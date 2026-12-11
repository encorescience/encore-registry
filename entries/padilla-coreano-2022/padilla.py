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
  errors; standard choices for a description of the clock, on which no outcome rests.
- No analysis here draws random numbers, so no seed is used.
"""
import re

import h5py
import numpy as np
import remfile
import requests

DANDISET = "001749"
VERSION = "0.260311.1727"
API = "https://api.dandiarchive.org/api"
PAPER = "padilla-coreano-2022"
SCAN_OFFSETS = np.round(np.arange(-120, 120.001, 0.2), 1)  # s, for the clock check only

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


def open_asset(asset):
    url = requests.head(f"{API}/assets/{asset['asset_id']}/download/", allow_redirects=True,
                        timeout=60).url
    return h5py.File(remfile.File(url), "r")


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


def prepare(asset):
    """Load one file and reduce it to what the analyses use; the spike times are dropped.

    Keeps the end of the spike data (rec_end) and, for the clock check, offset_scan of the spike
    times as stored and multiplied by 1.5 (the ratio of the raw recording's length to the span of
    the spikes)."""
    d = load_session(asset, spikes=True)
    sp = d.pop("spikes")
    d["rec_end"] = max((s_[-1] for s_ in sp if len(s_)), default=0.0)
    d["scan"] = {fac: offset_scan([s_ * fac for s_ in sp], d["cs"], SCAN_OFFSETS) for fac in (1.0, 1.5)}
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


def offset_scan(spikes, cs, offsets, binw=0.1, win=2.0, thr=3.0):
    """For each offset added to the tone times, the fraction of units whose mean firing in the
    `win` s after the shifted tone differs from the `win` s before it by more than `thr` standard
    errors across tones. Used only to describe the clock problem (no outcome rests on it)."""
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
        if len(k) < 5:
            continue
        dlt = (C[:, k + w] - 2 * C[:, k] + C[:, k - w]) / w  # post - pre, per unit and tone
        se = dlt.std(1, ddof=1) / np.sqrt(len(k))
        with np.errstate(divide="ignore", invalid="ignore"):
            t = dlt.mean(1) / se
        out[j] = np.mean(np.abs(np.nan_to_num(t)) > thr)
    return out
