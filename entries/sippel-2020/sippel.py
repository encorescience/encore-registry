"""Loading and measures for Sippel et al. (2020), Sci Rep 10, 16374, on EBRAINS A2KP-FKD (v1).

Every file is streamed from the EBRAINS data proxy into memory with fsspec; nothing is written to
disk. Where a parameter comes from is said next to it:

- "Methods" is the paper's Methods section (paper/10.1038-s41598-020-72362-3.txt), quoted where used.
- "code" is the paper's linked detection code, https://github.com/MedPsych/LongTermMemory_Sleep at
  commit e543705 (SODetection.m, SpindleDetection.m, SmoothFilteredEEGEnvelope.m), or the MI code,
  https://github.com/jusjusjus/phac-python at tag v0.0.1 (phac/pac.py, util.py, hilbert.py,
  metrics.py), ported here line by line.
- "claims" is a reading named in claims/sippel-2020.yaml.
- "standard" marks a choice that cannot change a result (said so where made).
"""
from __future__ import annotations

import asyncio
import io
import os
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote, unquote

import aiohttp
import fsspec
import numpy as np
import pandas as pd
import requests
import scipy.fft as sfft
import scipy.signal as ss
from scipy import stats

KG_ID = "830f33f1-cb6e-45ac-9203-11f23e97c273"  # EBRAINS A2KP-FKD, version v1
DATASET = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
# The storage bucket that the KG record of version v1 names for its files. On 2026-12-16 the
# versioned endpoint above answered 504 for hours while the bucket served the same 630 files (same
# names and sizes, 17.31 GB). The endpoint is tried once at import, and the bucket is used when it
# does not answer; the notebook prints which one was read, and checks the bucket against the file
# list of the v1 KG record (kg_v1_files), whose file addresses are in this bucket.
BUCKET = "https://data-proxy.ebrains.eu/api/v1/buckets/p4791e-ext-d000040_EEG_and_MWM_CyclinD2-KO_vs_WT_pub"


def _pick_base() -> str:
    try:
        r = requests.get(f"{DATASET}?limit=1", timeout=90)
        if r.ok:
            return DATASET
    except requests.RequestException:
        pass
    return BUCKET


# worker processes inherit the choice through the environment
BASE = os.environ.get("SIPPEL_BASE") or _pick_base()
os.environ["SIPPEL_BASE"] = BASE
RECS = ["baseline", "wm-day1", "wm-day2", "wm-day3"]
DAY = {"baseline": "bl", "wm-day1": "d1", "wm-day2": "d2", "wm-day3": "d3"}
FS = 400.0  # Methods: "All EEG and EMG time series were sampled at 400 Hz"; checked against each EDF header
EPOCH_S = 4.0  # Methods: "non-overlapping consecutive epochs of 4 s"

# Scoring labels in the TXT files. "X" marks an artefact-contaminated epoch (Methods, Sleep scoring).
# The intermediate stages ("IS N-R", "IS R-N") are not named in the paper; they are counted as REM,
# which reproduces every REM duration in All_Data.xlsx (shown in the notebook's data check).
STAGE = {"Wake": "W", "Wake X": "W", "Artifact": "W", "Non REM": "N", "Non REM X": "N",
         "REM": "R", "REM X": "R", "IS N-R": "R", "IS R-N": "R"}


# ----------------------------------------------------------------------------------------------
# Reading
# ----------------------------------------------------------------------------------------------
def url(path: str) -> str:
    return f"{BASE}/{quote(path)}"


def list_files() -> pd.DataFrame:
    r = requests.get(f"{BASE}?limit=1000", timeout=60)
    r.raise_for_status()
    obj = r.json()["objects"]
    return pd.DataFrame([(o["name"], o.get("bytes", 0)) for o in obj], columns=["name", "bytes"])


KG_FILES = ("https://search.kg.ebrains.eu/api/groups/public/repositories/"
            "f6ccdaf3-f982-4af9-bdf6-77d4e69bfdba/files")  # the file repository of v1 in its KG record


def kg_v1_files() -> pd.DataFrame:
    """The files the Knowledge Graph lists for version v1: the path of each in the bucket (None for an
    address outside it) and its size as the KG gives it, in KiB or MiB rounded to a whole number."""
    r = requests.get(f"{KG_FILES}?from=0&size=1000", timeout=120)
    r.raise_for_status()
    d = r.json()
    assert d["total"] == len(d["data"])
    rows = []
    for o in d["data"]:
        iri = o["iri"]["value"]
        path = unquote(iri[len(BUCKET) + 1:]) if iri.startswith(BUCKET + "/") else None
        v, unit = o["size"]["value"].split()
        rows.append((path, iri, float(v), {"bytes": 0, "KB": 1, "MB": 2, "GB": 3}[unit]))
    return pd.DataFrame(rows, columns=["name", "iri", "size", "power"])


def read_bytes(path: str, attempts: int = 4) -> bytes:
    """Read a whole file into memory. The data proxy redirects each request to the object store and
    occasionally answers 404 for a file it lists; the read is tried again, and the last error is raised."""
    for i in range(attempts):
        try:
            with fsspec.open(url(path), "rb") as f:
                return f.read()
        except (FileNotFoundError, OSError, aiohttp.ClientError, asyncio.TimeoutError):
            if i == attempts - 1:
                raise
            time.sleep(5 * (i + 1))


def read_many(paths, workers: int = 8) -> dict:
    with ThreadPoolExecutor(workers) as ex:
        return dict(zip(paths, ex.map(read_bytes, paths)))


def animals(files: pd.DataFrame) -> pd.DataFrame:
    """Animal ids and groups from the folder names of Raw_Data_Sleep/<group>/<id>/."""
    parts = files.name[files.name.str.endswith(".edf")].str.split("/")
    out = pd.DataFrame({"group": parts.str[1], "id": parts.str[2]}).drop_duplicates()
    return out.sort_values(["group", "id"]).reset_index(drop=True)


def read_all_data() -> dict:
    """The three sheets of All_Data.xlsx, the authors' table "used for statistical analyses"."""
    x = read_bytes("All_Data.xlsx")
    sh = pd.read_excel(io.BytesIO(x), sheet_name=None)
    sleep = sh["Sleep"].copy()
    sleep.columns = ["id", "group", "day", "tst", "nrem", "rem", "nrem_pct", "rem_pct", "ratio",
                     "arousal", "sp_n", "sp_d", "so_n", "so_d", "mi"]
    mwm = sh["MWM"].copy()
    mwm.columns = ["id", "group", "day", "trial", "route_eff", "strategy", "latency", "velocity",
                   "quadrant"]
    ki = sh["Ki67"].copy()
    ki.columns = ["id", "group", "ki67"]
    return {"sleep": sleep, "mwm": mwm, "ki67": ki, "raw": sh}


# ----------------------------------------------------------------------------------------------
# Sleep scoring
# ----------------------------------------------------------------------------------------------
def scoring_path(group: str, aid: str, rec: str) -> str:
    return f"Raw_Data_Sleep/{group}/{aid}/{aid}_{rec}_epochs.txt"


def parse_scoring(text: str) -> pd.DataFrame:
    """Parse a scoring file. Two layouts occur: "start, duration, annotation" with ISO times, and
    "MM/DD/YYYY HH:MM:SS,annotation". The last field is the label in both."""
    rows = [l.split(",") for l in text.splitlines() if l.strip() and not l.startswith("#")]
    t = pd.to_datetime([r[0].strip() for r in rows], format="mixed")
    lab = [r[-1].strip() for r in rows]
    df = pd.DataFrame({"time": t, "label": lab, "ncols": [len(r) for r in rows]})
    df["stage"] = df.label.map(STAGE)
    df["artefact"] = df.label.str.endswith(" X") | (df.label == "Artifact")
    return df


def macro(sc: pd.DataFrame) -> dict:
    """Minutes of NREM and REM, TST, the ratio, and the arousal index.

    The arousal index follows claims/sippel-2020.yaml (fig4e-baseline-arousal-index): every
    transition from a NREM or REM epoch to a Wake epoch, per minute of TST (Results: "the rate of
    arousals that occur during total sleep time")."""
    st = sc.stage.to_numpy()
    nrem = (st == "N").sum() * EPOCH_S / 60
    rem = (st == "R").sum() * EPOCH_S / 60
    sleep = st != "W"
    arousals = int((sleep[:-1] & ~sleep[1:]).sum())
    tst = nrem + rem
    return {"tst": tst, "nrem": nrem, "rem": rem, "ratio": nrem / rem, "arousals": arousals,
            "arousal": arousals / tst, "n_epochs": len(st)}


def wake_bouts_after_sleep(sc: pd.DataFrame, max_epochs: int) -> int:
    """Number of wake bouts of at most `max_epochs` epochs that follow sleep (a variant only)."""
    st = (sc.stage.to_numpy() == "W")
    ch = np.flatnonzero(st[1:] != st[:-1]) + 1
    s, e = np.r_[0, ch], np.r_[ch, len(st)]
    w = st[s]
    prev_sleep = np.r_[False, ~w[:-1]]
    return int((w & prev_sleep & ((e - s) <= max_epochs)).sum())


def epoch_samples(sc: pd.DataFrame, edf_start: pd.Timestamp, n_samples: int) -> np.ndarray:
    """Sample index of each epoch's start: the difference of the scoring file's wall time and the
    EDF start time. The scoring clock runs without daylight saving time: three of the four baselines
    that span 2016-03-27 list epochs between 02:00 and 03:00, an hour that does not exist in local
    time, and in all four the EEG delta power and EMG power after 02:00 match the stages only on this
    reading (notebook, clock check). The gk-3977 file skips 02:00 to 03:00, so that hour of its EEG is
    unscored."""
    sec = (sc.time - pd.Timestamp(edf_start)).dt.total_seconds()
    return np.round(sec.to_numpy() * FS).astype(np.int64)


def epoch_samples_local(sc: pd.DataFrame, edf_start: pd.Timestamp) -> np.ndarray:
    """A variant for the clock check: the file read as local time with daylight saving, converted to
    UTC, epochs in the skipped hour moved to its end (the conversion used in round 1 of the attempt)."""
    tz = "Europe/Berlin"
    t = sc.time.dt.tz_localize(tz, ambiguous="NaT", nonexistent="shift_forward").dt.tz_convert("UTC")
    t0 = pd.Timestamp(edf_start).tz_localize(tz).tz_convert("UTC")
    return np.round((t - t0).dt.total_seconds().to_numpy() * FS).astype(np.int64)


def af_nrem_mask(sc: pd.DataFrame, edf_start, n_samples: int) -> np.ndarray:
    """Sample mask of artefact-free NREM ("Non REM" without X). Methods: "Epochs containing EEG or
    EMG artefacts were excluded"; code: detection uses only artefact-free NREM samples."""
    idx = epoch_samples(sc, edf_start, n_samples)
    ok = ((sc.label == "Non REM").to_numpy()) & (idx >= 0)
    m = np.zeros(n_samples, bool)
    n_ep = int(EPOCH_S * FS)
    for i in idx[ok]:
        m[i:min(i + n_ep, n_samples)] = True
    return m


# ----------------------------------------------------------------------------------------------
# EDF
# ----------------------------------------------------------------------------------------------
def edf_path(group: str, aid: str, rec: str) -> str:
    return f"Raw_Data_Sleep/{group}/{aid}/{aid}_{rec}.edf"


def parse_edf_header(buf: bytes) -> dict:
    h = buf[:256]
    ns = int(h[252:256])
    h2 = buf[256:256 * (ns + 1)]

    def field(off, width):
        return [h2[off + i * width: off + (i + 1) * width].decode().strip() for i in range(ns)]

    o = 0
    labels = field(o, 16); o += 16 * ns
    o += 80 * ns  # transducer
    dims = field(o, 8); o += 8 * ns
    pmin = np.array(field(o, 8), float); o += 8 * ns
    pmax = np.array(field(o, 8), float); o += 8 * ns
    dmin = np.array(field(o, 8), float); o += 8 * ns
    dmax = np.array(field(o, 8), float); o += 8 * ns
    o += 80 * ns  # prefilter
    nsamp = np.array(field(o, 8), int)
    start = pd.to_datetime(h[168:176].decode() + " " + h[176:184].decode(), format="%d.%m.%y %H.%M.%S")
    return {"patient": h[8:88].decode().strip(), "start": start, "n_records": int(h[236:244]),
            "record_s": float(h[244:252]), "labels": labels, "units": dims, "pmin": pmin,
            "pmax": pmax, "dmin": dmin, "dmax": dmax, "nsamp": nsamp, "header_bytes": int(h[184:192])}


def read_edf(group: str, aid: str, rec: str, channels=("EEG1", "EEG2")):
    """Stream one EDF into memory; return the header and the named channels in microvolts."""
    buf = read_bytes(edf_path(group, aid, rec))
    hd = parse_edf_header(buf)
    per_rec = int(hd["nsamp"].sum())
    data = np.frombuffer(buf, dtype="<i2", offset=hd["header_bytes"],
                         count=hd["n_records"] * per_rec).reshape(hd["n_records"], per_rec)
    off = np.r_[0, np.cumsum(hd["nsamp"])]
    out = {}
    for ch in channels:
        i = [l.split(".")[0] for l in hd["labels"]].index(ch)
        gain = (hd["pmax"][i] - hd["pmin"][i]) / (hd["dmax"][i] - hd["dmin"][i])
        x = data[:, off[i]:off[i + 1]].reshape(-1).astype(np.float32)
        out[ch] = (x - hd["dmin"][i]) * gain + hd["pmin"][i]
    hd["fs"] = hd["nsamp"][0] / hd["record_s"]
    del buf, data
    return hd, out


# ----------------------------------------------------------------------------------------------
# Events
# ----------------------------------------------------------------------------------------------
def _runs(mask: np.ndarray):
    d = np.diff(np.r_[0, mask.astype(np.int8), 0])
    return np.flatnonzero(d == 1), np.flatnonzero(d == -1)  # start, end (exclusive)


def so_candidates(x: np.ndarray, valid: np.ndarray, variant: str = "methods"):
    """Candidate slow oscillations: (negative peak, peak-to-peak) of each segment.

    methods: filtered 0.4 to 4.5 Hz with a fourth-order Butterworth applied forward and backward,
      cut at negative-to-positive zero crossings, 0.4 to 2.0 s, the whole segment inside
      artefact-free NREM (Methods, EEG event detection).
    code: third-order Butterworth low-pass 4.5 Hz then high-pass 0.3 Hz, each forward and backward;
      cut at positive-to-negative crossings that fall in artefact-free NREM (SODetection.m)."""
    if variant == "methods":
        sos = ss.butter(4, [0.4, 4.5], btype="band", fs=FS, output="sos")
        f = ss.sosfiltfilt(sos, x)
        sg = np.signbit(f)
        cross = np.flatnonzero(sg[:-1] & ~sg[1:]) + 1  # negative to positive
    else:
        b, a = ss.butter(3, 4.5, btype="low", fs=FS)
        f = ss.filtfilt(b, a, x)
        b, a = ss.butter(3, 0.3, btype="high", fs=FS)
        f = ss.filtfilt(b, a, f)
        sg = np.signbit(f)
        cross = np.flatnonzero(~sg[:-1] & sg[1:]) + 1  # positive to negative
        cross = cross[valid[cross]]
    s, e = cross[:-1], cross[1:]
    dur = (e - s) / FS
    keep = (dur >= 0.4) & (dur <= 2.0)
    s, e = s[keep], e[keep]
    if variant == "methods":
        cv = np.r_[0, np.cumsum(~valid)]
        inside = (cv[e] - cv[s]) == 0
        s, e = s[inside], e[inside]
    neg = np.minimum.reduceat(f, s)[: len(s)] if len(s) else np.array([])
    pos = np.maximum.reduceat(f, s)[: len(s)] if len(s) else np.array([])
    # reduceat runs to the next start, not to e; recompute exactly where segments do not abut
    if len(s):
        gap = np.r_[s[1:] != e[:-1], True]
        for k in np.flatnonzero(gap):
            seg = f[s[k]:e[k]]
            neg[k], pos[k] = seg.min(), seg.max()
    return neg.astype(np.float32), (pos - neg).astype(np.float32)


def so_select(neg: np.ndarray, p2p: np.ndarray, ref_neg=None, ref_p2p=None, variant="methods"):
    """Number of SOs among candidates (neg, p2p), with thresholds taken from the pool (ref_*).

    methods: top 35% by negative peak amplitude, and of those the top 45% by peak-to-peak
      (Methods). The thresholds are percentiles of the pool, applied to the candidates.
    code: negative peak below the 36.9th percentile and peak-to-peak above the 46.9th percentile of
      all candidates, applied jointly (SODetection.m).
    fixed: negative peak at or below -80 uV and peak-to-peak at or above 120 uV (Methods).
    code_volts: the code's thresholds as its histograms compute them on a signal in volts (below).
    Returns the count and the two thresholds in uV."""
    ref_neg = neg if ref_neg is None else ref_neg
    ref_p2p = p2p if ref_p2p is None else ref_p2p
    if variant == "methods":
        tn = np.percentile(ref_neg, 35)
        tp = np.percentile(ref_p2p[ref_neg <= tn], 55)
        return int(((neg <= tn) & (p2p >= tp)).sum()), tn, tp
    if variant == "fixed":
        # Methods: "The criteria resulted in the detection of SOs with downstate peak amplitudes
        # exceeding - 80 uV and peak-to-peak amplitudes exceeding 120 uV" (claims, fig5ab variant)
        return int(((neg <= -80) & (p2p >= 120)).sum()), -80.0, 120.0
    if variant == "code_volts":
        # SODetection.m as written: the percentiles are read from histograms with edges
        # -1e-4:1e-6:0 (negative peaks) and 0:1e-6:2e-4 (peak-to-peak), in volts, and the
        # threshold is the left edge of the first bin at which the cumulative share reaches the
        # percentile. histcounts ignores values outside the edges, so candidates deeper than
        # -100 uV or larger than 200 uV peak-to-peak do not enter the percentiles, but are kept
        # by the selection. Run here on the signal in volts.
        tn = _hist_threshold(ref_neg * 1e-6, np.arange(-100, 1) * 1e-6, 36.9) * 1e6
        tp = _hist_threshold(ref_p2p * 1e-6, np.arange(0, 201) * 1e-6, 46.9) * 1e6
        return int(((neg < tn) & (p2p > tp)).sum()), tn, tp
    tn = np.percentile(ref_neg, 36.9)
    tp = np.percentile(ref_p2p, 46.9)
    return int(((neg < tn) & (p2p > tp)).sum()), tn, tp


def _hist_threshold(v, edges, perc):
    """SODetection.m: [N, E] = histcounts(v, edges); the first i with sum(N(1:i))/sum(N)*100 >=
    perc gives the threshold E(i). histcounts bins are [E(k), E(k+1)), the last one closed."""
    n, e = np.histogram(v, edges)  # numpy bins match histcounts: half-open, last closed
    cum = np.cumsum(n) / n.sum() * 100
    return float(e[np.flatnonzero(cum >= perc)[0]])


def spindle_envelope(x: np.ndarray, variant: str = "methods") -> np.ndarray:
    """Smoothed Hilbert envelope of the spindle band.

    methods: fourth-order Butterworth 10 to 16 Hz forward and backward, |Hilbert|, moving average of
      200 ms (80 samples) (Methods). code: third-order low-pass 16 Hz then high-pass 10 Hz, moving
      average of 200 samples (SpindleDetection.m, SmoothFilteredEEGEnvelope.m)."""
    if variant == "methods":
        sos = ss.butter(4, [10.0, 16.0], btype="band", fs=FS, output="sos")
        f = ss.sosfiltfilt(sos, x)
        w = int(round(0.2 * FS))
    else:
        b, a = ss.butter(3, 16.0, btype="low", fs=FS)
        f = ss.filtfilt(b, a, x)
        b, a = ss.butter(3, 10.0, btype="high", fs=FS)
        f = ss.filtfilt(b, a, f)
        w = 200
    n = len(f)
    env = np.abs(ss.hilbert(f, N=sfft.next_fast_len(n))[:n])
    c = np.r_[0.0, np.cumsum(env)]
    h = w // 2
    lo = np.clip(np.arange(n) - h, 0, n)
    hi = np.clip(np.arange(n) + h, 0, n)
    return ((c[hi] - c[lo]) / (hi - lo)).astype(np.float32)


def spindle_count(env_nrem: np.ndarray, seg_id: np.ndarray, thr: float) -> int:
    """Spindles: runs of the envelope above `thr` lasting 0.4 to 2.0 s, counted within artefact-free
    NREM (Methods; the code sets samples outside artefact-free NREM to zero, so a run ends there).
    env_nrem holds the envelope at artefact-free NREM samples only, seg_id the stretch of each."""
    above = env_nrem > thr
    brk = np.r_[True, seg_id[1:] != seg_id[:-1]]
    start = above & (brk | np.r_[True, ~above[:-1]])
    end = above & (np.r_[brk[1:], True] | np.r_[~above[1:], True])
    s, e = np.flatnonzero(start), np.flatnonzero(end) + 1
    dur = (e - s) / FS
    return int(((dur >= 0.4) & (dur <= 2.0)).sum())


# ----------------------------------------------------------------------------------------------
# Phase-amplitude coupling: a port of phac-python v0.0.1
# ----------------------------------------------------------------------------------------------
def _phac_filtfilt(x, band):
    b, a = ss.butter(4, 2 * np.array(band) / FS, btype="band")  # phac/util.py _bandpass
    return ss.filtfilt(b, a, x, padtype="constant", method="pad")


def _trapezoid(n, m):
    tr = np.linspace(0, 1, m + 1, endpoint=False)[1:]
    return np.concatenate([tr, np.ones(n - 2 * m), tr[::-1]])


def _phac_hilbert(arr, nsegment=8192, noverlap=1024):
    """phac/hilbert.py: Hilbert transform in overlapping segments joined with trapezoid weights."""
    if arr.size < nsegment:
        return ss.hilbert(arr)
    step = nsegment - noverlap
    nseg = int(np.ceil(arr.size / step))
    ans = np.zeros(arr.size, complex)
    tz = _trapezoid(nsegment, noverlap)
    seg = ss.hilbert(arr[0:nsegment])
    seg[noverlap:] *= tz[noverlap:]
    ans[0:nsegment] += seg
    for i in range(1, nseg):
        m = i * step
        t = ss.hilbert(arr[m:m + nsegment])
        ans[m:m + nsegment] += tz[:t.size] * t
    return ans


def phase_envelope(x):
    """Slow phase (0.4 to 4.5 Hz, angle + pi/2, wrapped) and fast envelope (10 to 20 Hz) of one
    stretch (Methods, Cross-frequency coupling; phac/signal.py)."""
    phi = np.mod(np.angle(_phac_hilbert(_phac_filtfilt(x, (0.4, 4.5)))) + np.pi / 2, 2 * np.pi)
    env = np.abs(_phac_hilbert(_phac_filtfilt(x, (10.0, 20.0))))
    return phi, env


def modulation_index(phi, env, nbins=12):
    """phac/metrics.py: medians of the envelope in 12 equal phase bins, MI = 1 - H(P)/log(12)."""
    edges = np.linspace(0, 2 * np.pi, nbins + 1)
    b = np.clip(np.searchsorted(edges, phi, side="right") - 1, 0, nbins - 1)
    med = np.array([np.median(env[b == k]) if np.any(b == k) else np.nan for k in range(nbins)])
    if np.any(~np.isfinite(med)) or np.any(med <= 0):
        return np.nan
    p = med / med.sum()
    return float(1.0 - (-np.sum(p * np.log(p + 1e-9))) / np.log(nbins))


def stretches(valid: np.ndarray):
    """Consecutive artefact-free NREM samples (Methods: "Each consecutive signal of artefact-free
    NREM EEG was extracted")."""
    return list(zip(*_runs(valid)))


# ----------------------------------------------------------------------------------------------
# One animal: all four recordings, both channels
# ----------------------------------------------------------------------------------------------
def process_animal(group: str, aid: str, scoring_texts: dict) -> dict:
    """Event counts and MI for one animal's four recordings. Returns plain numbers and the SO
    candidate arrays, so that thresholds can be pooled per recording or per animal (claims,
    opening comment, reading b)."""
    out = {"recs": {}}
    env_store = {}
    for rec in RECS:
        hd, eeg = read_edf(group, aid, rec, ("EEG1", "EEG2", "EMG"))
        emg = eeg.pop("EMG")
        n = len(eeg["EEG1"])
        sc = parse_scoring(scoring_texts[rec])
        valid = af_nrem_mask(sc, hd["start"], n)
        r = {"n_samples": n, "af_nrem_min": valid.sum() / FS / 60,
             "nrem_min": (sc.stage == "N").sum() * EPOCH_S / 60, "ch": {}}
        seg_id = np.cumsum(np.r_[True, np.diff(np.flatnonzero(valid)) > 1]).astype(np.int32)
        st = stretches(valid)
        # per-second delta power of EEG1 and EMG power, for the check of the scoring clock
        sos = ss.butter(4, [0.5, 4.0], btype="band", fs=FS, output="sos")
        nsec = n // int(FS)
        d = ss.sosfiltfilt(sos, eeg["EEG1"])[: nsec * int(FS)].reshape(nsec, -1)
        e = emg[: nsec * int(FS)].astype(np.float64).reshape(nsec, -1)
        r["delta_s"] = (d ** 2).mean(1).astype(np.float32)
        r["emg_s"] = e.var(1).astype(np.float32)
        r["epoch_idx"] = epoch_samples(sc, hd["start"], n)
        r["epoch_idx_local"] = epoch_samples_local(sc, hd["start"])
        r["stage"] = sc.stage.to_numpy()
        r["start"], r["patient"] = hd["start"], hd["patient"]
        del d, e, emg
        for ch, x in eeg.items():
            c = {}
            c["so_neg"], c["so_p2p"] = so_candidates(x, valid, "methods")
            c["so_neg_c"], c["so_p2p_c"] = so_candidates(x, valid, "code")
            c["so_code"] = so_select(c["so_neg_c"], c["so_p2p_c"], variant="code")[0]
            env = spindle_envelope(x, "methods")
            ev = env[valid]
            env_store[(rec, ch)] = (ev, seg_id)
            c["env_sum"], c["env_sq"], c["env_n"] = float(ev.sum(dtype=np.float64)), float(
                (ev.astype(np.float64) ** 2).sum()), int(ev.size)
            c["sp_rec"] = spindle_count(ev, seg_id, ev.mean() + 1.5 * ev.std())
            envc = spindle_envelope(x, "code")[valid]
            c["sp_code"] = spindle_count(envc, seg_id, envc.mean() + 1.5 * envc.std())
            del env, envc
            # MI, three ways of combining the stretches (claims, fig5d-baseline-pac-reduced)
            phis, envs, mis, lens = [], [], [], []
            for s0, s1 in st:
                if s1 - s0 < 30:  # shorter than filtfilt's padding; none occur with 4 s epochs
                    continue
                phi, en = phase_envelope(x[s0:s1].astype(np.float64))
                phis.append(phi.astype(np.float32)); envs.append(en.astype(np.float32))
                mis.append(modulation_index(phi, en)); lens.append(s1 - s0)
            mis, lens = np.array(mis), np.array(lens)
            ok = np.isfinite(mis)
            c["mi_pooled"] = modulation_index(np.concatenate(phis), np.concatenate(envs))
            c["mi_weighted"] = float(np.sum(mis[ok] * lens[ok]) / lens[ok].sum())
            c["mi_mean"] = float(mis[ok].mean())
            c["mi_n_stretch"], c["mi_n_nan"] = int(len(mis)), int((~ok).sum())
            r["ch"][ch] = c
            del phis, envs
        out["recs"][rec] = r
        del eeg
    # spindles with the threshold pooled over the animal's four recordings
    for ch in ("EEG1", "EEG2"):
        s = sum(out["recs"][r]["ch"][ch]["env_sum"] for r in RECS)
        q = sum(out["recs"][r]["ch"][ch]["env_sq"] for r in RECS)
        m = sum(out["recs"][r]["ch"][ch]["env_n"] for r in RECS)
        mu = s / m
        sd = np.sqrt(q / m - mu ** 2)
        for rec in RECS:
            ev, seg_id = env_store[(rec, ch)]
            out["recs"][rec]["ch"][ch]["sp_animal"] = spindle_count(ev, seg_id, mu + 1.5 * sd)
    return out


def fingerprint(group: str, aid: str, rec: str, seconds: int = 600) -> np.ndarray:
    """The first `seconds` of EEG1 of a recording, for the check of duplicate recordings."""
    nbytes = 256 * 5 + int(seconds / 10) * 24800
    for i in range(4):
        try:
            with fsspec.open(url(edf_path(group, aid, rec)), "rb") as f:
                buf = f.read(nbytes)
            break
        except (FileNotFoundError, OSError, aiohttp.ClientError, asyncio.TimeoutError):
            if i == 3:
                raise
            time.sleep(5 * (i + 1))
    data = np.frombuffer(buf, dtype="<i2", offset=256 * 5).reshape(-1, 12400)
    return data[:, :4000].reshape(-1).astype(np.float32)


# ----------------------------------------------------------------------------------------------
# Water maze
# ----------------------------------------------------------------------------------------------
def mwm_path(group: str, aid: str, day: int, trial: int) -> str:
    return f"Raw_MWM_Data/{group}/{aid.upper()}/Day_{day}/Trial_{trial}.xlsx"


def parse_track(buf: bytes):
    """EthoVision export: a header block of 'name, value' lines, then the track table, whose header
    row starts with "Trial time" (36 or 40 lines down; the longer exports add a row of units)."""
    raw = pd.read_excel(io.BytesIO(buf), header=None)
    hrow = int(np.flatnonzero(raw.iloc[:, 0].astype(str).to_numpy() == "Trial time")[0])
    meta = dict(zip(raw.iloc[:hrow, 0].astype(str), raw.iloc[:hrow, 1]))
    cols = raw.iloc[hrow].astype(str).tolist()
    tr = raw.iloc[hrow + 1:].copy()
    tr.columns = cols
    tr = tr.replace("-", np.nan).apply(pd.to_numeric, errors="coerce")
    return meta, tr


def track_measures(tr: pd.DataFrame, platform: tuple, target: str) -> dict:
    """Per-trial measures from the track.

    Route efficiency: straight line from the drop position to the platform over the length of the
    path swum, times 100 (Methods, Morris water maze task). The drop position is the first tracked
    point; the path is the tracked points in order. `route_eff_from` gives the variants with a
    nominal drop position.
    Latency: the recording time of the last tracked point (the trial ends at the platform or at
    120 s; Methods). Speed: path length over the tracked duration (claims, suppfig1c, a standard
    choice). Time in target quadrant: share of tracked samples in EthoVision's zone "In zone 2(<target>)"
    (reading a), or within 45 degrees of the platform's bearing from the pool centre (reading b)."""
    ok = tr["X center"].notna() & tr["Y center"].notna()
    t = tr.loc[ok]
    x, y = t["X center"].to_numpy(float), t["Y center"].to_numpy(float)
    path = float(np.sum(np.hypot(np.diff(x), np.diff(y))))
    direct = float(np.hypot(platform[0] - x[0], platform[1] - y[0]))
    rt = t["Recording time"].to_numpy(float)
    dur = rt[-1] - rt[0]
    zc = [c for c in t.columns if c.startswith(f"In zone 2({target}")]
    quad_a = float(t[zc[0]].mean() * 100) if zc else np.nan
    ang = np.arctan2(y, x) - np.arctan2(platform[1], platform[0])
    ang = np.mod(ang + np.pi, 2 * np.pi) - np.pi
    quad_b = float(np.mean(np.abs(ang) <= np.pi / 4) * 100)
    return {"route_eff": direct / path * 100, "path_cm": path, "direct_cm": direct,
            "latency": float(rt[-1]), "dur": float(dur), "speed": path / dur if dur > 0 else np.nan,
            "quad_a": quad_a, "quad_b": quad_b, "x0": x[0], "y0": y[0], "x_end": x[-1],
            "y_end": y[-1], "t_first": float(rt[0]), "n_pts": int(ok.sum()), "n_rows": len(tr)}


def route_eff_from(tr: pd.DataFrame, platform: tuple, drop: tuple) -> float:
    """Route efficiency with the direct path measured from a given drop position (a variant;
    the path swum is still the tracked path)."""
    ok = tr["X center"].notna() & tr["Y center"].notna()
    x, y = tr.loc[ok, "X center"].to_numpy(float), tr.loc[ok, "Y center"].to_numpy(float)
    path = float(np.sum(np.hypot(np.diff(x), np.diff(y))))
    return float(np.hypot(platform[0] - drop[0], platform[1] - drop[1])) / path * 100


STRATEGY_NAMES = {0: "unclassified", 1: "thigmotaxis", 2: "random search", 3: "scanning", 4: "chaining",
                  5: "directed search", 6: "focal search", 7: "direct swimming", 8: "perseverance"}
STRATEGY_POINTS = {5: 1, 6: 2, 7: 3}  # Methods: directed search 1, focal search 2, direct swimming 3, others 0


def strategy_class(buf: bytes, platform: tuple) -> int:
    """Search strategy class of one trial, a port of the deposited Matlab_Strategy_Analyzer.m with the
    platform set to N, the line the script carries commented out ("% Platform Position N"). The port
    keeps the script's arithmetic as written, including its quirks: the track is read from cells
    C43:D4000 (xlsread trims rows with no number at the start and end); missing samples become 0 and
    then the pool centre (0.5, 0.5) after normalisation, while the last as many rows are dropped;
    zone shares are taken over all rows read; the distances to the centre and to the goal add |dx|
    and dy^2; the heading angle mixes the [-1, 1] and [0, 1] coordinates. Its classes: 7 direct
    swimming, 6 focal search, 5 directed search, 4 chaining, 3 scanning, 1 thigmotaxis, 2 random
    search, 0 none (8, perseverance at an old goal, cannot occur, as the old goal is set to 1000)."""
    raw = pd.read_excel(io.BytesIO(buf), header=None, usecols="C:D", skiprows=42, nrows=3958)
    v = raw.apply(pd.to_numeric, errors="coerce").to_numpy(float)
    has = np.flatnonzero(~np.isnan(v).all(1))
    v = v[has[0]:has[-1] + 1]
    n_rows = len(v)
    v = np.nan_to_num(v, nan=0.0)
    x, y = v[:, 0], v[:, 1]
    n = int((x != 0).sum())  # rows_real
    x2, y2 = (x[:n] + 100) / 200, (y[:n] + 100) / 200
    xb, yb = x[:n] / 100, y[:n] / 100
    gx, gy = (platform[0] + 100) / 200, (platform[1] + 100) / 200
    d = np.hypot(xb, yb)
    wall = (d > 0.75).sum() / n_rows
    annulus = ((d < 0.7) & (d > 0.3)).sum() / n_rows
    pogx, pogy = x2.mean(), y2.mean()
    cov = (x2.max() - x2.min()) * (y2.max() - y2.min())  # pi * xdist * ydist over pi * 1 * 1
    dt_pog = np.mean(np.hypot(x2 - pogx, y2 - pogy))
    dt_center = np.mean(np.abs(xb) + yb ** 2)
    dt_goal = np.mean(np.abs(x2 - gx) + (y2 - gy) ** 2)
    with np.errstate(divide="ignore", invalid="ignore"):
        ang = np.degrees(np.arctan((gy - y2[0]) / (gx - x2[0]))) - np.degrees(np.arctan(np.diff(y2) / np.diff(x2)))
        outliers_rel = 1 - (np.abs(ang) > 22.5).sum() / n
        m1 = np.diff(xb) / np.diff(yb)
        m2 = (gx - xb[:-1]) / (gy - yb[:-1])
        alpha = np.r_[np.degrees(np.arctan((m2 - m1) / (1 + m1 * m2))), 0.0]
    mean_alpha = np.nanmean(np.abs(alpha))
    eff = (np.abs(alpha) < 15).sum() / n * 100
    if mean_alpha < 20 and eff > 80:
        return 7
    if dt_pog < 0.2 and dt_goal < 0.25:
        return 6
    if outliers_rel < 0.25 and dt_goal < 0.3:
        return 5
    if annulus > 0.45 and dt_center > 0.5:
        return 4
    if cov < 0.75 and wall < 0.75 and dt_center < 0.75:
        return 3
    if wall > 0.6 and dt_center > 0.58:
        return 1
    if cov > 0.6 and wall < 0.6:
        return 2
    return 0


# ----------------------------------------------------------------------------------------------
# Statistics
# ----------------------------------------------------------------------------------------------
def ttest_ind(a, b):
    r = stats.ttest_ind(a, b)
    return float(r.statistic), float(r.pvalue)


def ttest_rel(a, b):
    r = stats.ttest_rel(a, b)
    return float(r.statistic), float(r.pvalue)


def rm_anova(wide: np.ndarray) -> dict:
    """One-way repeated-measures ANOVA over the columns of `wide` (subjects x conditions), with
    Mauchly's test and the Greenhouse-Geisser correction where sphericity is rejected (Methods,
    Statistical analysis)."""
    import pingouin as pg
    n, k = wide.shape
    df = pd.DataFrame({"s": np.repeat(np.arange(n), k), "c": np.tile(np.arange(k), n),
                       "v": wide.reshape(-1)})
    a = pg.rm_anova(df, dv="v", within="c", subject="s", correction=True)
    a.columns = [c.replace("-", "_") for c in a.columns]  # pingouin 0.7 uses p_unc, older p-unc
    sph = pg.sphericity(df, dv="v", within="c", subject="s")
    p_unc = float(a["p_unc"].iloc[0])
    p_gg = float(a["p_GG_corr"].iloc[0]) if "p_GG_corr" in a else p_unc
    rejected = bool(sph.pval < 0.05)
    return {"F": float(a["F"].iloc[0]), "p_unc": p_unc, "p_gg": p_gg,
            "mauchly_p": float(sph.pval), "p": p_gg if rejected else p_unc}
