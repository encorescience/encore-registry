"""Loading and measures for Padilla-Coreano et al. (2022), Nature 603, 667-671, on DANDI:001749.

Data are streamed from the DANDI archive at version VERSION with remfile and h5py; nothing is
written to disk.

Where each parameter comes from:
- Trial winner: Methods 5, "Reward competition behavioral analysis": "If the port was occupied
  during reward delivery, winning was assigned based on who was at the reward port for seconds
  1.5-3 post tone onset. If there was complete switch ... not assigned as a win nor lose. If the
  port was unoccupied during the reward delivery winning and losing was assigned based on latency
  to enter port post-delivery of reward." Here read from the hand-scored labels (4, 5 = self in
  port; 6, 7 = other in port). Delivery is taken at 2 s, as Methods 5 say ("delivered 2 seconds
  after tone onset"); the files put it 0.49 s after tone onset, which is shown as a variant.
- Label columns and tones: where a file has fewer label columns than tones, the files do not say
  which tones were scored; label_trial_map chooses by agreement with the port entries (an
  assumption, shown with its alternatives in the notebook).
- Reward latency (ED Fig. 5d): from tone onset to the subject's first port entry interval (0 when
  an interval covers the onset); Methods 5 measure latency "from tone onset". A variant reads it
  from the labels.
- offset_scan (clock check only): 0.1 s bins, 2 s before and after each shifted tone, 3 standard
  errors; standard choices for a description of the clock, on which no outcome rests. The main scan
  uses a fixed factor (1.0 or 1.5) and offsets of -120 to +120 s. A wider scan (WIDE_OFFSETS, -600
  to +600 s) is run with the factors 1.0 and 1.5 and with each file's own ratio of the raw recording's
  length to the span of its spikes, counting an offset only where at least 15 tones fall inside the
  spikes; a clock that drifts within a session is not found by either.
- video_led (clock check only): the dandiset description says that "the LED is on whenever the
  CS-tone is played" in the videos, and that the offset between the neural recording and the
  videos "in contained in the video_gap variable"; the files hold it as the BehaviorVideo
  starting_time ("Video starts X seconds after session start"). Frames are reduced to the mean of
  a 10 x 10 grid of blocks (a standard choice); the LED block is the one brightest during the 10 s
  tones at the best lag.
- pose_port_check (ed7b, check only): the head is the midpoint of the two ears; the port is taken
  as the median head position of a track during the subject's port entries, and the subject's
  track as the one whose head is closer to that point (median distance) during them. This is how
  the verifier suggested the port and identity could be found; it is a check, no outcome rests on
  it.
- No analysis here draws random numbers, so no seed is used.
"""
import re

import av
import h5py
import numpy as np
import remfile
import requests

DANDISET = "001749"
VERSION = "0.260311.1727"
API = "https://api.dandiarchive.org/api"
PAPER = "padilla-coreano-2022"
SCAN_OFFSETS = np.round(np.arange(-120, 120.001, 0.2), 1)  # s, for the clock check only
WIDE_OFFSETS = np.round(np.arange(-600, 600.001, 0.2), 1)  # s, for the clock check only

IN_PORT_SELF = (4, 5)
IN_PORT_OTHER = (6, 7)
LABEL_NAMES = {1: "Push", 2: "Resist", 3: "Displaced", 4: "Self in port/other close",
               5: "Self in port/other far", 6: "Other in port/self close",
               7: "Other in port/self far", 8: "Close to other/far from port",
               9: "Alone and far from port"}


def list_assets():
    out, url = [], f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=200"
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        j = r.json()
        out += j["results"]
        url = j.get("next")
    return out


def nwb_assets():
    return sorted([a for a in list_assets() if a["path"].endswith(".nwb")], key=lambda a: a["path"])


def download_url(asset):
    return requests.head(f"{API}/assets/{asset['asset_id']}/download/", allow_redirects=True,
                         timeout=60).url


def open_asset(asset):
    return h5py.File(remfile.File(download_url(asset)), "r")


def _s(x):
    return x.decode() if isinstance(x, bytes) else str(x)


NAME_RE = re.compile(r"sub-(\d{8})-([A-Za-z]+\d)-(\d)-(\d)v(\d)")


def parse_name(path):
    """Cohort, date, subject mouse number and the two mice of the competition, from the file name."""
    m = NAME_RE.search(path)
    date, cohort, subj, a, b = m.groups()
    subj, a, b = int(subj), int(a), int(b)
    comp = b if subj == a else a
    return dict(date=date, cohort=cohort, mouse=subj, competitor=comp,
                kind=re.sub(r"\d", "", cohort), sub_dir=path.split("/")[0])


DESC_RE = re.compile(r"Mouse\s*(\d)\s*\(social rank\s*(\d)[^)]*\)\s*in competition with cagemate mouse\s*(\d)\s*\(social rank\s*(\d)",
                     re.I)


def parse_description(desc):
    m = DESC_RE.search(desc)
    if not m:
        return None
    return dict(desc_mouse=int(m.group(1)), desc_rank=int(m.group(2)),
                desc_comp=int(m.group(3)), desc_comp_rank=int(m.group(4)))


def load_session(asset, spikes=True):
    """Read one file: metadata, events, labels and spike times (seconds)."""
    f = open_asset(asset)
    d = parse_name(asset["path"])
    d["path"] = asset["path"]
    d["description"] = _s(f["general/subject/description"][()])
    d["session_start"] = _s(f["session_start_time"][()])
    d.update(parse_description(d["description"]) or {})
    d["cs"] = f["intervals/cs_onsets/start_time"][:]
    d["cs_stop"] = f["intervals/cs_onsets/stop_time"][:]
    d["us"] = f["intervals/us_deliveries/start_time"][:]
    if "port_entries" in f["intervals"]:
        d["pe_start"] = f["intervals/port_entries/start_time"][:]
        d["pe_stop"] = f["intervals/port_entries/stop_time"][:]
    else:
        d["pe_start"] = d["pe_stop"] = None
    lab = "processing/behavior/BehavioralLabels/manual_behavior_labels"
    if lab in f:
        d["labels"] = f[lab + "/data"][:].T.astype(int)  # trials x 280 bins of 50 ms
        d["labels_t0"] = float(f[lab + "/starting_time"][()])
        d["labels_rate"] = float(f[lab + "/starting_time"].attrs["rate"])
    else:
        d["labels"] = None
    d["video"] = _s(f["acquisition/BehaviorVideo"].attrs["description"])
    d["es_shape"] = f["acquisition/ElectricalSeries/data"].shape
    d["es_rate"] = float(f["acquisition/ElectricalSeries/starting_time"].attrs["rate"])
    d["quality"] = np.array([_s(q) for q in f["units/quality"][:]])
    idx = f["units/spike_times_index"][:]
    d["n_units"] = len(idx)
    if spikes:
        st = f["units/spike_times"][:]
        d["spikes"] = np.split(st, idx[:-1].astype(np.int64))
    d["processing"] = list(f["processing"].keys())
    pose = "processing/behavior_Mouse1/PoseEstimation_Mouse1"
    d["pose_t0"] = float(f[pose][list(f[pose].keys())[0]]["timestamps"][0]) if pose in f else None
    d["pose_nan"] = None
    if pose in f:  # fraction of frames with no position, per track (left ear)
        d["pose_nan"] = tuple(float(np.isnan(f[f"processing/behavior_Mouse{m}/PoseEstimation_Mouse{m}/Mouse{m}_LeftEar/data"][:, 0]).mean())
                              for m in (1, 2))
    d["video_start"] = float(f["acquisition/BehaviorVideo/starting_time"][()])
    f.close()
    return d


def label_time(d):
    return d["labels_t0"] + np.arange(d["labels"].shape[1]) / d["labels_rate"]


def port_occupancy(d, t_rel, cs):
    """1 where the subject is in a port_entries interval, for times t_rel around each onset in cs."""
    occ = np.zeros((len(cs), len(t_rel)), bool)
    for i, c in enumerate(cs):
        t = c + t_rel
        j = np.searchsorted(d["pe_start"], t, side="right") - 1
        ok = j >= 0
        occ[i, ok] = t[ok] <= d["pe_stop"][j[ok]]
    return occ


def label_trial_map(d):
    """Which tone onsets the label columns belong to.

    When there are as many label columns as tones, they are the tones in order. Otherwise the
    files do not say; the candidates are the first n tones, the last n tones and the tones followed
    by a reward delivery (when there are n of them). Where port entries exist, the candidate whose
    self-in-port labels agree best with the port entry intervals is used; otherwise the first n."""
    n, ncs = d["labels"].shape[0], len(d["cs"])
    cands = {}
    if n == ncs:
        cands["all"] = np.arange(ncs)
    else:
        cands["first"] = np.arange(n)
        cands["last"] = np.arange(ncs - n, ncs)
        withus = np.array([i for i, c in enumerate(d["cs"]) if np.any((d["us"] >= c) & (d["us"] < c + 10))])
        if len(withus) == n:
            cands["with_us"] = withus
    agree = {}
    if d["pe_start"] is not None:
        tl = label_time(d)
        lab_in = np.isin(d["labels"], IN_PORT_SELF)
        for k, idx in cands.items():
            occ = port_occupancy(d, tl, d["cs"][idx])
            agree[k] = float(np.mean(occ == lab_in))
    if agree:
        best = max(agree, key=agree.get)
    else:
        best = "all" if "all" in cands else "first"
    d["label_cands"] = cands
    return cands[best], best, agree


def trial_outcome(labels, t0=-2.0, rate=20.0, delivery=2.0):
    """Win (1), lose (0) or excluded (-1) per labelled trial, from the subject's labels (Methods 5)."""
    t = t0 + np.arange(labels.shape[1]) / rate
    win = np.isin(labels, IN_PORT_SELF)
    lose = np.isin(labels, IN_PORT_OTHER)
    w = (t >= 1.5) & (t < 3.0)
    out = np.full(labels.shape[0], -1)
    for i in range(labels.shape[0]):
        s, o = win[i, w].any(), lose[i, w].any()
        if s and not o:
            out[i] = 1
        elif o and not s:
            out[i] = 0
        elif s and o:
            out[i] = -1  # switch of who is at the port
        else:  # port empty: first to the port after delivery
            after = t >= delivery
            fs = np.flatnonzero(win[i] & after)
            fo = np.flatnonzero(lose[i] & after)
            if len(fs) and (not len(fo) or fs[0] < fo[0]):
                out[i] = 1
            elif len(fo):
                out[i] = 0
    return out


def in_port(pe_start, pe_stop, t0, t1):
    """Whether any port entry interval overlaps [t0, t1)."""
    return bool(np.any((pe_start < t1) & (pe_stop >= t0)))


def first_entry(pe_start, pe_stop, t, t_end):
    """Latency from t to the first port entry at or after t (0 when an interval covers t), up to t_end."""
    if in_port(pe_start, pe_stop, t, t):
        return 0.0
    nxt = pe_start[(pe_start >= t) & (pe_start < t_end)]
    return float(nxt[0] - t) if len(nxt) else np.nan


def trial_outcome_ports(d, e, delivery=2.0):
    """Win (1), lose (0) or excluded (-1) per tone for the subject of d against e, the rule of
    Methods 5 applied to the two mice's port entry intervals in place of the labels (used for a
    pair with port entries and no labels): who is at the port 1.5 to 3 s after tone onset; both is
    a switch and excluded; neither, the first to enter after delivery (up to 12 s, the end of the
    labelled window)."""
    out = np.full(len(d["cs"]), -1)
    for i, c in enumerate(d["cs"]):
        s = in_port(d["pe_start"], d["pe_stop"], c + 1.5, c + 3.0)
        o = in_port(e["pe_start"], e["pe_stop"], c + 1.5, c + 3.0)
        if s != o:
            out[i] = int(s)
        elif not s:
            ls = first_entry(d["pe_start"], d["pe_stop"], c + delivery, c + 12)
            lo = first_entry(e["pe_start"], e["pe_stop"], c + delivery, c + 12)
            if np.isfinite(ls) or np.isfinite(lo):
                out[i] = int(np.nan_to_num(ls, nan=np.inf) < np.nan_to_num(lo, nan=np.inf))
    return out


def prepare(asset):
    """Load one file and reduce it to what the analyses use; the spike times are dropped.

    Keeps the end of the spike data (rec_end) and, for the clock check, offset_scan of the spike
    times as stored and multiplied by 1.5 (the ratio of the raw recording's length to the span of
    the spikes), and the wider scan of the same with the file's own ratio added ("file")."""
    d = load_session(asset, spikes=True)
    sp = d.pop("spikes")
    d["rec_end"] = max((s_[-1] for s_ in sp if len(s_)), default=0.0)
    d["scan"] = {fac: offset_scan([s_ * fac for s_ in sp], d["cs"], SCAN_OFFSETS) for fac in (1.0, 1.5)}
    d["ratio"] = d["es_shape"][0] / d["es_rate"] / d["rec_end"]
    d["scan_wide"] = {k: offset_scan([s_ * fac for s_ in sp], d["cs"], WIDE_OFFSETS, min_tones=15)
                      for k, fac in (("1.0", 1.0), ("1.5", 1.5), ("file", d["ratio"]))}
    if d["labels"] is not None:
        d["outcome"] = trial_outcome(d["labels"], d["labels_t0"], d["labels_rate"], 2.0)
        d["outcome_049"] = trial_outcome(d["labels"], d["labels_t0"], d["labels_rate"], 0.49)
    return d


def link_partners(sessions):
    """Find the competitor's file of each file (same cohort and date, mice swapped), then map the
    label columns to tones (choose_label_maps)."""
    for d in sessions:
        for e in sessions:
            if e is not d and e["cohort"] == d["cohort"] and e["date"] == d["date"] and \
                    e["mouse"] == d["competitor"] and e["competitor"] == d["mouse"]:
                d["partner"] = e["path"]
    choose_label_maps(sessions)
    return sessions


def choose_label_maps(sessions):
    """Map label columns to tones (label_trial_map), choosing one candidate for both files of a
    pair, as their labels describe the same trials (the mean agreement over the two files)."""
    by = {d["path"]: d for d in sessions}
    for d in sessions:
        if d["labels"] is None:
            continue
        idx, how, agree = label_trial_map(d)
        d["label_cs_idx"], d["label_map"], d["label_agree"] = idx, how, agree
    for d in sessions:
        e = by.get(d.get("partner"))
        if d["labels"] is None or e is None or e["labels"] is None:
            continue
        if d["label_agree"] and e["label_agree"] and set(d["label_agree"]) == set(e["label_agree"]):
            tot = {k: d["label_agree"][k] + e["label_agree"][k] for k in d["label_agree"]}
            best = max(tot, key=tot.get)
            if best != d["label_map"]:
                d["label_cs_idx"] = d["label_cands"][best]
                d["label_map"] = best
    for d in sessions:
        if d["labels"] is not None:
            d["full_labels"] = d["labels"].shape[0] == len(d["cs"])


def offset_scan(spikes, cs, offsets, binw=0.1, win=2.0, thr=3.0, min_tones=5):
    """For each offset added to the tone times, the fraction of units whose mean firing in the
    `win` s after the shifted tone differs from the `win` s before it by more than `thr` standard
    errors across tones, where at least `min_tones` shifted tones fall inside the spikes (0
    otherwise). Used only to describe the clock problem (no outcome rests on it)."""
    T = max(s[-1] for s in spikes if len(s)) + 1
    nb = int(T / binw) + 1
    X = np.zeros((len(spikes), nb), np.float32)
    for u, s in enumerate(spikes):
        np.add.at(X[u], (s / binw).astype(int), 1)
    C = np.concatenate([np.zeros((len(spikes), 1)), np.cumsum(X, 1)], 1)
    w = int(round(win / binw))
    out = np.zeros(len(offsets))
    for j, off in enumerate(offsets):
        k = ((cs + off) / binw).astype(int)
        k = k[(k - w >= 0) & (k + w < nb)]
        if len(k) < min_tones:
            continue
        dlt = (C[:, k + w] - 2 * C[:, k] + C[:, k - w]) / w  # post - pre, per unit and tone
        se = dlt.std(1, ddof=1) / np.sqrt(len(k))
        with np.errstate(divide="ignore", invalid="ignore"):
            t = dlt.mean(1) / se
        out[j] = np.mean(np.abs(np.nan_to_num(t)) > thr)
    return out


def list_tree(f, skip=("specifications",)):
    """Every group and dataset of an open file: path, shape, dtype, a scalar's value and the text
    attributes."""
    rows = []

    def visit(name, obj):
        if name.split("/")[0] in skip:
            return
        attrs = {k: _s(v) for k, v in obj.attrs.items()
                 if k not in ("namespace", "object_id") and isinstance(v, (str, bytes))}
        if isinstance(obj, h5py.Dataset):
            val = _s(obj[()]) if obj.shape == () and obj.dtype.kind in "OSUf" else ""
            rows.append(dict(path=name, shape=obj.shape, dtype=str(obj.dtype), value=val[:60],
                             attrs={k: v[:70] for k, v in attrs.items()}))
        else:
            rows.append(dict(path=name + "/", shape=None, dtype="", value="",
                             attrs={k: v[:70] for k, v in attrs.items()}))
    f.visititems(visit)
    return rows


def video_block_means(url, t_end, grid=10):
    """Stream an mp4 (remfile and PyAV, nothing written to disk) and return, for each frame up to
    t_end s of video time, the mean grey level of each block of a grid x grid division of the
    frame, with the frame times."""
    c = av.open(remfile.File(url))
    s = c.streams.video[0]
    s.thread_type = "AUTO"
    B, T = [], []
    for fr in c.decode(s):
        if fr.time > t_end:
            break
        g = fr.to_ndarray(format="gray")
        H, W = g.shape
        B.append(g[:H // grid * grid, :W // grid * grid].reshape(grid, H // grid, grid, W // grid).mean((1, 3)).ravel())
        T.append(fr.time)
    c.close()
    return np.array(B, np.float32), np.array(T)


def video_led(B, T, cs, cs_stop, lags=np.round(np.arange(-60, 60.001, 0.1), 1)):
    """The block and lag (video time = tone time + lag) at which a block is brightest during the
    tones, then the LED-on onsets of that block (threshold midway between its 5th and 99.5th
    percentiles) nearest each tone + lag, within 5 s."""
    Z = (B - B.mean(0)) / (B.std(0) + 1e-6)
    C = np.vstack([np.zeros(Z.shape[1]), np.cumsum(Z, 0)])
    best = (-np.inf, None, None)
    for L in lags:
        ok = (cs + L >= T[0]) & (cs_stop + L <= T[-1])
        if ok.sum() < 3:
            continue
        i0, i1 = np.searchsorted(T, cs[ok] + L), np.searchsorted(T, cs_stop[ok] + L)
        sc = (C[i1] - C[i0]).sum(0) / (i1 - i0).sum()
        b = int(np.argmax(sc))
        if sc[b] > best[0]:
            best = (float(sc[b]), b, float(L))
    score, b, lag = best
    x = B[:, b]
    thr = (np.percentile(x, 5) + np.percentile(x, 99.5)) / 2
    on = (x > thr).astype(int)
    onsets = T[np.flatnonzero(np.diff(on) == 1) + 1]
    led = []
    for c in cs:
        if c + lag < T[0] + 2 or c + lag > T[-1] - 2:
            continue
        near = onsets[np.abs(onsets - (c + lag)) < 5]
        led.append((c, near[0] if len(near) else np.nan))
    return dict(block=b, score=score, lag=lag, led=np.array(led))


def pose_port_check(f):
    """For a file with port entries and pose: per track, the median head position during the
    subject's port entries (the port estimate) and the median distance of the head from it, during
    the entries and outside them (pose times are video times plus the BehaviorVideo starting_time)."""
    v0 = float(f["acquisition/BehaviorVideo/starting_time"][()])
    pe, pe2 = f["intervals/port_entries/start_time"][:], f["intervals/port_entries/stop_time"][:]
    out = {}
    for m in (1, 2):
        g = f[f"processing/behavior_Mouse{m}/PoseEstimation_Mouse{m}"]
        h = (g[f"Mouse{m}_LeftEar/data"][:, :2] + g[f"Mouse{m}_RightEar/data"][:, :2]) / 2
        ts = g[f"Mouse{m}_LeftEar/timestamps"][:] + v0
        j = np.searchsorted(pe, ts, side="right") - 1
        inside = (j >= 0) & (ts <= pe2[np.maximum(j, 0)])
        if np.all(np.isnan(h)):
            out[m] = dict(nan_frac=1.0)
            continue
        med = np.nanmedian(h[inside], 0)
        dist = np.linalg.norm(h - med, axis=1)
        out[m] = dict(nan_frac=float(np.isnan(h[:, 0]).mean()), port_xy=tuple(np.round(med).astype(int)),
                      dist_in=float(np.nanmedian(dist[inside])), dist_out=float(np.nanmedian(dist[~inside])))
    return out


def pulse_power(es, t, fs, dur=4.0):
    """Check for a light-pulse train (phototagging, Methods 12) in dur s of raw voltage from t:
    the power at 10 and 20 Hz, over the median power from 5 to 100 Hz, of (1) the multi-unit
    threshold crossings summed over channels (4 SD, after removing the median over channels) and
    (2) the absolute steps of the median over channels, both in 1 ms bins. Standard choices for a
    check on which no outcome rests."""
    x = es[int(t * fs):int((t + dur) * fs), :].astype(np.float32)
    cm = np.median(x, 1)
    y = x - x.mean(0) - cm[:, None]
    sd = y.std(0)
    cr = ((y[1:] < -4 * sd) & (y[:-1] >= -4 * sd)).sum(1).astype(float)
    k = int(fs / 1000)
    out = []
    for sig in (cr, np.abs(np.diff(cm))):
        b = sig[:len(sig) // k * k].reshape(-1, k).sum(1)
        F = np.abs(np.fft.rfft(b - b.mean())) ** 2
        fr = np.fft.rfftfreq(len(b), 1e-3)
        ref = np.median(F[(fr > 5) & (fr < 100)])
        out += [F[np.argmin(np.abs(fr - h))] / ref for h in (10, 20)]
    return out
