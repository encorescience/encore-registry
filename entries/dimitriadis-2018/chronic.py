"""Read the chronic recordings' deposited results from EBRAINS and analyse them.

The data set is EBRAINS 1YN8-1J4 version 1 (knowledge graph id DATASET below), by the paper's
authors. Only plain arrays (.npy without pickles, and the t-SNE program's result.dat) are read,
over https and into memory. The pickled data frames beside them are never loaded.
"""
import io
import json
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import requests
from scipy import ndimage, signal, stats
from scipy.spatial.distance import cdist

DATASET = "73bb52d7-d217-4da1-98f8-d81e10063499"
DATASET_ID, DATASET_VERSION = "1YN8-1J4", "v1"
URL = "https://data-proxy.ebrains.eu/api/v1/public/datasets/" + DATASET + "/"
RATE = 20000            # samples per second
MICRONS = 2.25          # position unit to micrometres, POSITION_MULT in the authors' code
FULL, LONG, SPARSE = ("", "Analysis/NeuropixelSimulations/Long/Kilosort/",
                      "Analysis/NeuropixelSimulations/Sparce/Kilosort/")

# session name: folder, folder of the sorting. "Data sets used.docx" names the denoised sorting for Animal 1
# days 7 and 10, but on day 7 only 102 of its units are marked, so the other sorting is read there.
SESSIONS = {
    "Animal 1 day 3": ("AK_33.1/2018_04_23-11_49/", "Analysis/Kilosort/"),
    "Animal 1 day 7": ("AK_33.1/2018_04_27-09_44/", "Analysis/Kilosort/"),
    "Animal 1 day 10": ("AK_33.1/2018_04_30-11_38/", "Analysis/Denoised/Kilosort/"),
    "Animal 2 day 3": ("AK_47.2/2019_06_18-10_15/", "Analysis/Kilosort/"),
    "Animal 2 day 10": ("AK_47.2/2019_06_25-12_50/", "Analysis/Kilosort/"),
    "Animal 3 day 7": ("AK_47.1/2019_07_04-11_51/", "Analysis/Kilosort/"),
}
LAST = {1: "Animal 1 day 10", 2: "Animal 2 day 10", 3: "Animal 3 day 7"}

# Upper edge of each region in micrometres from the probe's lowest electrode, BRAIN_REGIONS in the
# authors' constants_33p1.py, constants_47p2.py and constants_47p1.py (commit f138cf5).
REGIONS = {
    1: {"Cortex": 8100, "CA1": 6200, "CA3": 5030, "LPMR/LDVL": 4410, "Po": 3420, "VPM": 2200,
        "ZI": 1210, "Subthalamic nucleus": 750, "Internal capsule": 300},
    2: {"Cortex": 7990, "CA1": 5460, "CA3": 4475, "LPMR/LDVL": 3735, "Po": 2730, "VPM": 2400, "ZI": 720},
    3: {"Cortex": 7220, "CA1": 5460, "CA3": 4475, "LPMR/LDVL": 3735, "Po": 2730, "VPM": 2400},
}
SEVEN = ["Cortex", "CA1", "CA3", "LPMR/LDVL", "Po", "VPM", "ZI"]
_S1, _S2, _S3 = (SESSIONS[LAST[a]][0] for a in (1, 2, 3))
_SP = "Analysis/NeuropixelSimulations/Sparce/Results/Tsnes/SpikingVectors/All_spikes_100msbin_count_top40PCs_"
_FU = "/SpikingVectors/All_spikes_100msbin_count_top40PCs_"
_V = "/Video/CroppedVideo_100ms_Top100PCs/"
EMBEDDINGS = {      # full probe, Sparse 4 shanks, video: the folders of compare_tsnes_for_nn_and_sparse.py
    1: (_S1 + "Analysis/Tsne" + _FU + "6Kiters/", _S1 + _SP + "6Kiter/", _S1 + "Analysis/Tsne" + _V),
    2: (_S2 + "Analysis/Tsnes" + _FU + "10Kiter/", _S2 + _SP + "10Kiter/", _S2 + "Analysis/Tsnes" + _V),
    3: (_S3 + "Analysis/Tsnes" + _FU + "6Kiter/", _S3 + _SP + "6Kiter/", _S3 + "Analysis/Tsnes" + _V),
}
CODE_EPS = {1: 0.022, 2: 0.025, 3: 0.015}   # t_sne_cropped_video.py of each animal


def fetch(path, first=None, last=None):
    """The bytes of a file, or of the range first to last, with retries."""
    headers = {} if first is None else {"Range": f"bytes={first}-{last}"}
    for attempt in range(8):
        try:
            r = requests.get(URL + requests.utils.quote(path), headers=headers, timeout=300)
            if r.ok:
                return r.content
            problem = f"{r.status_code} {r.text[:200]}"
        except requests.RequestException as error:
            problem = repr(error)
        time.sleep(3)
    raise OSError(f"{path}: {problem}")


def folder_listing(prefix=""):
    """Files (with bytes) and folders directly under a folder of the data set."""
    for attempt in range(8):
        r = requests.get(URL.rstrip("/"), params=dict(prefix=prefix, delimiter="/", limit=1000), timeout=300)
        if r.ok:
            break
        time.sleep(3)                               # it answers 504 now and then
    r.raise_for_status()
    return {o.get("name") or o["subdir"]: o.get("bytes") for o in r.json()["objects"]}


def pieces(path):
    """Where a file's bytes are: [(path, bytes)]. A large file is served as a JSON list of its pieces."""
    if not fetch(path, 0, 1).startswith(b"["):
        return [(path, float("inf"))]
    top = path.split("/")[0] + "/"
    return [(top + p["name"].split("/" + top, 1)[1], p["bytes"]) for p in json.loads(fetch(path))]


def fetch_range(parts, first, stop):
    """Bytes first to stop (exclusive) of a file given by its pieces."""
    out, at = [], 0
    for path, size in parts:
        low, high = max(first, at), min(stop, at + size)
        if low < high:
            out.append(fetch(path, low - at, high - at - 1))
        at += size
    return b"".join(out)


def array(path):
    return np.load(io.BytesIO(fetch(path)), allow_pickle=False)


def fetch_all(paths, reader=array):
    with ThreadPoolExecutor(6) as pool:
        return list(pool.map(reader, paths))


def embedding(folder):
    """The result.dat of the Barnes-Hut t-SNE program: two int32 (points, dimensions), then doubles."""
    raw = fetch(folder + "result.dat")
    n, d = np.frombuffer(raw, "<i4", 2)
    return np.frombuffer(raw, "<f8", n * d, offset=8).reshape(n, d)


def sorting(session, version=FULL):
    """Spike samples and unit of every spike of a kept unit (mark above 0), and the marks of those units."""
    folder, main = SESSIONS[session]
    base = folder + (version or main)
    marks, times, templates = fetch_all([base + f for f in
                                         ("template_marking.npy", "spike_times.npy", "spike_templates.npy")])
    marks, times, templates = marks.ravel(), times.ravel().astype(np.int64), templates.ravel().astype(np.int64)
    kept = np.flatnonzero(marks > 0)
    index = np.full(marks.size, -1)
    index[kept] = np.arange(kept.size)
    unit = index[templates]
    good = unit >= 0
    return dict(times=times[good], unit=unit[good], marks=marks[kept].astype(int), found=times.size,
                last=int(times.max()))


def binned(times, unit, units, width, start, bins):
    """Spike counts, units by bins of `width` samples from sample `start`."""
    b = (times - start) // width
    ok = (times >= start) & (b < bins)
    return np.bincount(unit[ok] * bins + b[ok], minlength=units * bins).reshape(units, bins)


def variance_explained(counts, components=40):
    """Share of variance in the first principal components of windows (samples) by neurons (features)."""
    x = counts.astype(np.float32)
    x -= x.mean(1, keepdims=True)
    values = np.linalg.eigvalsh((x @ x.T).astype(float))[::-1]
    return values[:components].sum() / values.sum()


def region_of(depth, animal):
    """Name of the region of each depth in micrometres from the lowest electrode."""
    names = list(REGIONS[animal])
    tops = np.array([REGIONS[animal][n] for n in names])
    out = []
    for d in depth:
        above = np.flatnonzero(tops >= d)
        out.append(names[above[np.argmin(tops[above])]] if above.size else names[int(np.argmax(tops))])
    return np.array(out)


# ---- firing around pokes ---------------------------------------------------------------------------

def around(s, units, events, seconds=8.0, width=None, step=None):
    """Mean rate of each unit around each event, events by units by windows, scaled 0 to 1 per trial.

    Windows of `width` samples every `step`, `seconds` to each side. A unit whose rate does not change
    in a trial is left at 0 there."""
    width = width or RATE // 4
    step = step or width
    fine = np.gcd(width, step)
    n = int(round(2 * seconds * RATE / fine))
    order = np.argsort(s["times"], kind="stable")
    times, unit = s["times"][order], s["unit"][order]
    out = []
    for e in events:
        start = int(e - seconds * RATE)
        a, b = np.searchsorted(times, [start, start + n * fine])
        c = binned(times[a:b], unit[a:b], units, fine, start, n).cumsum(1)
        c = np.pad(c, ((0, 0), (1, 0)))
        first = np.arange(0, n - width // fine + 1, step // fine)
        out.append(c[:, first + width // fine] - c[:, first])
    x = np.array(out, dtype=np.float32)
    raw = x / (width / RATE)
    low, high = x.min(2, keepdims=True), x.max(2, keepdims=True)
    return np.divide(x - low, high - low, out=np.zeros_like(x), where=high > low), raw


def cluster_test(a, b, direction, seed, permutations=1000, alpha=0.05, minimum=5, statistic="area",
                 welch=False):
    """Cluster permutation test between the trials of a and b (trials by units by windows).

    direction: 'increase', 'decrease' (one-sided) or 'both' (two-sided). Returns the labelled map of the
    clusters of at least `minimum` points and the Monte-Carlo p-value of each, from the distribution of
    the largest cluster."""
    shape, n1 = a.shape[1:], len(a)
    x = np.concatenate([a, b]).reshape(n1 + len(b), -1).astype(np.float32)
    n, n2 = len(x), len(b)
    square, total, total2 = x ** 2, x.sum(0), (x ** 2).sum(0)

    def maps(member):
        s1, q1 = member @ x, member @ square
        m1, m2 = s1 / n1, (total - s1) / n2
        v1 = np.maximum(q1 / n1 - m1 ** 2, 0) * n1 / (n1 - 1)
        v2 = np.maximum((total2 - q1) / n2 - m2 ** 2, 0) * n2 / (n2 - 1)
        if welch:
            e1, e2 = v1 / n1, v2 / n2
            se2 = e1 + e2
            df = se2 ** 2 / np.maximum(e1 ** 2 / (n1 - 1) + e2 ** 2 / (n2 - 1), 1e-30)
        else:
            se2 = ((n1 - 1) * v1 + (n2 - 1) * v2) / (n - 2) * (1 / n1 + 1 / n2)
            df = n - 2
        t = np.where(se2 > 1e-10, (m1 - m2) / np.sqrt(np.maximum(se2, 1e-10)), 0)
        limit = stats.t.ppf(1 - (alpha / 2 if direction == "both" else alpha), df)
        hit = {"increase": t > limit, "decrease": t < -limit, "both": np.abs(t) > limit}[direction]
        return t, hit

    def clusters(t, hit):
        labels, k = ndimage.label(hit.reshape(shape))
        sizes = np.bincount(labels.ravel(), minlength=k + 1)
        weight = sizes if statistic == "area" else np.bincount(labels.ravel(), np.abs(t), minlength=k + 1)
        sizes[0] = weight[0] = 0
        return labels, sizes, weight

    first = np.zeros((1, n), np.float32)
    first[0, :n1] = 1
    t, hit = maps(first)
    labels, sizes, weight = clusters(t[0], hit[0])
    rng = np.random.default_rng(seed)
    largest = []
    for start in range(0, permutations, 50):
        member = np.zeros((min(50, permutations - start), n), np.float32)
        for row in member:
            row[rng.permutation(n)[:n1]] = 1
        tt, hh = maps(member)
        largest += [clusters(u, h)[2].max() for u, h in zip(tt, hh)]
    largest = np.array(largest)
    keep = np.flatnonzero(sizes >= minimum)
    p = np.array([((largest >= weight[k]).sum() + 1) / (permutations + 1) for k in keep])
    return dict(labels=labels, keep=keep, p=p, sizes=sizes[keep], t=t[0].reshape(shape),
                mask=np.isin(labels, keep[p < 0.05]) if keep.size else np.zeros(shape, bool))


# ---- embeddings ------------------------------------------------------------------------------------

def density_clusters(points, eps=0.025, minimum=40):
    """DBSCAN labels after scaling each axis to run from -1 to 1, as the authors' fit_dbscan does."""
    from sklearn.cluster import DBSCAN
    low, high = points.min(0), points.max(0)
    return DBSCAN(eps=eps, min_samples=minimum, n_jobs=4).fit(2 * (points - low) / (high - low) - 1).labels_


def mean_distance(points):
    return np.mean([cdist(points[i:i + 2000], points).mean(1).sum() for i in range(0, len(points), 2000)]) \
        * len(range(0, len(points), 2000)) / len(points)


def spreads(points, labels, seed, sample=20000):
    """Mean distance within each behavioural cluster over the mean distance of `sample` random points."""
    rng = np.random.default_rng(seed)
    overall = mean_distance(points[rng.choice(len(points), min(sample, len(points)), replace=False)])
    return np.array([mean_distance(points[labels == k]) for k in np.unique(labels) if k >= 0]) / overall


# ---- spread of a spike over the electrodes -----------------------------------------------------------

def template_troughs(session, channels_at_once=64):
    """Lowest value over time of every Kilosort template on every electrode, and the electrodes' positions.

    templates.npy (about 1 GB) is stored channel after channel, so it is read in pieces and never held whole."""
    folder, main = SESSIONS[session]
    head = fetch(folder + main + "templates.npy", 0, 255)
    size = 10 + int.from_bytes(head[8:10], "little")
    text = head[10:size].decode("latin1")
    if "'<f4'" not in text or "'fortran_order': True" not in text:
        raise ValueError(text)
    n, t, c = (int(v) for v in text.split("'shape': (")[1].split(")")[0].split(","))
    block = n * t * 4

    def piece(first):
        last = min(first + channels_at_once, c)
        raw = fetch(folder + main + "templates.npy", size + first * block, size + last * block - 1)
        return np.frombuffer(raw, "<f4").reshape(n, t, last - first, order="F").min(1)

    with ThreadPoolExecutor(4) as pool:
        low = np.concatenate(list(pool.map(piece, range(0, c, channels_at_once))), axis=1)
    return low, array(folder + main + "channel_positions.npy") * MICRONS


def average_troughs(session, kept):
    """Depth of the average raw waveform's trough below its median, kept unit by electrode, in counts of the
    raw AP file.

    avg_spike_template.npy holds averages of raw samples over the spikes of each of the 2240 templates. For
    Animal 1 day 10 the file of that name has only 838 rows; the full one is avg_spike_template_original.npy."""
    folder, main = SESSIONS[session]
    name = "avg_spike_template_original.npy" if session == LAST[1] else "avg_spike_template.npy"
    parts = pieces(folder + main + name)
    head = fetch_range(parts, 0, 256)
    size = 10 + int.from_bytes(head[8:10], "little")
    text = head[10:size].decode("latin1")
    n, c, t = (int(v) for v in text.split("'shape': (")[1].split(")")[0].split(","))
    if "<f8" not in text or "'fortran_order': False" not in text or n <= kept.max():
        raise ValueError(text)
    block = c * t * 8

    def eight(k):                                   # requests of about 9 MB; many small ones are ten times slower
        x = np.frombuffer(fetch_range(parts, size + k * block, size + min(k + 8, n) * block), "<f8").reshape(-1, c, t)
        return (np.median(x, 2) - x.min(2)).astype(np.float32)

    depth = np.zeros((n, c), np.float32)
    wanted = np.unique(kept // 8) * 8
    with ThreadPoolExecutor(12) as pool:
        for k, part in zip(wanted, pool.map(eight, wanted)):
            depth[k:k + 8] = part
    return depth[kept]


def raw_noise(session, seconds=5):
    """The Methods' sigma of every sorted electrode, in counts of the raw AP file (int16, 1368 channels), over
    the 5 s from seven tenths of the file (the window of the code for the acute recordings), after a
    third-order Butterworth band-pass of 500 to 3500 Hz (the Methods' band)."""
    folder, main = SESSIONS[session]
    parts = pieces(folder + "Data/Amplifier_APs.bin")
    samples = sum(size for _, size in parts) // (2 * 1368)
    start, step = samples // 10 * 7, RATE // 4
    with ThreadPoolExecutor(8) as pool:
        raw = list(pool.map(lambda k: fetch_range(parts, (start + k * step) * 2736, (start + (k + 1) * step) * 2736),
                            range(seconds * 4)))
    x = np.frombuffer(b"".join(raw), "<i2").reshape(-1, 1368)
    sos = signal.butter(3, [500, 3500], "bandpass", fs=RATE, output="sos")
    electrodes = array(folder + main + "channel_map.npy").ravel()
    return np.array([np.median(np.abs(signal.sosfiltfilt(sos, x[:, e].astype(float)))) for e in electrodes]) / 0.6745


def group_sizes(hit, peak, positions, reach=50.0):
    """Electrodes in `hit` (unit by electrode) that connect to the unit's peak electrode in steps of up to
    `reach` micrometres. The paper gives no distance. 50 um (two rows, so that one missing row does not cut a
    group) is a choice of this attempt, and the notebook shows 25 and 33 um beside it."""
    near = cdist(positions, positions) <= reach
    sizes = []
    for row, start in zip(hit, peak):
        group = np.zeros(len(positions), bool)
        group[start] = row[start]
        while True:
            grown = row & near[group].any(0)
            if grown.sum() <= group.sum():
                break
            group = grown
        sizes.append(int(group.sum()))
    return np.array(sizes)


# ---- jobs, each for a process of its own --------------------------------------------------------------

def load_summary(session):
    """Counts, spike rate, unit depths and variance explained of a session and of its reduced sorts."""
    folder, main = SESSIONS[session]
    animal = int(session.split()[1])
    s = sorting(session)
    r = requests.get(URL + requests.utils.quote(folder + "Data/Sync.bin"), headers={"Range": "bytes=0-1"}, timeout=300)
    seconds = int(r.headers["Content-Range"].split("/")[1]) / 2 / RATE      # one 16-bit word per sample
    out = dict(session=session, marks=np.bincount(s["marks"], minlength=8), spikes=len(s["times"]),
               found=s["found"], minutes=seconds / 60, sorted_minutes=s["last"] / RATE / 60, reduced={}, pca={})
    if session == "Animal 1 day 3":
        return out                                                          # no positions, not analysed further
    depth = array(folder + main + "weighted_template_positions.npy")[:, 1] * MICRONS
    out["regions"] = region_of(depth, animal)
    if session != LAST[animal]:
        return out
    out["electrodes"] = {}
    versions = {"full": (FULL, s), "Sparse long": (LONG, None), "Sparse 4 shanks": (SPARSE, None)}
    for name, (version, have) in versions.items():
        have = have or sorting(session, version)
        out["reduced"][name] = np.bincount(have["marks"], minlength=8)
        out["electrodes"][name] = array(folder + (version or main) + "channel_map.npy").ravel()
        if name != "Sparse long":
            c = binned(have["times"], have["unit"], len(have["marks"]), RATE // 10, 0, have["last"] // (RATE // 10))
            out["pca"][name] = (variance_explained(c), variance_explained(c > 0), c.shape)
    return out


def poke_events(animal, seed, end):
    """The deposited exploratory pokes used here, up to sample `end`, and as many random times between the
    first and the last of them."""
    e = array(SESSIONS[LAST[animal]][0] + "Analysis/Results/EventsDefinitions/"
              "events_first_pokes_after_5_delay_non_reward.npy").ravel()
    deposited = len(e)
    rng = np.random.default_rng(seed)
    e = e[:-1] if animal == 1 else e[1:]            # the code's scripts drop this one
    e = e[e < end]                                  # Animal 1's sorting stops before its last poke
    if animal == 3:
        e = np.sort(rng.choice(e, 100, replace=False))
    return deposited, e, np.sort(rng.choice(np.arange(e.min(), e.max(), 100), len(e), replace=False))


def poke_analysis(animal, seeds, permutations):
    """The cluster tests of fig4-poke-clusters for one animal, under every reading and seed."""
    session = LAST[animal]
    folder, main = SESSIONS[session]
    s = sorting(session)
    units = len(s["marks"])
    depth = array(folder + main + "weighted_template_positions.npy")[:, 1] * MICRONS
    order = np.argsort(depth)
    regions = region_of(depth[order], animal)
    end = s["last"] - 8 * RATE
    centre = np.arange(64) * 0.25 - 7.875
    rows, keep = [], {}

    def test(a, b, times, seed, label, direction, **options):
        q = cluster_test(a, b, direction, seed, permutations, **options)
        w = times[np.nonzero(q["mask"])[1]]
        rows.append(dict(animal=animal, seed=seed, test=label, direction=direction, clusters=len(q["p"]),
                         significant=int((q["p"] < 0.05).sum()), smallest_p=q["p"].min() if len(q["p"]) else np.nan,
                         regions=[r for r in SEVEN if q["mask"][regions == r].any()], points=len(w),
                         in_window=float(((w > -1) & (w < 6)).mean()) if len(w) else np.nan))
        return q

    for k, seed in enumerate(seeds):
        deposited, e, r = poke_events(animal, seed, end)
        (a, rate), (b, other) = around(s, units, e), around(s, units, r)
        a, b = a[:, order], b[:, order]
        for direction in ("increase", "decrease", "both"):
            q = test(a, b, centre, seed, "Methods", direction)
            if k == 0 and direction == "both":
                mean, reference = rate[:, order].mean(0), other[:, order].mean(0)
                low, high = mean.min(1, keepdims=True), mean.max(1, keepdims=True)
                keep = dict(animal=animal, deposited=deposited, used=len(e), random=len(r), regions=regions,
                            centre=centre, mask=q["mask"], silent=int((high == low).sum()),
                            average=(mean - low) / np.where(high > low, high - low, 1))
        if k == 0:
            test(a, b, centre, seed, "sum of t", "both", statistic="sum")
            wide, step = RATE // 2, RATE // 5       # the code's step of 20 frames (1/6 s) is no whole number of samples
            a2, b2 = around(s, units, e, width=wide, step=step)[0][:, order], around(s, units, r, width=wide, step=step)[0][:, order]
            t2 = np.arange(a2.shape[2]) * step / RATE - 8 + 0.25
            test(a2, b2, t2, seed, "code", "both", alpha=0.05 if animal == 1 else 0.02,
                 minimum=5 if animal == 1 else 6, welch=True)
    return rows, keep


PAPER_COUNT = 1.2 / 1023 * 1171.87      # uV per count in the paper's scale (cmos.py); 1.173 at a gain of 1000


def spread_analysis(session):
    """Electrodes per spike under each reading of spike-spread-40-electrodes, one row per reading and joining
    distance, and a check of the average waveforms against the templates."""
    folder, main = SESSIONS[session]
    s = sorting(session)
    marks = array(folder + main + "template_marking.npy").ravel()
    kept = np.flatnonzero(marks > 0)
    weight = np.bincount(s["unit"], minlength=len(kept))
    low, positions = template_troughs(session)
    low = low[kept]
    rows = []

    def add(reading, hit, peak):
        for reach in (50, 33, 25):
            sizes = group_sizes(hit, peak, positions, reach)
            order = np.argsort(sizes)
            share = np.cumsum(weight[order]) / weight.sum()
            q = [int(sizes[order][np.searchsorted(share, p)]) for p in (0.05, 0.5, 0.95)]
            rows.append({"session": session, "reading": reading, "reach": reach, "5%": q[0], "median": q[1], "95%": q[2],
                         "spikes on 40 or more": weight[sizes >= 40].sum() / weight.sum(),
                         "spikes on 9 to 55": weight[(sizes >= 9) & (sizes <= 55)].sum() / weight.sum(),
                         "smallest": int(sizes.min()), "largest": int(sizes.max())})

    for m in (0.1, 0.2, 0.3, 0.5, 1.0):
        add(f"template, {m} SD below median", low < (np.median(low, 1) - m * low.std(1))[:, None], low.argmin(1))
    depth, sigma = average_troughs(session, kept), raw_noise(session)
    works = sigma > 0
    for m in (1, 2):
        add(f"average, over {m} x own noise", (depth > m * sigma) & works, np.where(works, depth, -1).argmax(1))
    add("average, over the paper's 12 uV", depth > 12 / PAPER_COUNT, depth.argmax(1))
    apart = np.linalg.norm(positions[depth.argmax(1)] - positions[low.argmin(1)], axis=1)
    # The noise reading again, on the units whose average waveform peaks where the template does.
    same = apart <= 50
    sizes = group_sizes(((depth > sigma) & works)[same], np.where(works, depth, -1).argmax(1)[same], positions, 50)
    part = weight[same] / weight[same].sum()
    return rows, dict(session=session, units=len(kept), electrodes=len(sigma), without_signal=int((~works).sum()),
                      noise_counts=np.median(sigma[works]), noise_uV_at_gain_1000=np.median(sigma[works]) * 1.2e6 / 1023 / 1000,
                      noise_uV_paper_scale=np.median(sigma[works]) * PAPER_COUNT,
                      same_peak_within_50_um=float(same.mean()),
                      same_peak_40_or_more=part[sizes >= 40].sum(),
                      same_peak_9_to_55=part[(sizes >= 9) & (sizes <= 55)].sum())
