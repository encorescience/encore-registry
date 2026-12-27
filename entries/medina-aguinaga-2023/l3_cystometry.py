"""Loading and measures for SPARC:338 (Medina-Aguinaga et al. 2023), Spike2 recordings of cystometry.

Loading. Each rat is one Spike2 64-bit file (.smrx). CED's own reader, sonpy, needs a file path, so the
bytes are read by ranges with fsspec from the pinned object version into an anonymous in-memory file
(os.memfd_create), checked against the manifest's SHA-256, and opened from there. Nothing goes to disk.
The channels are interleaved in 64 kB blocks, so a file is read whole. It is reduced as it is read.

Where the parameters come from
- Fill rate 0.25 ml/min; frequencies 5, 10, 30, 45, 60 Hz; intensities 50, 75, 100, 150, 300 uA;
  500 ms trains, 1 per second; 5 baseline cycles: Methods, "Mapping procedure".
- ICI "time between two voids": Introduction, paragraph 4. In-out ratio "ml saline voided / ml saline
  infused": Methods, "Statistical analysis". Infused = fill rate x ICI: the claims file.
- Opening pressure, readings (a) first expelled fluid and (b) onset of phasic EUS activity: the claims file.
- ASSUMPTIONS, as the paper gives no detection rules (each is varied in the notebook):
  a void is a run of drops (gaps up to 10 s) at a bladder contraction, and where the volume was recorded it
  collects half a drop or more (MIN_VOL); a non-voiding contraction is
  a rise of at least NVC_PROM mmHg without a drop; an EUS burst is a bout of the EMG envelope between two
  silent periods, at intervals of 50 to 350 ms (see `bursts`).
- A block that ended before a void: overflow is the "leak of multiple drops without detrusor contraction"
  (Methods, "Mapping procedure"; `leaks`); the readings of its ICI are in `condition_table`.
- Standard choices that do not change a result: 100-3000 Hz EMG band, 1 ms bins, 100 Hz pressure and volume.
- Blanking of -0.5 to 1.5 ms round each stimulus: the artifact seen in the raw traces lasts about 1 ms, and
  the compound response of the muscle starts at about 2 ms (notebook, data check).
"""
import base64
import hashlib
import os
import re
from concurrent.futures import ProcessPoolExecutor

import fsspec
import numpy as np
import sonpy
from scipy.ndimage import gaussian_filter1d, uniform_filter1d
from scipy.signal import butter, find_peaks, sosfiltfilt

BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/338/"
MANIFEST = BUCKET + "manifest.json?versionId=A_84QSrgHRpDBRMHWvL0WXXLQVpK_EQG"
FILL = 0.25 / 60          # ml/s
FREQS = [5, 10, 30, 45, 60]
AMPS = [50, 75, 100, 150, 300]
RAW_S = 400               # seconds of unfiltered EMG kept from before the first stimulation block
FE, FP = 1000, 100        # rates of the reduced EMG and of pressure, volume, leaks
VOID_GAP = 10.0
NVC_PROM = 5.0
MIN_VOL = 0.02            # ml, half of the 0.044 ml of one drop: ringing that collects less is no void
DROP_RING = 0.6           # ml on the volume channel: drops ring at 0.75 or more, noise stays below 0.5
SHAM = ["IF13", "IF14", "IF16", "IF19", "IF20", "IF21", "IF22", "IF23"]
SCI = ["STxF14", "STxF21", "STxF22", "STxF23", "STxF24", "STxF26", "STxF27", "STxF29", "STxF30"]


def manifest():
    import json
    with fsspec.open(MANIFEST) as f:
        return {x["path"]: x for x in json.load(f)["files"]}


def url(entry):
    return f"{BUCKET}{entry['path']}?versionId={entry['s3VersionId']}"


def recordings(man):
    return {p.split("/")[2][4:]: e for p, e in man.items() if p.endswith(".smrx")}


# ---------------------------------------------------------------- loading
def open_smrx(entry, chunk=2**24, batch=8):
    """The file as a sonpy SonFile over an in-memory copy; returns (file, fd, sha256 matches)."""
    n = entry["size"]
    fd = os.memfd_create("smrx")
    os.ftruncate(fd, n)
    fs = fsspec.filesystem("https", block_size=2**20)
    u, h = url(entry), hashlib.sha256()
    starts = list(range(0, n, chunk))
    for k in range(0, len(starts), batch):
        s = starts[k:k + batch]
        for attempt in range(5):
            try:
                parts = fs.cat_ranges([u] * len(s), s, [min(n, a + chunk) for a in s], on_error="raise")
                break
            except Exception:
                if attempt == 4:
                    raise
        for a, b in zip(s, parts):
            os.pwrite(fd, b, a)
            h.update(b)
    ok = base64.b64encode(h.digest()).decode() == entry["sha256"] or h.hexdigest() == entry["sha256"]
    f = sonpy.SonFile(f"/proc/self/fd/{fd}", True)
    if f.GetOpenError() != 0:
        raise OSError(f"{entry['path']}: {f.GetOpenError()}")
    return f, fd, ok


def channel_table(f):
    tb, rows = f.GetTimeBase(), []
    for c in range(f.MaxChannels()):
        ty = f.ChannelType(c)
        if ty == sonpy.DataType.Off:
            continue
        wave = ty in (sonpy.DataType.Adc, sonpy.DataType.RealWave)
        rows.append(dict(channel=c + 1, kind=str(ty).split(".")[-1], title=f.GetChannelTitle(c),
                         units=f.GetChannelUnits(c).strip(), comment=f.GetChannelComment(c),
                         rate=round(1 / (f.ChannelDivide(c) * tb), 1) if wave else np.nan))
    return rows


def _roles(table):
    """Pressure, EUS, leak button and volume channels; channels computed from others are not used."""
    d = {}
    for r in table:
        k = {"CMG pres": "P", "EUS": "E", "Leaks": "L", "Volume": "V"}.get(r["title"])
        k = "V" if r["comment"] == "volumen" else k
        if k and k not in d and not r["comment"].startswith("Chan"):
            d[k] = r["channel"] - 1
    return d


def _pieces(f, c, sec=100, pad=1.0):
    dv = f.ChannelDivide(c)
    fs = 1 / (dv * f.GetTimeBase())
    n = f.ChannelMaxTime(c) // dv + 1
    step, p = int(sec * fs), int(pad * fs)
    for k in range(0, n, step):
        lo, hi = max(0, k - p), min(n, k + step + p)
        x, ok, t = np.zeros(hi - lo, np.float32), np.zeros(hi - lo, bool), lo * dv
        while t < hi * dv:
            t0 = f.FirstTime(c, t, hi * dv)
            if t0 < 0:
                break
            y = f.ReadFloats(c, hi - lo, t0, hi * dv)
            if len(y) == 0:
                break
            i = t0 // dv - lo
            y = y[:len(x) - i]
            x[i:i + len(y)], ok[i:i + len(y)] = y, True
            t = t0 + len(y) * dv
        yield lo, x, ok, k - lo, min(n, k + step) - lo, fs


def reduce_recording(args):
    """One rat: markers, stimulus times, EMG power in 1 ms bins (stimuli blanked), slow channels at 100 Hz."""
    rat, entry = args
    f, fd, ok = open_smrx(entry)
    tb = f.GetTimeBase()
    r = dict(rat=rat, sha_ok=ok, dur=f.MaxTime() * tb, table=channel_table(f), missing={},
             date="{6}-{5:02d}-{4:02d}".format(*f.GetTimeDate()))
    st = np.array(f.ReadEvents(6, 10**7, 0)) * tb
    r["st"] = st
    r["keys"] = [(m.Tick * tb, chr(m.Code1) if 32 <= m.Code1 < 127 else "\b" if m.Code1 == 8 else "/")
                 for m in f.ReadMarkers(30, 10**6, 0)]
    for k, c in _roles(r["table"]).items():
        fo = FE if k == "E" else FP
        n = int(r["dur"] * fo) + 2
        s, cnt, mx, shape = np.zeros(n), np.zeros(n), np.full(n, -np.inf), []
        miss = 0
        for lo, x, good, a, b, fs in _pieces(f, c):
            idx = ((lo + np.arange(a, b)) / fs * fo + 1e-6).astype(int)
            j0 = idx[0]
            m = idx[-1] - j0 + 1
            w = good[a:b].copy()
            miss += int((~w).sum())
            y = x[a:b]
            if k == "E":
                y = sosfiltfilt(butter(4, [100, 3000], "band", fs=fs, output="sos"), x)[a:b] ** 2
                i = np.round(st[(st > (lo + a) / fs) & (st < (lo + b) / fs)] * fs).astype(int) - lo - a
                for q in i:
                    w[max(0, q - int(.0005 * fs)):q + int(.0015 * fs)] = False
                shape += [(q + lo + a, x[a + q - 20:a + q + 100]) for q in i[::25] if q > 20 and q + 100 < b - a]
            else:
                np.maximum.at(mx, idx, y)
            s[j0:j0 + m] += np.bincount(idx - j0, y * w, m)
            cnt[j0:j0 + m] += np.bincount(idx - j0, w, m)
        with np.errstate(all="ignore"):
            v = s / cnt
        bad = ~np.isfinite(v)
        if bad.any() and (~bad).any():
            v[bad] = np.interp(np.flatnonzero(bad), np.flatnonzero(~bad), v[~bad])
        if k == "L":
            v = np.where(np.isfinite(mx), mx, 0)
        if k == "E":
            r["shape_t"] = np.array([q / fs for q, _ in shape])
            r["shape"] = np.array([z for _, z in shape], np.float32)
        r[k], r["missing"][k] = v.astype(np.float32), miss
    c, t0 = _roles(r["table"])["E"], first_stim(r) - RAW_S     # the EMG as recorded, for the zooms
    fs = 1 / (f.ChannelDivide(c) * tb)
    r["raw"] = t0, fs, np.array(f.ReadFloats(c, int(RAW_S * fs), int(t0 / tb), int((t0 + RAW_S) / tb)), np.float32)
    del f
    os.close(fd)
    return r


def load_all(rats, recs, workers=3):
    """Three files at a time: each worker holds at most one file (up to 2 GB) and about 1 GB of arrays."""
    with ProcessPoolExecutor(workers) as ex:
        return {r["rat"]: r for r in ex.map(reduce_recording, [(s, recs[s]) for s in rats])}


# ---------------------------------------------------------------- conditions
# Typed labels that are incomplete or mistyped; each is settled by its place in the rat's own sequence of
# conditions and by the measured pulse rate. (rat, onset of the block in s, to 5 s): intensity in uA.
LABEL_FIX = {
    ("IF16", 2658): 0,       # typed "5hz300Ua", but the pulses came at 10 Hz and evoked no EUS response
    ("IF19", 3986): 50, ("IF19", 6170): 150, ("IF21", 1933): 300, ("IF21", 4530): 300, ("IF21", 5234): 150,
    ("STxF14", 3524): 75, ("STxF14", 7664): 300, ("STxF22", 5585): 150, ("STxF23", 1679): 50,
    ("STxF23", 4278): 100, ("STxF23", 5745): 50, ("STxF23", 5985): 75, ("STxF23", 6224): 100, ("STxF29", 2086): 75, ("STxF29", 5443): 75,
}


def typed_labels(r, gap=15):
    out = []
    for t, c in r["keys"]:
        if not out or t - out[-1][2] > gap:
            out.append([t, "", t])
        out[-1][1] = out[-1][1][:-1] if c == "\b" else out[-1][1] + c
        out[-1][2] = t
    return [(a, w) for a, w, _ in out]


def blocks(r):
    if "blocks" not in r:
        r["blocks"] = _blocks(r)
    return r["blocks"]


def _blocks(r):
    """Stimulation blocks (trains less than 6 s apart at one rate) with measured rate and typed label."""
    st = r["st"]
    first = np.r_[0, np.flatnonzero(np.diff(st) > .3) + 1]
    last = np.r_[first[1:], len(st)] - 1
    t0, n = st[first], last - first + 1
    hz = np.array([1 / np.median(np.diff(st[a:b + 1])) if b > a else 0 for a, b in zip(first, last)])
    cut = np.flatnonzero((np.diff(t0) > 6) | (np.abs(np.diff(hz)) > .25 * np.maximum(hz[1:], hz[:-1]))) + 1
    out = []
    for i, j in zip(np.r_[0, cut], np.r_[cut, len(t0)]):
        if j - i < 8:
            continue
        h = float(np.median(hz[i:j]))
        f = min(FREQS, key=lambda q: abs(q - h)) if h > 0 else 0
        out.append(dict(on=t0[i], off=t0[j - 1] + 0.5, trains=j - i, hz=h, freq=f if f and abs(f - h) < .15 * f else 0,
                        pulses=int(np.median(n[i:j])), train_s=float(np.median(st[last[i:j]] - t0[i:j])), t=t0[i:j],
                        label="", amp=0, fixed=False))
    for t, w in typed_labels(r):
        if not re.search(r"[zZxX]|ua$|uA$", w) or "contin" in w or "contn" in w:
            continue
        before = [b for b in out if b["on"] <= t + 12]
        if before and not before[-1]["label"]:
            before[-1]["label"] = w
    for b in out:
        m = re.search(r"(\d+)\s*(?:uh?a|ha$)", b["label"], re.I)
        b["typed_amp"] = b["amp"] = int(m.group(1)) if m else 0
        q = re.match(r"\D*(\d+)\s*[hH]", b["label"])
        b["typed_hz"] = int(q.group(1)) if q else 0
        for (s, on), a in LABEL_FIX.items():
            if s == r["rat"] and abs(on - b["on"]) < 5:
                b["amp"], b["fixed"] = a, True
    return out


def conditions(r):
    """First block of each frequency and intensity of the paper."""
    d = {}
    for b in blocks(r):
        if b["amp"] in AMPS and b["freq"] and (b["freq"], b["amp"]) not in d:
            d[b["freq"], b["amp"]] = b
    return d


# ---------------------------------------------------------------- voids
def smooth_pressure(r, sec=2.0):
    return uniform_filter1d(np.clip(r["P"].astype(float), -50, 100), int(sec * FP))


def drops(r):
    """Times of expelled drops: presses of the leak button, or the ringing of the weight transducer."""
    if "V" not in r:
        up = r["L"] > 2.5
        t = np.flatnonzero(up[1:] & ~up[:-1]) / FP
        return t[np.r_[True, np.diff(t) > .1]] if len(t) else t
    v = r["V"].astype(float)
    hp = v - uniform_filter1d(v, FP)
    pk, _ = find_peaks(np.abs(hp), height=DROP_RING, distance=int(.35 * FP))
    return pk / FP


def contractions(r, prom=NVC_PROM):
    if ("con", prom) not in r:
        pk, q = find_peaks(smooth_pressure(r), prominence=prom, distance=3 * FP)
        r["con", prom] = pk / FP, q["prominences"]
    return r["con", prom]


def volume_step(r, a, b):
    """Collected volume between just before a and just after b (medians of 3 s)."""
    v = r["V"]
    return float(np.median(v[int((b + 1.5) * FP):int((b + 4.5) * FP)]) - np.median(v[int((a - 3.5) * FP):int((a - .5) * FP)]))


def voids(r):
    """Runs of drops (gaps up to VOID_GAP) at a bladder contraction. Keys: t first drop, end last drop,
    n drops, pk time and p height of the contraction peak, vol collected volume (ml) or nan."""
    if "voids" in r:
        return r["voids"]
    d = drops(r)
    if len(d) == 0:
        return []
    p = smooth_pressure(r, .5)
    cp, _ = contractions(r, 3.0)
    out = []
    for g in np.split(d, np.flatnonzero(np.diff(d) > VOID_GAP) + 1):
        near = cp[(cp > g[0] - 6) & (cp < g[-1] + 6)]
        if len(near) == 0:
            continue
        i0, i1 = int(max(0, (g[0] - 6)) * FP), int((g[-1] + 3) * FP)
        vol = volume_step(r, g[0], g[-1]) if "V" in r else np.nan
        if abs(vol) < MIN_VOL:
            continue
        pk = i0 + int(np.argmax(p[i0:i1])) if i1 > i0 else i0
        out.append(dict(t=g[0], end=g[-1], n=len(g), pk=pk / FP, p=float(p[pk]), drops=g,
                        p_first=float(r["P"][int(g[0] * FP)]), vol=vol))
    r["voids"] = out
    return out


def leaks(r, multiple=True):
    """Leaks without a detrusor contraction, as (time, drops): the runs of drops that `voids` leaves out.
    multiple=True keeps those of two drops or more, as in "leak of multiple drops without detrusor
    contraction" (Methods, Mapping procedure)."""
    d, t = drops(r), {v["t"] for v in voids(r)}
    g = np.split(d, np.flatnonzero(np.diff(d) > VOID_GAP) + 1) if len(d) else []
    return [(q[0], len(q)) for q in g if q[0] not in t and len(q) >= 1 + multiple]


def drip_voids(r):
    """Overflow rats, reading (a) of the claims file: each small contraction with its drops. Contractions
    are parted at the lowest pressure between their peaks (prominence of 1.5 mmHg or more)."""
    if "drip" in r:
        return r["drip"]
    d, p = drops(r), smooth_pressure(r)
    pk, q = find_peaks(p, prominence=1.5, distance=5 * FP)
    cut = [0] + [a + int(np.argmin(p[a:b])) for a, b in zip(pk[:-1], pk[1:])] + [len(p) - 1]
    out = []
    for k, (a, b) in enumerate(zip(cut[:-1], cut[1:])):
        g = d[(d >= a / FP) & (d < b / FP)]
        if len(g):
            out.append(dict(t=g[0], end=g[-1], n=len(g), pk=pk[k] / FP, p=float(p[pk[k]]), drops=g,
                            amp=float(p[pk[k]] - p[a]), p_first=float(r["P"][int(g[0] * FP)]),
                            vol=volume_step(r, g[0], g[-1]) if "V" in r else np.nan))
    r["drip"] = out
    return out


def expulsion(r, b):
    """Overflow rats: the fluid expelled under block b, from its first drop until drops are more than
    VOID_GAP apart or the block ends. Its ICI runs from the last contraction with drops before the block."""
    d = drops(r)
    before = [v for v in drip_voids(r) if v["t"] < b["on"]]
    g = d[(d > b["on"]) & (d < b["off"] + 2)]
    if len(g) == 0 or not before:
        return None
    g = g[:int(np.argmax(np.r_[np.diff(g) > VOID_GAP, True])) + 1]
    v = dict(t=g[0], end=g[-1], n=len(g), vol=volume_step(r, g[0], g[-1]) if "V" in r else np.nan)
    ici = v["t"] - before[-1]["t"]
    return dict(ici=ici, latency=v["t"] - b["on"], volume=v["vol"], ratio=v["vol"] / (FILL * ici), drops=v["n"],
                p_open=float(r["P"][int(v["t"] * FP)]), void_s=v["end"] - v["t"])


# ---------------------------------------------------------------- EUS bursts
def envelope(r, a, b, sd=0.010):
    """RMS envelope of the EUS EMG (uV) between a and b s, Gaussian smoothing of sd s, 1 ms steps."""
    i0, i1 = int(max(0, a) * FE), int(b * FE)
    return i0 / FE, 1e3 * np.sqrt(np.maximum(gaussian_filter1d(r["E"][i0:i1].astype(float), sd * FE), 0))


def trains(r, a, b):
    """First and last pulse of each stimulus train between a and b s."""
    st = r["st"][(r["st"] > a - 1) & (r["st"] < b + 1)]
    if len(st) == 0:
        return np.empty((0, 2))
    c = np.flatnonzero(np.diff(st) > .3)
    return np.c_[st[np.r_[0, c + 1]], st[np.r_[c, len(st) - 1]]]


def noise_power(r):
    """Power of the EMG at its quietest, before stimulation: 1st centile of 0.2 s means (mV^2)."""
    if "noise" not in r:
        x = r["E"][60 * FE:int(r["st"][0] * FE)].astype(float)
        r["noise"] = float(np.percentile(uniform_filter1d(x, 200)[::50], 1))
    return r["noise"]


def bursts(r, v, depth=0.3, sd=0.018, snr=1.0, gap=(0.05, 0.35), min_bouts=4, pre=2.5, post=1.0, longest=7.0, begins=1.5,
           endogenous=False):
    """EUS bursts of a void, as an array of on and off times (s); empty when there is no phasic activity.

    The paper: "repeated bouts of high frequency activity followed by a short period of electric inactivity
    between bouts" (Results, Baseline CMG, paragraph 1), with no threshold. Here (assumption) the envelope,
    less the noise power, is smoothed with sd s; a bout is a peak from which it falls by the fraction
    `depth` or more before the next one. Bouts at intervals within `gap` form a train. The trains of
    min_bouts bouts or more that begin no later than `begins` s after the first drop are the phasic activity
    of the void, which runs "from the first to the last burst" (claims file). `depth` and `sd` are
    chosen for the contrast between shams and tonic rats, not for the durations they give (notebook). On and off are the
    half-way crossings between each peak and the silence beside it.
    With endogenous=True the stimulus trains (50 ms before to 80 ms after) are bridged by a straight line and only bouts
    between trains count; trains of bouts may then bridge the 0.5 s of a train."""
    t0 = max(0, v["t"] - pre)
    t1 = min(v["end"], v["t"] + longest) + post
    i0, i1 = int(t0 * FE), int(t1 * FE)
    pw = gaussian_filter1d(r["E"][i0:i1].astype(float), sd * FE)
    e = np.sqrt(np.maximum(pw - noise_power(r), 0))
    if endogenous:
        for x, y in trains(r, t0, t1):
            a, b = max(0, int((x - .05) * FE) - i0), min(len(e), int((y + .08) * FE) - i0)
            if b > a:                           # a straight line, so that a cut makes neither bout nor silence
                e[a:b] = np.linspace(e[a - 1] if a else e[b - 1], e[b] if b < len(e) else e[a - 1], b - a)
        gap = (gap[0], .9)
    floor = .15 * np.percentile(e, 95)          # peaks this small are tonic background or noise
    pk = [k for k in find_peaks(e)[0] if e[k] > max(2 * floor, snr * noise_power(r) ** .5)]
    keep = []
    for k in pk:                                # merge peaks that are not separated by a deep enough trough
        if keep and e[keep[-1]:k].min() > (1 - depth) * min(e[keep[-1]], e[k]):
            if e[k] > e[keep[-1]]:
                keep[-1] = k
        else:
            keep.append(k)
    if len(keep) < min_bouts:
        return np.empty((0, 2))
    keep = np.array(keep)
    d = np.diff(keep) / FE
    good = (d >= gap[0]) & (d <= gap[1])
    runs, start = [], 0
    for k in range(len(good) + 1):
        if k == len(good) or not good[k]:
            runs.append((start, k + 1))
            start = k + 1
    runs = [q for q in runs if q[1] - q[0] >= min_bouts and i0 / FE + keep[q[0]] / FE <= v["t"] + begins]
    if not runs:
        return np.empty((0, 2))
    k = np.concatenate([keep[x:y] for x, y in runs])
    out, dip = [], [int(k[q] + np.argmin(e[k[q]:k[q + 1]])) for q in range(len(k) - 1)]
    lim = [max(0, k[0] - 200)] + dip + [min(len(e) - 1, k[-1] + 200)]
    for q, m in enumerate(k):                   # half-way crossings, inside the troughs on either side
        lo_a, lo_b = e[lim[q]:m + 1].min(), e[m:lim[q + 1] + 1].min()
        a = m - np.argmax(e[lim[q]:m + 1][::-1] < (e[m] + lo_a) / 2)
        b = m + np.argmax(e[m:lim[q + 1] + 1] < (e[m] + lo_b) / 2)
        out.append((a, b))
    return i0 / FE + np.array(out) / FE


def rhythm(r, v, pre=0.5, dur=3.0, band=(4, 15)):
    """Spectral check of phasic activity, free of a bout threshold: frequency of the largest peak of the
    envelope's spectrum within `band`, and its share of the envelope's power between 2 and 30 Hz."""
    t0, e = envelope(r, v["t"] - pre, v["t"] - pre + dur, .006)
    e = np.log(e + 1e-3)
    e = (e - uniform_filter1d(e, FE)) * np.hanning(len(e))
    n = 8192
    p, f = np.abs(np.fft.rfft(e, n)) ** 2, np.fft.rfftfreq(n, 1 / FE)
    k = np.flatnonzero((f >= band[0]) & (f <= band[1]))
    pk = k[np.argmax(p[k])]
    return f[pk], p[np.abs(f - f[pk]) <= .75].sum() / p[(f >= 2) & (f <= 30)].sum()


# ---------------------------------------------------------------- cycles
def cycle(r, prev, v, prom=NVC_PROM, **kw):
    """The measures of the cycle that runs from the void `prev` to the void `v`."""
    ici = v["t"] - prev["t"]
    b = bursts(r, v, **kw)
    k, h = contractions(r, prom)
    fill = (k > prev["end"] + 5) & (k < v["t"] - 5) & (k < v["pk"] - 5)
    on = b[:, 0] if len(b) else []
    return dict(ici=ici, volume=v["vol"], ratio=v["vol"] / (FILL * ici), p_open=v["p_first"],
                p_phasic=float(r["P"][int(b[0, 0] * FP)]) if len(b) else np.nan,
                burst_s=b[-1, 1] - b[0, 0] if len(b) else np.nan, burst0_s=b[-1, 1] - b[0, 0] if len(b) else 0.0, bursts=len(b),
                burst_hz=1 / np.median(np.diff(on)) if len(b) > 2 else np.nan,
                silent_s=float(np.median(b[1:, 0] - b[:-1, 1])) if len(b) > 2 else np.nan,
                nvc=int(fill.sum()), nvc_mmHg=float(np.mean(h[fill])) if fill.any() else np.nan,
                drops=v["n"], t=v["t"], void_s=v["end"] - v["t"])


def first_stim(r):
    return min(b["on"] for b in blocks(r))


def baseline(r, n=5, **kw):
    """The last n complete cycles before the first stimulation block (Methods: 5 cycles as baseline)."""
    v = [x for x in voids(r) if x["t"] < first_stim(r) - 1]
    return [cycle(r, a, b, **kw) for a, b in zip(v[-n - 1:-1], v[-n:])]


def stimulated(r, b, which="full", **kw):
    """Cycles under the block b. "Void to void stimulation" (Methods): the cycle whose fill and void are both
    under stimulation, that is, it starts no more than 20 s before the block and voids in it (or within
    2 s of its end). which="full" gives all such cycles, for blocks of a fixed 2 min hold several, and
    the first void of the block when there is none; which="first" always the first void of the block.
    Without a void in the block: void=False and, from the void before it, the time to the next void (ici), to
    the end of the stimulation (ici_off), and to the first leak without a contraction under the stimulation
    (ici_leak for two drops or more, ici_drop for any), nan when there was none."""
    v = voids(r)
    i = [k for k in range(1, len(v)) if b["on"] + .5 < v[k]["t"] <= b["off"] + 2]
    full = [k for k in i if v[k - 1]["t"] >= b["on"] - 20]
    if i:
        use = full if which == "full" and full else i[:1]
        return [dict(cycle(r, v[k - 1], v[k], **kw), void=True, latency=v[k]["t"] - b["on"]) for k in use]
    k = next((k for k in range(1, len(v)) if v[k]["t"] > b["off"]), None)
    if k is None:
        return []
    t0 = v[k - 1]["t"]
    leak = [next((t - t0 for t, _ in leaks(r, m) if b["on"] < t <= b["off"] + 2), np.nan) for m in (True, False)]
    return [dict(ici=v[k]["t"] - t0, void=False, latency=v[k]["t"] - b["on"], ici_off=b["off"] - t0, ici_leak=leak[0], ici_drop=leak[1])]


# ---------------------------------------------------------------- alignment to the stimulus trains
def follow(r, b):
    """EUS, pressure and drops against the onset of each train of block b.

    eus_ratio: RMS during the trains over RMS from 100 ms after them to the next. eus_s: from the first to
    the last time the train average exceeds its level before the train by a tenth of its peak.
    eus_frac: trains with twice the RMS of the interval after them. p_rise: peak to trough of
    the train-averaged pressure, less the straight line between successive onsets, and p_lag the time of its
    peak; p_up and p_down: how far it goes above and below the level at onset; p_frac: trains whose own swing exceeds the 95th centile of the same measure at sham onsets in the
    baseline, both away from voids (15 s) where there are enough.
    drop_r, drop_p: vector strength of the drops at the train period, and Rayleigh's p."""
    t, per = b["t"], float(np.median(np.diff(b["t"])))
    x = np.arange(-250, 1000)
    i = (t * FE).astype(int)[:, None] + x
    e = 1e3 * np.sqrt(np.maximum(gaussian_filter1d(np.nanmean(r["E"][i[1:-1]].astype(float), 0), 5), 0))
    tr = b["train_s"]
    pw = r["E"][i].astype(float)
    inn = np.sqrt(pw[:, (x >= 0) & (x <= 1000 * tr + 20)].mean(1))
    gap = np.sqrt(pw[:, (x > 1000 * tr + 120) & (x < 1000 * per - 20)].mean(1))
    pre = np.median(e[x < -20])
    above = x[(e > pre + .1 * (e.max() - pre)) & (x >= 0)]

    def rises(on):
        k = (on * FP).astype(int)[:, None] + np.arange(int(per * FP) + 1)
        k = k[k[:, -1] < len(r["P"])]
        p = r["P"][k].astype(float)
        p = p - p[:, :1] - (p[:, -1:] - p[:, :1]) * np.linspace(0, 1, p.shape[1])
        return np.ptp(p, axis=1), p.mean(0)

    vv = voids(r)
    quiet = lambda on: on[np.array([all(q < v["pk"] - 15 or q > v["end"] + 15 for v in vv) for q in on], bool)]
    s0 = np.arange(max(300, first_stim(r) - 900), first_stim(r) - 2, per)
    q0, q1 = quiet(s0), quiet(t[:-1])
    base = rises(q0 if len(q0) > 30 else s0)[0]
    own, avg = rises(q1 if len(q1) > 10 else t[:-1])
    d = drops(r)
    d = d[(d > b["on"]) & (d < b["off"] + .5)]
    ph = np.exp(2j * np.pi * (d - t[np.maximum(np.searchsorted(t, d) - 1, 0)]) / per) if len(d) else np.array([])
    rr = abs(ph.mean()) if len(d) else np.nan
    return dict(eus_ratio=float(np.median(inn / gap)), eus_frac=float(np.mean(inn > 2 * gap)),
                eus_s=(above.max() - above.min()) / 1e3 if len(above) else np.nan, train_s=tr, period=per,
                p_rise=float(avg.max() - avg.min()), p_lag=float(np.argmax(avg) / FP),
                p_up=float(avg.max()), p_down=float(avg.min()), p_frac=float(np.mean(own > np.percentile(base, 95))), n_drops=len(d), drop_r=rr,
                drop_p=float(np.exp(-len(d) * rr ** 2)) if len(d) else np.nan, eus_avg=(x / 1e3, e), p_avg=avg)


# ---------------------------------------------------------------- the paper's statistics
def random_intercept(y, X, groups):
    """REML fit of y = X beta + rat + error. The one variance ratio, rat over error, is found by a bounded
    search over the profiled likelihood; returns beta, its covariance and the ratio."""
    from scipy.optimize import minimize_scalar
    Z = (np.asarray(groups)[:, None] == np.unique(groups)).astype(float)
    n, p = X.shape

    def fit(lam):
        Vi = np.linalg.inv(np.eye(n) + lam * Z @ Z.T)
        XV = X.T @ Vi
        A = np.linalg.inv(XV @ X)
        beta = A @ XV @ y
        e = y - X @ beta
        s2 = float(e @ Vi @ e) / (n - p)
        ll = (n - p) * np.log(s2) - np.linalg.slogdet(Vi)[1] - np.linalg.slogdet(A)[1]
        return ll, beta, s2 * A

    q = minimize_scalar(lambda u: fit(np.exp(u))[0], bounds=(-12, 8), method="bounded", options=dict(xatol=1e-6))
    lam = float(np.exp(q.x))
    _, beta, cov = fit(lam)
    return beta, cov, lam


def mixed_sidak(tab, value, family=None):
    """Methods, "Statistical analysis": mixed model (condition fixed, rat random, REML) with Sidak's test of
    each condition against baseline. `tab` has rat, cond ("base" or (Hz, uA)) and the value. Returns the
    comparisons and the overall test. p: pooled error of the model (sphericity assumed), t on
    N - rats - conditions + 1 df. p_pair: each comparison's own error (paired t), which is what
    a Geisser-Greenhouse correction does to the comparisons in Prism. `family` limits the family."""
    import pandas as pd
    from scipy import stats
    d = tab[["rat", "cond", value]].dropna().rename(columns={value: "y"})
    d = d.assign(c=[("a_base" if q == "base" else f"{q[0]:02d}Hz_{q[1]:03d}uA") for q in d.cond])
    df = len(d) - d.rat.nunique() - d.c.nunique() + 1
    names = sorted(set(d.c) - {"a_base"})
    X = np.column_stack([np.ones(len(d))] + [(d.c == n).values.astype(float) for n in names])
    beta, cov, lam = random_intercept(d.y.values, X, d.rat.values)
    b, V = beta[1:], cov[1:, 1:]
    F = float(b @ np.linalg.solve(V, b) / len(b))
    wide = d.pivot(index="rat", columns="c", values="y")
    cv = wide.cov(min_periods=3)
    keep = [c for c in cv if cv[c].notna().all()]
    S = cv.loc[keep, keep].values
    k = len(S)
    Sc = S - S.mean(0) - S.mean(1)[:, None] + S.mean()
    eps = float(np.clip(np.trace(Sc) ** 2 / ((k - 1) * (Sc ** 2).sum()), 1 / (k - 1), 1)) if k > 2 else np.nan
    out = []
    for n, est, se in zip(names, b, np.sqrt(np.diag(V))):
        lab = n
        f, a = int(lab[:2]), int(lab[5:8])
        q = wide[["a_base", lab]].dropna()
        out.append(dict(freq=f, amp=a, n=len(q), mean=wide[lab].mean(), diff=est, raw=2 * stats.t.sf(abs(est / se), df),
                        raw_pair=stats.ttest_rel(q[lab], q["a_base"]).pvalue if len(q) > 2 else np.nan))
    t = pd.DataFrame(out)
    if family is not None:
        t = t[[family(r.freq, r.amp) for r in t.itertuples()]].copy()
    for c, r in (("p", "raw"), ("p_pair", "raw_pair")):
        t[c] = 1 - (1 - t[r]) ** len(t)
    return t, dict(F=F, df1=len(b), df2=df, p=float(stats.f.sf(F, len(b), df)), eps=eps,
                   p_gg=float(stats.f.sf(F, eps * len(b), eps * df)), lam=lam, n_obs=len(d), base=wide["a_base"].mean())


def friedman_dunn(tab, value, conds):
    """The non-parametric variant, on the rats that have every condition in `conds`, with baseline."""
    from scipy import stats
    w = tab.pivot(index="rat", columns="cond", values=value)
    w = w[["base"] + [c for c in conds if c in w]].dropna()
    n, k = w.shape
    if n < 3:
        return dict(n=n, p=np.nan, dunn={})
    rk = w.rank(axis=1)
    z = (rk.mean() - rk["base"].mean()) / np.sqrt(k * (k + 1) / (6 * n))
    return dict(n=n, p=float(stats.friedmanchisquare(*w.values.T).pvalue),
                dunn={c: float(min(1, 2 * stats.norm.sf(abs(z[c])) * (k - 1))) for c in w if c != "base"})


def condition_table(D, rats, which="full", novoid="next", **kw):
    """One value per rat and condition: means of the 5 baseline cycles and of the stimulated cycles.
    novoid says what a block without a void gives as its ICI. "next": the time to the next void, by the paper's
    "time between two voids"; "end": the time to the end of the stimulation, the least it can have been; "leak"
    and "leak1": the time to the first contraction-free leak under the stimulation, of two drops or more, or
    of any; "out": nothing. burst0_s is burst_s with 0 for a void without phasic activity."""
    import pandas as pd
    out = []
    keys = ["ici", "volume", "ratio", "p_open", "p_phasic", "burst_s", "burst0_s", "bursts", "drops", "latency"]
    alt = dict(end="ici_off", leak="ici_leak", leak1="ici_drop")
    for s in rats:
        r = D[s]
        out.append(dict(rat=s, cond="base", freq=0, amp=0, novoid=0,
                        **{k: np.nanmean([c.get(k, np.nan) for c in baseline(r, **kw)] or [np.nan]) for k in keys}))
        for (f, a), b in conditions(r).items():
            q = [c for c in stimulated(r, b, which, **kw) if c["void"] or novoid != "out"]
            q = [c if c["void"] or novoid == "next" else dict(c, ici=c[alt[novoid]]) for c in q]
            if q:
                out.append(dict(rat=s, cond=(f, a), freq=f, amp=a, novoid=int(not q[0]["void"]),
                                **{k: np.nanmean([c.get(k, np.nan) for c in q]) for k in keys}))
    return pd.DataFrame(out)
