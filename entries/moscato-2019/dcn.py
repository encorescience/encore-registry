"""Loading and measures for EBRAINS dataset YFQ9-MCP (v1), fastigial single units with air puffs.

Moscato, Montagna, De Propris, Tritto, Mapelli & D'Angelo (2019), Frontiers in Cellular
Neuroscience 13:84, doi:10.3389/fncel.2019.00084.

The dataset holds four mice. Each has one TDT tank block of about 605 s (300 air puffs at 0.5 Hz)
and one SpikeTrain file (`.spd`, a MATLAB classdef object) that holds the first third of the
block for channel 14: its raw trace, the `Rate` stimulus events and the spike times SpikeTrain
sorted (event channel `m`), with the threshold used. Files are read through the EBRAINS data
proxy into memory; nothing is written to disk (the `.spd` file is opened from an in-memory file,
`os.memfd_create`, because the MATLAB object reader needs a path).

What is read from the tank: channel 14 of the raw store `SPK1` (24414.0625 Hz, float32 volts),
the stimulus store `Stm1` (381.47 Hz, 0 or 5) and the epoc stores. `Stm1` carries one pulse of 24
to 29 ms per trial, preceded by a 2.6 ms pulse in most trials; the long pulse is taken as the puff
(its onset is 0.5025 s after the `Rate` event of the same trial, and units respond 10 to 40 ms
after it). No store carries the laser: `Cycl` is a 1 Hz epoc on three channels whose values
(about 56.5, 47.5 and 25.4) do not change between the thirds of a block, and the 2.6 ms `Stm1`
pulse falls 5.2 ms before the puff in every third.

Where the parameters come from:

- Spikes in epoch 1 are SpikeTrain's own sorted unit (`m`). For the comparisons between epochs,
  spikes in all epochs come from one rule: crossings of SpikeTrain's threshold on the raw trace
  in the direction it names ("Falling through", read as crossing below minus the threshold, the
  polarity that recovers 95 to 99.6% of `m`), with a 1 ms dead time (a standard choice), each
  crossing kept when a linear discriminant trained on epoch 1 (SpikeTrain's labels, 40-sample
  waveforms) assigns it to the unit. This is a standard choice made to apply the authors' own
  sorting consistently to epochs 2 and 3, which SpikeTrain's file does not cover.
- PSTH bins of 5 ms for peaks and 15 ms for pauses; detection threshold at twice the SD of the
  pre-stimulus bins around the basal frequency (Methods, Data Analysis and Statistics, paragraph
  1; claim fig2a-response-categories). Pre-stimulus window, 1 s (reading a) or 2 s (reading b),
  from the claim's criterion. Bins are aligned to the puff (a bin edge at 0), so the pre-stimulus
  window is the whole bins inside it (0.99 s or 1.995 s for 15 ms bins).
- `SEARCH_INITIAL` (0 to 100 ms) and `SEARCH_FOLLOW` (to 200 ms): the window after the puff in
  which the first burst or pause, and the response that follows it, are looked for. The paper
  gives none. This is an assumption: the paper's initial latencies are all below about 80 ms
  (Results, Bursts and Pauses, paragraphs 2 and 4) and its later pauses and rebound bursts fall at
  58 and 91 ms on average (paragraphs 6 and 7). A 0 to 200 ms initial window is shown as a
  variant.
- Latency is the left edge of the first bin over threshold (reading a of the criterion) or of the
  extreme bin (reading b); duration is the run of consecutive bins over threshold from the first.
  The left edge is a standard choice; bin centres add half a bin, which the notebook shows.
- Peak amplitude, (a) highest bin minus basal or (b) highest bin; pause depth, (a) basal minus
  lowest bin or (b) mean drop below basal over the pause bins, as a fraction of basal (claim
  fig3a-blockers-abolish-burst, used by the other claims). Pause area is depth times duration
  (Figure 3B legend).
- Oscillation: autocorrelation (MATLAB xcorr with 'coeff', that is normalized to 1 at zero lag)
  of the mean-subtracted PSTH (Methods, paragraph 4); frequency is the inverse lag of the first
  side peak (the first local maximum after the first local minimum) and magnitude its height
  (claim fig4c-two-oscillation-clusters, reading c). Subtracting the mean is a standard choice
  without which an autocorrelation of counts has no side peaks. Segment, (a) after the initial
  response to +1 s or (b) the whole -1 to +1 s sweep, and bin, 5 or 15 ms, are the criterion's
  readings.
"""

from __future__ import annotations

import os
import time

import fsspec
import numpy as np

DATASET_KG_ID = "53f3023c-4299-41b9-898b-821ed8e65545"
DATASET_DOI = "10.25493/YFQ9-MCP"
DATASET_VERSION = "v1"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{DATASET_KG_ID}/"

FS = 24414.0625
FS_STM = 381.469726
SUBJECTS = {
    1: ("MEA-opto_Subject01_17-05-18", "170518_opto_Block-124_Ch14_Epoc1of3.spd", "Block-124"),
    2: ("MEA-opto_Subject02_04-07-18", "040718_ch14_Block-133_Ch14_Epoc1of3.spd", "Block-133"),
    3: ("MEA-opto_Subject03_09-07-18", "090718_Ch14_Block-137_Ch14_Epoc1of3.spd", "Block-137"),
    4: ("MEA-opto_Subject04_17-07-18", "170718_Ch14_Block-117_Ch14_Epoc1of3.spd", "Block-117"),
}

BIN_PEAK, BIN_PAUSE = 0.005, 0.015
PRE_WINDOWS = {"a": 1.0, "b": 2.0}
SEARCH_INITIAL = 0.100
SEARCH_FOLLOW = 0.200
DEAD_TIME = 0.001
SNIP = (12, 28)   # samples before and after the crossing

TSQ_DTYPE = np.dtype([("size", "<i4"), ("type", "<i4"), ("code", "S4"), ("chan", "<u2"),
                      ("sort", "<u2"), ("ts", "<f8"), ("off", "<u8"), ("fmt", "<i4"), ("fs", "<f4")])


# ---------------------------------------------------------------- reading

def list_files() -> list[dict]:
    import requests
    r = requests.get(BASE.rstrip("/") + "?limit=500", timeout=60)
    r.raise_for_status()
    return r.json()["objects"]


def _retry(fn, tries=6):
    for i in range(tries):
        try:
            return fn()
        except Exception as e:  # the proxy answers an occasional 500
            if i == tries - 1:
                raise
            print(f"  retry {i + 1} after {type(e).__name__}: {e}")
            time.sleep(5 * (i + 1))


def read_all(path: str) -> bytes:
    def go():
        with fsspec.open(BASE + path, "rb") as f:
            return f.read()
    return _retry(go)


def read_range(path: str, start: int, n: int) -> bytes:
    return _retry(lambda: fsspec.filesystem("http").cat_file(BASE + path, start=start, end=start + n))


def read_tsq(block_base: str) -> np.ndarray:
    return np.frombuffer(read_all(block_base + ".tsq"), TSQ_DTYPE)


def stream_tev(block_base, tsq, want, chunk=64 << 20):
    """Read the records of the stores in `want` ({name: (code, channel)}) from the .tev file,
    in order of their offsets, reading the file in chunks into memory."""
    recs = []
    for k, (code, chan) in want.items():
        r = tsq[(tsq["code"] == code) & (tsq["chan"] == chan)]
        recs += [(int(o), (int(s) - 10) * 4, k) for o, s in zip(r["off"], r["size"])]
    recs.sort()
    out = {k: [] for k in want}
    buf, start = b"", 0
    for off, n, k in recs:
        if off + n > start + len(buf):
            buf, start = read_range(block_base + ".tev", off, max(chunk, n)), off
        out[k].append(buf[off - start:off - start + n])
    return out


def read_spd(path: str) -> dict:
    """SpikeTrain .spd file: raw trace, events and file information."""
    import matio
    b = read_all(path)
    fd = os.memfd_create("spd")
    try:
        os.write(fd, b)
        d = matio.load_from_mat(f"/proc/self/fd/{fd}")["data"].properties
    finally:
        os.close(fd)
    ch = d["channel"].ravel()
    fi = d["fileInfo"]
    out = {"file_name": str(fi["fileName"][0, 0][0]), "tank": str(fi["tank"][0, 0][0]),
           "block": str(fi["block"][0, 0][0]), "lead_channel": int(fi["leadChannel"][0, 0].ravel()[0]),
           "cut": fi["cutRange"][0, 0].ravel().astype(float),
           "original_length": fi["originalLength"][0, 0].ravel().astype(float), "events": {}}
    wf = ch[0].properties
    h = wf["header"]
    out["wave_store"] = str(h["title"][0, 0][0])
    out["wave_channel"] = int(h["chanName"][0, 0].ravel()[0])
    out["wave_fs"] = float(h["fs"][0, 0].ravel()[0])
    out["wave"] = wf["data"]["originalADC"][0, 0].ravel()
    for c in ch[1:]:
        p = c.properties
        title = str(p["header"]["title"][0, 0][0])
        out["events"][title] = p["data"]["timings"][0, 0].ravel().astype(float)
        if "threshold" in p["header"].dtype.names:
            th = p["header"]["threshold"][0, 0]
            out["threshold"] = float(th["value"][0, 0].ravel()[0])
            out["threshold_type"] = str(th["type"][0, 0][0])
            out["unit_event"] = title
    return out


def load_unit(subject: int) -> dict:
    """Everything the analysis uses for one mouse, reduced as it streams."""
    folder, spd_name, block = SUBJECTS[subject]
    spd = read_spd(f"{folder}/{spd_name}")
    base = f"{folder}/{block}/DEMOTANK2_{block}"
    tsq = read_tsq(base)
    t0 = tsq["ts"][(tsq["code"] == b"\x01")][0] if (tsq["code"] == b"\x01").any() else tsq["ts"][1]
    lead = spd["lead_channel"]
    o = stream_tev(base, tsq, {"x": (b"SPK1", lead), "stm": (b"Stm1", 1)})
    x = np.frombuffer(b"".join(o["x"]), "<f4")
    stm = np.frombuffer(b"".join(o["stm"]), "<i2")
    n = min(len(x), len(spd["wave"])) - 2
    w = spd["wave"]
    eq0 = x[1:n + 1] == w[1:n + 1]
    eq_shift = (x[2:n + 2] == w[1:n + 1]) | (x[:n] == w[1:n + 1])
    thr = spd["threshold"]
    i = np.where((x[:-1] >= -thr) & (x[1:] < -thr))[0] + 1
    i = i[(i >= SNIP[0]) & (i < len(x) - SNIP[1])]
    keep = np.r_[True, np.diff(i) > DEAD_TIME * FS]
    i = i[keep]
    snips = np.stack([x[k - SNIP[0]:k + SNIP[1]] for k in i])
    epoc = {}
    for code in (b"Rate", b"Numx", b"Tick", b"Cycl"):
        r = tsq[tsq["code"] == code]
        epoc[code.decode()] = (r["ts"] - t0, r["off"].view("<f8"), r["chan"])
    en = tsq[(tsq["code"] == b"eNeu") & (tsq["chan"] == lead)]
    stores = {}
    for code in np.unique(tsq["code"]):
        r = tsq[tsq["code"] == code]
        if code in (b"", b"\x01", b"\x02"):
            continue
        stores[code.decode()] = {"records": len(r), "channels": sorted(set(int(c) for c in r["chan"])),
                                 "fs": float(r["fs"][0]), "type": hex(int(r["type"][0]))}
    duration = float(tsq["ts"][tsq["code"] == b"\x02"][0] - t0) if (tsq["code"] == b"\x02").any() else float(tsq["ts"].max() - t0)
    return {"subject": subject, "folder": folder, "spd": {k: v for k, v in spd.items() if k != "wave"},
            "stm": stm, "cross": i / FS, "snips": snips, "x_len": len(x), "x_rms": float(np.std(x)),
            "same_samples_frac": float(eq0.mean()), "shifted_samples_frac": float((~eq0 & eq_shift).mean()),
            "epoc": epoc, "eneu": en["ts"] - t0, "stores": stores, "duration": duration}


# ---------------------------------------------------------------- stimuli and spikes

def puffs(stm: np.ndarray) -> np.ndarray:
    """Onsets (s) of the long Stm1 pulses (more than 20 ms), the air puffs."""
    b = (stm > 0).astype(np.int8)
    on = np.where(np.diff(b) == 1)[0] + 1
    off = np.where(np.diff(b) == -1)[0] + 1
    off = off[off > on[0]]
    n = min(len(on), len(off))
    on, off = on[:n], off[:n]
    return on[(off - on) / FS_STM > 0.020] / FS_STM


def stm_pulses(stm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    b = (stm > 0).astype(np.int8)
    on = np.where(np.diff(b) == 1)[0] + 1
    off = np.where(np.diff(b) == -1)[0] + 1
    off = off[off > on[0]]
    n = min(len(on), len(off))
    return on[:n] / FS_STM, (off[:n] - on[:n]) / FS_STM


def match(a: np.ndarray, b: np.ndarray, tol=3e-4) -> np.ndarray:
    """For each time in a, whether b has one within tol."""
    if len(b) == 0:
        return np.zeros(len(a), bool)
    j = np.clip(np.searchsorted(b, a), 1, len(b) - 1)
    return np.minimum(np.abs(b[j] - a), np.abs(b[j - 1] - a)) < tol


def classify_spikes(u: dict) -> dict:
    """Unit spikes over the whole block: threshold crossings kept by a linear discriminant
    trained on SpikeTrain's labels in epoch 1 (see module docstring)."""
    from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
    from sklearn.model_selection import cross_val_score
    cut = u["spd"]["cut"][1]
    m = u["spd"]["events"][u["spd"]["unit_event"]]
    c, S = u["cross"], u["snips"].astype(float)
    ep1 = c < cut
    y = match(c[ep1], m)
    scale = S[ep1].std()
    res = {"n_cross_ep1": int(ep1.sum()), "n_m": len(m), "m_recovered": float(match(m, c[ep1]).mean()),
           "cross_are_m": float(y.mean())}
    if (~y).sum() >= 5:
        lda = LinearDiscriminantAnalysis()
        res["cv_accuracy"] = float(cross_val_score(lda, S[ep1] / scale, y, cv=5).mean())
        keep = lda.fit(S[ep1] / scale, y).predict(S / scale)
    else:
        res["cv_accuracy"] = float("nan")
        keep = np.ones(len(c), bool)
    res["spikes"] = c[keep]
    res["trough"] = S[keep].min(1)
    return res


# ---------------------------------------------------------------- PSTH and responses

def psth(spikes, events, t0, t1, width):
    """Spike counts summed over trials in bins of `width` around each event, aligned so that the
    event is a bin edge: the whole bins between t0 and t1 (s). A 1 s pre-stimulus window in 15 ms
    bins thus covers 0.99 s, and a 2 s one 1.995 s."""
    edges = np.arange(int(np.ceil(t0 / width - 1e-9)), int(np.floor(t1 / width + 1e-9)) + 1) * width
    counts = np.zeros(len(edges) - 1)
    for e in events:
        s = spikes[(spikes >= e + t0) & (spikes < e + t1)] - e
        counts += np.histogram(s, edges)[0]
    return edges, counts


def runs(mask, first):
    """Length of the run of True in mask starting at index first."""
    n = 0
    while first + n < len(mask) and mask[first + n]:
        n += 1
    return n


def response(spikes, events, pre="a", search=SEARCH_INITIAL, follow=SEARCH_FOLLOW):
    """First burst (5 ms bins) and first pause (15 ms bins) after the puff, with the response
    that follows the initial one. Rates in spikes/s per trial."""
    ntr = len(events)
    out = {"n_trials": ntr}
    for kind, w in (("burst", BIN_PEAK), ("pause", BIN_PAUSE)):
        p = PRE_WINDOWS[pre]
        edges, cnt = psth(spikes, events, -p, follow + 0.05, w)
        rate = cnt / ntr / w
        left = edges[:-1]
        pre_bins = rate[left < -1e-9]
        basal, sd = pre_bins.mean(), pre_bins.std(ddof=1)
        post = left >= -1e-9
        rp, lp = rate[post], left[post]
        mask = rp > basal + 2 * sd if kind == "burst" else rp < basal - 2 * sd
        out[f"{kind}_basal"], out[f"{kind}_sd"] = basal, sd
        out[f"{kind}_rate"], out[f"{kind}_left"] = rp, lp
        out[f"{kind}_mask"] = mask
        out[f"{kind}_thr"] = basal + 2 * sd if kind == "burst" else basal - 2 * sd
        out[f"{kind}_first"] = _first(mask, lp, search)
    return out


def _first(mask, left, limit):
    idx = np.where(mask & (left < limit - 1e-9))[0]
    return int(idx[0]) if len(idx) else None


def describe(r, kind, start=None, limit=SEARCH_FOLLOW):
    """Latency, duration and size of a burst or pause, the first one at or after `start` (s)."""
    w = BIN_PEAK if kind == "burst" else BIN_PAUSE
    mask, left, rate = r[f"{kind}_mask"], r[f"{kind}_left"], r[f"{kind}_rate"]
    lo = 0 if start is None else np.searchsorted(left, start - 1e-9)
    idx = np.where(mask[lo:] & (left[lo:] < limit - 1e-9))[0]
    if not len(idx):
        return None
    i0 = lo + idx[0]
    n = runs(mask, i0)
    seg = rate[i0:i0 + n]
    basal = r[f"{kind}_basal"]
    d = {"latency": left[i0], "duration": n * w, "bins": (i0, i0 + n), "end": left[i0] + n * w}
    if kind == "burst":
        k = int(np.argmax(seg))
        d["latency_extreme"] = left[i0 + k]
        d["amp_a"] = seg.max() - basal
        d["amp_b"] = seg.max()
    else:
        k = int(np.argmin(seg))
        d["latency_extreme"] = left[i0 + k]
        d["depth_a"] = (basal - seg.min()) / basal
        d["depth_b"] = (basal - seg).mean() / basal
        d["area_a"] = d["depth_a"] * d["duration"]
        d["area_b"] = d["depth_b"] * d["duration"]
    return d


def category(r):
    b, p = r["burst_first"], r["pause_first"]
    if b is None and p is None:
        return "none"
    tb = r["burst_left"][b] if b is not None else np.inf
    tp = r["pause_left"][p] if p is not None else np.inf
    return "burst-first" if tb <= tp else "pause-first"


def profile(spikes, events, pre="a", search=SEARCH_INITIAL):
    """Category, initial response, and the response that follows it."""
    r = response(spikes, events, pre, search)
    cat = category(r)
    out = {"category": cat, "r": r}
    if cat == "burst-first":
        b = describe(r, "burst")
        out["initial"] = b
        # a second peak: the next run of bins over threshold after the first ends
        out["second_peak"] = describe(r, "burst", start=b["end"] + 1e-6, limit=search)
        out["following"] = describe(r, "pause", start=b["latency"])
    elif cat == "pause-first":
        p = describe(r, "pause")
        out["initial"] = p
        out["following"] = describe(r, "burst", start=p["latency"] + p["duration"] - BIN_PAUSE)
    return out


# ---------------------------------------------------------------- oscillation

def xcorr_coeff(x):
    x = np.asarray(x, float) - np.mean(x)
    c = np.correlate(x, x, "full")[len(x) - 1:]
    return c / c[0]


def oscillation(spikes, events, width, segment, start=None):
    """Frequency (Hz) and magnitude of the first side peak of the PSTH autocorrelation."""
    if segment == "whole":
        t0 = -1.0
    else:
        t0 = start if start is not None else SEARCH_FOLLOW
        t0 = np.ceil(t0 / width - 1e-9) * width
    edges, cnt = psth(spikes, events, t0, 1.0, width)
    ac = xcorr_coeff(cnt)
    d = np.diff(ac)
    mins = np.where((d[:-1] < 0) & (d[1:] >= 0))[0] + 1
    if not len(mins):
        return np.nan, np.nan, ac
    maxs = np.where((d[:-1] > 0) & (d[1:] <= 0))[0] + 1
    maxs = maxs[maxs > mins[0]]
    if not len(maxs):
        return np.nan, np.nan, ac
    k = maxs[0]
    return 1.0 / (k * width), ac[k], ac


# ---------------------------------------------------------------- optogenetics comparisons

# Stability controls as the paper reports them (Results, Stability Controls, and Spontaneous
# Activity, paragraph 3): mean and SEM of the percent change, and n. The dataset holds no
# stability controls, so the claims' criteria use these reported numbers; SD = SEM * sqrt(n).
STABILITY = {"burst": (4.7, 11.7, 7), "pause": (5.6, 10.0, 5), "oscillation": (5.1, 0.5, 10)}


def stability_sd(kind):
    mean, sem, n = STABILITY[kind]
    return sem * np.sqrt(n)


def pause_in(r, cat, ctrl):
    """The pause of the same kind as the control one (initial for pause-first units, the pause
    after the burst for burst-first units). With no pause over threshold, depth is read over the
    control pause bins and duration and area are 0 (`detected` False); the notebook counts these
    apart, as a change of -100% then reflects the detection threshold, not the size of the pause."""
    if cat == "pause-first":
        p = describe(r, "pause", limit=SEARCH_INITIAL)
    else:
        b = describe(r, "burst", limit=SEARCH_INITIAL)
        start = b["latency"] if b is not None else ctrl["burst_latency"]
        p = describe(r, "pause", start=start)
    if p is None:
        i0, i1 = ctrl["pause"]["bins"]
        seg = r["pause_rate"][i0:i1]
        basal = r["pause_basal"]
        p = {"depth_a": (basal - seg.min()) / basal, "depth_b": (basal - seg).mean() / basal,
             "duration": 0.0, "area_a": 0.0, "area_b": 0.0, "latency": np.nan, "detected": False}
    else:
        p["detected"] = True
    return p


def peak_in(r, ctrl):
    b = describe(r, "burst", limit=SEARCH_INITIAL)
    if b is None:
        i0, i1 = ctrl["burst"]["bins"]
        seg = r["burst_rate"][i0:i1]
        b = {"amp_a": seg.max() - r["burst_basal"], "amp_b": seg.max(), "detected": False}
    else:
        b["detected"] = True
    return b


def control_reference(prof):
    """What the light epoch is compared with: the control pause and initial burst."""
    cat = prof["category"]
    ref = {"category": cat, "pause": None, "burst": None, "burst_latency": None}
    if cat == "pause-first":
        ref["pause"] = prof["initial"]
    elif cat == "burst-first":
        ref["burst"] = prof["initial"]
        ref["burst_latency"] = prof["initial"]["latency"]
        ref["pause"] = prof.get("following")
    return ref


def pct(new, old):
    return 100.0 * (new - old) / old if old else np.nan


def opto_changes(spikes, light_events, pre, ref):
    """Percent changes of the pause (area, depth, duration) and of the initial peak, light
    against control."""
    r = response(spikes, light_events, pre)
    out = {}
    if ref["pause"] is not None:
        p = pause_in(r, ref["category"], ref)
        for k in ("area_a", "area_b", "depth_a", "depth_b", "duration"):
            out[f"pause_{k}"] = pct(p[k], ref["pause"][k])
        out["pause_detected"] = p["detected"]
    if ref["burst"] is not None:
        b = peak_in(r, ref)
        for k in ("amp_a", "amp_b"):
            out[f"peak_{k}"] = pct(b[k], ref["burst"][k])
        out["peak_detected"] = b["detected"]
    return out
