"""Loading and measures for SPARC dataset 691 (Hubscher et al. 2026), version 1.

Blood pressure during bladder filling (CMG, "Uro") and anorectal manometry (ARM) after spinal cord
injury. Everything is read from the version's objects on the public S3 bucket, into memory.

Where each choice comes from is said beside it:
  [claims]      the claim's criterion or the opening comment of claims/hubscher-2026.yaml
  [paper]       a passage of the paper
  [assumption]  the paper is silent and the choice could matter; variants are run in the notebook
  [standard]    a detail that does not change a result

LabChart files (.adicht). ADInstruments' reader runs on Windows only, so the format is decoded here:
an "ADInstruments Compound File" whose directory names a stream `Map` (comments, channel names and
the index of data segments) and `Blocks_0` (the samples). A segment holds up to 16000 int16 samples,
raw or as 17 bit planes (sign, then 16 magnitude bits) of the sample-to-sample differences packed
with PackBits. The index stores each segment's minimum and maximum, and `check_segments` compares
every decoded segment with them.
"""
import base64
import hashlib
import json
import re
import struct
import urllib.parse

import fsspec
import numpy as np
from scipy.signal import butter, filtfilt, find_peaks
from scipy.stats import chi2, f_oneway, shapiro, ttest_ind

BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/691/"
MANIFEST_VERSION = "whbzgXNjyF3i76FrZWgOyS.zeLe20a_e"
_manifest = None


def manifest():
    global _manifest
    if _manifest is None:
        with fsspec.open(BUCKET + "manifest.json?versionId=" + MANIFEST_VERSION, block_size=2**20) as f:
            _manifest = {x["path"]: x for x in json.loads(f.read())["files"]}
    return _manifest


def read(path):
    """The whole of one file of version 1, in memory, checked against the manifest's SHA-256."""
    entry = manifest()[path]
    url = BUCKET + urllib.parse.quote(path) + "?versionId=" + entry["s3VersionId"]
    for attempt in range(4):
        try:
            with fsspec.open(url, block_size=2**20) as f:
                b = f.read()
            break
        except Exception:
            if attempt == 3:
                raise
    assert base64.b64encode(hashlib.sha256(b).digest()).decode() == entry["sha256"], path
    return b


def paths(kind, suffix):
    """Files of one kind ("Uro", "ARM", "Quest") and suffix, by participant."""
    out = {}
    for p in sorted(manifest()):
        m = re.match(r"files/primary/sub-(\w+)/\1-(\w+)", p)
        if m and m.group(2) == kind and p.endswith(suffix):
            out.setdefault(m.group(1), []).append(p)
    return out


# ---------------------------------------------------------------- LabChart files

def _stream(b, name):
    found = []
    for m in re.finditer(re.escape(name.encode("utf-16le") + b"\0\0"), b):
        if m.start() + 96 <= len(b):
            start, size, end = struct.unpack("<QQQ", b[m.start() + 72:m.start() + 96])
            if 0 < start <= end < len(b) and 0 < size <= len(b):
                found.append((start, size))
    return found[-1]


def _streams(b):
    (s1, z1), (s2, z2) = _stream(b, "Map"), _stream(b, "Blocks_0")
    a = b.find(b"ADInstruments Chart Data") - 18
    sector, rest = divmod(a - 512, s1 - 2)
    assert rest == 0 and sector in (1024, 4096)
    o = 512 + (s2 - 2) * sector
    return b[a:a + z1], b[o:o + z2]


def _unpackbits(d):
    out, i = bytearray(), 0
    while i < len(d):
        c = d[i]
        if c < 128:
            out += d[i + 1:i + c + 2]
            i += c + 2
        else:
            out += d[i + 1:i + 2] * (257 - c)
            i += 2
    return bytes(out)


def _segment(blocks, off, n):
    size, _, neg, version = struct.unpack("<IIiI", blocks[off:off + 16])
    assert neg == -size and version in (0x104, 0x80000100)
    if version == 0x80000100:
        return np.frombuffer(blocks[off + 16:off + 16 + 2 * n], "<i2").astype(np.int64)
    u = np.frombuffer(_unpackbits(blocks[off + 20:off + 4 + size]), "u1")
    planes = np.unpackbits(u, bitorder="little").reshape(17, -1)[:, :n].astype(np.int64)
    mag = (planes[1:] * (1 << np.arange(16))[:, None]).sum(0)
    return np.cumsum(np.where(planes[0] == 1, -mag, mag))


def _records(m):
    """Start time, rate, length and comments of each recorded block."""
    out = []
    for x in re.finditer(rb"(?=(....)(....)\x03\x00\x00\x00(....))", m, re.S):
        k, neg, n0 = struct.unpack("<iiI", b"".join(x.groups()))
        if not (k > 0 and neg == -k and 0 < n0 <= 16000) or (out and x.start() < out[-1]["end"]):
            continue
        p, total, comments = x.start() + 8, 0, []
        for _ in range(k):
            tag, n, _, _, nc = struct.unpack("<IIIHH", m[p:p + 16])
            assert tag == 3
            p += 16
            for _ in range(nc):
                kind, zero, flag = struct.unpack("<HIH", m[p:p + 8])
                assert kind == 2 and zero == 0
                p += 8 + (16 if flag & 0x4000 else 0)
                _, _, pos, _, length, neg = struct.unpack("<IhHIii", m[p:p + 20])
                assert neg == -length
                p += 20
                comments.append((total + pos, m[p:p + 2 * length - 2].decode("utf-16le").strip()))
                p += 2 * length
            total += n
        h = m[max(0, x.start() - 110):x.start()]
        i = [i for i in range(len(h) - 15) if 1.4e9 < struct.unpack("<d", h[i:i + 8])[0] < 1.8e9][-1]
        out.append(dict(end=p, start=struct.unpack("<d", h[i:i + 8])[0],
                        rate=struct.unpack("<I", h[i - 8:i - 4])[0], n=total, comments=comments))
    return out


def _tables(m):
    out = []
    for x in re.finditer(rb"(?=\x01\x00.\x80\x00{8})", m, re.S):
        p = x.start()
        if p < 28:
            continue
        k, neg = struct.unpack("<Ii", m[p - 8:p])
        if k == -neg and k > 0 and p + 36 * k <= len(m):
            rows = [struct.unpack("<4sQIIffQ", m[p + 36 * i:p + 36 * i + 36]) for i in range(k)]
            if all(r[0] == rows[0][0] and r[1] == 0 and r[3] == 0 for r in rows):
                out.append((p, [(r[2], r[4], r[5], r[6]) for r in rows]))
    return out


def labchart(b):
    """Records of a LabChart file: start, rate, comments, and channels {name: loader}."""
    m, blocks = _streams(b)
    records, tables = _records(m), _tables(m)
    tail = m[tables[-1][0] + 36 * len(tables[-1][1]):]
    names = []
    for x in re.finditer(rb"\x01\x00\x00\x80(....)(....)", tail, re.S):
        n, neg = struct.unpack("<ii", x.group(1) + x.group(2))
        if neg == -n and n > 1:
            names.append(tail[x.end():x.end() + 2 * n - 2].decode("utf-16le"))
    prev, rec, last_ch, last, own = 0, -1, 99, None, {}
    for r in records:
        r["channels"] = {}
    for p, rows in tables:
        ctx = m[prev:p]
        ch = [struct.unpack("<I", y.group(1))[0] for y in
              re.finditer(rb".\x80\x03\x00\x00\x00(..\x00\x00)\x01\x00\x00\x00", ctx, re.S)][-1]
        scales = [struct.unpack("<dd", ctx[y.start() - 16:y.start()]) for y in
                  re.finditer(rb"\x00\xfe\xff\x46\x00\xfe\xff\xc6", ctx)]
        rec += ch <= last_ch
        last_ch, prev = ch, p + 36 * len(rows)
        if scales:
            own[ch] = scales[-1]
        # A channel stored without a scale refers to an earlier object: its own scale in an earlier
        # block or, for the beat channels of the Human NIBP device, that of channel 0. The notebook
        # checks the result against the waveform.
        nibp = names[ch] in ("Systolic", "Mean Arterial", "Diastolic", "Heart Rate")
        last = own.get(ch) or (own[0] if nibp else last)
        records[rec]["channels"].setdefault(names[ch], (rows, last))
    for r in records:
        r["blocks"] = blocks
    return records


def samples(record, name):
    rows, (gain, offset) = record["channels"][name]
    x = np.concatenate([_segment(record["blocks"], off, n) for n, _, _, off in rows])
    return (x + offset) * gain


def check_segments(records):
    """(segments, segments whose minimum or maximum differs from the stored ones)."""
    n = bad = 0
    for r in records:
        for rows, _ in r["channels"].values():
            for k, lo, hi, off in rows:
                v = _segment(r["blocks"], off, k)
                n += 1
                bad += v.min() != lo or v.max() != hi
    return n, bad


# ---------------------------------------------------------------- beats

# The reconstructed brachial waveform where the device gives it, else the finger waveform.
WAVES = ("reBAP NOVA", "Ch 2 Brachial reBAP Pro", "Brachial reBAP Pro", "MIDI reBAP", "Finger Pressure")


def beats(x, fs):
    """Beats of a pressure waveform: time (s), systolic, diastolic, heart rate, from peaks at least
    0.33 s apart and 12 mmHg prominent at 200 Hz [standard; checked against the device's beats]."""
    k = int(round(fs / 200))
    if k > 1:
        x, fs = x[:len(x) // k * k].reshape(-1, k).mean(1), fs / k
    if len(x) < 5 * fs:
        return np.zeros((0, 4))
    b, a = butter(3, 12 / (fs / 2))
    pk, _ = find_peaks(filtfilt(b, a, x), distance=int(0.33 * fs), prominence=12)
    if len(pk) < 3:
        return np.zeros((0, 4))
    sbp = [x[max(0, i - 3):i + 4].max() for i in pk]
    dbp = [x[max(0, i - int(0.45 * fs)):i + 1].min() for i in pk]
    return np.c_[pk / fs, sbp, dbp, 60 * fs / np.r_[np.nan, np.diff(pk)]]


def device_beats(record):
    """Beats of the Human NIBP device's own systolic, diastolic and heart rate channels."""
    s, d, h = (samples(record, c) for c in ("Systolic", "Diastolic", "Heart Rate"))
    k = min(map(len, (s, d, h)))
    s, d, h = s[:k], d[:k], h[:k]
    if k < 100:
        return np.zeros((0, 4))
    i = np.flatnonzero((np.diff(s) != 0) | (np.diff(d) != 0) | (np.diff(h) != 0))
    if len(i) == 0:
        return np.zeros((0, 4))
    i = i[np.r_[np.diff(i) > 20, True]] + 1
    return np.c_[i / 200, s[i], d[i], h[i]]


def good(b, limit=20.0):
    """Beats kept [assumption]: physiological values, and systolic within `limit` mmHg of the median
    of the 11 beats around it. The paper does not say how artefacts were removed."""
    if len(b) < 11:
        return np.zeros(len(b), bool)
    med = np.median(np.lib.stride_tricks.sliding_window_view(np.pad(b[:, 1], 5, mode="edge"), 11), axis=1)
    pp = b[:, 1] - b[:, 2]
    return ((pp > 15) & (pp < 150) & (b[:, 1] > 50) & (b[:, 1] < 300) & (b[:, 3] > 30)
            & (b[:, 3] < 180) & (np.abs(b[:, 1] - med) <= limit))


CUFF = re.compile(r"(?<!\d)(\d{2,3})\s*[/ ]\s*(\d{2,3})(?:\s*/\s*|\D+)(\d{2,3})(?!\d)")


def cuffs(comments):
    """Brachial cuff readings (t, SBP, DBP, HR) typed as comments, such as "122/74 71"."""
    out = []
    for t, text in comments:
        m = CUFF.search(text)
        if m:
            s, d, h = map(int, m.groups())
            if 50 <= s <= 260 and 25 <= d <= 180 and d < s and 30 <= h <= 180:
                out.append((t, s, d, h))
    return out


def session(files):
    """One participant's assessment: beats and comments in seconds from the first recorded block."""
    B, DEV, comments, blocks, seg = [], [], [], [], np.zeros(2, int)
    records = []
    for p in files:
        r = labchart(read(p))
        seg += check_segments(r)
        records += r
    records.sort(key=lambda r: r["start"])
    t0 = records[0]["start"]
    for r in records:
        dt = r["start"] - t0
        blocks.append((dt, dt + r["n"] / r["rate"]))
        comments += [(dt + s / r["rate"], c) for s, c in r["comments"]]
        wave = [w for w in WAVES if w in r["channels"]][0]
        x = samples(r, wave)
        fs = 200 if wave == "Finger Pressure" else r["rate"]
        if wave != "Finger Pressure":
            x = x * 100  # analogue output, 1 V per 100 mmHg (checked against the cuff readings)
        b = beats(x, fs)
        b[:, 0] += dt
        B.append(b)
        if "Systolic" in r["channels"]:
            d = device_beats(r)
            d[:, 0] += dt
            DEV.append(d)
    comments = [(t, c) for t, c in sorted(comments) 
                if not re.search(r"Human NIBP Nano Error|^\W*(start|end|stop) mbp|^\W*(start|end|stop) arm bp", c, re.I)]
    return dict(beats=np.concatenate(B), device=np.concatenate(DEV) if DEV else np.zeros((0, 4)),
                comments=comments, blocks=blocks, wave=wave, start=t0, segments=seg)


# ---------------------------------------------------------------- Laborie text files

def _clock(x):
    s = 0.0
    for part in x.split(":"):
        s = 60 * s + float(part)
    return s


def laborie(b):
    """Columns of a Laborie export at 10 Hz: {name: values}, with `t` in seconds.

    Two layouts: one table with a header, or one block per column ("Time\\t\\tPves"), where only
    some rows carry a time."""
    lines = b.decode("latin1").replace("\r", "").split("\n")
    heads = [i for i, x in enumerate(lines) if x.startswith("Time")]
    cols = {}
    for i, j in zip(heads, heads[1:] + [len(lines)]):
        names = [x for x in lines[i].split("\t")[1:] if x]
        if len(names) == 1 and names[0] not in ("Pves", "Pabd", "Inf Vol", "VH2O", "Void Vol", "Volume"):
            continue
        rows = [x.split("\t") for x in lines[i + 1:j] if x.strip()]
        at = [k for k, r in enumerate(rows) if r[0].strip()]
        t = np.interp(np.arange(len(rows)), at, [_clock(rows[k][0]) for k in at])
        grid = np.arange(0, t[-1], 0.1)
        for c, name in enumerate(names):
            v = np.array([float(r[-1] if len(names) == 1 else r[c + 1]) for r in rows])
            cols[name] = np.interp(grid, t, v)
    n = min(map(len, cols.values()))
    cols = {k: v[:n] for k, v in cols.items()}
    cols["t"] = np.arange(n) / 10
    cols["volume"] = cols["VH2O"] if "VH2O" in cols else cols.get("Inf Vol")
    return cols


# ---------------------------------------------------------------- events

START = re.compile(r"(start|resume|rersume|restart)\s*(new\s*)?(fill|pump)|10ml fill rate", re.I)
STOP = re.compile(r"(stop\w*|end)\s*(fill|pump)|pump stop|leak\s*-\s*stopped", re.I)
LAB_START = re.compile(r"(start|run) labori|start lab", re.I)
LAB_STOP = re.compile(r"sto\w* (labori|lab\b)", re.I)


def times(comments, pattern, exclude=None):
    return [t for t, c in comments if re.search(pattern, c) and not (exclude and re.search(exclude, c))]


def infusion(lab):
    """Seconds at which the infused volume first and last rises in a Laborie export."""
    on = np.flatnonzero(np.diff(lab["volume"]) > 0.02)
    return on[0] / 10, on[-1] / 10


def fills(ses, labs):
    """Fill periods (start, end), from the typed comments. A fill without a typed stop ends at the
    typed end of the Laborie recording or, without that, when the Laborie infusion ends; if that is
    not in the LabChart recording, at the first void attempt."""
    c = ses["comments"]
    starts, stops = times(c, START, STOP), times(c, STOP)
    lab_stops, voids = times(c, LAB_STOP), times(c, r"(?i)void attempt")
    starts = [t for i, t in enumerate(starts) if i == 0 or t - starts[i - 1] > 30]
    out = []
    for i, t in enumerate(starts):
        nxt = starts[i + 1] if i + 1 < len(starts) else np.inf
        end = [x for x in stops if t < x < nxt] or [x for x in lab_stops if t < x < nxt]
        if end:
            out.append((t, end[-1] if stops else end[0]))
        elif nxt == np.inf:
            a, b = infusion(labs[-1])
            e = t + b - (a if len(starts) == 1 else np.interp(t - starts[0], [0, b - a], [a, b]))
            if not any(x <= e <= y for x, y in ses["blocks"]):
                e = voids[0]
            out.append((t, e))
        else:
            out.append((t, nxt))
    a, b = infusion(labs[0])
    if len(out) == 1 and len(labs) == 1 and b - a > out[0][1] - out[0][0] + 60:
        out = [(out[0][1] - (b - a), out[0][1])]  # the start was typed late (A101)
    return out


def window(b, lo, hi):
    return b[(b[:, 0] >= lo) & (b[:, 0] <= hi)]


def rest(b, lo, hi, least=10):
    """Mean SBP, DBP and HR of a resting period; missing with fewer than `least` beats."""
    w = window(b, lo, hi)
    return w[:, 1:].mean(0) if len(w) >= least else np.full(3, np.nan)


def peak(b, lo, hi):
    """Time, SBP, DBP and HR of the beat with the highest SBP in a period [claims: the changes in DBP
    and HR are taken at the beat of maximum SBP]."""
    w = window(b, lo, hi)
    return w[np.argmax(w[:, 1])] if len(w) else np.full(4, np.nan)


INSERT = re.compile(r"insert\w*\s*cath|^insertion$|^insert$|insertcath", re.I)
EMG_END = re.compile(r"(stop\w*|end)\s*(emg|la\b|lab|labori)|laborie stop|^stop$", re.I)
ARM_START = re.compile(r"^(start|begin) arm$", re.I)
REMOVE = re.compile(r"remov\w*\s*(the\s*)?cath|cath\w*\s*remov", re.I)
EXPEL = re.compile(r"expul|explus|balloon exp", re.I)


def arm_periods(ses, insertion=180, removal=180):
    """Event periods of an anorectal manometry session, from the typed comments:
    insertion, pull-through, RAIR, sensation, expulsion, removal [paper: Methods, Data collection and
    analysis, paragraph 2: insertion and removal were "selected manually", the others came from
    Laborie comments, which are not in the export].

    [assumption] Without a typed insertion, the period starts `insertion` seconds before the first rest
    of the pull-through, or at the end of the EMG test where that is later, and ends at that rest. 180 s
    is the median time from a typed insertion to the pull-through, which the notebook prints. "Start
    arm", typed seconds before the pull-through in six sessions, tells its first rest from that of the
    EMG test, and does not mark the insertion. Removal runs from the end of the expulsion test to 60 s after its
    typed comment or, without one, for `removal` seconds. A stretch whose events were not typed is
    "unlabelled". The notebook varies both lengths.

    Returns [(period, start, end)], and whether insertion and removal were typed."""
    c, end = ses["comments"], ses["blocks"][-1][1]
    five = times(c, r"(?i)^\W*(5\s*cm|(rest\w*|squeeze)\s*5\s*cm)")[:1]
    rests = five or times(c, r"(?i)^\W*(\d\s*cm )?rest")
    ins = [t for t, x in c if INSERT.search(x) and (any(r > t for r in rests) or x == "insertion")
           and (not five or t < five[0])][:1]
    exp = [t for t in times(c, EXPEL) if t > (rests[0] if rests else 0)]
    if not exp:
        exp = [t for t in times(c, r"(?i)^(pushing|start)$") if t > max(times(c, r"(?i)sensation") + [end])] or \
              [t for t in times(c, r"(?i)^(pushing|start)$")
               if t > min([x for x in times(c, r"(?i)\bsensation|inserting air") if x > (rests + [0])[0]] + [end])][-1:]
    emg = [t for t in times(c, EMG_END) if any(r > t for r in rests)]
    if five:
        pull = five[0]
        emg = [t for t in emg if t < pull]
    else:
        began = [t for t in times(c, ARM_START) if any(r > t for r in rests)]
        after = (ins or sorted(emg + began)[:1] or [0])[0]
        pull = ([t for t in rests if t > after] or [None])[0]
    late = pull if pull is not None else (ins or [0])[0]
    sens = [t for t in times(c, r"(?i)sensation|FSF|^First Desire") if t > late]
    rair = [t for t in times(c, r"(?i)rair|insert\w* air|air inserting|^\W*\d+\s*cc|insert \d+cc")
            if t > late and (not sens or t < sens[0])]
    begin = ins[0] - 10 if ins else (max([t for t in emg if t < pull] + [pull - insertion]) if pull else None)
    last = [t for t in times(c, r"(?i)\bend\b|stop|unsuccess|negative") if exp and t > exp[0] + 5]
    last = last[0] if last else (min(exp[0] + 185, end) if exp else None)
    rem = [t for t in times(c, REMOVE) if last is None or t >= last - 1]
    stop = min(end, rem[0] + 60) if rem else (min(end, last + removal) if last else end)
    marks = [("insertion", begin), ("pull-through", pull), ("RAIR", rair[0] - 5 if rair else None),
             ("sensation", sens[0] if sens else None), ("expulsion", exp[0] if exp else None), ("removal", last)]
    if pull is None:
        marks.append(("unlabelled", begin + 130 if ins else ses["beats"][0, 0] + 60))
    marks = sorted([(n, t) for n, t in marks if t is not None], key=lambda x: x[1])
    return [(n, a, b) for (n, a), (_, b) in zip(marks, marks[1:] + [("", stop)])], bool(ins), bool(rem)


# ---------------------------------------------------------------- measures per participant

NAN3 = np.full(3, np.nan)
BASELINES = ("B1", "B2", "B3")
WAYS = ("main", "+30 s", "all beats", "device")
SENSATION = re.compile(r"sensation|desire|\burge\b|tolerance", re.I)


def _peaks(ses, lo, hi, limit):
    """The beat of maximum SBP between lo and hi: kept beats (main), the same to 30 s after the end,
    every detected beat (no artefact filter), and the device's own beats (filtered)."""
    raw, dev = ses["beats"], ses["device"]
    b, d = raw[good(raw, limit)], dev[good(dev, limit)]
    return {"main": peak(b, lo, hi), "+30 s": peak(b, lo, hi + 30),
            "all beats": peak(raw, lo, hi), "device": peak(d, lo, hi)}


def cmg(ses, labs, limit=20.0, length=60, start=30):
    """Measures of one bladder filling, with the limit of `good`, the length of B1 and B2 and that of B3.

    Baselines, each a mean over beats [claims: readings B1 to B3; assumption: their lengths]:
    B1 the 60 s before the Laborie recording or, if that is not typed, before the fill; B2 the first
    60 s of the recording; B3 the first 30 s of filling. `cuff` is the last brachial cuff reading
    before the fill [paper: Figure 6 legend, "brachial" values prior].
    The window of the maximum runs from the start of the first fill to the end of the last [claims].
    `clock` is the difference in seconds between the infusion in a single Laborie export and the typed
    fill, and `t_stop` the end of the last fill.
    """
    b, c = ses["beats"][good(ses["beats"], limit)], ses["comments"]
    periods = fills(ses, labs)
    lo, hi = periods[0][0], periods[-1][1]
    before = [t for t in times(c, LAB_START) if t <= lo and lo - t < 300]
    ref = before[-1] if before else lo
    cuff = [x[1:] for x in cuffs(c) if x[0] <= lo]
    base = dict(B1=rest(b, ref - length, ref), B2=rest(b, b[0, 0], b[0, 0] + length), B3=rest(b, lo, lo + start),
                cuff=np.array(cuff[-1], float) if cuff else NAN3)
    pks = _peaks(ses, lo, hi, limit)
    # the largest change in HR, from a running median of 11 beats, against missed beats [standard]
    h = np.median(np.lib.stride_tricks.sliding_window_view(np.pad(window(b, lo, hi)[:, 3], 5, mode="edge"), 11), 1)
    hr = {k: h[np.argmax(np.abs(h - v[2]))] - v[2] if np.isfinite(v[2]) else np.nan for k, v in base.items()}
    # Laborie recordings aligned at the start of infusion: maximum vesical pressure within the fills
    best = (np.nan, -np.inf)
    for i, lab in enumerate(labs):
        t = lab["t"] - infusion(lab)[0] + (periods[i][0] if len(labs) > 1 else lo)
        n = 21
        p = np.median(np.lib.stride_tricks.sliding_window_view(np.pad(lab["Pves"], n // 2, mode="edge"), n), 1)
        k = (t >= lo) & (t <= hi)  # a 2 s running median, against coughs [standard]
        if k.any() and p[k].max() > best[1]:
            best = (t[k][np.argmax(p[k])], p[k].max())
    clock = np.subtract(*infusion(labs[0])[::-1]) - (hi - lo) if len(labs) == 1 else np.nan
    sens = [t for t, x in c if SENSATION.search(x) and not re.search(r"(?i)void", x) and lo <= t <= hi + 5]
    return dict(base=base, peak=pks, hr_max=hr, window=(lo, hi), fills=len(periods), t_pves=best[0],
                pves=best[1], t_sens=sens, t_stop=hi, clock=clock, infused=sum(l["volume"].max() for l in labs), cuff_n=len(cuff))


def arm(ses, limit=20.0, length=60, insertion=180, removal=180):
    """Measures of one anorectal manometry session. Baselines as in `cmg`: B1 the 60 s before the EMG
    test or, without one, before insertion [claims: rest before insertion]; B2 the 60 s before the
    first rest of the pull-through [claims: the value after insertion]; `first` the first 60 s. Without
    enough beats B1 is `first`, and `fallback` is true."""
    b, c = ses["beats"][good(ses["beats"], limit)], ses["comments"]
    periods, typed_in, typed_out = arm_periods(ses, insertion, removal)
    lo, hi = periods[0][1], periods[-1][2]
    test = [t for t in times(c, r"(?i)(start|begin|run)\s*(emg|lab)") if t < lo]
    ref = min(test + [lo])
    pull = [a for n, a, _ in periods if n == "pull-through"]
    cuff = [x[1:] for x in cuffs(c) if x[0] <= lo]
    first = rest(b, b[0, 0], b[0, 0] + length)
    B1 = rest(b, ref - length, ref)
    base = dict(B1=B1 if np.isfinite(B1[0]) else first, B2=rest(b, pull[0] - length, pull[0]) if pull else NAN3,
                first=first, cuff=np.array(cuff[-1], float) if cuff else NAN3)
    if not pull and not np.isfinite(B1[0]):
        base["B1"] = NAN3
    fallback = bool(np.isfinite(base["B1"][0]) and not np.isfinite(B1[0]))
    pks = {n: peak(b, x, y) for n, x, y in periods}
    return dict(base=base, peak=_peaks(ses, lo, hi, limit), fallback=fallback, periods=periods, by_period=pks, typed_in=typed_in,
                typed_out=typed_out, event=max((v[1], n) for n, v in pks.items() if np.isfinite(v[1]))[1])


def change(measures, baseline="B1", way="main"):
    """{participant: change in SBP, DBP and HR at the beat of maximum SBP}, where both exist."""
    out = {s: m["peak"][way][1:] - m["base"][baseline] for s, m in measures.items()}
    return {s: v for s, v in out.items() if np.isfinite(v).all()}


# ---------------------------------------------------------------- symptoms

SYMPTOMS = {  # the six symptoms of the Figure 2 legend [claims], in the words of the typed comments
    "goosebumps": r"goose|piloerec|\bgb\b",  # "gb" is taken as goosebumps [assumption]
    "sweating": r"perspir|sweat", "flushing": r"flush|warm", "chills": r"chill",
    "tingling": r"tingl|tickl", "headache": r"headache|head (is |starting to )?hurt"}
OTHER = r"spasm|cramp|vision|pain|discomfort|shaking|\bAD\b|symptom"  # reading (d), any sign


REASONS = (("high SBP", r"high bp"), ("detrusor pressure", r"p ?det|detrusor"), ("leak", r"leak"),
           ("600 mL", r": (maximum )?volume|at 600"),
           ("maximum tolerable", r"sensation|capacity|urgency|desire|void attempt|fullness|spasm"))


def stop_reason(ses, end):
    """The reason typed with the comment that ends the last fill, and whether a leak was typed within
    15 s of it. The first pattern that matches counts, as only one reason is given per case."""
    near = [x for t, x in ses["comments"] if abs(t - end) <= 1.5 and re.search(r"stop|leak", x, re.I)]
    text = " ".join(near)
    typed = next((n for n, p in REASONS if re.search(p, text, re.I)), None)
    return typed, any(re.search(r"\bleak", x, re.I) and abs(t - end) <= 15 for t, x in ses["comments"]), text


def symptoms(comments, other=False):
    p = dict(SYMPTOMS, other=OTHER) if other else SYMPTOMS
    return sorted(n for n, r in p.items() if any(re.search(r, c, re.I) for _, c in comments))


# ---------------------------------------------------------------- questionnaires

FORM = "B208"  # an unmarked example of the printed item, from the dataset itself
WORDS = {"Perspiration": (448, 555), "Piloerection": (581, 687), "Headache": (713, 802), "Chills": (820, 874)}
PHRASES = {"cramping": (401, 716, 780), "muscle spasms": (735, 965, 780), "leg spasms": (166, 430, 804)}


def form_pages(b):
    """The page with the item on awareness of the need to empty the bladder and the one on the need
    to defecate, as ink (0 to 255) at 150 dpi."""
    import pymupdf
    d = pymupdf.open(stream=b, filetype="pdf")
    text = [p.get_text() for p in d]
    bowel = ([i for i, t in enumerate(text) if re.search(r"(?i)need to defec", t)] + [2])[0]
    out = []
    for i in (0, bowel):
        x = d[i].get_pixmap(dpi=150, colorspace=pymupdf.csGRAY)
        out.append(255 - np.frombuffer(x.samples, "u1").reshape(x.h, x.stride)[:, :x.w].astype(float))
    return out


def marks(path):
    """`awareness` of both items of one participant's questionnaire."""
    global _ref
    if _ref is None:
        _ref = form_pages(read(paths("Quest", ".pdf")[FORM][0]))[0]
    return [awareness(p, _ref) for p in form_pages(read(path))]


_ref = None


def _match(im, t):
    from scipy.ndimage import gaussian_filter
    from scipy.signal import fftconvolve
    im, t = gaussian_filter(im, 1.5), gaussian_filter(t, 1.5)
    z, one = t - t.mean(), np.ones_like(t)
    m, q = fftconvolve(im, one, "valid"), fftconvolve(im**2, one, "valid")
    r = fftconvolve(im, z[::-1, ::-1], "valid") / np.sqrt(np.maximum(q - m * m / t.size, 1) * (z**2).sum())
    return np.unravel_index(r.argmax(), r.shape)


def awareness(page, ref):
    """The marks on the awareness item: ink inside the "Indirect" box (share of its pixels), and for
    each autonomic word and each other indicator (PHRASES) the share of 24 directions around it that
    hold ink the printed form does not have (a circle covers most of them). `item` is the picture of
    the item. `ref` is the unmarked form's page."""
    from scipy.ndimage import maximum_filter
    y, x = _match(page[380:980, 100:1070], ref[760:860, 160:980])
    y, x = y + 380 - 760, x + 100 - 160

    def patch(a, b, c, d):
        top, left = max(0, y + b - 10), max(0, x + a - 30)
        s = page[top:y + d + 10, left:x + c + 30]
        i, j = _match(s, ref[b:d, a:c])
        return s[i:i + d - b, j:j + c - a], ref[b:d, a:c]

    box = patch(158, 782, 271, 814)[0][9:21, 13:25]
    out = {"box": (box > 100).mean()}
    for w, (a, c, b) in {**{w: (*v, 804) for w, v in WORDS.items()}, **PHRASES}.items():
        p, t = patch(a - 12, b, c + 12, b + 36)
        i, j = np.nonzero((p > 90) & ~(maximum_filter(t, 7) > 60))
        h, l = p.shape
        ang = np.arctan2((i - h / 2) / (h / 2), (j - l / 2) / (l / 2))
        out[w] = len(set(((ang + np.pi) / (2 * np.pi) * 24).astype(int) % 24)) / 24
    out["item"] = (255 - page[max(0, y + 754):y + 864, max(0, x + 150):x + 1130]).astype("u1")
    return out


# ---------------------------------------------------------------- statistics [paper: Methods, last paragraph]

def brown_mood(groups):
    """Brown-Mood median test as in SAS NPAR1WAY: counts above the pooled median, chi-square with the
    exact (N - 1) variance."""
    x = np.concatenate(groups)
    med, n = np.median(x), len(x)
    above = np.array([(g > med).sum() for g in groups])
    size = np.array([len(g) for g in groups])
    p = above.sum() / n
    chi = (n - 1) / n * ((above - size * p) ** 2 / (size * p * (1 - p))).sum()
    return chi, chi2.sf(chi, len(groups) - 1)


def group_test(groups, normality="N1"):
    """(test, p, smallest Shapiro-Wilk p): t-test or analysis of variance when normal, else Brown-Mood.
    N1 tests the whole outcome, N2 each group of three or more [claims]."""
    groups = [np.asarray(g, float) for g in groups]
    parts = [np.concatenate(groups)] if normality == "N1" else [g for g in groups if len(g) > 2]
    sw = min(shapiro(g).pvalue for g in parts)
    if sw < 0.05:
        return "Brown-Mood", brown_mood(groups)[1], sw
    if len(groups) == 2:
        return "t-test", ttest_ind(*groups).pvalue, sw
    return "ANOVA", f_oneway(*groups).pvalue, sw


# ---------------------------------------------------------------- participants

def participants():
    """subjects.xlsx, with the three level and grade values in which Table 1 of the paper differs
    [claims: the grade and level columns of Table 1 decide]."""
    import io
    import pandas as pd
    d = pd.read_excel(io.BytesIO(read("files/subjects.xlsx")))
    d.index = d["subject id"].str.replace("sub-", "")
    d = d.rename(columns={"Neuro level": "level", "AIS grade": "ais"})
    d["level_file"], d["ais_file"] = d["level"], d["ais"]
    for s, (level, ais) in TABLE1.items():
        d.loc[s, ["level", "ais"]] = level, ais
    d["group"] = [level_group(x) for x in d["level"]]
    d["group_file"] = [level_group(x) for x in d["level_file"]]
    return d


TABLE1 = {"B213": ("C4", "B"), "C193": ("C4", "C"), "B238": ("C5", "C")}  # [paper: Table 1]
GROUPS = ("C2-C4", "C5-C8", "T1-T5", "T6-L3")


def level_group(x):
    r, n = x[0], int(x[1:])
    return GROUPS[0] if r == "C" and n <= 4 else GROUPS[1] if r == "C" else GROUPS[2] if r == "T" and n <= 5 else GROUPS[3]


def load_all():
    """Every session, bladder pressure recording and questionnaire, reduced as they load, with three
    processes. Returns (bladder sessions, anorectal sessions, Laborie recordings, questionnaire marks)."""
    from concurrent.futures import ProcessPoolExecutor
    uro, ano, lab, quest = (paths("Uro", ".adicht"), paths("ARM", ".adicht"), paths("Uro", ".txt"),
                            paths("Quest", ".pdf"))
    with ProcessPoolExecutor(3) as ex:
        u, a = ex.map(session, uro.values()), ex.map(session, ano.values())
        l, q = ex.map(_labs, lab.values()), ex.map(marks, [p[0] for p in quest.values()])
        return dict(zip(uro, u)), dict(zip(ano, a)), dict(zip(lab, l)), dict(zip(quest, q))


def _labs(files):
    return [laborie(read(p)) for p in files]
