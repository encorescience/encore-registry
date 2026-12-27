"""Loading and measures for SPARC:391 version 1 (pelvic nerve recordings of Payne et al. 2023).

Every file is read from the public bucket by HTTP range, pinned by the S3 object version in the
version's manifest. Nothing is written to disk.

Where each parameter comes from
- Current of a stimulus level: 17.5 * 100 ** (level / 255) uA, from the Igor procedures deposited with
  sub-12-027 (Timon_Stimulator.ipf and NIC_Stimulator.ipf). Levels 110 and 150 give 128 and 263 uA, the two
  thresholds the paper prints for Figure 3(a).
- Pressure scale: 2.5 mV per mmHg, 40 Hz low pass, 100 Hz sampling (SPARC.ipf, LoadPressureData).
- Spine and Bladder channels: Rec 1 is the pair closest to the spine and Rec 2 the pair closest to the
  bladder (Results, "Classification of physiologically evoked activity", and Figure 3 legend).
- Lag: C(L) = sum over t of Rec1(t) * Rec2(t + L). Activity that travels from bladder to spine reaches
  Rec 2 first and peaks at L < 0, so negative lag is afferent, as in the Methods.
- Band: 110 to 3000 Hz (Methods, Recording and cross-correlation analysis). The stored signals hold
  energy outside it, so it is applied here (Butterworth, order 3, zero phase; the order is a standard
  choice). The variant "code" is the band of SPARC.ipf (function Magic): 50 Hz notch, 50 to 5000 Hz.
- Heatmap: 50 ms segments every 25 ms (Methods). The mean of each segment is removed.
- Scale (Open A of the claims file): "coef" divides by the root of the product of the energies of the two
  segments; "raw" does not. The deposited code does not normalise.
- Segment of a void (Open B): "void" is the mean heatmap from 10 s before OP to 10 s after CP, the segment
  that SPARC.ipf (function AnalyseVoid, buffer=10) takes for one void; "30s" is the mean heatmap over 30 s
  centred on the middle of OP to CP (Methods, "typically 30 s").
"""
import io
import json
import os
import re
import zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import fsspec
import h5py
import numpy as np
import openpyxl
import pandas as pd
from scipy import fft as sfft
from scipy.signal import butter, find_peaks, iirnotch, sosfilt, sosfiltfilt, tf2sos
from scipy.stats import pearsonr

DATASET_ID = "391"
DATASET_VERSION = "1"
DATASET = "sparc:391/1"
BASE = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/391/"
MANIFEST_VERSION = "ijpYjijCicY3LWdpWmYyvRYiXHI6LS8O"

FS = 30000
SEG, STEP = 1500, 750                      # 50 ms segments every 25 ms (Methods)
NFFT = 3072
MAXLAG = 900                               # 30 ms on each side
LAG = np.arange(-MAXLAG, MAXLAG + 1) * 1000 / FS      # ms
DISTANCE = 3.25                            # mm between the electrode pairs (Methods)
MV = 5000 / 32767                          # mV per count (range given in the file headers)

# Lags whose heatmap value is kept over time (ms), for the claims of Figures 4 and 6.
TRACK = np.array([-26.0, -4.0, -3.7, -3.5667, -3.4, -1.5, -1.1, -1.0, -0.9, -0.4, -0.3333, -0.3, -0.2667, -0.2, 0.0, 0.3, 0.3333, 0.4, 1.0,
                  1.4, 1.5, 1.6, 3.5667, 26.0])
TRACK_I = np.round(TRACK * FS / 1000).astype(int) + MAXLAG

SOS_PAPER = butter(3, [110, 3000], "band", fs=FS, output="sos")
SOS_CODE = np.vstack([tf2sos(*iirnotch(50, 50, FS)), butter(3, [50, 5000], "band", fs=FS, output="sos")])

_fs = None
_files = None


def http():
    global _fs
    if _fs is None:
        _fs = fsspec.filesystem("https", block_size=2 ** 20)
    return _fs


def files():
    """path -> manifest record, for the pinned version."""
    global _files
    if _files is None:
        raw = http().cat_file(f"{BASE}manifest.json?versionId={MANIFEST_VERSION}")
        _files = {f["path"]: f for f in json.loads(raw)["files"]}
    return _files


def read(path, start=None, end=None):
    url = f"{BASE}{path.replace(' ', '%20')}?versionId={files()[path]['s3VersionId']}"
    for attempt in range(4):
        try:
            return http().cat_file(url, start=start, end=end)
        except Exception:
            if attempt == 3:
                raise


def sheet(path):
    rows = list(openpyxl.load_workbook(io.BytesIO(read(path)), data_only=False).active.iter_rows(values_only=True))
    return pd.DataFrame(rows[1:], columns=[str(c).strip() for c in rows[0]])


def documents():
    """Text of the dataset's documents (path -> text): readme, protocols, spreadsheets, and the archive's file lists. The Igor
    procedures and the binary settings files (.ccf) are not among them."""
    out = {}
    for path in files():
        if path.endswith((".docx", ".xlsx")):
            with zipfile.ZipFile(io.BytesIO(read(path))) as z:
                out[path] = " ".join(re.sub("<[^>]+>", " ", z.read(n).decode("utf-8", "ignore")) for n in z.namelist() if n.endswith(".xml"))
        elif path.endswith((".md", ".csv")):
            out[path] = read(path).decode("utf-8", "ignore")
    return out


def subjects():
    return sheet("files/subjects.xlsx").dropna(how="all").dropna(subset=["subject id"])


def recordings():
    """One row per cystometry recording, with the labels of files/primary/manifest.xlsx."""
    m = sheet("files/primary/manifest.xlsx")
    m = m[m.filename.astype(str).str.endswith(".ns2")].copy()
    m["rat"] = m.filename.str.extract(r"sub-12-(\d+)")[0]
    m["run"] = m.filename.str.extract(r"(\d+)\.ns2$")[0].astype(int)
    out = m.rename(columns={"flow_rate (mL/hr)": "flow", "pharmacological_intervention": "pharm",
                            "nerve_intervention_location": "location", "nerve_ intervention": "nerve"})
    return out[["rat", "run", "flow", "pharm", "location", "nerve", "Comment"]].reset_index(drop=True)


def path_of(rat, run, ext):
    hits = [p for p in files() if p.startswith(f"files/primary/sub-12-{rat}/") and p.endswith(f"{run:03d}.{ext}")]
    return hits[0] if hits else None


# ---------------------------------------------------------------- the per-rat HDF5 files

def h5_all():
    """rat -> open h5py file, held in memory (0.5 GB in all)."""
    paths = [p for p in sorted(files()) if p.endswith(".h5")]
    with ThreadPoolExecutor(6) as ex:
        data = list(ex.map(read, paths))
    return {p[-6:-3]: h5py.File(io.BytesIO(d), "r") for p, d in zip(paths, data)}


def marks_raw(h5):
    """The void table of one rat, as stored: times (s) of OP, CP and TP, and three text labels."""
    for day in h5["cystometry"]:
        g = h5["cystometry"][day]
        if "all_voidInfo_num" in g:
            num, txt = g["all_voidInfo_num"][()], g["all_voidInfo_text"][()]
            d = pd.DataFrame(num, columns=["run", "void", "flow", "op", "cp", "tp"]).astype({"run": int, "void": int})
            d[["pharm", "location", "nerve"]] = [[x.decode() for x in r] for r in txt]
            return d
    return None


CONTROL = "control"


def condition(*labels):
    """Condition of a recording or void from its labels, whichever column they are in: in the primary
    manifest most nerve labels sit one column to the right of their heading, and in two void tables they
    are in the wrong column too."""
    words = {str(x) for x in labels}
    where = "accessory" if "accessory nerve" in words else "proximal" if "proximal pelvic nerve" in words else ""
    for what in ("capsaicin", "PGE2"):
        if what in words:
            return what
    if "saline wash" in words:
        return "wash"
    for what in ("cut", "crush", "TTX", "lidocaine", "saline control"):
        if what in words:
            return f"{where} {what}"
    return CONTROL


def marks(h5s):
    """All marked voids. Location and intervention come from the primary manifest; the void table decides
    only whether a void in a capsaicin file came before the switch from saline (rats 013 and 225)."""
    rec = recordings()
    rec["cond"] = [condition(r.pharm, r.location, r.nerve, r.Comment) for r in rec.itertuples()]
    lab = rec.set_index(["rat", "run"]).cond
    out = []
    for rat, f in h5s.items():
        d = marks_raw(f)
        if d is None:
            continue
        d.insert(0, "rat", rat)
        d["cond_table"] = [condition(*x) for x in d[["pharm", "location", "nerve"]].values]
        d["cond"] = [t if (t == CONTROL and lab[rat, r] == "capsaicin") else lab[rat, r]
                     for r, t in zip(d.run, d.cond_table)]
        out.append(d)
    return pd.concat(out, ignore_index=True)


# ---------------------------------------------------------------- Blackrock files

def header(path):
    b = read(path, 0, 4096)
    n = int.from_bytes(b[10:14], "little")
    period = int.from_bytes(b[286:290], "little")
    nc = int.from_bytes(b[310:314], "little")
    labels, ranges, units = [], [], []
    for i in range(nc):
        c = b[314 + 66 * i:380 + 66 * i]
        labels.append(c[4:20].split(b"\0")[0].decode())
        ranges.append(tuple(np.frombuffer(c[22:30], "<i2").tolist()))
        units.append(c[30:46].split(b"\0")[0].decode())
    npt = int.from_bytes(b[n + 5:n + 9], "little")
    return {"offset": n + 9, "fs": 30000 / period, "n": npt, "labels": labels, "ranges": ranges, "units": units,
            "complete": n + 9 + 2 * nc * npt == files()[path]["size"]}


def samples(path, h, t0, t1):
    i, j = max(0, int(round(t0 * h["fs"]))), min(h["n"], int(round(t1 * h["fs"])))
    k = 2 * len(h["labels"])
    x = np.frombuffer(read(path, h["offset"] + k * i, h["offset"] + k * j), "<i2").reshape(-1, len(h["labels"]))
    return i / h["fs"], x


SIDE = {"013": "L", "016": "R", "020": "R", "026": "R", "027": "R", "028": "R"}     # subjects.xlsx, implantation_side


def pair(rat, labels):
    """Column of Rec 1 (Spine) and Rec 2 (Bladder)."""
    s = f" {SIDE[rat]}" if rat in SIDE else ""
    return [labels.index("Spine" + s), labels.index("Bladder" + s)]


SOS_P = butter(4, 40, "low", fs=1000, output="sos")


def pressure(rat, run):
    """Bladder pressure in mmHg at 100 Hz."""
    p = path_of(rat, run, "ns2")
    h = header(p)
    _, x = samples(p, h, 0, h["n"] / h["fs"])
    y = x[:, h["labels"].index("Pressure")] * MV / 2.5
    return sosfiltfilt(SOS_P, y)[::10]


def heat(a, b):
    """Cross correlation of Rec 1 (a) with Rec 2 (b) in 50 ms segments: raw values and coefficients."""
    n = (len(a) - SEG) // STEP + 1
    at = np.arange(n) * STEP
    A = np.lib.stride_tricks.sliding_window_view(a, SEG)[at]
    B = np.lib.stride_tricks.sliding_window_view(b, SEG)[at]
    A = A - A.mean(1, keepdims=True)
    B = B - B.mean(1, keepdims=True)
    c = sfft.irfft(np.conj(sfft.rfft(A, NFFT, axis=1)) * sfft.rfft(B, NFFT, axis=1), NFFT, axis=1)
    c = np.concatenate([c[:, -MAXLAG:], c[:, :MAXLAG + 1]], 1)
    norm = np.sqrt((A ** 2).sum(1) * (B ** 2).sum(1))
    return c / SEG, c / np.maximum(norm, 1e-12)[:, None]


def filtered(x, band):
    x = x.astype("f8") * MV
    x = x - x.mean(0)
    return (sosfiltfilt(SOS_PAPER, x, axis=0) if band == "paper" else sosfilt(SOS_CODE, x, axis=0)).astype("f4")


def _file_job(job):
    """All voids of one recording. Returns one dict per void."""
    rat, run, voids, track = job
    path = path_of(rat, run, "ns5")
    h = header(path)
    cols = pair(rat, h["labels"])
    T = h["n"] / h["fs"]
    out = []
    for void, op, cp in voids:
        mid = (op + cp) / 2
        spans = {"void": (max(0, op - 10), min(T, cp + 10)), "30s": (max(0, mid - 15), min(T, mid + 15))}
        lo = min(s[0] for s in spans.values())
        hi = max(s[1] for s in spans.values())
        full = (max(0, op - 125), min(T, cp + 45)) if track else (lo, hi)
        lo, hi = min(lo, full[0]), max(hi, full[1])
        t0, x = samples(path, h, lo - 0.5, hi + 0.5)
        res = {"rat": rat, "run": run, "void": void, "avg": {}}
        for band in ("paper", "code"):
            y = filtered(x[:, cols], band)
            if band == "paper" and track:
                i, j = int(round((full[0] - t0) * FS)), int(round((full[1] - t0) * FS))
                raws, coefs = [], []
                for k in range(i, j - SEG, 400 * STEP):
                    r, c = heat(y[k:min(j, k + 400 * STEP + SEG - STEP), 0], y[k:min(j, k + 400 * STEP + SEG - STEP), 1])
                    raws.append(r[:, TRACK_I])
                    coefs.append(c[:, TRACK_I])
                res["raw"], res["coef"] = np.concatenate(raws), np.concatenate(coefs)
                res["t"] = full[0] + (np.arange(len(res["raw"])) * STEP + SEG / 2) / FS
            for name, (a, b) in spans.items():
                i, j = int(round((a - t0) * FS)), int(round((b - t0) * FS))
                r, c = heat(y[i:j, 0], y[i:j, 1])
                res["avg"][band, "raw", name] = r.mean(0)
                res["avg"][band, "coef", name] = c.mean(0)
        out.append(res)
    return out


def load_voids(voids, tracked):
    """Cross correlations of every void in the table; `tracked` is a boolean column for the time courses."""
    jobs = []
    for (rat, run), d in voids.groupby(["rat", "run"]):
        rows = list(d[["void", "op", "cp"]].itertuples(index=False, name=None))
        jobs += [(rat, run, rows[i:i + 6], bool(tracked[d.index].any())) for i in range(0, len(rows), 6)]
    with ProcessPoolExecutor(os.cpu_count() or 2, initializer=_one_thread) as ex:
        got = [r for part in ex.map(_file_job, jobs) for r in part]
    return {(r["rat"], r["run"], r["void"]): r for r in got}


def _one_thread():
    """Fresh HTTP client in each worker process."""
    global _fs
    fsspec.asyn.reset_lock()
    fsspec.asyn.iothread[0] = None
    fsspec.asyn.loop[0] = None
    _fs = fsspec.filesystem("https", block_size=2 ** 20, skip_instance_cache=True)


# ---------------------------------------------------------------- void marks where the file has none

SOS_1HZ = butter(2, 1, "low", fs=100, output="sos")


def detect_voids(rat, run, k=5, gap=1.5):
    """OP and CP from the burst of nerve and sphincter activity around each pressure peak.

    The deposited Jeri_Analysis.ipf also marks OP and CP from the burst in the neural signal. The numbers
    here (peaks of 8 mmHg, burst above the median plus 5 robust SD of the 0.1 s RMS) are this attempt's; the
    notebook checks them against the marks of the rats that have them.
    """
    p = pressure(rat, run)
    peaks, _ = find_peaks(sosfiltfilt(SOS_1HZ, p), prominence=8, distance=1000)
    path = path_of(rat, run, "ns5")
    h = header(path)
    out = []
    for q in peaks / 100:
        t0, x = samples(path, h, q - 20, q + 25)
        y = filtered(x[:, pair(rat, h["labels"])], "paper")[:, 1]
        r = y[:len(y) // 3000 * 3000].reshape(-1, 3000).std(1)
        m = np.median(r)
        on = np.flatnonzero(r > m + k * 1.4826 * np.median(np.abs(r - m)))
        if len(on) == 0:
            continue
        runs = np.split(on, np.flatnonzero(np.diff(on) > gap * 10) + 1)
        w = max(runs, key=lambda i: (r[i] - m).sum())
        if w[-1] - w[0] >= 15:
            o, c = t0 + w[0] / 10, t0 + (w[-1] + 1) / 10
            if not any(abs(o - v[0]) < 10 for v in out):
                out.append((o, c))
    return out


def baseline_time(p, cp):
    """BP: the first time after CP at which pressure (1 Hz low pass) has made 95% of its fall to the minimum
    of the next 40 s. The paper gives no rule; the minimum itself lies on a flat floor and its time is noise."""
    i = int(cp * 100)
    y = sosfiltfilt(SOS_1HZ, p)[i:i + 4000]
    low = y.min()
    return cp + np.flatnonzero(y <= low + 0.05 * (y[0] - low))[0] / 100


# ---------------------------------------------------------------- peaks of an average cross correlation

def local(c, sign):
    """Indices of local maxima (sign "max") or of extrema of either sign ("either": maxima above zero and
    minima below zero)."""
    d = np.diff(c)
    up = np.flatnonzero((d[:-1] > 0) & (d[1:] <= 0)) + 1
    if sign == "max":
        return up
    dn = np.flatnonzero((d[:-1] < 0) & (d[1:] >= 0)) + 1
    return np.sort(np.concatenate([up[c[up] > 0], dn[c[dn] < 0]]))


def largest(c, lo, hi, sign):
    """The largest peak with lag in [lo, hi] ms: (lag, value), or None. One sample of margin."""
    eps = 1000 / FS + 1e-6
    k = [i for i in local(c, sign) if lo - eps <= LAG[i] <= hi + eps]
    if not k:
        return None
    i = max(k, key=lambda j: c[j] if sign == "max" else abs(c[j]))
    return LAG[i], c[i]


FAR = np.abs(LAG) > 21.7                   # slower than any fiber: 3.25 mm at 0.15 m/s (claims file)


def has_peak(c, lag, value, rule, sign):
    """Whether a response is present at `lag`. Rule "a": a local peak within 10% of the lag (at least one
    sample), of the sign of the control peak. Rule "b": that peak is also larger than the largest value
    beyond 21.7 ms."""
    tol = max(0.1 * abs(lag), 1000 / FS) + 1e-6
    s = 1 if value > 0 else -1
    k = [i for i in local(c, sign) if abs(LAG[i] - lag) <= tol and np.sign(c[i]) == s]
    if not k:
        return False
    return rule == "a" or max(abs(c[i]) for i in k) > np.abs(c[FAR]).max()


# ---------------------------------------------------------------- electrically evoked potentials

EP_DT = 0.005                              # ms per sample (wave scaling in the files)
SOS_EP = butter(2, 5000, "low", fs=200000, output="sos")
CONFIG = {"S12R34": ("E1R2", "E2R1"), "S34R12": ("E3R4", "E4R3")}


def current(level):
    return 17.5 * 100 ** (np.asarray(level) / 255)


def ep_traces(h5):
    """{electrodes: {level: mean trace in uV}} over the sets of 50 responses of one rat, first 20 ms."""
    out = {}
    for day in h5["EPs"]:
        for name in h5["EPs"][day]:
            g = h5["EPs"][day][name]
            if name.strip() not in ("E1R2", "E2R1", "E3R4", "E4R3"):
                continue
            for s in g:
                if not hasattr(g[s], "keys"):
                    continue
                for w in g[s]:
                    m = re.match(r"w_E\dR\d (\d+)CL$", w)
                    if m and g[s][w].shape[0] >= 4000:
                        out.setdefault(name.strip(), {}).setdefault(int(m[1]), []).append(g[s][w][:4000] * 1e6)
    return {e: {lv: np.mean(v, 0) for lv, v in d.items()} for e, d in out.items()}


def ep_config(traces, config, polarity):
    """Traces of one configuration. "one" is the first polarity as recorded; "both" averages the two
    polarities, which cancels the stimulus artifact, where the rat has both."""
    first, second = (traces.get(e, {}) for e in CONFIG[config])
    if polarity == "both" and len(second) > 5:
        return {lv: (first[lv] + second[lv]) / 2 for lv in first if lv in second}
    return first


def ep_peaks(trace, lo=0.7, hi=8.0, blank=0.6, least=0.05):
    """Positive peaks (latency ms, prominence uV) of at least 0.05 uV (Methods). The first 0.6 ms holds the
    stimulus artifact (Blank of EP_Analysis.ipf)."""
    i0 = int(round(blank / EP_DT))
    y = sosfiltfilt(SOS_EP, trace[i0:] - trace[i0])
    a, b = int(round((lo - blank) / EP_DT)), int(round((hi - blank) / EP_DT))
    p, q = find_peaks(y[a:b], prominence=least)
    return [(lo + i * EP_DT, float(v)) for i, v in zip(p, q["prominences"])]


# ---------------------------------------------------------------- control against intervention, under a reading

AXES = {"band": ["paper", "code"], "scale": ["raw", "coef"], "segment": ["void", "30s"], "sign": ["max", "either"],
        "value": ["fixed", "local"], "voids": ["last5", "last3", "all"], "lag": ["paper"]}
ADOPTED = {"band": "paper", "scale": "raw", "segment": "void", "sign": "max", "value": "fixed", "voids": "last5",
           "lag": "paper"}


def readings(**fixed):
    """Every combination of the readings, the adopted one first. `fixed` holds some axes at one value.

    lag="reversed" gives the same readings with the lags mirrored. That is a variant taken from the order of
    arguments in the deposited Igor code. The paper states the sign of the lag throughout, so it is not one of
    its readings and is tallied apart."""
    from itertools import product
    axes = {k: ([fixed[k]] if k in fixed else v) for k, v in AXES.items()}
    out = [dict(zip(axes, x)) for x in product(*axes.values())]
    first = {k: fixed.get(k, v) for k, v in ADOPTED.items()}
    return [first] + [r for r in out if r != first]


def pick(d, which):
    """The voids of one condition in time order: the last five, the last three, or all."""
    d = d.sort_values(["run", "op"])
    return d if which == "all" else d.tail({"last5": 5, "last3": 3}[which])


def averages(corr, d, r):
    """One average cross correlation per void. Lag "reversed" mirrors the lags: the Igor code deposited with the data
    says negative lags are afferent, but its order of arguments puts afferent activity at positive lags."""
    X = np.array([corr[x]["avg"][r["band"], r["scale"], r["segment"]]
                  for x in d[["rat", "run", "void"]].itertuples(index=False, name=None)])
    return X[:, ::-1] if r.get("lag") == "reversed" else X


def compare(corr, control, other, lo, hi, r):
    """Peak correlation of two sets of voids inside the lag range [lo, hi] ms.

    The lag is that of the largest peak of the mean control correlation in the range; with no peak there,
    the lag of its largest value is used and `peak` is False. For sign "either" values are multiplied by
    the sign of the control peak, so a larger value is a stronger correlation. A void has a response when
    its own correlation has a peak within 10% of that lag (rule a) that also exceeds the values beyond
    21.7 ms (rule b).

    `change` is the criterion's formula, 100 * (intervention - control) / control, so its sign has no meaning when the
    control mean is below zero; `diff` (intervention minus control) gives the direction in every case."""
    C, V = averages(corr, pick(control, r["voids"]), r), averages(corr, pick(other, r["voids"]), r)
    mean = C.mean(0)
    p = largest(mean, lo, hi, r["sign"])
    if p is None:
        eps = 1000 / FS + 1e-6
        k = np.flatnonzero((LAG >= lo - eps) & (LAG <= hi + eps))
        i = k[np.argmax(mean[k] if r["sign"] == "max" else np.abs(mean[k]))]
        lag, value = LAG[i], mean[i]
    else:
        lag, value = p
    i = int(np.argmin(np.abs(LAG - lag)))
    s = 1 if r["sign"] == "max" else (1 if value > 0 else -1)

    def values(X):
        if r["value"] == "fixed":
            return X[:, i] * s
        out = []
        for c in X:
            q = largest(c * s, lo, hi, "max")
            out.append(q[1] if q else c[i] * s)
        return np.array(out)

    def responds(X, rule):
        return np.array([has_peak(c, lag, value, rule, r["sign"]) for c in X])

    c, v = values(C), values(V)
    res = {"lag": lag, "peak": p is not None, "control": c, "other": v,
           "change": 100 * (v.mean() - c.mean()) / c.mean() if c.mean() else np.nan, "diff": v.mean() - c.mean()}
    for rule in "ab":
        rc, rv = responds(C, rule), responds(V, rule)
        res["n_" + rule] = (int(rc.sum()), len(rc), int(rv.sum()), len(rv))
        res["abolished_" + rule] = not has_peak(V.mean(0), lag, value, rule, r["sign"])
        both = rc.any() and rv.any()
        res["diff_resp_" + rule] = v[rv].mean() - c[rc].mean() if both else np.nan
        res["change_resp_" + rule] = 100 * res["diff_resp_" + rule] / c[rc].mean() if both else np.nan
    return res


def responses_in_range(X, lo, hi, rule, sign):
    """Voids (rows of X) with a peak anywhere in the lag range [lo, hi] ms, as the criterion of table3-response-counts
    says. Rule "a": a local peak above zero (for sign "either", of either sign). Rule "b": also larger than the largest
    value beyond 21.7 ms."""
    n = 0
    for c in X:
        q = largest(c, lo, hi, sign)
        n += bool(q and (q[1] > 0 or sign == "either") and (rule == "a" or abs(q[1]) > np.abs(c[FAR]).max()))
    return n


# ---------------------------------------------------------------- neural activity over time (Figures 4 and 6)

WIN, HOP = 2.0, 1.5                        # sliding RMS: 2 s window, 0.5 s overlap (Results, on Figure 6)


def course(void, scale, lag):
    """Heatmap value at one lag over time: (time in the recording, value)."""
    return void["t"], void[scale][:, int(np.argmin(np.abs(TRACK - lag)))].astype("f8")


def sliding(t, x, how="rms"):
    """RMS (or mean) in 2 s windows every 1.5 s: (window centre, value)."""
    dt = STEP / FS
    n, h = int(round(WIN / dt)), int(round(HOP / dt))
    if len(x) < n:
        return np.array([]), np.array([])
    w = np.lib.stride_tricks.sliding_window_view(x, n)[::h]
    return t[:len(x) - n + 1:h] + WIN / 2 - dt / 2, np.sqrt((w ** 2).mean(1)) if how == "rms" else w.mean(1)


def threshold_time(p, op):
    """TP where the void table has none: the start of the voiding contraction, taken as the last time before OP
    at which pressure (1 Hz low pass) is within 10% of its rise from the median of OP-30 to OP-15 s to its
    value at OP (this attempt's rule for the definition in the claims file, Open E)."""
    y = sosfiltfilt(SOS_1HZ, p)
    i = int(op * 100)
    base = np.median(y[max(0, i - 3000):max(1, i - 1500)])
    low = np.flatnonzero(y[max(0, i - 1500):i] <= base + 0.1 * (y[i] - base))
    return op - 15 + low[-1] / 100 if len(low) and i > 1500 else max(op - 15, 0)


def r2(x, y):
    x, y = np.asarray(x), np.asarray(y)
    ok = np.isfinite(x) & np.isfinite(y)
    if ok.sum() < 3 or np.std(x[ok]) == 0:
        return np.nan, np.nan, np.nan
    s = pearsonr(x[ok], y[ok])
    return s.statistic ** 2, s.pvalue, s.statistic


def against_pressure(corr, pressures, voids, lag, r, press="mean"):
    """R2 of the extracted activity, its RMS, its running integral, and time alone, against bladder pressure in
    the 120 s before OP. `voids` has the columns rat, run, void, op and start (end of the void before).
    r: scale; combine (pooled, mean, average); window (whole, after); rect (bool).
    Returns {measure: (R2, P, r)}."""
    got = {k: [] for k in ("extracted", "rms", "integral", "time")}
    for v in voids.itertuples():
        t, x = course(corr[v.rat, v.run, v.void], r["scale"], lag)
        p = pressures[v.rat, v.run]
        keep = (t >= max(v.op - 120, v.start if r["window"] == "after" else 0)) & (t <= v.op)
        t, x = t[keep], x[keep]
        if len(t) < 200:
            continue
        P = np.interp(t, np.arange(len(p)) / 100, p)
        if r["rect"]:
            x = np.abs(x)
        rel = t - v.op
        ts, rm = sliding(t, x)
        _, pm = sliding(t, P, "mean")
        if press == "centre":
            pm = np.interp(ts, t, P)
        got["extracted"].append((rel, x, P))
        got["rms"].append((ts - v.op, rm, pm))
        got["integral"].append((rel, np.cumsum(x) * STEP / FS, P))
        got["time"].append((rel, rel, P))
    out = {}
    for k, parts in got.items():
        if not parts:
            out[k] = (np.nan,) * 3
        elif r["combine"] == "pooled":
            out[k] = r2(np.concatenate([q[1] for q in parts]), np.concatenate([q[2] for q in parts]))
        elif r["combine"] == "mean":
            s = np.array([r2(q[1], q[2]) for q in parts])
            out[k] = (np.nanmean(s[:, 0]), np.nanmax(s[:, 1]), np.nanmean(s[:, 2]))
        else:
            grid = np.arange(-120, 0.01, HOP if k == "rms" else STEP / FS)
            a, b = (np.array([np.interp(grid, q[0], q[i], left=np.nan, right=np.nan) for q in parts]) for i in (1, 2))
            n = np.isfinite(a).sum(0) == len(parts)
            out[k] = r2(a[:, n].mean(0), b[:, n].mean(0))
    return out


def phases(corr, pressures, voids, lag, scale, align):
    """Average over voids of the sliding RMS at one lag, aligned on "tp" or "op".
    Returns (grid s, mean trace, {tp, op, cp, bp: mean time on the grid})."""
    grid = np.arange(-60, 60, 0.5)
    rows = []
    for v in voids.itertuples():
        t, x = sliding(*course(corr[v.rat, v.run, v.void], scale, lag))
        ok = t >= v.start
        rows.append(np.interp(grid, t[ok] - getattr(v, align), x[ok], left=np.nan, right=np.nan))
    ref = voids[align]
    at = {k: float((voids[k] - ref).mean()) for k in ("tp", "op", "cp", "bp")}
    Y = np.array(rows)
    n = np.isfinite(Y).sum(0)
    return grid, np.where(n > 0, np.nansum(Y, 0) / np.maximum(n, 1), np.nan), at


# ---------------------------------------------------------------- the synthetic model (Figure 2)

def synthetic(rng, snr_db, emg=1.0, seconds=10, units=1000):
    """Two synthetic recordings (Methods, Recording and cross-correlation analysis, paragraph 2).

    Each of 1000 signals per type repeats single cycles of its own 500 to 600 Hz sinusoid at its own rate of 5 to
    20 per second; each cycle is jittered by up to 100 ms. Delays from Rec 1 to Rec 2 are +1 ms (efferent), -1 and
    -4 ms (afferent), and 0 (EMG, the same waveform, `emg` times the amplitude: the paper gives neither). The noise
    is white and independent in the two recordings; the SNR is the power of the summed neural signal over it."""
    n = seconds * FS
    out = np.zeros((2, n))
    for delay, amp in ((1.0, 1.0), (-1.0, 1.0), (-4.0, 1.0), (0.0, emg)):
        kick = np.zeros((11, n))                       # one train of impulses for each of 11 sinusoid frequencies
        f = rng.integers(0, 11, units)
        rate = rng.uniform(5, 20, units)
        for u in range(units):
            t = np.arange(rng.uniform(0, 1 / rate[u]), seconds, 1 / rate[u])
            t = t + rng.uniform(0, 0.1, len(t))
            np.add.at(kick[f[u]], np.minimum((t * FS).astype(int), n - 1), 1)
        wave = np.zeros(n)
        for k in range(11):
            c = np.sin(2 * np.pi * np.arange(int(FS / (500 + 10 * k))) / int(FS / (500 + 10 * k)))
            wave += np.convolve(kick[k], c)[:n]
        d = int(round(delay * FS / 1000))
        out[0] += amp * wave
        out[1] += amp * np.roll(wave, d)
    sd = np.sqrt(out.var(axis=1).mean() / 10 ** (snr_db / 10))
    return out + rng.normal(0, sd, out.shape)


def synthetic_expected(emg=1.0):
    """The average cross correlation the model tends to without noise: the autocorrelation of one sinusoid cycle, averaged
    over the 11 frequencies, placed at the delay of each component. Scaled to its largest value."""
    out = np.zeros(2 * MAXLAG + 1)
    for k in range(11):
        n = int(FS / (500 + 10 * k))
        c = np.sin(2 * np.pi * np.arange(n) / n)
        auto = np.zeros(2 * MAXLAG + 1)
        auto[MAXLAG - n + 1:MAXLAG + n] = np.correlate(c, c, "full")
        for delay, amp in ((1.0, 1.0), (-1.0, 1.0), (-4.0, 1.0), (0.0, emg)):
            out += amp ** 2 * np.roll(auto, int(round(delay * FS / 1000)))
    return out / out.max()


# ---------------------------------------------------------------- populations and thresholds of the evoked potentials

WINDOWS = {"P1": (0.7, 2.2), "P2": (2.2, 4.15), "P3": (4.15, 8.0)}      # halfway between Table I's mean latencies


def ep_noise(traces):
    """Largest peak prominence in the average with the lowest current (0 uA in most rats)."""
    return max([q for _, q in ep_peaks(traces[min(traces)])] or [0])


def ep_populations(traces, detect, assign):
    """P1, P2 and P3 of one rat and configuration: {P: (latency at top current, latency at threshold, threshold uA)}.

    assign "nearest": the largest peak in the window around each of Table I's mean latencies; "order": the first three
    peaks at the highest current. detect "any": threshold is the lowest current above zero with a peak of at least 0.05 uV
    in the window (the Methods' rule as written); "0.05": the peak is followed down from the highest current while one of
    at least 0.05 uV stays within 15% of its latency; "noise": the same with the larger of 0.05 uV and ep_noise."""
    least = max(0.05, ep_noise(traces)) if detect == "noise" else 0.05
    levels = sorted((lv for lv in traces if lv > 0), reverse=True)
    P = {lv: ep_peaks(traces[lv], least=least) for lv in levels}
    top = levels[0]
    out = {}
    for k, (name, (a, b)) in enumerate(WINDOWS.items()):
        inside = {lv: [p for p in P[lv] if a <= p[0] < b] for lv in levels}
        if detect == "any":
            hit = [lv for lv in levels if inside[lv]]
            if hit:
                big = [max(inside[lv], key=lambda p: p[1])[0] for lv in (hit[0], hit[-1])]
                out[name] = (big[0], big[1], float(current(hit[-1])))
            continue
        if assign == "nearest":
            start = max(inside[top], key=lambda p: p[1], default=None)
        else:
            start = P[top][k] if k < len(P[top]) else None
        if start is None:
            continue
        lat, low = start[0], top
        for lv in levels[1:]:
            near = [p for p in P[lv] if abs(p[0] - lat) <= 0.15 * lat]
            if not near:
                break
            lat, low = min(near, key=lambda p: abs(p[0] - lat))[0], lv
        out[name] = (start[0], lat, float(current(low)))
    return out
