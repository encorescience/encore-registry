"""Loading and measures for CRCNS hc-19 (Ciliberti, Michon & Kloosterman 2018, eLife 7:e36275).

The data set is read from the public CRCNS bucket, streaming each tar.gz archive once
(fsspec + tarfile in stream mode); nothing is written to disk.

Where each parameter comes from is said next to it:
  [claims]  the claim's criterion in claims/ciliberti-2018.yaml (which cites the paper or code);
  [paper]   a passage of the paper (Materials and methods, section named), taken under
            protocol step 1.6;
  [data]    a configuration file deposited in hc-19 with the data;
  [assumed] a choice the paper leaves open, stated as an assumption in the attempt record;
  [standard] a detail that cannot change a result (plotting, seeds).
"""
import io
import pickle
import re
import sys
import tarfile
import types

import fsspec
import h5py
import numpy as np
import yaml
from scipy.ndimage import gaussian_filter1d
from scipy.signal import lfilter

DATASET = "hc-19"
VERSION = "unversioned"   # CRCNS data sets are not versioned (docs/archives/crcns.md)
DOI = "10.6080/K0PN93T4"
BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-19/live/"
SESSIONS = {1: "2017_08_23", 2: "2017_08_24", 3: "2017_08_25"}   # datasets 1-3 are numbered by date [claims]
EPOCH_DIR = {"RUN1": "prerun", "REST": "sleep", "RUN2": "postrun"}  # data descriptor, page 2
LIVE = {"REST": (2.5, 0.5), "RUN2": (3.0, 0.65)}  # live (theta_mua, theta_sharp) [paper, Parameter characterization]
N_BINS = 3            # [paper, Parameter characterization]
LOCKOUT = 0.075       # s [paper, Implementation; data, sink lockout_period: 75]
BIN = 0.010           # s, online decoding bin [paper]


# ----------------------------------------------------------------------------- streaming
MEMBERS = {}   # archive path -> [(member name, size)] of every member read, for the listings asked for


def _stream_tar(path, want, stop=None):
    """Yield (name, bytes) for members of a remote tar.gz whose name satisfies want(name); every
    member name read is kept in MEMBERS[path]. stop(names_found) ends the stream early."""
    names = MEMBERS.setdefault(path, [])
    found = []
    with fsspec.open(BUCKET + path, block_size=2**22) as f:
        tf = tarfile.open(fileobj=f, mode="r|gz")
        for m in tf:
            names.append((m.name, m.size))
            if m.isfile() and want(m.name):
                found.append(m.name)
                yield m.name, tf.extractfile(m).read()
                if stop is not None and stop(found):
                    return


class _Segment:  # stand-in for fklab.segments.Segment, whose pickles hold an (n, 2) array in _data
    pass


class _Unpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if module.startswith("fklab"):
            return _Segment
        if module.startswith("numpy.core"):
            module = module.replace("numpy.core", "numpy._core")
        return super().find_class(module, name)


def _unpickle(b):
    return _Unpickler(io.BytesIO(b), encoding="latin1").load()


def _load_object_npy(b):
    # object arrays saved by Python 2 numpy: the header line is followed by a pickle
    return _unpickle(b[b.find(b"\n") + 1:])


NEV_DTYPE = np.dtype([("nstx", "<i2"), ("pid", "<i2"), ("psize", "<i2"), ("ts", "<u8"),
                      ("eid", "<i2"), ("ttl", "<u2"), ("crc", "<i2"), ("d1", "<i2"), ("d2", "<i2"),
                      ("extra", "<i4", 8), ("s", "S128")])


def read_nev(b):
    """Neuralynx event file: 16 kB text header, then 184-byte records (Neuralynx format)."""
    return np.frombuffer(b[16384:], NEV_DTYPE)


def load_preprocessed():
    """Stream PreprocessedDatasets.tar.gz (140 MB) and return a dict keyed by (session, epoch)."""
    raw = dict(_stream_tar("data/PreprocessedDatasets.tar.gz", lambda n: True))
    out = {}
    for s, day in SESSIONS.items():
        for ep, d in EPOCH_DIR.items():
            pre = f"PreprocessedDatasets/dataset_{day}_{d}/"
            files = {k[len(pre):]: v for k, v in raw.items() if k.startswith(pre)}
            h5name = [k for k in files if k.endswith(".hdf5")][0]
            h = h5py.File(io.BytesIO(files[h5name]), "r")
            e = {"file": pre + h5name,
                 "start": float(h["general/start_time"][0]), "stop": float(h["general/stop_time"][0]),
                 "t": h["behavior/time"][:], "pos": h["behavior/linear_position"][:],
                 "speed": h["behavior/speed"][:],
                 "spikes": {tt: (h[f"ephys/{tt}/spikes/times"][:], h[f"ephys/{tt}/spikes/amplitudes"][:])
                            for tt in h["ephys"]},
                 "info": yaml.safe_load(files["preprocessing_info.yaml"]) if "preprocessing_info.yaml" in files else None}
            h.close()
            if "candidate_events.p" in files:
                e["bursts"] = np.asarray(_unpickle(files["candidate_events.p"]).__dict__["_data"], float)
                e["posteriors"] = list(_load_object_npy(files["posteriors_candidate_events.npy"]))
                e["burst_params"] = yaml.safe_load(files["candidate_detection_params.yaml"])
            if "Events.nev" in files:
                e["nev"] = read_nev(files["Events.nev"])
                e["nev_bytes"] = files["Events.nev"]
            out[(s, ep)] = e
    return out


_FALCON_TYPES = {"uint8": "u1", "uint16": "<u2", "uint32": "<u4", "uint64": "<u8", "int32": "<i4",
                 "int64": "<i8", "float32": "<f4", "float64": "<f8", "bool": "?"}


def falcon_dtype(b):
    """Record layout of a Falcon binary file, read from its YAML header ('- name type (count)')."""
    head = b[: b.find(b"\n...\n")].decode()
    fields = []
    for name, typ, cnt in re.findall(r"- (\w+) (\w+) \((\d+)\)", head):
        cnt = int(cnt)
        if typ == "string":
            fields.append((name, f"S{cnt}"))
        else:
            fields.append((name, _FALCON_TYPES[typ], cnt) if cnt > 1 else (name, _FALCON_TYPES[typ]))
    return np.dtype(fields)


def _falcon_binary(b, dtype=None):
    dtype = dtype or falcon_dtype(b)
    h = b.find(b"\n...\n") + 5     # YAML header ends with '...'
    n = (len(b) - h) // dtype.itemsize  # a trailing partial record (file cut while writing) is dropped
    return np.frombuffer(b[h:h + n * dtype.itemsize], dtype)


def falcon_tail_bytes(b):
    h = b.find(b"\n...\n") + 5
    return (len(b) - h) % falcon_dtype(b).itemsize


def _parse_replay_yaml(text):
    recs = []
    for blk in text.split("- stream:")[1:]:
        d = dict(re.findall(r"(serial_number|hardware_ts|source_ts|event): (\S+)", blk))
        recs.append((int(d["serial_number"]), int(d["hardware_ts"]), int(d["source_ts"]), d["event"]))
    return recs


def synch_features(a, half_window=6):
    """Per 10 ms bin: spike count, MAP grid index, MAP arm (-1 off the arms), sharpness.

    Sharpness is the posterior mass within half_window grid bins of the MAP
    ([data] replayidentifier half_integration_window: 6; [paper] 'within approximately 14 cm').
    The posterior is the stored log likelihood exponentiated and normalised (uniform prior, [paper] Decoding)."""
    ll = a["log_likelihood"]
    ll = ll - np.max(np.where(np.isfinite(ll), ll, -np.inf), 1, keepdims=True)
    lik = np.where(np.isfinite(ll), np.exp(ll), 0.0)
    post = lik / lik.sum(1, keepdims=True)
    imap = np.argmax(post, 1)
    cs = np.concatenate([np.zeros((len(post), 1)), np.cumsum(post, 1)], 1)
    lo = np.clip(imap - half_window, 0, post.shape[1])
    hi = np.clip(imap + half_window + 1, 0, post.shape[1])
    sharp = cs[np.arange(len(post)), hi] - cs[np.arange(len(post)), lo]
    return {"hw": a["hardware_ts"].astype(np.int64), "serial": a["serial_number"].astype(np.int64),
            "n": a["n_spikes"].astype(np.int64), "imap": imap.astype(np.int16),
            "sharp": sharp.astype(np.float32), "pmax": post.max(1).astype(np.float32),
            "ll": np.where(np.isfinite(ll), ll, -1e30).astype(np.float32)}


def rebin(feat, k, half_window=6):
    """Features for bins of k x 10 ms: the log likelihoods of k consecutive 10 ms bins are summed
    (the clusterless likelihood of a longer bin is the product of those of its parts), spike
    counts summed; the bin is stamped with the hardware time of its first 10 ms bin."""
    if k == 1:
        return feat
    n = len(feat["n"]) // k
    ll = feat["ll"][: n * k].astype(np.float64).reshape(n, k, -1).sum(1)
    ll = ll - ll.max(1, keepdims=True)
    post = np.exp(ll)
    post /= post.sum(1, keepdims=True)
    imap = np.argmax(post, 1)
    cs = np.concatenate([np.zeros((n, 1)), np.cumsum(post, 1)], 1)
    lo = np.clip(imap - half_window, 0, post.shape[1])
    hi = np.clip(imap + half_window + 1, 0, post.shape[1])
    out = {"hw": feat["hw"][: n * k: k], "n": feat["n"][: n * k].reshape(n, k).sum(1),
           "imap": imap, "sharp": cs[np.arange(n), hi] - cs[np.arange(n), lo]}
    return out


def set_arms(feat, content_nodes):
    """MAP arm per bin (0-2, -1 off the arms), from the deposited environment content_nodes.npy."""
    arm = np.full(len(feat["imap"]), -1, np.int8)
    for k, (a0, a1) in enumerate(content_nodes):
        arm[(feat["imap"] >= a0) & (feat["imap"] <= a1)] = k
    feat["arm"] = arm


RAW = {1: "2017-08-23_09-42-01", 2: "2017-08-24_09-36-44", 3: "2017-08-25_09-50-43"}


def load_raw_events(session, events=True):
    """Events.nev (when events) and info.yaml of a session from its raw Neuralynx archive (12 to
    16 GB), read as a stream until they are found (the members are in no fixed order); the
    preprocessed archive holds Events.nev for session 1 only."""
    path = f"data/dataset_{SESSIONS[session]}/{RAW[session]}.tar.gz"
    ends = ("/Events.nev", "/info.yaml") if events else ("/info.yaml",)
    want = lambda n: n.endswith(ends)
    out = {}
    for name, b in _stream_tar(path, want, stop=lambda found: len(found) >= len(ends)):
        out[name.split("/")[-1]] = b
    return {"nev": read_nev(out["Events.nev"]) if "Events.nev" in out else None,
            "info": yaml.safe_load(out["info.yaml"]) if "info.yaml" in out else None,
            "members_read": len(MEMBERS[path]), "archive": path}


def load_falcon(session, synch=True):
    """Stream falcon_files.tar.gz of a session (about 1 GB, 2 min) and keep what the analysis needs."""
    day = SESSIONS[session]
    keep = ("sink_replay", "stim_replay", "config_files", "/log/", "environment/content_nodes",
            "environment/grid", "mua/mua", "sink_synch" if synch else "@@")
    out = {"replay": {}, "stim": {}, "synch": {}, "config": {}, "log": {}}
    for name, b in _stream_tar(f"data/dataset_{day}/falcon_files.tar.gz",
                               lambda n: any(k in n for k in keep)):
        mm = re.search(r"falcon/output/([^/]+)/", name)
        ep = mm.group(1) if mm else None   # Falcon run folder: prerun, sleep (sleep1, sleep2), postrun
        if "sink_replay" in name:
            out["replay"][ep] = _parse_replay_yaml(b.decode())
        elif "stim_replay_arm" in name:
            arm = int(re.search(r"arm(\d)", name).group(1))
            out["stim"].setdefault(ep, {})[arm] = np.frombuffer(b, "<u8").astype(np.int64)
        elif "sink_synch" in name:
            out["synch"][ep] = synch_features(_falcon_binary(b))
            out["synch"][ep]["tail_bytes"] = falcon_tail_bytes(b)
            out["synch"][ep]["dtype"] = str(falcon_dtype(b))
            del b
        elif "config_files" in name:
            out["config"][name.split("/")[-1]] = b.decode()
        elif "/log/" in name:
            out["log"][name.split("/")[-1]] = b.decode(errors="replace")
        elif "environment/content_nodes" in name:
            out["content_nodes"] = np.load(io.BytesIO(b))
        elif "environment/grid" in name:
            out["grid"] = np.load(io.BytesIO(b))
        elif "encodingmodel_precomputations" in name and name.endswith("mua/mua.npy"):
            out["run1_mua"] = np.load(io.BytesIO(b))
    for feat in out["synch"].values():
        set_arms(feat, out["content_nodes"])
    return out


def runs_of(fal, ep):
    """Falcon run folders of an epoch: REST is 'sleep' (session 1: 'sleep1' and 'sleep2'), RUN2 'postrun'."""
    pre = {"REST": "sleep", "RUN2": "postrun", "RUN1": "prerun"}[ep]
    return sorted(k for k in fal["replay"] if k.startswith(pre))


def falcon_detections(fal, ep):
    """Online detections that drove a TTL: the serial numbers saved by the DigitalOutput sink
    (stim_replay_arm<k>.bin), looked up in the sink_replay events of the same run for their
    hardware time (s) and arm."""
    rows = []
    for run in runs_of(fal, ep):
        rec = {r[0]: r for r in fal["replay"][run]}
        for arm, serials in fal["stim"].get(run, {}).items():
            for s in serials:
                r = rec.get(int(s))
                rows.append((r[1] * 1e-6 if r else np.nan, arm, int(s), r[3] if r else ""))
    rows.sort()
    return (np.array([r[0] for r in rows]), np.array([r[1] for r in rows]),
            np.array([r[2] for r in rows]), [r[3] for r in rows])


def nev_detections(nev):
    """TTL times (s) of the 'detection' event strings in Events.nev."""
    s = nev["s"]
    return np.sort(nev["ts"][s == b"detection"].astype(np.int64)) * 1e-6


# ----------------------------------------------------------------------------- reference bursts
def ewma(x, span):
    alpha = 2.0 / (span + 1.0)
    y = lfilter([alpha], [1, alpha - 1], x, zi=[x[0] * (1 - alpha)])[0]
    return y


def detect_bursts(spike_times, start, stop, span=750, binsize=0.001, smooth=0.015,
                  low=0.5, high=2.5, merge=0.020, min_duration=0.0):
    """Reference population bursts, [paper] Offline detection of reference replay events:
    1 ms MUA histogram of all spikes, Gaussian smoothing (15 ms bandwidth, taken as the kernel SD,
    as fklab's smooth_mua_bw), detrended by the average of a forward and a backward exponentially
    weighted moving average (span in samples; the paper's 750 samples or 7.5 s are the two
    readings [claims]), z-scored over the epoch; periods above `low` with a peak of at least `high`,
    merged when less than 20 ms apart. min_duration is the deposited candidate_detection_params.yaml
    value (0.02 s), run as a variant [data]."""
    edges = np.arange(start, stop + binsize, binsize)
    mua = np.histogram(spike_times, edges)[0].astype(float) / binsize
    mua = gaussian_filter1d(mua, smooth / binsize)
    trend = 0.5 * (ewma(mua, span) + ewma(mua[::-1], span)[::-1])
    z = mua - trend
    z = (z - z.mean()) / z.std()
    above = z > low
    d = np.diff(np.concatenate([[0], above.astype(int), [0]]))
    on, off = np.where(d == 1)[0], np.where(d == -1)[0]
    keep = np.array([z[a:b].max() >= high for a, b in zip(on, off)], bool)
    on, off = on[keep], off[keep]
    t0 = edges[on]
    t1 = edges[off]
    if len(t0):
        segs = [[t0[0], t1[0]]]
        for a, b in zip(t0[1:], t1[1:]):
            if a - segs[-1][1] < merge:
                segs[-1][1] = b
            else:
                segs.append([a, b])
        segs = np.array(segs)
    else:
        segs = np.zeros((0, 2))
    if min_duration > 0:
        segs = segs[np.diff(segs, axis=1)[:, 0] >= min_duration]
    return segs


# ----------------------------------------------------------------------------- replay content
def arm_slices_offline(posteriors, thr=1e-4):
    """Grid bins of each maze arm in the offline posteriors: the stored posteriors have two runs of
    near-zero mass (the gaps between arms on the linearised grid); the arms are the three blocks
    between them. The grid spacing is 2.15 cm [paper, Decoding]."""
    m = np.concatenate(posteriors).mean(0)
    low = m < thr
    runs, i = [], 0
    while i < len(m):
        if low[i]:
            j = i
            while j < len(m) and low[j]:
                j += 1
            runs.append((i, j))
            i = j
        else:
            i += 1
    inner = [r for r in runs if r[0] > 0 and r[1] < len(m)]
    inner = sorted(sorted(inner, key=lambda r: r[1] - r[0])[-2:])
    b = [0, inner[0][0], inner[0][1], inner[1][0], inner[1][1], len(m)]
    return [slice(b[0], b[1]), slice(b[2], b[3]), slice(b[4], b[5])]


GRID_CM = 2.15


def _arm_mass(P, arms):
    return np.stack([P[:, s].sum(1) for s in arms], 1)   # (T, 3)


def bias_measures(P, arms, rng, nshuffle=2000, shuffle="arms"):
    """Bias per arm, bias max scaled to [0, 1], and its z-score against shuffles that circularly
    shift the arm masses of each time bin independently [paper, Bias]. shuffle='grid' is the other
    reading of "a random circular shift of positions across the three arms": each time bin's
    posterior is rolled by a random number of grid bins over the whole linearised grid [assumed,
    a diagnostic variant]."""
    M = _arm_mass(P, arms)
    bias = M.mean(0)
    k = int(np.argmax(bias))
    bmax = (bias[k] - 1 / 3) / (2 / 3)
    if shuffle == "grid":
        T, X = P.shape
        cs = np.concatenate([np.zeros((T, 1)), np.cumsum(np.concatenate([P, P], 1), 1)], 1)
        sh = rng.integers(0, X, size=(nshuffle, T))
        ti = np.arange(T)[None, :]
        nb = np.zeros((nshuffle, 3))
        for a, s in enumerate(arms):
            lo = (s.start - sh) % X          # rolled by sh, the arm holds the mass that was at lo..
            nb[:, a] = (cs[ti, lo + (s.stop - s.start)] - cs[ti, lo]).mean(1)
        null = (nb.max(1) - 1 / 3) / (2 / 3)
    else:
        sh = rng.integers(0, 3, size=(nshuffle, len(M)))
        idx = (np.arange(3)[None, None, :] + sh[:, :, None]) % 3
        Ms = np.take_along_axis(np.broadcast_to(M, (nshuffle,) + M.shape), idx, 2)
        null = (Ms.mean(1).max(1) - 1 / 3) / (2 / 3)
    sd = null.std()
    z = (bmax - null.mean()) / sd if sd > 0 else (np.inf if bmax > null.mean() else 0.0)
    return bias, k, bmax, z


def line_fit(P_arm, width_cm=15.0, renorm=False):
    """Time-averaged posterior within 15 cm of the best constant-velocity line on one arm
    [paper, Line fit]: an exhaustive search over lines through the (time bin, grid bin) plane
    (start and end positions on the grid, a discrete Radon transform as in Davidson et al. 2009).
    renorm: whether each time bin's arm posterior is renormalised to sum to 1 first [assumed,
    both run]."""
    T, X = P_arm.shape
    if renorm:
        s = P_arm.sum(1, keepdims=True)
        P_arm = np.where(s > 0, P_arm / np.where(s > 0, s, 1), 0)
    w = int(round(width_cm / GRID_CM))
    cs = np.concatenate([np.zeros((T, 1)), np.cumsum(P_arm, 1)], 1)
    x0 = np.arange(X)
    # lines from (t=0, x=a) to (t=T-1, x=b), for every pair a, b on the grid
    tt = np.arange(T) / max(T - 1, 1)
    pos = x0[:, None, None] + (x0[None, :, None] - x0[:, None, None]) * tt[None, None, :]  # (X, X, T)
    c = np.rint(pos).astype(int)
    lo = np.clip(c - w, 0, X)
    hi = np.clip(c + w + 1, 0, X)
    ti = np.broadcast_to(np.arange(T), c.shape)
    mass = cs[ti, hi] - cs[ti, lo]
    score = mass.mean(2)
    i = np.unravel_index(np.argmax(score), score.shape)
    return float(score[i]), (int(i[0]), int(i[1]))


def _wcorr(Pa):
    """|weighted Pearson r| between time and position for posteriors Pa (..., T, X)."""
    T, X = Pa.shape[-2:]
    tot = Pa.sum((-2, -1), keepdims=True)
    w = Pa / np.where(tot > 0, tot, 1)
    t = np.arange(T, dtype=float)[:, None]
    x = np.arange(X, dtype=float)[None, :]
    mt = (w * t).sum((-2, -1), keepdims=True)
    mx = (w * x).sum((-2, -1), keepdims=True)
    ct = (w * (t - mt) * (x - mx)).sum((-2, -1))
    vt = (w * (t - mt) ** 2).sum((-2, -1))
    vx = (w * (x - mx) ** 2).sum((-2, -1))
    with np.errstate(invalid="ignore", divide="ignore"):
        r = np.abs(ct / np.sqrt(vt * vx))
    return np.nan_to_num(r)


def correlation_measures(P, arms, k, rng, nshuffle=2000):
    """|r| between time and position on the arm of bias max, and a sequence score.
    [paper, Correlation coefficient] samples 2000 trajectories from the partial posterior; here
    |r| is the posterior-weighted Pearson correlation, the value that sampling estimates
    [assumed]. The sequence score is the z-score of |r| against 2000 shuffles that circularly
    shift positions across the three arms per time bin [paper, Sequence score]; arms are aligned
    at their start and cut to the shortest arm for the shift [assumed]."""
    r = float(_wcorr(P[:, arms[k]]))
    L = min(s.stop - s.start for s in arms)
    blocks = np.stack([P[:, s.start:s.start + L] for s in arms], 1)  # (T, 3, L)
    T = len(P)
    sh = rng.integers(0, 3, size=(nshuffle, T))
    Pa = blocks[np.arange(T)[None, :], (k + sh) % 3]               # (nshuffle, T, L)
    null = _wcorr(Pa)
    sd = null.std()
    return r, float((r - null.mean()) / sd) if sd > 0 else 0.0


def score_part(P, arms, rng, renorm=False, with_corr=False, nshuffle=2000, shuffle="arms"):
    bias, k, bmax, z = bias_measures(P, arms, rng, nshuffle, shuffle)
    lf, _ = line_fit(P[:, arms[k]], renorm=renorm)
    out = {"arm": k, "bias_max": bmax, "bias_max_score": z, "line_fit": lf}
    if with_corr:
        out["r"], out["seq"] = correlation_measures(P, arms, k, rng, nshuffle=nshuffle)
    return out


def classify_burst(P, duration, arms, rng, renorm=False, split_rule="both", with_corr=False,
                   nshuffle=2000, bms_thr=3.0, lf_thr=0.1, compare="bias_max", shuffle="arms"):
    """Replay label of one burst [paper, Offline detection, last two paragraphs]:
    full and half events (central bin in both halves when odd) have replay when bias max score > 3
    and line fit score > 0.1; bursts > 100 ms are split when a half has replay and the full
    event's bias max is lower than that of the halves. split_rule: 'both' (lower than both halves,
    the text's 'the partial events') or 'replay_half' (lower than the half with replay) [assumed,
    both run]. compare: 'bias_max' compares the bias max itself, as the Methods say (the main
    reading, Methods first, reader step 2); 'bias_max_score' compares the bias max scores, as the
    claims file says the code does (a variant)."""
    full = score_part(P, arms, rng, renorm, with_corr, nshuffle, shuffle)
    full["replay"] = full["bias_max_score"] > bms_thr and full["line_fit"] > lf_thr
    res = {"full": full, "halves": None, "split": False}
    T = len(P)
    if duration > 0.100 and T >= 2:
        h = (T + 1) // 2
        halves = [P[:h], P[T - h:]]
        hs = []
        for Ph in halves:
            s = score_part(Ph, arms, rng, renorm, with_corr, nshuffle, shuffle)
            s["replay"] = s["bias_max_score"] > bms_thr and s["line_fit"] > lf_thr
            hs.append(s)
        res["halves"] = hs
        if any(s["replay"] for s in hs):
            if split_rule == "both":
                lower = all(full[compare] < s[compare] for s in hs)
            else:
                lower = all(full[compare] < s[compare] for s in hs if s["replay"])
            res["split"] = bool(lower)
    # single content: the full event has replay and is not split; joint: no single content and a
    # half has replay ([claims] replay-fraction, the code's is_joint); joint events are scored as
    # split events [paper, Evaluation of detection performance]
    res["single"] = bool(full["replay"] and not res["split"])
    res["joint"] = bool(not res["single"] and res["halves"] is not None and any(s["replay"] for s in res["halves"]))
    res["replay"] = res["single"] or res["joint"]
    return res


# ----------------------------------------------------------------------------- scoring
def score_epoch(bursts, labels, det_t, det_arm):
    """Confusion matrix of the online detections against the reference bursts
    [paper, Evaluation of detection performance]. Returns counts and per-burst records."""
    c = dict(TP=0, FN=0, FP_burst=0, TN=0, TPacc=0, FP_non_burst=0)
    recs = []
    inside_any = np.zeros(len(det_t), bool)
    for i, ((t0, t1), lab) in enumerate(zip(bursts, labels)):
        sel = np.where((det_t >= t0) & (det_t <= t1))[0]
        inside_any[sel] = True
        first = sel[0] if len(sel) else None
        dur = t1 - t0
        rec = {"i": i, "start": t0, "dur": dur, "detected": first is not None, "replay": lab["replay"],
               "joint": lab["joint"], "lat": None, "rel": None, "outcome": None}
        if first is not None:
            rec["lat"] = det_t[first] - t0
            rec["rel"] = rec["lat"] / dur
        if lab["joint"]:
            h = lab["halves"]
            if first is None:
                c["FN"] += 1; rec["outcome"] = "FN"
            else:
                half = 0 if rec["rel"] < 0.5 else 1
                if half == 1:
                    if h[0]["replay"]:
                        c["FN"] += 1
                    else:
                        c["TN"] += 1
                if h[half]["replay"]:
                    c["TP"] += 1; rec["outcome"] = "TP"
                    if det_arm[first] - 1 == h[half]["arm"]:
                        c["TPacc"] += 1; rec["acc"] = True
                    else:
                        rec["acc"] = False
                else:
                    c["FP_burst"] += 1; rec["outcome"] = "FP_burst"
        else:
            if lab["replay"]:
                if first is None:
                    c["FN"] += 1; rec["outcome"] = "FN"
                else:
                    c["TP"] += 1; rec["outcome"] = "TP"
                    ok = det_arm[first] - 1 == lab["full"]["arm"]
                    c["TPacc"] += int(ok); rec["acc"] = ok
            else:
                if first is None:
                    c["TN"] += 1; rec["outcome"] = "TN"
                else:
                    c["FP_burst"] += 1; rec["outcome"] = "FP_burst"
        recs.append(rec)
    c["FP_non_burst"] = int((~inside_any).sum())
    c["inside"] = int(inside_any.sum())
    return c, recs


def metrics(c):
    def div(a, b):
        return a / b if b else np.nan
    sens = div(c["TP"], c["TP"] + c["FN"])
    spec = div(c["TN"], c["TN"] + c["FP_burst"])
    FOR = div(c["FN"], c["FN"] + c["TN"])
    FDR = div(c["FP_burst"], c["FP_burst"] + c["TP"])
    inf = sens + spec - 1
    mark = 1 - FOR - FDR
    mcc = np.sign(inf) * np.sqrt(inf * mark) if inf * mark >= 0 else np.nan
    return dict(sensitivity=sens, specificity=spec, FOR=FOR, FDR=FDR, informedness=inf,
                markedness=mark, MCC=mcc, accuracy=div(c["TPacc"], c["TP"]))


# ----------------------------------------------------------------------------- offline playback
def playback(feat, theta_mua, theta_sharp, mua_mean, mua_sd, nbins=N_BINS, lockout=LOCKOUT, binsize=BIN):
    """The online algorithm applied to the saved Falcon posteriors [paper, Online replay detection;
    Parameter characterization]: in each 10 ms bin, the mean MUA rate over the last N bins exceeds
    mean + theta_mua SD of the RUN1 MUA ([claims] opening comment; the RUN1 MUA is the deposited
    encoding-model mua.npy), the sharpness exceeds theta_sharp in the last bin and on average over
    the last N bins, and the MAP of each of the last N bins is on the same arm; then a 75 ms
    lock-out. Returns the indices of the triggering bins and the arm (1-3)."""
    rate = feat["n"] / binsize
    k = np.ones(nbins) / nbins
    mrate = np.convolve(rate, k)[: len(rate)]
    msharp = np.convolve(feat["sharp"], k)[: len(rate)]
    arm = feat["arm"].astype(int)
    same = arm >= 0
    for j in range(1, nbins):
        same &= np.concatenate([np.zeros(j, bool), arm[j:] == arm[:-j]])
    cand = (mrate > mua_mean + theta_mua * mua_sd) & (feat["sharp"] > theta_sharp) & (msharp > theta_sharp) & same
    cand[: nbins - 1] = False
    idx = np.where(cand)[0]
    t = feat["hw"] * 1e-6
    out, last = [], -np.inf
    for i in idx:
        if t[i] - last >= lockout:
            out.append(i)
            last = t[i]
    out = np.array(out, int)
    return out, arm[out] + 1


# ----------------------------------------------------------------------------- run decoding
RUN_SPEED = 8.5      # cm/s [paper, Implementation of online replay detection]
BW_POS = 8.0         # cm [claims, opening comment; paper, Decoding]
BW_AMP = 30.0        # uV [claims, opening comment; paper, Decoding]
DEC_BIN = 0.200      # s [paper, Implementation]


def arm_bounds(*epochs):
    """Ranges of each arm on the linear axis: the three contiguous ranges of tracked position
    (the linearisation lays the arms end to end with gaps of about 100 cm)."""
    p = np.concatenate([e["pos"] for e in epochs])
    p = np.sort(p[np.isfinite(p)])
    g = np.argsort(np.diff(p))[-2:]
    g = np.sort(g)
    return [(p[0], p[g[0]]), (p[g[0] + 1], p[g[1]]), (p[g[1] + 1], p[-1])]


def run_segments(e, min_speed=RUN_SPEED):
    """Periods of speed > min_speed with a tracked position, as (start, stop) in s."""
    ok = (e["speed"] > min_speed) & np.isfinite(e["pos"])
    d = np.diff(np.concatenate([[0], ok.astype(int), [0]]))
    on, off = np.where(d == 1)[0], np.where(d == -1)[0]
    t = e["t"]
    dt = np.median(np.diff(t))
    return np.array([(t[a], t[b - 1] + dt) for a, b in zip(on, off)])


def in_segments(t, segs):
    i = np.searchsorted(segs[:, 0], t, side="right") - 1
    return (i >= 0) & (t < segs[np.clip(i, 0, None), 1])


class Decoder:
    """Clusterless Bayesian decoder without compression (Kloosterman et al. 2014, as the paper's
    Decoding section describes it: uniform prior, Gaussian kernels of 8 cm and 30 uV, a 1D grid of
    2.15 cm). The paper compresses the kernel density estimates (threshold 1 to 2.5); this decoder
    uses every training spike, which is the uncompressed limit [assumed]."""

    def __init__(self, e, segs, grid):
        self.grid = grid
        keep = np.isfinite(e["pos"])
        t, p = e["t"][keep], e["pos"][keep]
        m = in_segments(t, segs)
        dt = np.median(np.diff(e["t"]))
        self.T = m.sum() * dt
        self.occ = self._kx(p[m]).sum(0) * dt + 1e-12                  # occupancy (s) per grid point
        self.tt = {}
        for name, (st, amp) in e["spikes"].items():
            sm = in_segments(st, segs)
            if sm.sum() == 0:
                continue
            sp = np.interp(st[sm], t, p)
            kx = self._kx(sp)                                           # (n, G)
            self.tt[name] = (amp[sm].astype(np.float32), kx.astype(np.float32),
                             kx.sum(0) / self.occ)                      # lambda(x), spikes/s

    def _kx(self, x):
        return np.exp(-0.5 * ((x[:, None] - self.grid[None, :]) / BW_POS) ** 2)

    def loglik(self, e, bins):
        """Log likelihood (len(bins), G) for (start, stop) bins of epoch e."""
        L = np.zeros((len(bins), len(self.grid)))
        dur = (bins[:, 1] - bins[:, 0])[:, None]
        for name, (a_tr, kx, lam_x) in self.tt.items():
            st, amp = e["spikes"][name]
            idx = np.searchsorted(bins[:, 0], st, side="right") - 1
            ok = (idx >= 0) & (st < bins[np.clip(idx, 0, None), 1])
            a_te, idx = amp[ok].astype(np.float32), idx[ok]
            L -= dur * lam_x[None, :]
            n2 = (a_tr ** 2).sum(1)
            for c0 in range(0, len(a_te), 4000):
                a = a_te[c0:c0 + 4000]
                d2 = (a ** 2).sum(1)[:, None] + n2[None, :] - 2 * a @ a_tr.T
                ka = np.exp(-0.5 * np.maximum(d2, 0) / BW_AMP ** 2)
                lam = (ka @ kx) / self.occ[None, :] + 1e-12
                np.add.at(L, idx[c0:c0 + 4000], np.log(lam))
        return L


def decode_error(L, true_pos, grid, bounds):
    """MAP estimate per bin and its error: (in-arm error, on-correct-arm flag, error through the
    centre). Distances through the centre are the sum of the distances of both points from the
    start of their arm (the central platform)."""
    imap = np.argmax(L, 1)
    est = grid[imap]

    def arm_of(x):
        a = np.full(len(x), -1)
        for k, (lo, hi) in enumerate(bounds):
            a[(x >= lo - 5) & (x <= hi + 5)] = k
        return a

    ae, at = arm_of(est), arm_of(true_pos)
    lo = np.array([b[0] for b in bounds])
    de = est - lo[np.clip(ae, 0, 2)]
    dt_ = true_pos - lo[np.clip(at, 0, 2)]
    same = (ae == at) & (at >= 0)
    err_all = np.where(same, np.abs(est - true_pos), np.abs(de) + np.abs(dt_))
    return np.abs(est - true_pos), same, err_all


def time_bins(segs, width=DEC_BIN):
    out = []
    for a, b in segs:
        n = int((b - a) // width)
        out += [(a + i * width, a + (i + 1) * width) for i in range(n)]
    return np.array(out).reshape(-1, 2)


def loglik_per_tetrode(dec, e, bins):
    """Log likelihood per tetrode, {tetrode: (len(bins), G) float32}, for tetrode subsampling."""
    out = {}
    for name in dec.tt:
        sub = Decoder.__new__(Decoder)
        sub.grid, sub.occ, sub.tt = dec.grid, dec.occ, {name: dec.tt[name]}
        out[name] = sub.loglik(e, bins).astype(np.float32)
    return out


def sharpness(L, half_window=6):
    """Posterior mass within half_window grid bins of the MAP, from log likelihoods (uniform prior)."""
    L = L - L.max(1, keepdims=True)
    P = np.exp(L)
    P /= P.sum(1, keepdims=True)
    imap = np.argmax(P, 1)
    cs = np.concatenate([np.zeros((len(P), 1), P.dtype), np.cumsum(P, 1)], 1)
    n = np.arange(len(P))
    return cs[n, np.clip(imap + half_window + 1, 0, P.shape[1])] - cs[n, np.clip(imap - half_window, 0, P.shape[1])]


def hellinger(x, y, edges):
    p = np.histogram(x, edges)[0].astype(float)
    q = np.histogram(y, edges)[0].astype(float)
    p /= max(p.sum(), 1)
    q /= max(q.sum(), 1)
    return float(np.sqrt(max(0.0, 1 - np.sum(np.sqrt(p * q)))))


# ----------------------------------------------------------------------------- threshold grid, compiled
def _grid_kernel():
    import numba

    @numba.njit(cache=False)
    def kernel(t, arm, z, sm, mua_grid, sharp_grid, lockout, b0, b1, rep, joint, farm, h0r, h1r, h0a, h1a):
        nm, ns, nb = len(mua_grid), len(sharp_grid), len(b0)
        out = np.zeros((nm, ns, 6), np.int64)        # TP, FN, FP_burst, TN, TPacc, FP_non_burst
        first_t = np.empty(nb)
        first_a = np.empty(nb, np.int64)
        for a in range(nm):
            for c in range(ns):
                tm, ts = mua_grid[a], sharp_grid[c]
                for k in range(nb):
                    first_t[k] = np.nan
                last = -1e30
                j = 0
                fp_nb = 0
                for i in range(len(t)):
                    if z[i] > tm and sm[i] > ts and t[i] - last >= lockout:
                        last = t[i]
                        while j < nb and b1[j] < t[i]:
                            j += 1
                        if j < nb and b0[j] <= t[i]:
                            if np.isnan(first_t[j]):
                                first_t[j] = t[i]
                                first_a[j] = arm[i]
                        else:
                            fp_nb += 1
                TP = FN = FPb = TN = TPacc = 0
                for k in range(nb):
                    det = not np.isnan(first_t[k])
                    if joint[k]:
                        if not det:
                            FN += 1
                        else:
                            rel = (first_t[k] - b0[k]) / (b1[k] - b0[k])
                            half = 0 if rel < 0.5 else 1
                            if half == 1:
                                if h0r[k]:
                                    FN += 1
                                else:
                                    TN += 1
                            hr = h0r[k] if half == 0 else h1r[k]
                            ha = h0a[k] if half == 0 else h1a[k]
                            if hr:
                                TP += 1
                                if first_a[k] - 1 == ha:
                                    TPacc += 1
                            else:
                                FPb += 1
                    elif rep[k]:
                        if det:
                            TP += 1
                            if first_a[k] - 1 == farm[k]:
                                TPacc += 1
                        else:
                            FN += 1
                    else:
                        if det:
                            FPb += 1
                        else:
                            TN += 1
                out[a, c, 0] = TP; out[a, c, 1] = FN; out[a, c, 2] = FPb
                out[a, c, 3] = TN; out[a, c, 4] = TPacc; out[a, c, 5] = fp_nb
        return out
    return kernel


_KERNEL = None


def candidates(n, sharp, arm, mua_mean, mua_sd, hw_s, nbins=N_BINS, binsize=BIN):
    """Per 10 ms bin, the quantities the online criteria compare with the thresholds (as in
    playback): the MUA z-score of the mean rate over the last N bins, the smaller of the
    sharpness of the last bin and its mean over the N bins, and whether the MAP of each of the
    last N bins is on the same arm. Returns the bins where the arms agree, with detection time
    (end of the bin), arm (1-3), z and sharpness."""
    rate = n / binsize
    k = np.ones(nbins) / nbins
    mrate = np.convolve(rate, k)[: len(rate)]
    msharp = np.convolve(sharp, k)[: len(rate)]
    arm = arm.astype(int)
    same = arm >= 0
    for j in range(1, nbins):
        same &= np.concatenate([np.zeros(j, bool), arm[j:] == arm[:-j]])
    same[: nbins - 1] = False
    i = np.where(same)[0]
    return (hw_s[i] + binsize, arm[i] + 1, (mrate[i] - mua_mean) / mua_sd, np.minimum(sharp[i], msharp[i]))


def grid_confusion(cand, bursts, labels, mua_grid, sharp_grid, lockout=LOCKOUT):
    """Confusion counts (TP, FN, FP_burst, TN, TPacc, FP_non_burst) of the online algorithm at every
    point of a threshold grid, with the 75 ms lock-out and the scoring of score_epoch, compiled
    with numba; same result as playback followed by score_epoch (checked in the notebook)."""
    global _KERNEL
    if _KERNEL is None:
        _KERNEL = _grid_kernel()
    t, arm, z, sm = cand
    lab = labels
    h = [l["halves"] if l["halves"] is not None else [{"replay": False, "arm": -1}] * 2 for l in lab]
    return _KERNEL(np.asarray(t, float), np.asarray(arm, np.int64), np.asarray(z, float), np.asarray(sm, float),
                   np.asarray(mua_grid, float), np.asarray(sharp_grid, float), float(lockout),
                   np.ascontiguousarray(bursts[:, 0], float), np.ascontiguousarray(bursts[:, 1], float),
                   np.array([l["replay"] for l in lab]), np.array([l["joint"] for l in lab]),
                   np.array([l["full"]["arm"] for l in lab], np.int64),
                   np.array([x[0]["replay"] for x in h]), np.array([x[1]["replay"] for x in h]),
                   np.array([x[0]["arm"] for x in h], np.int64), np.array([x[1]["arm"] for x in h], np.int64))


def metrics_grid(C):
    """metrics() over an array of confusion counts (..., 6)."""
    TP, FN, FPb, TN, TPacc = (C[..., i].astype(float) for i in range(5))
    with np.errstate(invalid="ignore", divide="ignore"):
        sens, spec = TP / (TP + FN), TN / (TN + FPb)
        FOR, FDR = FN / (FN + TN), FPb / (FPb + TP)
        inf, mark = sens + spec - 1, 1 - FOR - FDR
        mcc = np.where(inf * mark >= 0, np.sign(inf) * np.sqrt(np.abs(inf * mark)), np.nan)
        acc = TPacc / TP
    return dict(sensitivity=sens, specificity=spec, FOR=FOR, FDR=FDR, informedness=inf, markedness=mark, MCC=mcc, accuracy=acc)
