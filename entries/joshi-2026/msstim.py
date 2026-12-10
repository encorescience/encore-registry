"""Loading and measures for dandiset 001634 (Joshi et al. 2026, medial septal PV stimulation).

Joshi, Comrie, Bray, Mankili, Guidera, Nevers, Sun, Monroe, Kharazia & Frank (2026), eLife
Reviewed Preprint, doi:10.7554/elife.109375.

The dandiset is a Spyglass export. Each recording day has one raw file
(`*_behavior+ecephys+image.nwb`) with the epochs, the raw position, the digital events (well
pokes, rewards, the laser `stim` line) and the statescript logs; and many small analysis files
(`*_obj-<id>[_suffix].nwb`), one per stored Spyglass object: LFP of one run epoch (`scratch/
filtered data`, about 1 kHz), processed position of one epoch (`scratch/Position`,
`scratch/BehavioralTimeSeries/velocity`), sorted units, waveform features, and tables such as
ripple times. No file says which object an analysis file holds, which stimulation protocol an
epoch received, or which part of an epoch was stimulation-on; this module finds them from the
data, as described at each function. Files are streamed from the archive at the pinned version;
nothing is written to disk.

Where the parameters come from:

- Groups: targeted Winnie, Frodo, Totoro, Banner, Odins; control Wallie, Olive, Yoshi, Bilbo
  (claims file, from the alias table of the paper's code).
- W-track days per rat: the "multiple day" map of the paper's code
  (notebooks/Behavior/learning_curves.ipynb, cell 8, in github.com/LorenFrankLab/ms_stim_analysis
  at commit 4c959d5): Yoshi 2022-05-17 and 05-18, Olive 07-11, Wallie 09-22, Bilbo 2023-08-02
  and 08-04, Totoro 2022-06-13 and 06-14, Winnie 07-19, Banner 02-24 and 02-25, Frodo
  2023-08-14.
- Well numbers: statescript port 2 is the home (centre) well, 1 and 3 the outer wells (the
  statescripts' `wArms = [1, 2, 3]` and the code's `replace_nums_map = {2: "home", 1: "outer_1",
  3: "outer_2"}`); in the digital events these are Din2, Din1 and Din3.
- Trial outcomes: the code's parser for the Joshi et al. 2023 rats (learning_curves.ipynb cell
  6), applied to the deduplicated sequence of well entries.
- Reward port zone: head within 20 cm of a well (Methods, Codebase and statistical approach,
  "within 20 cm of the end of the track"); well locations are the median head position at the
  pokes of each well in the epoch (a standard choice; the dandiset holds no track geometry).
- Running: head speed at least 10 cm/s (Methods).
- LFP: the electrode of the group described as "reference" (the code's
  get_yaml_defined_reference_electrode); for silicon probe rats, which have no such group, the
  electrode named in the electrodes table's `ref_elect_id` column (the code uses the probe's
  "original_reference_electrode"). Artifacts where |LFP| exceeds 2000 uV are excluded (Methods
  and the code's LFP_AMP_CUTOFF). Spectra: the code's power_spectrum (Welch, 1 s Hamming window,
  half overlap, nfft 10000); intervals shorter than the window are skipped, as in the code.
- Stimulation-on and stimulation-off intervals: the files do not hold them (the code reads
  them from a manual table, OptoStimProtocol). They are taken here from the laser events: the
  stimulation-off interval is the longest gap between pulses in the epoch when it lasts more
  than 60 s (the Methods give a 5 to 7 min middle interval); the rest of the epoch is
  stimulation-on. This is an assumption stated in the notebook.
- Protocol of an epoch: from the laser events. An epoch is open loop when its inter-pulse
  intervals are regular (10th and 90th percentiles within 3% of the median), with period the
  median interval; closed loop when they are irregular with a minimum near the 80 ms theta
  lockout (Methods, 2400 samples at 30 kHz). Pulse length is the median on-to-off time. Laser
  power and target phase are named only in the epoch tags of Banner and Odins; elsewhere 77 mW
  (Methods, "used for all subsequent experiments") and 90 degrees (Methods, closed loop
  parameters) are assumed.
"""

from __future__ import annotations

import re
import warnings
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy import signal

warnings.filterwarnings("ignore")

DANDISET_ID = "001634"
VERSION = "0.260826.2320"
API = "https://api.dandiarchive.org/api"

TARGETED = ("Winnie", "Frodo", "Totoro", "Banner", "Odins")
CONTROL = ("Wallie", "Olive", "Yoshi", "Bilbo")
WTRACK_TARGETED = ("Totoro", "Winnie", "Banner", "Frodo")
WTRACK_CONTROL = ("Yoshi", "Olive", "Wallie", "Bilbo")
# learning_curves.ipynb cell 8, "Multiple day" map; dandiset session names
WTRACK_SESSIONS = {
    "Yoshi": ["Yoshi-20220517", "Yoshi-20220518"],
    "Olive": ["Olive-20220711"],
    "Wallie": ["Wallie-20220922"],
    "Bilbo": ["5", "6"],
    "Totoro": ["Totoro-20220613", "Totoro-20220614"],
    "Winnie": ["Winnie-20220719"],
    "Banner": ["Banner-20220224", "Banner-20220225"],
    "Frodo": ["5"],
}
HOME, OUTER = 2, (1, 3)
PORT_RADIUS_CM = 20.0
RUN_SPEED_CM_S = 10.0
LFP_AMP_CUTOFF_UV = 2000.0
OFF_GAP_MIN_S = 60.0


def group_of(subject):
    return "targeted" if subject in TARGETED else "control"


# ---------------------------------------------------------------- archive access
@lru_cache(maxsize=1)
def assets() -> pd.DataFrame:
    """All assets of the pinned version: path, size, asset_id, subject and session."""
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{VERSION}/assets/?page_size=1000"
    rows = []
    while url:
        r = requests.get(url, timeout=120)
        r.raise_for_status()
        j = r.json()
        rows += j["results"]
        url = j["next"]
    df = pd.DataFrame(rows)[["asset_id", "path", "size"]]
    df["subject"] = df.path.str.extract(r"sub-([^/]+)/")[0]
    df["session"] = df.path.str.extract(r"_ses-([^_.]+)")[0]
    df["kind"] = np.where(df.path.str.contains("_obj-"), df.path.str.extract(r"_obj-[0-9a-z]+_?([^.]*)\.nwb")[0].fillna(""), "session:" + df.path.str.extract(r"_ses-[^_.]+_?([^.]*)\.nwb")[0].fillna(""))
    return df


def s3_url(asset_id: str) -> str:
    r = requests.get(f"{API}/assets/{asset_id}/download/", allow_redirects=False, timeout=60)
    return r.headers["Location"]


def open_h5(path: str) -> h5py.File:
    a = assets().set_index("path").loc[path]
    return h5py.File(remfile.File(s3_url(a.asset_id)), "r")


def pmap(fn, items, workers=16):
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(fn, items))


# ---------------------------------------------------------------- session files
def raw_path(subject, session):
    df = assets()
    p = df[(df.subject == subject) & (df.session == session) & (df.kind == "session:behavior+ecephys+image")].path
    return p.iloc[0] if len(p) else None


def read_epochs(f) -> pd.DataFrame:
    ep = f["intervals/epochs"]
    tags = [t.decode() if isinstance(t, bytes) else str(t) for t in ep["tags"][:]]
    return pd.DataFrame({"start": ep["start_time"][:], "stop": ep["stop_time"][:], "tag": tags})


def read_events(f) -> dict:
    """Digital events of a raw file: {name: (description, times, values)}, camera ticks left out."""
    be = f["processing/behavior/behavioral_events"]
    out = {}
    for k in be:
        if "camera_ticks" in k:
            continue
        desc = be[k].attrs.get("description")
        desc = desc.decode() if isinstance(desc, bytes) else str(desc)
        out[k] = (desc, be[k]["timestamps"][:], be[k]["data"][:].astype(int))
    return out


def events_from_dio_table(subject, session) -> tuple[pd.DataFrame, dict]:
    """Epochs and digital events of a day whose raw file is not in the dandiset, from the
    Spyglass DIO events table stored in one of its analysis files."""
    df = assets()
    cand = df[(df.subject == subject) & (df.session == session) & (df.kind == "ecephys")].sort_values("size")
    for p in cand.path:
        f = open_h5(p)
        if "scratch" in f and "pandas_table_dio_events_object_id" in f["scratch"]:
            g = f["scratch/pandas_table_dio_events_object_id"]
            names = [x.decode() for x in g["dio_name"][:]]
            descs = [x.decode() for x in g["dio_description"][:]]
            ti, vi = g["dio_event_times_index"][:], g["dio_event_values_index"][:]
            tt, vv = g["dio_event_times"][:], g["dio_event_values"][:]
            out, s = {}, 0
            for n, d, e in zip(names, descs, ti):
                out[n] = (d, tt[s:e], vv[s:e].astype(int))
                s = e
            return read_epochs(f), out
    return None, None


def day(subject, session):
    """Epochs and digital events of one recording day, from the raw file or, when the raw
    file is missing, from the stored DIO table."""
    p = raw_path(subject, session)
    if p is not None:
        f = open_h5(p)
        return read_epochs(f), read_events(f), "raw"
    ep, ev = events_from_dio_table(subject, session)
    return ep, ev, ("dio_table" if ep is not None else None)


# ---------------------------------------------------------------- stimulation
def stim_pulses(ev, t0, t1):
    """Laser onsets and pulse lengths (s) within [t0, t1)."""
    _, t, v = ev["stim"]
    on, off = t[v == 1], t[v == 0]
    on = on[(on >= t0) & (on < t1)]
    idx = np.searchsorted(off, on)
    ok = idx < len(off)
    pl = np.full(len(on), np.nan)
    pl[ok] = off[idx[ok]] - on[ok]
    return on, pl


def classify_protocol(on, pl, tag=""):
    """Open or closed loop, period (ms), pulse length (ms), laser power and target phase."""
    out = dict(n_pulses=len(on), kind=None, period_ms=np.nan, pulse_ms=np.nan, power_mw=77.0, phase_deg=np.nan, power_from_tag=False)
    m = re.search(r"(\d+)mW", tag)
    if m:
        out["power_mw"], out["power_from_tag"] = float(m.group(1)), True
    if len(on) < 20:
        return out
    ipi = np.diff(on) * 1000
    med = np.median(ipi)
    out["pulse_ms"] = float(np.nanmedian(pl) * 1000)
    p10, p90 = np.percentile(ipi, [10, 90])
    if (p90 - p10) / med < 0.03:
        out.update(kind="open", period_ms=float(np.round(med, 0)))
    elif np.percentile(ipi, 5) >= 75:
        out.update(kind="closed")
        mt = re.search(r"theta(\d+)", tag)
        out["phase_deg"] = float(mt.group(1)) if mt else 90.0
    else:
        out.update(kind="other")
    return out


def stim_off_interval(on, t0, t1):
    """The stimulation-off interval: the longest gap between pulses, when longer than 60 s."""
    if len(on) < 2:
        return None
    gaps = np.diff(on)
    i = int(np.argmax(gaps))
    if gaps[i] < OFF_GAP_MIN_S:
        return None
    return (float(on[i]), float(on[i + 1]))


def stim_mask(t, off_iv, t0, t1):
    """True for stimulation-on times, False for stimulation-off, within the epoch."""
    return ~((t > off_iv[0]) & (t < off_iv[1]))


# ---------------------------------------------------------------- wells and trials
def poke_ups(ev, t0, t1):
    """Well entries (time, well) in [t0, t1), wells 1 to 3 from Din1 to Din3, consecutive
    entries at the same well merged."""
    rows = []
    for name, (desc, t, v) in ev.items():
        m = re.fullmatch(r"Din([123])", desc)
        if not m or not name.startswith("poke"):
            continue
        sel = (v == 1) & (t >= t0) & (t < t1)
        rows += [(tt, int(m.group(1))) for tt in t[sel]]
    rows.sort()
    out = []
    for tt, w in rows:
        if out and out[-1][1] == w:
            continue
        out.append((tt, w))
    return out


def poke_entries(ev, t0, t1):
    """Entries at any well (time, Din number) in [t0, t1), consecutive entries at the same
    well merged; used for the linear track, whose wells are on other inputs than the W-track's."""
    rows = []
    for name, (desc, t, v) in ev.items():
        m = re.fullmatch(r"Din(\d+)", desc)
        if not m or not name.startswith("poke"):
            continue
        sel = (v == 1) & (t >= t0) & (t < t1)
        rows += [(tt, int(m.group(1))) for tt in t[sel]]
    rows.sort()
    out = []
    for tt, w in rows:
        if out and out[-1][1] == w:
            continue
        out.append((tt, w))
    return out


def trial_speeds(pos, entries, inport):
    """Per trial (from one well entry to the next at another well): mean head speed over the
    samples outside the port zones, all samples and samples at 10 cm/s or more, and the samples."""
    t = pos.t.values
    out = []
    for (ta, wa), (tb, wb) in zip(entries[:-1], entries[1:]):
        sel = (t > ta) & (t < tb) & ~inport
        sp = pos.speed.values[sel]
        if sp.size == 0:
            continue
        out.append(dict(t_start=ta, t_end=tb, t_mid=(ta + tb) / 2, from_well=wa, to_well=wb, mean_speed=float(np.mean(sp)),
                        mean_speed_run=float(np.mean(sp[sp >= RUN_SPEED_CM_S])) if np.any(sp >= RUN_SPEED_CM_S) else np.nan,
                        samples=sp))
    return out


def outcomes(wells):
    """Trial outcomes as in the code's parser (learning_curves.ipynb, cell 6)."""
    prev, prev_outer, res = None, None, []
    for w in wells:
        if prev == HOME and w in OUTER and prev_outer is not None and w != prev_outer:
            res.append("correct_outbound")
        elif prev in OUTER and w == HOME:
            res.append("correct_inbound")
        elif prev == HOME and w in OUTER and prev_outer is not None and w == prev_outer:
            res.append("incorrect_outbound")
        elif prev in OUTER and w in OUTER:
            res.append("incorrect_inbound")
        elif w == HOME and prev is None:
            res.append("first_home")
        elif w in OUTER and prev_outer is None:
            res.append("first_outer")
        else:
            res.append("unassigned")
        prev = w
        if w in OUTER:
            prev_outer = w
    return res


def parse_statescript_ups(text):
    """Well entries from a statescript log, as the code reads the 2023 rats' logs."""
    lines = [x for x in text.split("\n") if len(x) > 0 and x[0] != "#"]
    lines = [x.split(" ")[1:] for x in lines if ("UP" in x or "DOWN" in x)]
    last_up, ups = None, []
    for x in lines:
        if len(x) != 2:
            continue
        if x[0] == "UP":
            w = int(x[1])
            if w != last_up:
                ups.append(w)
                last_up = w
    return ups


# ---------------------------------------------------------------- position
@lru_cache(maxsize=None)
def position_files(subject, session):
    """Processed position files of a day (30 Hz, with velocity), with their time range."""
    df = assets()
    cand = df[(df.subject == subject) & (df.session == session) & (df.kind.isin(["behavior", "behavior+ecephys"]))
              & (df["size"] > 1.2e6) & (df["size"] < 2.5e7)]

    def one(p):
        f = open_h5(p)
        sc = f["scratch"]
        if "Position" not in sc or "BehavioralTimeSeries" not in sc or "velocity" not in sc["BehavioralTimeSeries"] or "CompassDirection" not in sc:
            return None
        ts = sc["Position/position/timestamps"]
        n = ts.shape[0]
        t0, t1 = float(ts[0]), float(ts[-1])
        rate = (n - 1) / (t1 - t0)
        return dict(path=p, t0=t0, t1=t1, n=n, rate=rate)

    rows = [r for r in pmap(one, list(cand.path), 24) if r is not None]
    return pd.DataFrame(rows, columns=["path", "t0", "t1", "n", "rate"])


def load_position(subject, session, t0, t1):
    """Head position (cm) and speed (cm/s) of one epoch from the processed 30 Hz position."""
    pf = position_files(subject, session)
    if len(pf) == 0:
        return None
    sel = pf[(pf.t0 >= t0 - 5) & (pf.t1 <= t1 + 5) & (pf.rate < 100)].sort_values("path")
    if len(sel) == 0:
        return None
    f = open_h5(sel.path.iloc[0])
    sc = f["scratch"]
    pos = sc["Position/position/data"][:] * sc["Position/position/data"].attrs["conversion"] * 100
    vel = sc["BehavioralTimeSeries/velocity/data"][:] * sc["BehavioralTimeSeries/velocity/data"].attrs["conversion"] * 100
    t = sc["Position/position/timestamps"][:]
    return pd.DataFrame({"t": t, "x": pos[:, 0], "y": pos[:, 1], "speed": vel[:, 2]})


def well_locations(pos, ups):
    """Median head position at the entries of each well (cm)."""
    out = {}
    for w in sorted(set(u[1] for u in ups)):
        tt = np.array([u[0] for u in ups if u[1] == w])
        i = np.clip(np.searchsorted(pos.t.values, tt), 0, len(pos) - 1)
        out[w] = (float(np.nanmedian(pos.x.values[i])), float(np.nanmedian(pos.y.values[i])))
    return out


def in_port(pos, wells):
    d = np.full(len(pos), np.inf)
    for x, y in wells.values():
        d = np.minimum(d, np.hypot(pos.x.values - x, pos.y.values - y))
    return d < PORT_RADIUS_CM


def intervals_from_mask(t, mask):
    """Contiguous runs of True as [start, stop] time pairs."""
    m = np.r_[False, mask.astype(bool), False]
    d = np.diff(m.astype(int))
    s, e = np.where(d == 1)[0], np.where(d == -1)[0] - 1
    return np.c_[t[s], t[e]] if len(s) else np.zeros((0, 2))


def trials_from_ports(pos, inport):
    """Trials: from leaving a port zone to entering the next (Methods), as [start, stop]."""
    t = pos.t.values
    iv = intervals_from_mask(t, ~inport)
    # keep the travel bouts bounded by port occupancy on both sides
    keep = (iv[:, 0] > t[0]) & (iv[:, 1] < t[-1])
    return iv[keep]


# ---------------------------------------------------------------- LFP
@lru_cache(maxsize=None)
def lfp_files(subject, session):
    """LFP analysis files of a day (`scratch/filtered data`), with time range and electrodes."""
    df = assets()
    cand = df[(df.subject == subject) & (df.session == session) & (df.kind == "ecephys") & (df["size"] > 15e6)]

    def one(p):
        f = open_h5(p)
        if "scratch" not in f or "filtered data" not in f["scratch"]:
            return None
        g = f["scratch/filtered data"]
        ts = g["timestamps"]
        return dict(path=p, t0=float(ts[0]), t1=float(ts[-1]), n=ts.shape[0], electrodes=tuple(int(x) for x in g["electrodes"][:]))

    rows = [r for r in pmap(one, list(cand.path), 16) if r is not None]
    return pd.DataFrame(rows, columns=["path", "t0", "t1", "n", "electrodes"])


def reference_electrode(f):
    """Electrode id of the reference electrode (see module docstring) and how it was found."""
    e = f["general/extracellular_ephys/electrodes"]
    ids = e["id"][:]
    gname = np.array([x.decode() if isinstance(x, bytes) else str(x) for x in e["group_name"][:]])
    groups = f["general/extracellular_ephys"]
    ref_groups = [k for k in groups if k != "electrodes" and isinstance(groups[k], h5py.Group)
                  and str(groups[k].attrs.get("description", b"")).strip("b'") == "reference"]
    if ref_groups:
        return [int(i) for i in ids[gname == ref_groups[0]]], "reference group " + ref_groups[0]
    ref = e["ref_elect_id"][:]
    vals, counts = np.unique(ref, return_counts=True)
    return [int(vals[np.argmax(counts)])], "ref_elect_id"


def load_lfp(subject, session, t0, t1):
    """Reference electrode LFP (uV) of one epoch: (t, x, electrode id, how chosen)."""
    lf = lfp_files(subject, session)
    if len(lf) == 0:
        return None
    sel = lf[(lf.t0 >= t0 - 5) & (lf.t1 <= t1 + 5)]
    for _, r in sel.sort_values("path").iterrows():
        f = open_h5(r.path)
        refs, how = reference_electrode(f)
        el = list(r.electrodes)
        hit = [x for x in refs if x in el]
        if not hit:
            continue
        g = f["scratch/filtered data"]
        x = g["data"][:][:, el.index(hit[0])].astype(float)  # whole block, then the column: faster when streaming
        t = g["timestamps"][:]
        return t, x, hit[0], how
    return None


def artifact_free(t, x):
    """Intervals where |LFP| stays at or below the 2000 uV cutoff."""
    return intervals_from_mask(t, np.abs(x) <= LFP_AMP_CUTOFF_UV)


def intersect(a, b):
    """Intersection of two lists of [start, stop] intervals."""
    out = []
    i = j = 0
    a, b = np.asarray(a), np.asarray(b)
    while i < len(a) and j < len(b):
        s, e = max(a[i, 0], b[j, 0]), min(a[i, 1], b[j, 1])
        if s < e:
            out.append((s, e))
        if a[i, 1] < b[j, 1]:
            i += 1
        else:
            j += 1
    return np.array(out).reshape(-1, 2)


def power_spectrum(data, window_size=1000, fs=1000.0):
    """The code's power_spectrum (lfp_analysis.py): Welch, Hamming window, half overlap, nfft 10000."""
    win = signal.windows.hamming(window_size, sym=True)
    return signal.welch(data, fs=fs, window=win, noverlap=window_size // 2, scaling="density", nfft=10000)


def bout_spectra(t, x, bouts, fs=1000.0):
    """One spectrum per bout of at least one window; returns frequencies and a list of spectra."""
    spectra, freqs = [], None
    for s, e in bouts:
        i0, i1 = np.searchsorted(t, [s, e])
        seg = x[i0:i1]
        if seg.size < 1000:
            continue
        freqs, p = power_spectrum(seg, 1000, fs)
        spectra.append(p)
    return freqs, spectra


def entrainment_score(test, control, freqs, target):
    i = np.argmin(np.abs(freqs - target))
    return (test[i] - control[i]) / (control[i] + test[i])


def suppression_score(test, control, freqs):
    rng = np.where((freqs > 4) & (freqs < 12))[0]
    i = rng[np.argmax(control[rng])]
    return (control[i] - test[i]) / (test[i] + control[i])


# ---------------------------------------------------------------- stored Spyglass tables
@lru_cache(maxsize=None)
def stored_tables(subject, session):
    """Tables stored in the day's analysis files (`scratch/<name>` DynamicTables): ripple times
    (`pandas_table` with `ripple_number`) and place fields (`place_fields`, with a `condition`
    column), with the file each comes from."""
    df = assets()
    cand = df[(df.subject == subject) & (df.session == session) & (df.kind == "ecephys") & (df["size"] < 3.2e7)]

    def one(p):
        f = open_h5(p)
        if "scratch" not in f:
            return []
        out = []
        for k in f["scratch"]:
            g = f["scratch"][k]
            if not isinstance(g, h5py.Group) or "id" not in g or g["id"].shape[0] == 0:
                continue
            if k == "pandas_table" and "ripple_number" in g:
                out.append(dict(path=p, table="ripples", start=g["start_time"][:], end=g["end_time"][:]))
            if k == "place_fields" and "condition" in g:
                out.append(dict(path=p, table="place_fields", unit_id=[x.decode() for x in g["unit_id"][:]],
                                condition=[x.decode() for x in g["condition"][:]], field=g["place_field"][:],
                                count=g["encoding_spike_count"][:]))
        return out

    return [t for ts in pmap(one, list(cand.path), 24) for t in ts]


def hpd50_cm(field, bin_cm=2.0):
    """Size of the smallest set of bins holding 50% of the normalised field (cm)."""
    p = np.sort(field / field.sum())[::-1]
    return (np.searchsorted(np.cumsum(p), 0.5) + 1) * bin_cm


def kl_divergence(p, q, eps=1e-12):
    """D(p || q) of two normalised fields."""
    p = p / p.sum()
    q = q / q.sum()
    return float(np.sum(p * np.log((p + eps) / (q + eps))))


# ---------------------------------------------------------------- ripples
def load_lfp_all(subject, session, t0, t1):
    """All LFP channels of one epoch except the reference group's (on probes, the reference electrode) and those
    marked bad: (t, X, electrode ids)."""
    lf = lfp_files(subject, session)
    sel = lf[(lf.t0 >= t0 - 5) & (lf.t1 <= t1 + 5)].copy()
    if len(sel) == 0:
        return None
    sel["n_el"] = sel.electrodes.apply(len)
    r = sel.sort_values(["n_el", "path"], ascending=[False, True]).iloc[0]
    f = open_h5(r.path)
    refs, how = reference_electrode(f)
    e = f["general/extracellular_ephys/electrodes"]
    ids = list(e["id"][:])
    bad = e["bad_channel"][:] if "bad_channel" in e else np.zeros(len(ids), bool)
    gname = np.array([x.decode() if isinstance(x, bytes) else str(x) for x in e["group_name"][:]])
    ref_groups = set(gname[[ids.index(x) for x in refs if x in ids]])
    el = list(r.electrodes)
    if how == "ref_elect_id":  # silicon probe: one group; leave out the reference electrode only
        keep = [i for i, x in enumerate(el) if x in ids and not bad[ids.index(x)] and x not in refs]
    else:
        keep = [i for i, x in enumerate(el) if x in ids and not bad[ids.index(x)] and gname[ids.index(x)] not in ref_groups]
    g = f["scratch/filtered data"]
    X = g["data"][:][:, keep].astype(np.float32)
    return g["timestamps"][:], X, [el[i] for i in keep]


def detect_ripples(t, X, pos, fs=1000.0, band=(150, 250), speed_max=4.0, z_thresh=2.0, smooth_ms=4.0, min_ms=15.0):
    """Kay et al. (2016) consensus detector as in ripple_detection, with the Methods' parameters: band power summed
    over channels, Gaussian smoothing (4 ms), square root, z-score; events where it exceeds 2 while the head speed is
    below 4 cm/s for at least 15 ms, extended to where it returns to its mean. The filter (4th-order Butterworth,
    zero phase) is a standard choice. Returns [start, end] times."""
    sos = signal.butter(4, band, btype="band", fs=fs, output="sos")
    y = signal.sosfiltfilt(sos, X, axis=0)
    p = np.sum(y.astype(np.float64) ** 2, axis=1)
    from scipy.ndimage import gaussian_filter1d
    c = np.sqrt(gaussian_filter1d(p, smooth_ms * fs / 1000.0))
    z = (c - c.mean()) / c.std()
    sp = np.interp(t, pos.t.values, np.nan_to_num(pos.speed.values, nan=np.inf))
    cand = intervals_from_mask(np.arange(len(t)), (z > z_thresh) & (sp < speed_max))
    out = []
    for s, e in cand.astype(int):
        if (e - s + 1) / fs * 1000 < min_ms:
            continue
        while s > 0 and z[s - 1] > 0:
            s -= 1
        while e < len(z) - 1 and z[e + 1] > 0:
            e += 1
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return np.array([[t[s], t[e]] for s, e in out]).reshape(-1, 2)
