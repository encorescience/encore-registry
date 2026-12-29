"""Loading and measures for Hires et al. (2015), eLife 4:e06619, on DANDI:000013 and CRCNS:ssc-5.

Both datasets hold the same 52 juxtacellular recordings, one cell per session. Each loader
reduces a session to the same structure (a dict per cell, see ``_cell``): per-trial arrays of
the whisker variables at 1 kHz (trials x ms), the spike times of the cell in ms from the trial
start, the trial table and the cell's labels. Nothing is written to disk; the files are streamed.

Where a parameter comes from is said where it is defined:
  [claim]    the claim's criterion in claims/hires-2015.yaml, which cites the paper;
  [paper]    a passage of the paper, quoted (author, step 1.6);
  [assumed]  an assumption, with the reason;
  [standard] a standard choice for a detail that cannot change a result.
"""
import io
import re
import tarfile
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
import scipy.io as sio
from scipy import signal, stats

DANDISET = "000013"
DANDI_VERSION = "0.220126.2143"
CRCNS_ID = "ssc-5"
CRCNS_VERSION = "unversioned"  # crcns:ssc-5/unversioned; CRCNS data sets have no versions
CRCNS_BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/ssc-5/live/"
CRCNS_DATAFILES_MD5 = "1045f4192b2a7e1fe1755f493c41bee9"  # from ssc-5/live/checksums.md5
PAPER_KEY = "hires-2015"

GROUPS = ("L4C2", "L4out", "L5")


def seed(claim_id, k=0):
    """Seed of a claim's generator (protocol, Write the entry); k = 1000, 2000... for the seed check."""
    return zlib.crc32(f"{PAPER_KEY}/{claim_id}".encode()) + k


# ----------------------------------------------------------------------------------------------
# Loading
# ----------------------------------------------------------------------------------------------

def dandi_assets():
    """Paths and asset ids of the pinned version."""
    url = f"https://api.dandiarchive.org/api/dandisets/{DANDISET}/versions/{DANDI_VERSION}/assets/?page_size=200"
    out = []
    while url:
        r = requests.get(url, timeout=60).json()
        out += [(a["path"], a["asset_id"], a["size"]) for a in r["results"]]
        url = r["next"]
    return sorted(out)


def _asset_url(asset_id):
    r = requests.get(f"https://api.dandiarchive.org/api/assets/{asset_id}/download/",
                     allow_redirects=False, timeout=60)
    return r.headers["location"]


def _parse_location(s):
    d = dict(kv.split(": ", 1) for kv in s.split("; ") if ": " in kv)
    return d


def _group(layer, subregion):
    layer = str(layer)
    if layer.startswith("5"):
        return "L5"
    if subregion.strip().upper() == "C2":
        return "L4C2"
    return "L4out"


def _cell(meta, trials, beh, spikes_ms):
    """Assemble the common structure. beh: dict of K x T arrays (1 kHz); spikes_ms: list of arrays."""
    K, T = beh["theta"].shape
    binned = np.zeros((K, T), np.uint8)
    for k, s in enumerate(spikes_ms):
        i = np.floor(s).astype(int)
        i = i[(i >= 0) & (i < T)]
        np.add.at(binned[k], i, 1)
    return dict(meta=meta, trials=trials, K=K, T=T, spikes=spikes_ms, S=binned, **beh)


def load_dandi_cell(path, asset_id):
    import h5py
    import remfile
    f = h5py.File(remfile.File(_asset_url(asset_id)), "r")
    ident = f["identifier"][()].decode()
    cellnum = int(re.search(r"Cell(\d+)", ident).group(1))
    elec = list(f["general/intracellular_ephys"].keys())[0]
    loc = _parse_location(f[f"general/intracellular_ephys/{elec}/location"][()].decode())
    meta = dict(cell=cellnum, source="dandi", path=path, identifier=ident, internal_id=elec,
                subject=f["general/subject/subject_id"][()].decode(),
                genotype=f["general/subject/genotype"][()].decode(),
                layer=loc.get("cortical_layer"), subregion=loc.get("brain_subregion"),
                depth=float(loc.get("depth", "nan")))
    meta["group"] = _group(meta["layer"], meta["subregion"])
    tr = f["intervals/trials"]
    st = tr["start_time"][:]
    K = len(st)
    dec = lambda a: np.array([x.decode() if isinstance(x, bytes) else x for x in a])
    trials = pd.DataFrame(dict(
        start=st, stop=tr["stop_time"][:], type=dec(tr["type"][:]), response=dec(tr["response"][:]),
        pole_in=tr["pole_in_time"][:] - st, pole_out=tr["pole_out_time"][:] - st,
        first_lick=tr["first_lick_time"][:] - st, stim=tr["stim_present"][:],
        pole_pos=tr["pole_position"][:]))
    B = "acquisition/behavior/"
    bt = f[B + "theta_at_base/timestamps"][:]
    T = len(bt) // K
    meta["beh_start_offset_ms"] = float(np.median(bt[::T] - st) * 1000)
    names = dict(theta="theta_at_base", amp="amplitude", phase="phase", setpoint="set_point",
                 thetafilt="theta_filt", dkappa="delta_kappa", touch_on="touch_onset",
                 touch_off="touch_offset", pole="pole_available", lick="beam_break_times",
                 dist="distance_to_pole")
    beh = {}
    for k, n in names.items():
        x = f[B + n + "/data"][:]
        x = x.reshape(K, T)
        beh[k] = x.astype(bool) if x.dtype == bool else x.astype(np.float32)
    sd = f["acquisition/SpikeTrain/data"][:]
    idx = np.flatnonzero(sd)
    sts = f["acquisition/SpikeTrain/timestamps"]
    ne = sts.shape[0] // K
    meta["ephys_start_offset_ms"] = float(np.median(sts[::ne][:] - st) * 1000)
    t_sp = sts[idx] if len(idx) else np.array([])
    trial_of = idx // ne
    spikes = [(t_sp[trial_of == k] - st[k]) * 1000.0 for k in range(K)]
    meta["n_spikes"] = int(len(idx))
    f.close()
    return _cell(meta, trials, beh, spikes)


def load_dandi(n_threads=4, cells=None, log=print):
    """Load every asset of the pinned version (or those whose path is in ``cells``)."""
    assets = dandi_assets()
    if cells is not None:
        assets = [a for a in assets if a[0] in cells]
    with ThreadPoolExecutor(n_threads) as ex:
        out = list(ex.map(lambda a: load_dandi_cell(a[0], a[1]), assets))
    out = sorted(out, key=lambda c: c["meta"]["cell"])
    log(f"DANDI:{DANDISET}/{DANDI_VERSION}: {len(out)} files loaded")
    return out


def crcns_metadata():
    """Per-cell metadata from ssc-5/live/matadata.tar.gz (52 small .mat files)."""
    b = requests.get(CRCNS_BASE + "matadata.tar.gz", timeout=120).content
    tf = tarfile.open(fileobj=io.BytesIO(b))
    rows = []
    for m in tf.getmembers():
        if not m.isfile():
            continue
        md = sio.loadmat(io.BytesIO(tf.extractfile(m).read()), squeeze_me=True,
                         struct_as_record=False)["meta_data"]
        ex = md.extracellular
        loc = list(np.atleast_1d(ex.recording_coord_location))
        rows.append(dict(cell=int(re.search(r"Cell(\d+)", m.name).group(1)), internal_id=md.cell,
                         subject=str(md.animal_ID), strain=str(md.source_strain),
                         whisker=str(md.whisker), onsetLatency=float(md.onsetLatency),
                         location=loc[0], depth=float(re.findall(r"[\d.]+", loc[1])[0]),
                         experimenter=str(md.experimenters)))
    df = pd.DataFrame(rows).sort_values("cell").reset_index(drop=True)
    df["group"] = ["L5" if "Layer 5" in l else ("L4C2" if "C2" in l else "L4out") for l in df.location]
    return df


def _row(M, i):
    """Row i of a valueMatrix, which some files store as a sparse matrix."""
    import scipy.sparse as sps
    if sps.issparse(M):
        return np.asarray(M.tocsr()[[i], :].todense()).ravel()
    return np.asarray(M[i]).ravel()


def _crcns_cell(c, name, meta_row):
    cellnum = int(re.search(r"Cell(\d+)", name).group(1))
    st = np.atleast_1d(c.trialStartTimes).astype(float)
    K = len(st)
    tp = c.trialPropertiesHash
    keys = list(tp.keyNames)
    val = dict(zip(keys, tp.value))
    tts = list(c.trialTypeStr)
    tm = np.atleast_2d(c.trialTypeMat)
    resp = np.array(["?"] * K, dtype=object)
    for r in ("Hit", "Miss", "CR", "FA"):
        resp[tm[tts.index(r)] == 1] = r
    licks = [np.atleast_1d(np.asarray(x, float)) for x in val["LickTime"]]
    first_lick = np.array([l.min() if l.size else np.nan for l in licks])
    trials = pd.DataFrame(dict(
        start=st, type=[str(x) for x in val["TrialName"]], response=resp,
        pole_in=np.asarray(val["PoleInTime"], float), pole_out=np.asarray(val["PoleOutTime"], float),
        first_lick=first_lick, stim=tm[tts.index("Stimtrials")] if "Stimtrials" in tts else 0,
        pole_pos=np.asarray(val["PolePos"], float)))
    w, e = c.timeSeriesArrayHash.value
    ids = list(w.idStr)
    vm = w.valueMatrix
    T = vm.shape[1] // K
    meta = dict(cell=cellnum, source="crcns", path=name, internal_id=str(meta_row.internal_id),
                subject=str(c.animalId), genotype=str(meta_row.strain), group=meta_row.group,
                depth=meta_row.depth, layer="5" if meta_row.group == "L5" else "4",
                subregion="C2" if meta_row.group != "L4out" else "surround",
                onsetLatency=meta_row.onsetLatency)
    # Three sessions hold two tracked whiskers ("_first_whisker", "_second_whisker"); the first is
    # taken [assumed: DANDI:000013 holds one whisker for these sessions, and the comparison of the
    # two datasets in the notebook shows which one it is].
    def ix(n):
        return ids.index(n) if n in ids else ids.index(n + "_first_whisker")
    meta["n_whiskers"] = 2 if any("second_whisker" in i for i in ids) else 1
    # Time vectors: seconds in some files, ms in others (see the notebook). The offset between
    # the whisker and the ephys clocks is read from the first samples of the two time vectors.
    wt = np.asarray(w.time, float)
    et = np.asarray(e.time, float)
    w_ms = 1000.0 if np.median(np.diff(wt[:100])) < 0.01 else 1.0
    e_ms = 1000.0 if np.median(np.diff(et[:100])) < 0.001 else 1.0
    meta["time_units"] = ("s" if w_ms == 1000 else "ms", "s" if e_ms == 1000 else "ms")
    meta["timeUnit_field"] = (int(np.atleast_1d(w.timeUnit)[0]), int(np.atleast_1d(e.timeUnit)[0]))
    meta["whisker_meta"] = str(meta_row.whisker)
    meta["w_time0_ms"], meta["e_time0_ms"] = wt[0] * w_ms, et[0] * e_ms
    offset = 10.0 * np.round((wt[0] * w_ms - et[0] * e_ms) / 10.0)
    meta["ephys_start_offset_ms"] = -offset
    names = dict(theta="thetaAtBase", amp="amplitude", phase="phase", setpoint="setpoint",
                 thetafilt="thetafilt", dkappa="deltaKappa", touch_on="touch_onset",
                 touch_off="touch_offset", pole="pole_available", lick="beam_break_times",
                 dist="distance_to_pole")
    beh = {}
    for k, n in names.items():
        x = _row(vm, ix(n)).reshape(K, T)
        beh[k] = (x > 0.5) if k in ("touch_on", "touch_off", "pole", "lick") else x.astype(np.float32)
    eids = list(e.idStr)
    sp = _row(e.valueMatrix, eids.index("Spikes"))
    ne = len(sp) // K
    idx = np.flatnonzero(sp > 0.5)
    trial_of = idx // ne
    within = (idx - trial_of * ne) * 0.1  # ms, 10 kHz
    spikes = [within[trial_of == k] - offset for k in range(K)]
    meta["n_spikes"] = int(len(idx))
    return _cell(meta, trials, beh, spikes)


def load_crcns(log=print, cells=None):
    """Stream datafiles.tar.gz once, reading each session's .mat in memory, one at a time.

    Returns (cells, intermediate, md5_ok). ``intermediate`` holds the dataset's own
    intermediateAnalysisStructures.mat (r.trialRange etc.), kept only for its marking of the
    trials used, and its md5 is checked against checksums.md5 as the file streams.
    """
    import fsspec
    import hashlib
    meta = crcns_metadata()
    raw = fsspec.open(CRCNS_BASE + "datafiles.tar.gz", block_size=2 ** 22).open()

    class _H:
        def __init__(s, f):
            s.f, s.h = f, hashlib.md5()

        def read(s, n=-1):
            b = s.f.read(n)
            s.h.update(b)
            return b

    h = _H(raw)
    tf = tarfile.open(fileobj=h, mode="r|gz")
    out, inter = [], None
    for m in tf:
        if not m.isfile() or not m.name.endswith(".mat"):
            continue
        if "intermediateAnalysis" in m.name:
            d = sio.loadmat(io.BytesIO(tf.extractfile(m).read()), squeeze_me=True,
                            struct_as_record=False, variable_names=["r"])
            inter = d.get("r")
            continue
        num = int(re.search(r"Cell(\d+)", m.name).group(1))
        if cells is not None and num not in cells:
            continue
        c = sio.loadmat(io.BytesIO(tf.extractfile(m).read()), squeeze_me=True,
                        struct_as_record=False)["c"]
        out.append(_crcns_cell(c, m.name, meta.set_index("cell").loc[num]))
        del c
    while h.read(2 ** 22):
        pass
    md5_ok = h.h.hexdigest() == CRCNS_DATAFILES_MD5
    log(f"CRCNS:{CRCNS_ID}: {len(out)} sessions loaded; datafiles.tar.gz md5 matches checksums.md5: {md5_ok}")
    return sorted(out, key=lambda c: c["meta"]["cell"]), inter, meta, md5_ok


# ----------------------------------------------------------------------------------------------
# Epochs and events (Methods, Whisker analysis)
# ----------------------------------------------------------------------------------------------

def _runs(mask):
    """Start and stop (exclusive) of runs of True in a 1-D boolean array."""
    m = np.concatenate([[False], mask, [False]])
    d = np.diff(m.astype(np.int8))
    return np.flatnonzero(d == 1), np.flatnonzero(d == -1)


def touches(c):
    """Touch events: DataFrame of trial, onset and offset (ms), first-of-trial flag, intervals.

    Onsets and offsets are the dataset's touch_onset / touch_offset samples, paired in order
    within a trial [paper: "Touch epochs were periods where the whisker was in contact with the
    pole"; contact detection is taken as given, claims file opening comment].
    """
    rows = []
    for k in range(c["K"]):
        on = np.flatnonzero(c["touch_on"][k])
        off = np.flatnonzero(c["touch_off"][k])
        for i, o in enumerate(on):
            later = off[off >= o]
            e = later[0] if len(later) else c["T"] - 1
            rows.append((k, o, e, i == 0))
    t = pd.DataFrame(rows, columns=["trial", "on", "off", "first"])
    t["dur"] = t.off - t.on + 1
    prev_off = t.groupby("trial").off.shift(1)
    prev_on = t.groupby("trial").on.shift(1)
    t["ici_off"] = t.on - prev_off  # time since the previous touch offset (NaN for the first)
    t["ici_on"] = t.on - prev_on
    t["order"] = t.groupby("trial").cumcount() + 1
    return t


def touch_mask(c, tt=None, max_dur=None, min_dur=None):
    tt = touches(c) if tt is None else tt
    m = np.zeros((c["K"], c["T"]), bool)
    for r in tt.itertuples():
        if max_dur is not None and r.dur > max_dur:
            continue
        if min_dur is not None and r.dur <= min_dur:
            continue
        m[r.trial, r.on:r.off + 1] = True
    return m


def lick_onsets(c):
    return c["lick"]


def whisk_cycles(c):
    """Whisk cycles: runs between successive phase wraps (+pi to -pi) of the dataset's Hilbert phase.

    Returns DataFrame trial, start, stop (exclusive), max amplitude, monotonic flag.
    [paper: "individual whisking cycles spanning -pi to pi were extracted"]
    """
    rows = []
    for k in range(c["K"]):
        ph = c["phase"][k]
        d = np.diff(ph)
        wraps = np.flatnonzero(d < -np.pi) + 1
        for a, b in zip(wraps[:-1], wraps[1:]):
            seg = ph[a:b]
            mono = bool(np.all(np.diff(seg) > 0))
            rows.append((k, a, b, float(np.max(c["amp"][k, a:b])), mono))
    return pd.DataFrame(rows, columns=["trial", "start", "stop", "amp", "mono"])


def epochs(c, tt=None):
    """Masks (trials x ms) used throughout.

    touch      contact periods
    whisk      amplitude > 2.5 deg, outside touch [paper, Whisker analysis]
    whisk_x    whisk, leaving out whisk cycles that hold a lick onset or start within 70 ms after a
               touch offset [paper: "Whisking cycles during licking or within 70 ms after touch
               were excluded"; reading of "during licking" as a cycle holding a lick onset is
               assumed, the dataset giving lick onsets only]
    nowhisk    contiguous runs >= 100 ms of amplitude < 1.25 deg with no touch and no lick onset
               [paper: "Non-whisking periods were defined as contiguous periods of at least 100 ms
               with no touch or licking and with whisking amplitude <1.25"]
    sample     the pole is in reach (pole_available) [claim behavior-sample-epoch]
    explore    (amplitude > 2.5 or touch) without touches > 100 ms, within the sample epoch
               [paper, Spikes accounted by active sensation; Results "during whisking or touch in
               the sample epoch (exploration time)"]
    phase      whisk_x restricted to monotonic cycles and to the sample epoch (phase tuning)
               [paper: "Whisking epochs used for phase analysis had monotonic phase"]
    """
    tt = touches(c) if tt is None else tt
    K, T = c["K"], c["T"]
    touch = touch_mask(c, tt)
    long_touch = touch_mask(c, tt, min_dur=100)
    amp = c["amp"]
    whisk = (amp > 2.5) & ~touch
    after = np.zeros((K, T), bool)
    for r in tt.itertuples():
        after[r.trial, r.off + 1:min(T, r.off + 71)] = True
    cyc = whisk_cycles(c)
    lick = c["lick"]
    bad = np.zeros((K, T), bool)
    nonmono = np.zeros((K, T), bool)
    for r in cyc.itertuples():
        if lick[r.trial, r.start:r.stop].any() or after[r.trial, r.start:r.stop].any() or \
                touch[r.trial, r.start:r.stop].any():
            bad[r.trial, r.start:r.stop] = True
        if not r.mono:
            nonmono[r.trial, r.start:r.stop] = True
    whisk_x = whisk & ~bad & ~after
    quiet = (amp < 1.25) & ~touch
    nowhisk = np.zeros((K, T), bool)
    for k in range(K):
        # split quiet runs at lick onsets
        q = quiet[k] & ~lick[k]
        s, e = _runs(q)
        for a, b in zip(s, e):
            if b - a >= 100:
                nowhisk[k, a:b] = True
    sample = c["pole"].astype(bool)
    explore = ((amp > 2.5) | touch) & ~long_touch & sample
    phase = whisk_x & ~nonmono & sample
    return dict(touch=touch, whisk=whisk, whisk_x=whisk_x, nowhisk=nowhisk, sample=sample,
                explore=explore, phase=phase, cycles=cyc, after=after)


# ----------------------------------------------------------------------------------------------
# Spike measures
# ----------------------------------------------------------------------------------------------

def rate_in(c, mask):
    t = mask.sum() / 1000.0
    return c["S"][mask].sum() / t if t > 0 else np.nan


def pcth(c, tt, which="all", pre=50, post=100):
    """Peri-contact time histogram, 1 ms bins, -pre..post ms, mean spikes per bin per touch."""
    sel = tt if which == "all" else tt[tt["first"]] if which == "first" else tt[~tt["first"]]
    S, T = c["S"], c["T"]
    h = np.zeros(pre + post + 1)
    n = 0
    for r in sel.itertuples():
        a, b = r.on - pre, r.on + post + 1
        if a < 0 or b > T:
            continue
        h += S[r.trial, a:b]
        n += 1
    return (h / n if n else h * np.nan), n


def latency(c, tt, which="all", search=50):
    """Onset latency (ms): first 1 ms PCTH bin at or after onset above the pre-touch (-50 to 0 ms)
    mean + 2 s.d. [paper, Spike analysis]; search window 0..50 ms [claim latency-determinable];
    None when no bin crosses."""
    h, n = pcth(c, tt, which, pre=50, post=search)
    if n == 0:
        return None
    pre = h[:50]
    thr = pre.mean() + 2 * pre.std()
    i = np.flatnonzero(h[50:50 + search + 1] > thr)
    return int(i[0]) if len(i) else None


def counts_after(c, tt, a, b):
    """Spike count of each touch in [onset + a, onset + b) ms."""
    S, T = c["S"], c["T"]
    out = np.full(len(tt), np.nan)
    for j, r in enumerate(tt.itertuples()):
        lo, hi = r.on + a, r.on + b
        if lo < 0 or hi > T:
            continue
        out[j] = S[r.trial, lo:hi].sum()
    return out


def fano(x):
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    m = x.mean() if len(x) else np.nan
    return x.var(ddof=1) / m if len(x) > 1 and m > 0 else np.nan


def min_isi(c, floor=0.0):
    """Shortest interspike interval (ms) above ``floor``. With floor=1, intervals under 1 ms, which
    one neuron cannot fire and which are taken as double detections (finding-short-isi), are
    left out [assumed: no cortical neuron has an absolute refractory period under 1 ms]."""
    isis = np.concatenate([np.diff(np.sort(s)) for s in c["spikes"] if len(s) > 1] or [np.array([])])
    isis = isis[isis >= floor] if floor > 0 else isis[isis > 0]
    return float(isis.min()) if len(isis) else np.nan


def phase_tuning(c, ep, nbins=12):
    """Spike rate in 12 phase bins over the phase mask, fitted by A[1 + cos(x - phi)] + B, A, B > 0
    by least squares [paper, Spike analysis; least squares is the claim's standard choice].
    Spike phase by linear interpolation of the phase at the spike time [paper]."""
    mask = ep["phase"]
    edges = np.linspace(-np.pi, np.pi, nbins + 1)
    occ = np.zeros(nbins)
    cnt = np.zeros(nbins)
    for k in range(c["K"]):
        mk = mask[k]
        if not mk.any():
            continue
        ph = c["phase"][k]
        occ += np.histogram(ph[mk], edges)[0]
        s = c["spikes"][k]
        i = np.floor(s).astype(int)
        ok = (i >= 0) & (i < c["T"] - 1)
        s, i = s[ok], i[ok]
        ok = mk[i]
        s, i = s[ok], i[ok]
        if not len(s):
            continue
        p0, p1 = ph[i], ph[i + 1]
        dp = np.angle(np.exp(1j * (p1 - p0)))
        sp = np.angle(np.exp(1j * (p0 + (s - i) * dp)))
        cnt += np.histogram(sp, edges)[0]
    rate = np.where(occ > 0, cnt / np.maximum(occ, 1) * 1000.0, np.nan)
    ctr = (edges[:-1] + edges[1:]) / 2
    res = dict(rate=rate, centres=ctr, n_spikes=int(cnt.sum()), time_s=occ.sum() / 1000, occ=occ)
    if (occ > 0).sum() < 4 or cnt.sum() == 0:
        res.update(A=np.nan, B=np.nan, phi=np.nan, md=np.nan)
        return res
    A, phi, B = _cosine_fit(rate, ctr)
    res.update(A=A, B=B, phi=float(np.angle(np.exp(1j * phi))), md=A / (A + B) if A + B > 0 else np.nan)
    return res


def _cosine_fit(rate, ctr, starts=8):
    """Least-squares fit of A[1 + cos(x - phi)] + B, A, B >= 0, best of ``starts`` starting phases."""
    from scipy.optimize import curve_fit
    f = lambda x, A, phi, B: A * (1 + np.cos(x - phi)) + B
    ok = ~np.isnan(rate)
    best = None
    for phi0 in np.linspace(-np.pi, np.pi, starts, endpoint=False):
        try:
            p, _ = curve_fit(f, ctr[ok], rate[ok], p0=[max(np.nanmax(rate) - np.nanmin(rate), 1e-3) / 2, phi0,
                                                        max(np.nanmin(rate), 1e-3)],
                             bounds=([0, -2 * np.pi, 0], [np.inf, 2 * np.pi, np.inf]), maxfev=5000)
        except RuntimeError:
            continue
        sse = np.sum((f(ctr[ok], *p) - rate[ok]) ** 2)
        if best is None or sse < best[0]:
            best = (sse, p)
    return best[1]


def phase_null(pt, rng, nsim=200):
    """Modulation depth of an untuned cell with the same number of spikes in the same phase mask:
    the spikes are spread over the 12 bins in proportion to the time spent in each (multinomial),
    and fitted as phase_tuning does [added at the verifier's request, round 1, problem 1: the
    depth of a cell with few spikes is biased upwards]. Returns the median and 95th percentile of
    ``nsim`` draws, or NaN when the cell has no depth. A reference only; the claims are judged on
    the depth itself."""
    n, occ = pt["n_spikes"], pt["occ"]
    if not np.isfinite(pt["md"]) or n == 0:
        return np.nan, np.nan
    p = occ / occ.sum()
    mds = []
    for _ in range(nsim):
        cnt = rng.multinomial(n, p)
        rate = np.where(occ > 0, cnt / np.maximum(occ, 1) * 1000.0, np.nan)
        A, _, B = _cosine_fit(rate, pt["centres"], starts=4)
        mds.append(A / (A + B) if A + B > 0 else np.nan)
    return float(np.nanmedian(mds)), float(np.nanpercentile(mds, 95))


# ----------------------------------------------------------------------------------------------
# Spikes accounted by touch and whisking phase (Methods, Spikes accounted by active sensation)
# ----------------------------------------------------------------------------------------------

def _gidx(c, mask):
    k, t = np.nonzero(mask)
    return k * (c["T"] + 10000) + t


def _poly_increments(Y, deg=11):
    """Fit each column of Y (n_t x n) with a degree-11 polynomial in t and return the increments
    of the fitted curves [paper: "The derivative was calculated from these curves smoothed with a
    polynomial fit (degree 11)"]."""
    n = Y.shape[0]
    x = np.linspace(-1, 1, n)
    V = np.polynomial.legendre.legvander(x, deg)
    coef, *_ = np.linalg.lstsq(V, Y, rcond=None)
    F = V @ coef
    return np.diff(F, axis=0)  # increment at t_i = F(t_i) - F(t_i - 1), i = 1..n-1


def _cutoff(dy, thr, literal=False):
    """First t_i at which the increment falls below the surrogates' 95th percentile, after having
    been above it (the plateau after the rise) [claim fig3c-touch-spikes-l4c2]; ``literal``
    takes the first t_i from 1 ms on. Returns t_i in ms (index + 1), or None."""
    below = dy < thr
    if literal:
        i = np.flatnonzero(below)
        return int(i[0]) + 1 if len(i) else None
    above = np.flatnonzero(~below)
    if not len(above):
        return None
    i = np.flatnonzero(below[above[0]:])
    return int(above[0] + i[0]) + 1 if len(i) else len(dy)


def _elapsed(g_spk, g_ev, nearest):
    """Signed time from each spike to its closest event (before, or either side); NaN if none in
    the same trial (events of other trials are >= 10 s away and are dropped)."""
    if len(g_ev) == 0:
        return np.full(len(g_spk), np.nan)
    i = np.searchsorted(g_ev, g_spk, side="right") - 1
    before = np.where(i >= 0, g_spk - g_ev[np.clip(i, 0, None)], np.inf)
    if nearest == "before":
        d = before
    else:
        j = np.clip(i + 1, 0, len(g_ev) - 1)
        after = np.where(i + 1 < len(g_ev), g_spk - g_ev[j], -np.inf)
        d = np.where(np.abs(after) < np.abs(before), after, before)
    d = d.astype(float)
    d[np.abs(d) > 5000] = np.nan
    return d


def _surrogates(g_spk, g_space, trial_of_space, shuffle, rng, n):
    """n surrogate spike sets: uniform over the space, or each trial's spikes circularly shifted
    within that trial's samples of the space [claim, open detail (2)]."""
    if shuffle == "uniform":
        return g_space[rng.integers(0, len(g_space), size=(n, len(g_spk)))]
    out = np.empty((n, len(g_spk)), dtype=g_space.dtype)
    trials = np.unique(trial_of_space)
    starts = np.searchsorted(trial_of_space, trials)
    ends = np.searchsorted(trial_of_space, trials, side="right")
    lookup = dict(zip(trials, zip(starts, ends)))
    # the trial of each spike: the trial of the nearest sample of the space
    near = np.clip(np.searchsorted(g_space, g_spk), 0, len(g_space) - 1)
    tr = trial_of_space[near]
    for k in np.unique(tr):
        sel = np.flatnonzero(tr == k)
        a, b = lookup[k]
        m = b - a
        pos = np.clip(np.searchsorted(g_space[a:b], g_spk[sel]), 0, m - 1)
        sh = rng.integers(0, m, size=(n, 1))
        out[:, sel] = g_space[a + (pos[None, :] + sh) % m]
    return out


def _curve(d, tmax, absolute=False):
    """y(t_i), the number of spikes with 0 <= d <= t_i (|d| <= t_i when absolute), t_i = 0..tmax.
    d is an array of shape (..., n_spikes)."""
    d = np.abs(d) if absolute else d
    d = np.where(np.isnan(d) | (d < 0) | (d > tmax), tmax + 1, d)
    bins = np.floor(d).astype(np.int64)
    if d.ndim == 1:
        h = np.bincount(bins, minlength=tmax + 2)[:tmax + 1]
        return np.cumsum(h)
    off = np.arange(d.shape[0])[:, None] * (tmax + 2)
    h = np.bincount((bins + off).ravel(), minlength=d.shape[0] * (tmax + 2)).reshape(d.shape[0], tmax + 2)
    return np.cumsum(h[:, :tmax + 1], axis=1)


def touch_coupling(c, ep, tt, lat, rng, shuffle="uniform", nearest="before", tmax=100,
                   nsurr=1000, phase_pref=None, literal=False):
    """Touch-coupled (and optionally phase-coupled) share of exploration spikes and time.

    Exploration spikes are indexed by the time since the closest touch onset less the cell's
    latency; the cutoff t_on is found against 1000 shuffles (see _cutoff). When ``phase_pref``
    (radians) is given, the spikes left are indexed by the time to the closest preferred-phase
    time of a whisk cycle (amplitude > 2.5 deg, cycles with non-monotonic phase included), and
    the cutoff t_w is found the same way; the phase window is +-t_w (``pm``) or t_w wide in
    total (``total``), both returned, truncated at the cycle's margins [paper; claim
    fig3d-touch-phase-l4c2].
    """
    T = c["T"]
    E = ep["explore"]
    gE = _gidx(c, E)
    trialE = gE // (T + 10000)
    S = c["S"] * E
    k, t = np.nonzero(S)
    rep = S[k, t]
    g_spk = np.repeat(k * (T + 10000) + t, rep)
    N = len(g_spk)
    lat = 0 if lat is None else lat
    g_on = np.sort(tt.trial.values * (T + 10000) + tt.on.values + lat)
    out = dict(N=N, explore_ms=len(gE))
    if N == 0:
        out.update(t_on=None, touch_frac=np.nan, touch_time=np.nan)
        return out
    d = _elapsed(g_spk, g_on, nearest)
    y = _curve(d, tmax)
    sur = _surrogates(g_spk, gE, trialE, shuffle, rng, nsurr)
    ds = _elapsed(sur.ravel(), g_on, nearest).reshape(sur.shape)
    ys = _curve(ds, tmax)
    dy = _poly_increments(y[:, None].astype(float))[:, 0]
    dys = _poly_increments(ys.T.astype(float))
    thr = np.percentile(dys, 95, axis=1)
    t_on = _cutoff(dy, thr, literal=literal)
    ton = 0 if t_on is None else t_on
    coupled = (d >= 0) & (d <= ton) if t_on is not None else np.zeros(N, bool)
    win = np.zeros_like(E)
    if t_on is not None:
        for r in tt.itertuples():
            a = r.on + lat
            win[r.trial, max(a, 0):min(a + ton + 1, T)] = True
    out.update(t_on=t_on, touch_frac=coupled.sum() / N, touch_time=(win & E).sum() / E.sum(),
               y=y, latency=lat)
    if phase_pref is None:
        return out
    # phase coupling of the remaining spikes. Each spike is indexed by the time to the preferred
    # phase of the whisk cycle it falls in, and a spike outside every whisk cycle is not phase
    # coupled, so that the spikes counted are those inside the windows, which stop at the
    # cycle's margins [claim: "truncated at cycle margins (Figure 3B legend)"; round 1 revision,
    # verifier problem 2: indexing to the nearest preferred phase of any cycle counted spikes
    # outside every cycle]
    cyc = ep["cycles"]
    cyc = cyc[cyc.amp > 2.5]
    pref_g, cyc_lo, cyc_hi = [], [], []
    for r in cyc.itertuples():
        ph = c["phase"][r.trial, r.start:r.stop]
        i = int(np.argmin(np.abs(np.angle(np.exp(1j * (ph - phase_pref))))))
        pref_g.append(r.trial * (T + 10000) + r.start + i)
        cyc_lo.append(r.trial * (T + 10000) + r.start)
        cyc_hi.append(r.trial * (T + 10000) + r.stop)
    pref_g, cyc_lo, cyc_hi = np.array(pref_g, np.int64), np.array(cyc_lo, np.int64), np.array(cyc_hi, np.int64)
    order = np.argsort(cyc_lo)
    pref_g, cyc_lo, cyc_hi = pref_g[order], cyc_lo[order], cyc_hi[order]

    def own_cycle(g):
        g = np.asarray(g)
        j = np.searchsorted(cyc_lo, g, side="right") - 1
        inside = (j >= 0) & (g < cyc_hi[np.clip(j, 0, None)]) if len(cyc_lo) else np.zeros(g.shape, bool)
        d = np.where(inside, g - pref_g[np.clip(j, 0, None)] if len(cyc_lo) else 0, np.nan).astype(float)
        return d

    rest = g_spk[~coupled]
    space = np.setdiff1d(gE, _gidx(c, win & E))
    trialS = space // (T + 10000)
    dw = own_cycle(rest)
    yw = _curve(dw, tmax, absolute=True)
    surw = _surrogates(rest, space, trialS, shuffle, rng, nsurr) if len(rest) else np.zeros((nsurr, 0), int)
    dws = own_cycle(surw.ravel()).reshape(surw.shape)
    yws = _curve(dws, tmax, absolute=True)
    dyw = _poly_increments(yw[:, None].astype(float))[:, 0]
    thrw = np.percentile(_poly_increments(yws.T.astype(float)), 95, axis=1)
    t_w = _cutoff(dyw, thrw, literal=literal) if len(rest) else None
    tw = 0 if t_w is None else t_w
    out["t_w"] = t_w
    # what the earlier rule (nearest preferred phase of any cycle) would add: remaining spikes
    # outside every whisk cycle within t_w of a preferred-phase time [verifier, could not check]
    d_near = _elapsed(rest, np.sort(pref_g), "either")
    out["rest_spikes"], out["rest_outside_cycles"] = len(rest), int(np.isnan(dw).sum())
    out["outside_cycles_within_tw"] = int((np.isnan(dw) & (np.abs(d_near) <= tw)).sum()) if t_w is not None else 0
    for width in ("pm", "total"):
        half = tw if width == "pm" else tw / 2.0
        pcoupled = (np.abs(dw) <= half) if t_w is not None else np.zeros(len(rest), bool)
        pwin = np.zeros_like(E)
        if t_w is not None:
            for g, lo, hi in zip(pref_g, cyc_lo, cyc_hi):
                kk, tc = divmod(int(g), T + 10000)
                lo_, hi_ = int(lo) - kk * (T + 10000), int(hi) - kk * (T + 10000)
                a, b = max(int(np.ceil(tc - half)), lo_), min(int(np.floor(tc + half)) + 1, hi_)
                pwin[kk, a:b] = True
        out[f"phase_frac_{width}"] = pcoupled.sum() / N
        out[f"touch_phase_frac_{width}"] = (coupled.sum() + pcoupled.sum()) / N
        out[f"touch_phase_time_{width}"] = ((win | pwin) & E).sum() / E.sum()
    return out


# ----------------------------------------------------------------------------------------------
# Per-cell summary
# ----------------------------------------------------------------------------------------------

def prepare(c):
    """Touches and epochs of a cell, computed once."""
    tt = touches(c)
    ep = epochs(c, tt)
    return tt, ep


def ici(tt, kind="off"):
    """Inter-contact interval of each touch (ms); a trial's first touch has none and is given inf
    [assumed: no earlier contact in the trial, so it is not adapted]."""
    x = tt["ici_" + kind].values.astype(float)
    return np.where(np.isnan(x), np.inf, x)


def sample_rates(c, ep):
    """Per-trial spike rates 500 ms before the sample epoch and during it [claim example-cell-rates]."""
    base, samp = [], []
    for k in range(c["K"]):
        s, e = _runs(ep["sample"][k])
        if not len(s):
            continue
        a, b = s[0], e[-1]
        if a < 500:
            continue
        base.append(c["S"][k, a - 500:a].sum() / 0.5)
        samp.append(c["S"][k, ep["sample"][k]].sum() / (ep["sample"][k].sum() / 1000))
    return np.array(base), np.array(samp)


def _int_or_none(x):
    return None if x is None or (isinstance(x, (float, np.floating)) and np.isnan(x)) else int(x)


def touch_window_counts(c, tt, lat, ton):
    """Spike count of each touch in its touch spike window [onset + lat, onset + lat + ton]."""
    lat, ton = _int_or_none(lat), _int_or_none(ton)
    lat = 0 if lat is None else lat
    if ton is None:
        return np.zeros(len(tt))
    return counts_after(c, tt, lat, lat + ton + 1)


def grid_readings():
    """The readings of fig3c-touch-spikes-l4c2, open details (2) to (5)."""
    out = []
    for lat_from in ("all", "first"):
        for shuffle in ("uniform", "circular"):
            for nearest in ("before", "either"):
                for tmax in (100, 200):
                    out.append((lat_from, shuffle, nearest, tmax))
    return out


def coupling_grid(c, tt, ep, phi, base_seed, nsurr=1000, readings=None):
    """touch_coupling under every reading; one generator per reading, seeded from the claim."""
    rows = []
    lat_all = latency(c, tt, "all")
    lat_first = latency(c, tt, "first")
    for j, (lat_from, shuffle, nearest, tmax) in enumerate(readings or grid_readings()):
        if lat_from == "all":
            lat_a, lat_b = lat_all, lat_all
        else:
            lat_a, lat_b = lat_first, (lat_first if lat_first is not None else lat_all)
        for no_lat in ("a", "b"):
            lat = lat_a if no_lat == "a" else lat_b
            if no_lat == "b" and lat_b == lat_a:
                continue  # same as (a)
            rng = np.random.default_rng(base_seed + j)
            r = touch_coupling(c, ep, tt, lat, rng, shuffle, nearest, tmax, nsurr,
                               phase_pref=phi if np.isfinite(phi) else None)
            r.pop("y", None)
            rows.append(dict(lat_from=lat_from, shuffle=shuffle, nearest=nearest, tmax=tmax,
                             no_lat=no_lat, lat=lat, lat_missing=(lat_a is None), **r))
    df = pd.DataFrame(rows)
    # reading (a) and (b) coincide where the latency exists: duplicate rows for (b)
    dup = df[df.no_lat == "a"].copy()
    have_b = set(map(tuple, df[df.no_lat == "b"][["lat_from", "shuffle", "nearest", "tmax"]].values))
    dup = dup[[tuple(x) not in have_b for x in dup[["lat_from", "shuffle", "nearest", "tmax"]].values]]
    dup["no_lat"] = "b"
    return pd.concat([df, dup], ignore_index=True)


# ----------------------------------------------------------------------------------------------
# Population decoding (Methods, Population decoding)
# ----------------------------------------------------------------------------------------------

PRE, POST, W = 30, 50, 10  # [paper: "from t = 30 ms before touch up to t = 50 ms after touch";
#                             "causally integrated with a defined window (i.e., w = 10 ms)"]


def touch_responses(c, tt, ep, rng=None, n_away=None):
    """Touch-aligned spike counts r(t), t = -30..50 ms, of touches with no second touch in the 50 ms
    after onset [paper], causally integrated over 10 ms: I(t) = sum of r over t-9..t, for
    t = -21..50. Also 10 ms windows of exploration time away from touch (no touch within 50 ms
    either side), for reading (b) of the non-touch epochs [claim fig4a-touch-detection-c2]."""
    S, T = c["S"], c["T"]
    ons = tt.on.values
    tr = tt.trial.values
    keep = []
    for j in range(len(tt)):
        same = (tr == tr[j]) & (ons > ons[j]) & (ons <= ons[j] + POST)
        if not same.any() and ons[j] - PRE >= 0 and ons[j] + POST < T:
            keep.append(j)
    R = np.array([S[tr[j], ons[j] - PRE:ons[j] + POST + 1] for j in keep], dtype=np.int16).reshape(-1, PRE + POST + 1)
    cs = np.cumsum(np.pad(R, ((0, 0), (1, 0))), axis=1)
    I = cs[:, W:] - cs[:, :-W]  # I[:, m] sums r over bins m..m+9 -> ends at t = -30 + m + 9
    times = np.arange(-PRE + W - 1, POST + 1)
    # windows away from touch
    near = np.zeros_like(ep["explore"])
    for r in tt.itertuples():
        near[r.trial, max(0, r.on - 50):min(T, r.off + 51)] = True
    ok = ep["explore"] & ~near
    k, t = np.nonzero(ok)
    sel = t >= W - 1
    k, t = k[sel], t[sel]
    cs2 = np.cumsum(np.pad(S, ((0, 0), (1, 0))), axis=1)
    away = (cs2[k, t + 1] - cs2[k, t + 1 - W]).astype(np.int16)
    return dict(I=I, times=times, away=away, n_touch=len(keep))


def _best_threshold(xtr, ytr):
    """Threshold maximizing percent correct on the training half (touch if count > thr)."""
    hi = int(max(xtr.max(), ytr.max())) + 1
    hx = np.bincount(xtr, minlength=hi + 1)
    hy = np.bincount(ytr, minlength=hi + 1)
    # thr = v + 0.5 for v = -1..hi : touch detected when x > thr
    tp = np.concatenate([[len(xtr)], len(xtr) - np.cumsum(hx)])
    tn = np.concatenate([[0], np.cumsum(hy)])
    pc = tp / len(xtr) + tn / len(ytr)
    # ties: the middle of the tied thresholds [assumed: the paper's "optimal threshold" does not
    # say; the first or last of a tie would call every sample touch or none]
    best = np.flatnonzero(pc >= pc.max() - 1e-12)
    i = int(best[len(best) // 2])
    return i - 0.5


def detection_curve(resp, rng, nmax=200, ndraw=1000, reps=20, nontouch="a1"):
    """Touch detection by a one-dimensional threshold decoder on the pooled response, as a
    function of the number of neurons (1..nmax), for each repetition. Returns arrays
    (reps x nmax) of (a) fraction of touches detected and (b) percent correct on the test half,
    each at the post-touch time point best on the training half."""
    times = resp[0]["times"]
    post = np.flatnonzero(times >= 0)
    det = np.zeros((reps, nmax))
    pcs = np.zeros((reps, nmax))
    usable = [r for r in resp if r["n_touch"] > 0 and (nontouch != "b" or len(r["away"]) > 0)]
    for rep in range(reps):
        X = np.zeros((ndraw, len(post)), np.int32)
        Y = np.zeros(ndraw, np.int32)
        for n in range(nmax):
            r = usable[rng.integers(len(usable))]
            j = rng.integers(0, r["n_touch"], ndraw)
            X += r["I"][j][:, post]
            if nontouch == "a1":
                Y += r["I"][rng.integers(0, r["n_touch"], ndraw), np.flatnonzero(times == -1)[0]]
            elif nontouch == "a2":
                Y += r["I"][rng.integers(0, r["n_touch"], ndraw), 0]
            elif nontouch == "a3":
                pre = np.flatnonzero(times < 0)
                Y += r["I"][rng.integers(0, r["n_touch"], ndraw), rng.choice(pre, ndraw)]
            else:
                Y += r["away"][rng.integers(0, len(r["away"]), ndraw)]
            half = ndraw // 2
            ytr, yte = Y[:half], Y[half:]
            tr_d, tr_p, te_d, te_p = [], [], [], []
            for m in range(len(post)):
                xtr, xte = X[:half, m], X[half:, m]
                thr = _best_threshold(xtr, ytr)
                tr_d.append(np.mean(xtr > thr))
                tr_p.append((tr_d[-1] + np.mean(ytr <= thr)) / 2)
                te_d.append(np.mean(xte > thr))
                te_p.append((te_d[-1] + np.mean(yte <= thr)) / 2)
            # the best post-touch time point is chosen on the training half, and its performance
            # read on the test half [paper: "We used half of the data to find the optimal threshold
            # and the other half of the data to predict the performance of the decoder"; round 1
            # revision, verifier problem 4: choosing it on the test half biased detection upwards]
            det[rep, n] = te_d[int(np.argmax(tr_d))]
            pcs[rep, n] = te_p[int(np.argmax(tr_p))]
    return det, pcs


def first_reaching(curve, level=0.95):
    i = np.flatnonzero(curve >= level)
    return int(i[0]) + 1 if len(i) else None


def time_decoding(resp, rng, n_neurons=200, ndraw=1000, runs=100, split="half", classes="all",
                  alpha=1.0):
    """Multinomial naive Bayes decoding of the time since touch from the population's 10 ms
    integrated counts [paper]. Returns per true time t (ms): RMS error, half width of the 95%
    interval of the decoded time, over ``runs`` bootstrap runs; classes are every time point of
    the response (``all``, -21..50 ms) or from onset on (``post``)."""
    times = resp[0]["times"]
    cls = np.arange(len(times)) if classes == "all" else np.flatnonzero(times >= 0)
    usable = [r for r in resp if r["n_touch"] > 1]
    errs = [[] for _ in cls]
    decoded = [[] for _ in cls]
    for run in range(runs):
        pick = [usable[i] for i in rng.integers(0, len(usable), n_neurons)]
        if split == "half":
            tr_idx = [rng.integers(0, r["n_touch"], ndraw) for r in pick]
            tr_list = [r["I"][j[:ndraw // 2]][:, cls] for r, j in zip(pick, tr_idx)]
            te_list = [r["I"][j[ndraw // 2:]][:, cls] for r, j in zip(pick, tr_idx)]
        else:
            tr_list = [r["I"][rng.integers(0, r["n_touch"], ndraw)][:, cls] for r in pick]
            te_list = [r["I"][rng.integers(0, r["n_touch"], ndraw // 2)][:, cls] for r in pick]
        lam = np.stack([x.sum(0) for x in tr_list], 0).astype(float) + alpha  # neurons x classes
        logth = np.log(lam / lam.sum(0, keepdims=True))
        te = np.stack(te_list, 0)  # neurons x samples x classes(true time)
        for m in range(len(cls)):
            x = te[:, :, m].T  # samples x neurons
            ll = x @ logth  # samples x classes
            best = np.argmax(ll, axis=1)
            dt = times[cls][best] - times[cls][m]
            errs[m].append(dt)
            decoded[m].append(times[cls][best])
    out = []
    for m in range(len(cls)):
        e = np.concatenate(errs[m])
        dcd = np.concatenate(decoded[m])
        lo, hi = np.percentile(dcd, [2.5, 97.5])
        out.append(dict(t=int(times[cls][m]), rms=float(np.sqrt(np.mean(e.astype(float) ** 2))),
                        half95=float((hi - lo) / 2)))
    return pd.DataFrame(out)


# ----------------------------------------------------------------------------------------------
# Touch groups and Fano factors (Methods, Analysis of spike count variance)
# ----------------------------------------------------------------------------------------------

def touch_features(c, tt):
    """Pre-touch velocity (deg/ms, theta in the frame before onset less the frame before that)
    [claim fig5c, reading (b): "pretouch velocity"], velocity at onset (reading (a)), and max
    |delta kappa| over the touch and over 0-20 ms after onset."""
    th, dk, T = c["theta"], c["dkappa"], c["T"]
    v_pre, v_on, k_all, k_20 = [], [], [], []
    for r in tt.itertuples():
        k, o = r.trial, r.on
        v_pre.append(th[k, o - 1] - th[k, o - 2] if o >= 2 else np.nan)
        v_on.append(th[k, o] - th[k, o - 1] if o >= 1 else np.nan)
        k_all.append(np.nanmax(np.abs(dk[k, o:r.off + 1])) if r.off >= o else np.nan)
        k_20.append(np.nanmax(np.abs(dk[k, o:min(o + 21, T)])))
    return pd.DataFrame(dict(v_pre=v_pre, v_on=v_on, k_all=k_all, k_20=k_20), index=tt.index)


def _window_sums(D, N):
    """Sum over all pairs within each window of N consecutive points (D symmetric)."""
    cs = np.zeros((D.shape[0] + 1, D.shape[1] + 1))
    cs[1:, 1:] = np.cumsum(np.cumsum(D, 0), 1)
    i = np.arange(D.shape[0] - N + 1)
    return (cs[i + N, i + N] - cs[i, i + N] - cs[i + N, i] + cs[i, i]) / 2


def touch_groups(X, N, min_samples, n_groups=5):
    """Five groups of N touches: OPTICS ordering of the z-scored features, the run of N
    consecutive ordered points with the smallest sum of pairwise distances, removed, repeated
    [paper]. ``min_samples`` is the OPTICS parameter (claim open detail (1)); radius unbounded.
    Returns a list of index arrays into X."""
    from sklearn.cluster import OPTICS
    from scipy.spatial.distance import cdist
    left = np.arange(len(X))
    groups = []
    for _ in range(n_groups):
        if len(left) < N or len(left) < 2:
            break
        ms = min(min_samples, len(left))
        order = OPTICS(min_samples=max(ms, 2)).fit(X[left]).ordering_
        pts = X[left][order]
        D = cdist(pts, pts)
        s = _window_sums(D, N)
        i = int(np.argmin(s))
        g = left[order[i:i + N]]
        groups.append(np.sort(g))
        left = np.setdiff1d(left, g)
    return groups


def ff_windows(counts):
    """FF and mean across touches of each column of counts (touches x windows)."""
    m = counts.mean(0)
    v = counts.var(0, ddof=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(m > 0, v / m, np.nan), m


def sliding_counts(c, tt, starts, width=10):
    """Spike counts of each touch in windows [onset + s, onset + s + width) for s in starts."""
    S, T = c["S"], c["T"]
    out = np.full((len(tt), len(starts)), np.nan)
    for j, r in enumerate(tt.itertuples()):
        for m, s in enumerate(starts):
            a, b = r.on + s, r.on + s + width
            if 0 <= a and b <= T:
                out[j, m] = S[r.trial, a:b].sum()
    return out


def simulate_refractory(psth, n, ref_ms, rng, dt=0.1):
    """Spike trains of a Poisson process with an absolute refractory period whose output PSTH
    matches ``psth`` (spikes per 1 ms bin), by the free rate of Berry and Meister (1998),
    lambda(t) = r(t) / (1 - integral of r over [t - ref, t)) [claim fig6d-not-refractory].
    Returns counts per 1 ms bin, n x len(psth)."""
    r = np.repeat(psth, int(round(1 / dt))) / 1.0  # spikes per ms, at dt resolution
    nref = int(round(ref_ms / dt))
    cum = np.concatenate([[0], np.cumsum(r * dt)])
    idx = np.arange(len(r))
    integ = cum[idx] - cum[np.maximum(idx - nref, 0)]
    lam = np.where(integ < 0.95, r / np.maximum(1 - integ, 0.05), r / 0.05)
    p = np.clip(lam * dt, 0, 1)
    out = np.zeros((n, len(r)), np.uint8)
    last = np.full(n, -10 ** 9)
    u = rng.random((n, len(r)))
    for i in range(len(r)):
        ok = (i - last) > nref
        sp = ok & (u[:, i] < p[i])
        out[sp, i] = 1
        last[sp] = i
    return out.reshape(n, len(psth), -1).sum(2)


# ----------------------------------------------------------------------------------------------
# Everything per cell, for a process pool
# ----------------------------------------------------------------------------------------------

_POOL = {}
SEED_OFFSETS = (0, 1000, 2000, 3000, 4000)
MAIN = ("all", "uniform", "before", 100)  # the first reading of fig3c open details (2)-(5)


def run_pool(datasets, prep, n_proc=4):
    """Run cell_worker on every cell of every dataset with a fork pool; returns {ds: [dict]}."""
    import multiprocessing as mp
    _POOL["DS"], _POOL["PREP"] = datasets, prep
    jobs = [(k, i) for k in datasets for i in range(len(datasets[k]))]
    # largest cells first
    jobs.sort(key=lambda j: -datasets[j[0]][j[1]]["meta"]["n_spikes"])
    with mp.get_context("fork").Pool(n_proc) as pool:
        res = pool.map(cell_worker, jobs, chunksize=1)
    out = {k: [None] * len(v) for k, v in datasets.items()}
    for (k, i), r in zip(jobs, res):
        out[k][i] = r
    return out


def _mi(values):
    v = np.asarray(values, float)
    mx, mn = np.nanmax(v), np.nanmin(v)
    return (mx - mn) / (mx + mn) if mx + mn > 0 else np.nan


def _bins_equal(order_values, nb=10):
    return np.array_split(np.argsort(order_values, kind="stable"), nb)


def cell_worker(job):
    import traceback
    try:
        return _cell_worker(job)
    except Exception:
        return dict(cell=_POOL["DS"][job[0]][job[1]]["meta"]["cell"], ds=job[0], error=traceback.format_exc())


def _cell_worker(job):
    k, i = job
    c = _POOL["DS"][k][i]
    tt, ep = _POOL["PREP"][k][i]
    cell = c["meta"]["cell"]
    out = dict(cell=cell, group=c["meta"]["group"], ds=k)
    S = c["S"]
    # latencies, PCTH peaks
    out["lat_all"] = latency(c, tt, "all")
    out["lat_first"] = latency(c, tt, "first")
    for w in ("first", "later", "all"):
        h, n = pcth(c, tt, w, pre=50, post=50)
        out[f"peak_{w}"] = float(np.nanmax(h[50:])) * 1000 if n else np.nan  # spikes/s
    out["pcth_all"] = pcth(c, tt, "all", pre=50, post=100)[0]
    # phase tuning: main mask, and whisking without the monotonic and sample-epoch restrictions
    pt = phase_tuning(c, ep)
    ep2 = dict(ep, phase=ep["whisk_x"])
    pt2 = phase_tuning(c, ep2)
    out.update(md=pt["md"], phi=pt["phi"], phase_spikes=pt["n_spikes"], phase_rate=pt["rate"],
               md_loose=pt2["md"], phase_spikes_loose=pt2["n_spikes"], phase_rate_loose=pt2["rate"])
    # depth of an untuned cell with the same spikes and phase occupancy (verifier problem 1)
    rngn = np.random.default_rng(seed("phase-mod-l4-vs-l5") + cell)
    out["md_null"], out["md_null95"] = phase_null(pt, rngn)
    out["md_loose_null"], out["md_loose_null95"] = phase_null(pt2, rngn)
    # rates
    out["rate_whisk"] = rate_in(c, ep["whisk"])
    out["rate_whisk_x"] = rate_in(c, ep["whisk_x"])
    out["rate_nowhisk"] = rate_in(c, ep["nowhisk"])
    out["whisk_s"], out["nowhisk_s"] = ep["whisk"].sum() / 1000, ep["nowhisk"].sum() / 1000
    out["min_isi"] = min_isi(c)
    out["min_isi_1ms"] = min_isi(c, floor=1.0)
    # example-cell rates
    base, samp = sample_rates(c, ep)
    out["rate_base"], out["rate_sample"] = base.mean(), samp.mean()
    out["p_base_sample"] = stats.ranksums(base, samp).pvalue if len(base) > 1 else np.nan
    # FF of the sample-epoch count
    cnt = np.array([S[kk, ep["sample"][kk]].sum() for kk in range(c["K"]) if ep["sample"][kk].any()])
    out["ff_sample"] = fano(cnt)
    out["n_sample_trials"] = len(cnt)
    # touch-coupling grid (claim fig3c-touch-spikes-l4c2), one generator per reading
    base_seed = seed("fig3c-touch-spikes-l4c2") + (cell - 1) * 64
    g = coupling_grid(c, tt, ep, pt["phi"], base_seed)
    first = tt["first"].values
    spt_f, spt_l = [], []
    for r in g.itertuples():
        cn = touch_window_counts(c, tt, r.lat, r.t_on)
        spt_f.append(np.nanmean(cn[first]) if first.any() else np.nan)
        spt_l.append(np.nanmean(cn[~first]) if (~first).any() else np.nan)
    g["spt_first"], g["spt_later"] = spt_f, spt_l
    out["grid"] = g
    # seed check of the main reading
    sc = []
    for off in SEED_OFFSETS:
        rng = np.random.default_rng(seed("fig3c-touch-spikes-l4c2") + off + (cell - 1) * 64)
        r = touch_coupling(c, ep, tt, out["lat_all"], rng, "uniform", "before", 100,
                           phase_pref=pt["phi"] if np.isfinite(pt["phi"]) else None)
        sc.append(dict(offset=off, t_on=r["t_on"], touch_frac=r["touch_frac"], touch_time=r["touch_time"],
                       tp_frac=r.get("touch_phase_frac_pm", np.nan), tp_time=r.get("touch_phase_time_pm", np.nan)))
    out["seedcheck"] = pd.DataFrame(sc)
    # literal cutoff variant, main reading
    r = touch_coupling(c, ep, tt, out["lat_all"], np.random.default_rng(base_seed), "uniform", "before", 100,
                       literal=True)
    out["literal_touch_frac"], out["literal_t_on"] = r["touch_frac"], r["t_on"]
    main = g[(g.lat_from == "all") & (g.shuffle == "uniform") & (g.nearest == "before") & (g.tmax == 100) & (g.no_lat == "a")].iloc[0]
    lat_m, ton_m = _int_or_none(main.lat), _int_or_none(main.t_on)
    out["main_lat"], out["main_ton"] = lat_m, ton_m
    win_counts = touch_window_counts(c, tt, lat_m, ton_m)
    # fig5c modulation indices (L4 C2 cells use them; computed for all)
    fe = touch_features(c, tt)
    mi = {}
    rng5 = np.random.default_rng(seed("fig5c-modulation-index") + cell)
    order = tt["order"].values.astype(float)
    ok = ~np.isnan(win_counts)
    for name, vals in [("order_a", order + rng5.random(len(order)) * 1e-3), ("order_b", order),
                       ("vel_a", fe.v_on.values), ("vel_b", fe.v_pre.values),
                       ("kappa_a", fe.k_all.values), ("kappa_b", fe.k_20.values)]:
        sel = ok & ~np.isnan(vals)
        if sel.sum() < 10 or ton_m is None:
            mi[name] = np.nan
            mi[name + "_curve"] = None
            continue
        v = vals[sel]
        if name.startswith("vel"):
            v = np.abs(v)  # [assumed: velocity magnitude; the sign gives the direction of motion]
        bins = _bins_equal(v)
        curve = [win_counts[sel][b].mean() for b in bins]
        mi[name] = _mi(curve)
        mi[name + "_curve"] = curve
    out["mi"] = mi
    # Fano factors around touch
    ici_off = ici(tt, "off")
    ici_on = ici(tt, "on")
    for nm, sel in (("all", np.ones(len(tt), bool)), ("ici", ici_off > 250)):
        c38 = counts_after(c, tt[sel], 6, 44)
        out[f"ff38_{nm}"] = fano(c38)
        sc10 = sliding_counts(c, tt[sel], range(0, 21))
        ff10, m10 = ff_windows(sc10[~np.isnan(sc10).any(1)])
        out[f"ff10_{nm}_0_20"] = np.nanmin(ff10) if np.isfinite(ff10).any() else np.nan
        out[f"ff10_{nm}_0_10"] = np.nanmin(ff10[:11]) if np.isfinite(ff10[:11]).any() else np.nan
        out[f"n_touch_{nm}"] = int(sel.sum())
    # sliding FF around touch, ICI > 250 ms (example-cell-ff-around-touch)
    sel = ici_off > 250
    scw = sliding_counts(c, tt[sel], range(-50, 51))
    scw = scw[~np.isnan(scw).any(1)]
    ffw, mw = ff_windows(scw)
    out["ff_slide"], out["m_slide"] = ffw, mw
    # random 38 ms windows (fig6e-random-38ms-ff), 100 draws per seed
    rr = {}
    ntt = tt.groupby("trial").size()
    for off in SEED_OFFSETS:
        rng6 = np.random.default_rng(seed("fig6e-random-38ms-ff") + off + cell * 7)
        for where in ("sample", "trial"):
            ffs = []
            for _ in range(100):
                cs = []
                for kk, n in ntt.items():
                    if where == "sample":
                        pos = np.flatnonzero(ep["sample"][kk][:c["T"] - 38])
                        if not len(pos):
                            continue
                        st = pos[rng6.integers(0, len(pos), n)]
                    else:
                        st = rng6.integers(0, c["T"] - 38, n)
                    cs.extend(S[kk, s:s + 38].sum() for s in st)
                ffs.append(fano(cs))
            rr[(where, off)] = np.nanmean(ffs)
    out["ff_random38"] = rr
    # spikes per whisk cycle (whisk-cycle-spikes): cycles used for phase analysis
    cyc = ep["cycles"]
    used = [r for r in cyc.itertuples() if ep["phase"][r.trial, r.start:r.stop].all() and r.amp > 2.5]
    out["cycle_spikes"] = np.array([S[r.trial, r.start:r.stop].sum() for r in used])
    # touch groups and FF within them (Figure 6)
    out["groups"] = {}
    feats = fe
    for ici_kind, icis in (("off", ici_off), ("on", ici_on)):
        sel = np.flatnonzero((icis > 250) & ~np.isnan(feats.v_pre.values) & ~np.isnan(feats.k_20.values))
        if len(sel) < 20:
            continue
        X = np.column_stack([stats.zscore(feats.v_pre.values[sel]), stats.zscore(feats.k_20.values[sel])])
        X = np.nan_to_num(X)
        # 20% of the touches, rounded down so that five groups fit whenever there are 100 touches
        # or more [claim, open detail (3); round 1 revision, verifier problem 5: rounding to the
        # nearest left too few touches for the fifth group]
        N = max(20, int(0.2 * len(sel)))
        sc_all = sliding_counts(c, tt.iloc[sel], range(0, 21))
        for ms_name, ms in (("ms5", 5), ("msN", N)):
            grp = touch_groups(X, N, ms)
            res = []
            for gi, gidx in enumerate(grp):
                # variability test against random samples of N touches
                rngc = [np.random.default_rng(seed("fig6s1b-clusters-less-variable") + off + cell * 100 + gi) for off in SEED_OFFSETS]
                sd_g = X[gidx, 0].std(ddof=1)
                p_by_seed = []
                for rg in rngc:
                    rnd = np.array([X[rg.choice(len(X), N, replace=False), 0].std(ddof=1) for _ in range(1000)])
                    p_by_seed.append(float(np.mean(rnd <= sd_g)))
                counts = sc_all[gidx]
                counts = counts[~np.isnan(counts).any(1)]
                ff, m = ff_windows(counts)
                if np.isfinite(ff).any():
                    j20 = int(np.nanargmin(ff))
                    j10 = int(np.nanargmin(ff[:11])) if np.isfinite(ff[:11]).any() else j20
                    # bootstrap CI of the FF at the minimum window (fig6cd-ff-near-binomial)
                    rgb = np.random.default_rng(seed("fig6cd-ff-near-binomial") + cell * 100 + gi)
                    boots = []
                    for _ in range(1000):
                        b = counts[rgb.integers(0, len(counts), len(counts)), j20]
                        boots.append(b.var(ddof=1) / b.mean() if b.mean() > 0 else np.nan)
                    lo, hi = np.nanpercentile(boots, [2.5, 97.5])
                else:
                    j20 = j10 = None
                    lo = hi = np.nan
                res.append(dict(group=gi, n=len(gidx), sd_v=sd_g, p_rand=p_by_seed[0], p_rand_seeds=p_by_seed,
                                ff_min20=ff[j20] if j20 is not None else np.nan, m_min20=m[j20] if j20 is not None else np.nan,
                                w_min20=j20, ff_min10=ff[j10] if j10 is not None else np.nan,
                                ci_lo=lo, ci_hi=hi, idx=sel[gidx]))
            out["groups"][(ici_kind, ms_name)] = res
    # Poisson process with refractory period (fig6d), ICI > 250 ms (off) touches pooled, and per group
    sel = np.flatnonzero(ici_off > 250)
    ref = {}
    if len(sel) >= 20:
        win = sliding_counts(c, tt.iloc[sel], range(-50, 61), width=1)
        win = win[~np.isnan(win).any(1)]
        psth = win.mean(0)
        sc_d = sliding_counts(c, tt.iloc[sel], range(0, 21))
        sc_d = sc_d[~np.isnan(sc_d).any(1)]
        ffd, md_ = ff_windows(sc_d)
        if np.isfinite(ffd).any():
            j = int(np.nanargmin(ffd))
            for refname, refms in (("2.3", 2.3), ("own", out["min_isi_1ms"])):
                vals = []
                for off in SEED_OFFSETS:
                    rgs = np.random.default_rng(seed("fig6d-not-refractory") + off + cell)
                    sim = simulate_refractory(psth, len(win), refms, rgs)
                    cs = np.lib.stride_tricks.sliding_window_view(sim[:, 50:], 10, axis=1)[:, :21].sum(2)
                    ffm, _ = ff_windows(cs)
                    vals.append(ffm[j])
                ref[refname] = dict(ff_data=ffd[j], ff_model=vals[0], ff_model_seeds=vals, window=j, n=len(win))
    out["refractory"] = ref
    # per touch group (reading (1)(b) of fig6d and the per-group touches of
    # example-cell-ff-around-touch): FF around touch, and the refractory model matched to the
    # group's own PSTH [round 1 revision, verifier problem 6]
    out["ff_slide_groups"], out["refractory_groups"] = {}, {}
    for ki, (key, grp) in enumerate(out["groups"].items()):
        slides, refs = [], []
        for gi, g_ in enumerate(grp):
            gtt = tt.iloc[g_["idx"]]
            scw = sliding_counts(c, gtt, range(-50, 51))
            scw = scw[~np.isnan(scw).any(1)]
            slides.append(ff_windows(scw) if len(scw) > 1 else (np.full(101, np.nan), np.full(101, np.nan)))
            win = sliding_counts(c, gtt, range(-50, 61), width=1)
            win = win[~np.isnan(win).any(1)]
            sc_d = sliding_counts(c, gtt, range(0, 21))
            sc_d = sc_d[~np.isnan(sc_d).any(1)]
            ffd, _ = ff_windows(sc_d) if len(sc_d) > 1 else (np.full(21, np.nan), None)
            rg = {}
            if len(win) > 1 and np.isfinite(ffd).any():
                j = int(np.nanargmin(ffd))
                for refname, refms in (("2.3", 2.3), ("own", out["min_isi_1ms"])):
                    vals = []
                    for off in SEED_OFFSETS:
                        rgs = np.random.default_rng(seed("fig6d-not-refractory") + off + cell * 1000 + ki * 10 + gi)
                        sim = simulate_refractory(win.mean(0), len(win), refms, rgs)
                        cs = np.lib.stride_tricks.sliding_window_view(sim[:, 50:], 10, axis=1)[:, :21].sum(2)
                        vals.append(ff_windows(cs)[0][j])
                    rg[refname] = dict(ff_data=ffd[j], ff_model=vals[0], ff_model_seeds=vals, window=j, n=len(win))
            refs.append(rg)
        out["ff_slide_groups"][key], out["refractory_groups"][key] = slides, refs
    return out


# ----------------------------------------------------------------------------------------------
# Phase decoding (Figure 4C)
# ----------------------------------------------------------------------------------------------

def phase_responses(c, ep, nbins=120):
    """Spikes of each whisk cycle in 120 phase bins over -pi..pi [paper: "binned the response in
    120 bins"], over the cycles used for phase analysis (amplitude > 2.5 deg, monotonic, not during
    licking or within 70 ms after touch, in the sample epoch). Returns cycles x 120 counts."""
    edges = np.linspace(-np.pi, np.pi, nbins + 1)
    rows = []
    for r in ep["cycles"].itertuples():
        if r.amp <= 2.5 or not ep["phase"][r.trial, r.start:r.stop].all():
            continue
        s = c["spikes"][r.trial]
        s = s[(s >= r.start) & (s < r.stop - 1)]
        h = np.zeros(nbins)
        if len(s):
            i = np.floor(s).astype(int)
            ph = c["phase"][r.trial]
            dp = np.angle(np.exp(1j * (ph[i + 1] - ph[i])))
            sp = np.angle(np.exp(1j * (ph[i] + (s - i) * dp)))
            h = np.histogram(sp, edges)[0].astype(float)
        rows.append(h)
    return np.array(rows).reshape(-1, nbins)


def phase_discrimination(resp, rng, n_neurons=1000, runs=100, response="cycle", shifts="random",
                         smoothing="laplace", n_test=200, level=0.76):
    """Phase difference (deg) at which a naive Bayes (Poisson) classifier discriminates the
    population response at two phases with ``level`` correct; median over runs. The classifier's
    rates come from half of each drawn neuron's cycles and the test responses from the other half.
    ``response``: (a) "cycle", the counts in the phase bin of one test cycle, or (b) "mean", a
    Poisson draw from the test half's cycle-averaged rate. ``shifts``: random uniform circular shifts, or
    "even" spacing of preferred phases. ``smoothing``: add-one on the summed counts ("laplace")
    or a floor of 1e-4 spikes per bin and cycle ("floor"). None when no difference reaches it;
    ``best_pc`` is the median over runs of the highest percent correct over all differences."""
    usable = [r for r in resp if len(r) > 3]
    nb = usable[0].shape[1]
    out, best = [], []
    for run in range(runs):
        pick = rng.integers(0, len(usable), n_neurons)
        sh = rng.integers(0, nb, n_neurons) if shifts == "random" else (np.arange(n_neurons) * nb // n_neurons)
        # each drawn neuron's cycles are split at random into a training half, from which the
        # classifier's rates are estimated, and a test half, from which the test responses come
        # [paper: "We trained a naive Bayes classifier ... We tested the performance"; round 1
        # revision, verifier problem 3: training and testing on the same cycles leaked]
        lam = np.empty((n_neurons, nb))
        Xte = np.empty((n_test, n_neurons, nb), np.float32)
        for j, (p, s) in enumerate(zip(pick, sh)):
            R = usable[p]
            perm = rng.permutation(len(R))
            Rtr, Rte = R[perm[:len(R) // 2]], R[perm[len(R) // 2:]]
            tot = Rtr.sum(0)
            if smoothing == "laplace":
                l_ = (tot + 1.0) / (len(Rtr) + nb)
            else:
                l_ = np.maximum(tot / len(Rtr), 1e-4)
            lam[j] = np.roll(l_, s)
            if response == "cycle":
                Xte[:, j] = np.roll(Rte[rng.integers(0, len(Rte), n_test)], s, axis=1)
            else:
                Xte[:, j] = rng.poisson(np.roll(Rte.mean(0), s), size=(n_test, nb))
        b1 = int(rng.integers(0, nb))
        pcs = []
        for d in range(1, nb // 2 + 1):
            b2 = (b1 + d) % nb
            w = np.log(lam[:, b1] / lam[:, b2])
            cst = (lam[:, b1] - lam[:, b2]).sum()
            corr = 0
            for true_b, sign in ((b1, 1), (b2, -1)):
                llr = Xte[:, :, true_b] @ w - cst
                corr += np.sum(sign * llr > 0) + 0.5 * np.sum(llr == 0)
            pcs.append(corr / (2 * n_test))
        pcs = np.array(pcs)
        i = np.flatnonzero(pcs >= level)
        out.append((i[0] + 1) * 360.0 / nb if len(i) else np.nan)
        best.append(pcs.max())
    out = np.array(out)
    return dict(median_deg=float(np.nanmedian(out)) if np.isfinite(out).any() else None,
                reached=int(np.isfinite(out).sum()), runs=runs, best_pc=float(np.median(best)))
