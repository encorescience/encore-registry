"""Loading and measures for CRCNS:am-2 (Crandall, Aoki & Nick 2007).

Where each parameter comes from. "Methods CPA n" is Methods, Chronic population analysis,
paragraph n, of the paper; "O1" to "O8" are the open points of claims/crandall-2007.yaml.

  song envelope        1 to 8 kHz band-pass, rectify, 50 Hz low-pass (Methods CPA 4)
  neural envelope      300 to 6,000 Hz band-pass, rectify, 50 Hz low-pass (Methods CPA 5)
  filters              FIR, Hamming window ("fixed-impulse response hamming", Methods CPA 4)
  low-pass order       not in the paper (O3). LONG = 2940 (transition about 50 Hz wide), LONGER =
                       5880, and LAB = 256, the order in the laboratory's findvocs2.m (ToolBox.zip)
  band-pass order      256, as in findvocs2.m, for every reading
  zero phase           the filter delay is removed, as findvocs2.m does
  burst                a continuous period above the mean of the day's motif activity (Methods CPA 5)
  canonical motifs     ASSUMPTION (O1), see MOTIFS
  peak cut             O2, see the notebook
  reference            O4, both readings: wire minus reference ("d") and wire as stored ("w")
  burst rate           bursts per motif duration (O5 a) in the primary reading; 1 / onset interval is shown
  envelope step        40 samples (0.91 ms), a standard choice; threshold crossings are interpolated
  entropy variance     Wiener entropy as in Sound Analysis Pro: 9.27 ms windows, 1 ms step, 1,024-point
                       FFT, two Slepian tapers, log of geometric over arithmetic mean power. A
                       reimplementation, with the band 0.4 to 8.6 kHz (standard choice).
"""
import io, re, struct, zipfile, zlib, datetime
from multiprocessing import get_context
import fsspec
import numpy as np
import scipy.io as sio
from scipy.signal import firwin, oaconvolve
from scipy.signal.windows import dpss

BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/am-2/"
FS, DOWN = 44100, 40
FE = FS / DOWN
LONG, LONGER, LAB = 2940, 5880, 256
ORDERS = {"long": LONG, "longer": LONGER, "lab": LAB}

# From the data description (docs/crcns-am2-data-description.pdf): zips, good electrodes, date of
# hatching (a: arrival, so age is a minimum), surgery date. The year of each recording is not in the
# file names; it is the one that puts the recording after the surgery.
BIRDS = {
    "blk161": dict(zips=["blk161"], el=[2], hatch="2005-08-19", arrival=True, surgery="2006-03-01", group="adult"),
    "o222": dict(zips=["Orange222"], el=[1, 2], hatch="2005-08-05", arrival=False, surgery="2005-09-28", group="adult"),
    "r87": dict(zips=["r87"], el=[1, 2], hatch="2005-08-27", arrival=False, surgery="2005-11-14", group="adult"),
    "w293": dict(zips=["White293"], el=[2], hatch="2005-03-03", arrival=True, surgery="2005-09-08", group="adult"),
    "bu15": dict(zips=["Blue15"], el=[2], hatch="2005-09-26", arrival=False, surgery="2005-11-29", group="juvenile"),
    "bu46": dict(zips=["bu46"], el=[2], hatch="2005-11-04", arrival=False, surgery="2006-01-05", group="juvenile"),
    "bu57": dict(zips=["bu57"], el=[2], hatch="2005-11-30", arrival=False, surgery="2006-01-18", group="juvenile"),
    "bu70": dict(zips=["Blue70_1", "Blue70_2", "Blue70_3"], el=[2], hatch="2006-01-14", arrival=False, surgery="2006-03-23", group="juvenile"),
    "bu81": dict(zips=["bu81"], el=[1, 2], hatch="2005-12-16", arrival=False, surgery="2006-02-17", group="juvenile"),
}

# ASSUMPTION (O1): the canonical motifs, picked by eye on sonograms of the bird's oldest day with song.
# Rule: the syllable sequence the bird repeats, without the introductory notes, with about 15 ms of
# margin. blk161, bu46 and bu70 follow the sonograms of Figures 2B, 2A and 3A (about 0.87, 0.63 and
# 0.69 s by the scale bars). A second candidate cuts the sequence at another plausible boundary.
# (file name, start s, end s); "syl" is the longest syllable, in seconds from the start of motif 1.
MOTIFS = {
    "blk161": [("sng080046_0308v5", 0.46, 1.32), ("sng080046_0308v5", 0.60, 1.29)],
    "o222": [("sng121630_0420v2", 1.80, 2.55), ("sng121630_0420v2", 1.91, 2.55)],
    "r87": [("sng162610_0119v8", 0.58, 1.33), ("sng162042_0119v6", 1.03, 1.96)],
    "w293": [("sng081308_0920v6", 1.81, 2.46), ("sng081308_0920v6", 1.02, 1.79)],
    "bu15": [("sng174737_1230v3", 0.89, 1.48), ("sng174737_1230v3", 0.89, 1.60)],
    "bu46": [("sng081033_0113v3", 0.73, 1.36), ("sng081033_0113v3", 0.73, 1.23)],
    "bu57": [("sng174255_0207v1", 1.77, 2.49), ("sng174255_0207v1", 2.02, 2.49)],
    "bu70": [("sng150653_0505v1", 1.10, 1.78), ("sng150653_0505v1", 0.93, 1.78)],
    "bu81": [("sng130202_0318v2", 1.06, 1.72), ("sng130202_0318v2", 1.06, 1.54)],
}

# ASSUMPTION: the longest syllable of motif 1 (start, end in s), the one tracked for entropy variance (Methods,
# Behavioral analysis). The windows were set by hand on the sonogram of motif 1. For bu70 it has the shape of the insets of Figure 4A.
SYLLABLE = {"bu70": (.275, .485), "bu81": (.30, .48), "bu46": (.215, .485), "bu57": (.01, .205), "bu15": (.35, .575)}

# The two picks of each juvenile are cut from the same song: how much later motif 1 starts than motif 2, in s.
SHIFT = {b: MOTIFS[b][0][1] - MOTIFS[b][1][1] for b in SYLLABLE}


def members(zipname):
    """Every .mat member of a zip: (name, true offset, compressed size, method, crc).

    The zips over 4 GB have 32-bit offsets that wrapped, with no zip64 records, so zipfile alone
    cannot read them. The members are in file order, so each fall in the stored offset is a wrap."""
    f = fsspec.open(BUCKET + zipname + ".zip", block_size=2**20).open()
    e = zipfile._EndRecData(f)
    concat = e[9] - e[5] - e[6]           # what zipfile added to every stored offset
    out, k, prev = [], 0, -1
    for i in zipfile.ZipFile(f).infolist():
        stored = (i.header_offset - concat) % 2**32
        k += stored < prev
        prev = stored
        if i.filename.endswith(".mat") and "__MACOSX" not in i.filename:
            off = stored + k * 2**32
            # Orange222.zip lacks 20 MiB inside its members 119 to 134; those after it sit 20 MiB earlier
            if concat < 0 and off > GAP_AFTER:
                off += concat
            out.append((i.filename, off, i.compress_size, i.compress_type, i.CRC))
    return out


GAP_AFTER = 156465164                     # stored offset of the last readable header before the gap


def fetch(url, mem):
    """Read consecutive members as one range request and unpack them in memory."""
    a, b = mem[0][1], mem[-1][1] + mem[-1][2] + 430
    a = max(a, 0)
    buf = fsspec.filesystem("http").cat_file(url, start=a, end=b)
    out = []
    for name, off, csize, method, crc in mem:
        p, d = off - a, None
        if buf[p:p + 4] == b"PK\x03\x04":
            n, x = struct.unpack("<HH", buf[p + 26:p + 30])
            raw = buf[p + 30 + n + x:p + 30 + n + x + csize]
            try:
                raw = zlib.decompress(raw, -15) if method == 8 else raw
                if zlib.crc32(raw) == crc:
                    m = sio.loadmat(io.BytesIO(raw))
                    d = {k: m[k].ravel() for k in ("e1", "e2", "e3", "ref", "sng") if k in m}
            except Exception:
                d = None
        out.append((name, d))
    return out


def when(name):
    """(month-day, folder, file stem) of a member."""
    parts = name.split("/")
    stem = parts[-1][:-4]
    return stem.split("_")[1][:4], parts[-2], stem


def date_of(bird, md):
    s = datetime.date.fromisoformat(BIRDS[bird]["surgery"])
    d = datetime.date(s.year, int(md[:2]), int(md[2:]))
    return d if d >= s else datetime.date(s.year + 1, int(md[:2]), int(md[2:]))


def age(bird, md):
    return (date_of(bird, md) - datetime.date.fromisoformat(BIRDS[bird]["hatch"])).days


def implant_day(bird, md):
    return (date_of(bird, md) - datetime.date.fromisoformat(BIRDS[bird]["surgery"])).days


# ---------------------------------------------------------------- filters and envelopes
_BP = {b: firwin(257, b, pass_zero=False, fs=FS, window="hamming") for b in [(1000, 8000), (300, 6000)]}
_LP = {k: firwin(n + 1, 50, fs=FS, window="hamming") for k, n in ORDERS.items()}


def bandpass(x, band):
    x = np.asarray(x, np.float32)
    return oaconvolve(x - x.mean(), _BP[band].astype(np.float32), mode="same")


def smooth(rect, order):
    """Zero-phase low-pass of a rectified signal, read out every DOWN samples."""
    return oaconvolve(np.asarray(rect, np.float32), _LP[order].astype(np.float32), mode="same")[::DOWN]


def song_env(sng):
    return smooth(np.abs(bandpass(sng, (1000, 8000))), "long")


def ncc(env, tmpl):
    """Pearson correlation of the template with every stretch of env of its length."""
    n = len(tmpl)
    if len(env) < n:
        return np.zeros(0)
    t = tmpl - tmpl.mean()
    t = t / np.sqrt((t**2).sum())
    num = np.correlate(env.astype(float), t, "valid")
    c1 = np.r_[0, np.cumsum(env, dtype=float)]
    c2 = np.r_[0, np.cumsum(env.astype(float)**2)]
    v = (c2[n:] - c2[:-n]) - (c1[n:] - c1[:-n])**2 / n
    return num / np.sqrt(np.maximum(v, 1e-9))


def peaks(r, sep, floor):
    """Local maxima above floor, the highest first, none closer than sep."""
    if len(r) < 3:
        return []
    k = np.flatnonzero((r[1:-1] >= r[:-2]) & (r[1:-1] > r[2:]) & (r[1:-1] >= floor)) + 1
    out = []
    for i in k[np.argsort(-r[k])]:
        if all(abs(i - j) >= sep for j in out):
            out.append(int(i))
    return sorted(out)


# ---------------------------------------------------------------- Sound Analysis features
_WIN, _HOP, _NFFT = 409, 44, 1024
_TAP = dpss(_WIN, 1.5, 2)
_F = np.fft.rfftfreq(_NFFT, 1 / FS)
_BAND = (_F >= 400) & (_F <= 8600)


def spectra(x):
    x = np.asarray(x, float)
    n = (len(x) - _WIN) // _HOP + 1
    fr = np.lib.stride_tricks.sliding_window_view(x, _WIN)[::_HOP][:n]
    return [np.fft.rfft(fr * t, _NFFT) for t in _TAP]


def wiener(S):
    P = sum(np.abs(s)**2 for s in S)[:, _BAND] + 1e-6
    return np.log(P).mean(1) - np.log(P.mean(1))


def features(x):
    """Per ms: Wiener entropy, frequency modulation, mean frequency, amplitude modulation, goodness,
    and power in dB (used only to leave out silence)."""
    S = spectra(x)
    P = sum(np.abs(s)**2 for s in S)[:, _BAND] + 1e-6
    ent = np.log(P).mean(1) - np.log(P.mean(1))
    a, b = S[0][:, _BAND], S[1][:, _BAND]
    dt = -(a.real * b.real + a.imag * b.imag)      # time derivative of the multitaper spectrum
    df = a.imag * b.real - a.real * b.imag         # frequency derivative
    fm = np.degrees(np.arctan2(np.sqrt((dt**2).sum(1)), np.sqrt((df**2).sum(1)) + 1e-9))
    mf = (P * _F[_BAND]).sum(1) / P.sum(1)
    am = dt.sum(1) / P.sum(1)
    D = df / np.sqrt((df**2).mean(1, keepdims=True) + 1e-9)
    good = np.abs(np.fft.rfft(D, axis=1))[:, 20:].max(1)   # peak of the derivative cepstrum
    return np.c_[ent, fm, mf, am, good, 10 * np.log10(P.sum(1))].astype(np.float32)


# ---------------------------------------------------------------- one pass over the files
def _job(a):
    """Everything kept from a run of files of one bird."""
    bird, url, mem, tm, syl, opt = a
    B = BIRDS[bird]
    out = []
    for name, d in fetch(url, mem):
        md, folder, stem = when(name)
        rec = dict(name=stem, folder=folder, md=md, ok=d is not None)
        out.append(rec)
        if d is None or len(d.get("sng", ())) < 6000:
            rec["ok"] = False
            continue
        sng = d["sng"]
        rec["dur"] = len(sng) / FS
        rec["refsd"] = float(np.std(d["ref"].astype(float)))
        se = song_env(sng)
        rec["hits"] = []
        found = []
        for c, t in enumerate(tm):
            r = ncc(se, t)
            for i in peaks(r, len(t) // 2, opt["floor"]):
                found.append((c, i, float(r[i]), len(t)))
        # neural envelopes, only when something needs them; the RMS in silence for every recording
        cut = opt["silence"]
        pads = md in opt["pads"]
        ne = {}
        ref = d["ref"].astype(np.float32)
        for e in B["el"]:
            w = d["e%d" % e].astype(np.float32)
            for rn, x in (("d", w - ref), ("w", w)):
                a_ = np.abs(bandpass(x, (300, 6000)))
                for o in (("long", "longer", "lab") if rn == "d" else ("long", "longer")):
                    if found or (pads and o == "long"):
                        ne[e, rn, o] = smooth(a_, o)
                rec.setdefault("raw", {})[e, rn] = _pads(x, a_, se, cut)
        for c, i, r, n in found:
            h = dict(c=c, i=i, r=r)
            h["ne"] = {k: ne[k][i:i + n] for k in ne if c == 0 or k[2] != "lab"}
            if syl is not None:
                h["ev"] = _ev(sng, se, i, [v + SHIFT[bird] * c for v in syl])
            if c == 0:
                h["se"] = se[i:i + n].astype(np.float16)
                h["feat"] = features(sng[i * DOWN:(i + n) * DOWN]).astype(np.float16)
            rec["hits"].append(h)
        if pads:
            rec["edge"] = _edges(se, ne, cut)
        rec["maxsil"] = _longest(se < cut) / FE
    return out


def _longest(b):
    k = np.flatnonzero(np.diff(np.r_[0, b.astype(int), 0]))
    return int((k[1::2] - k[::2]).max()) if len(k) else 0


def _ev(sng, se, i, syl):
    """Entropy variance and mean entropy of the tracked syllable in the motif that starts at i."""
    a, b = i + int((syl[0] - .015) * FE), i + int((syl[1] + .015) * FE)
    w = se[max(a, 0):b]
    k = np.flatnonzero(w > 0.1 * w.max())
    a = max(a, 0)
    x = sng[(a + k[0]) * DOWN:(a + k[-1] + 1) * DOWN]
    if len(x) < 40 * 44:
        return (np.nan, np.nan, np.nan)
    e = wiener(spectra(x))
    return float(e.var()), float(e.mean()), len(x) / FS


def _voc(se, cut):
    k = np.flatnonzero(se >= cut)
    return (k[0], k[-1]) if len(k) else None


def _edges(se, ne, cut):
    """Neural envelope 0.5 s before the first sound and after the last, with 0.1 s inside the song."""
    p, q = int(.5 * FE), int(.1 * FE)
    # the file is song with 0.5 s of padding, so the first sound after 0.45 s starts the song
    s = int(.45 * FE)
    v = _voc(se[s:len(se) - s], cut)
    if v is None:
        return None
    on, off = v[0] + s, v[1] + s
    out = {}
    for k, y in ne.items():
        if k[2] != "long":
            continue
        pre, post = np.full(p + q, np.nan, np.float32), np.full(p + q, np.nan, np.float32)
        a = y[max(0, on - p):on + q]; pre[p + q - len(a):] = a
        b = y[off - q:off + p]; post[:len(b)] = b
        m = np.convolve(y, np.ones(q) / q, "valid")
        sil = se < cut
        out[k[:2]] = (pre, post, float(y[sil].mean()) if sil.any() else np.nan, float(m.min()))
    return dict(env=out, pre_silent=bool((se[max(0, on - p):on] < cut).all()),
                post_silent=bool((se[off + 1:off + p] < cut).all()), on=on, off=off)


def _pads(x, a_, se, cut):
    """RMS of the longest silent stretch, in raw counts: as acquired, and 300 to 6,000 Hz."""
    b = se < cut
    k = np.flatnonzero(np.diff(np.r_[0, b.astype(int), 0]))
    if not len(k):
        return None
    j = np.argmax(k[1::2] - k[::2])
    s, e = k[2 * j] * DOWN, k[2 * j + 1] * DOWN
    v = x[s:e]
    return (e - s) / FS, float(np.sqrt(np.mean((v - v.mean())**2))), float(np.sqrt(np.mean(a_[s:e]**2)))


def chunks(mem, size=24e6):
    out, cur, tot = [], [], 0
    for m in mem:
        if cur and (tot + m[2] > size or m[1] < cur[-1][1] or m[1] - cur[-1][1] > 4e7):
            out.append(cur); cur, tot = [], 0
        cur.append(m); tot += m[2]
    return out + ([cur] if cur else [])


def template(bird, c, index):
    """Song envelope of a canonical motif."""
    stem, a, b = MOTIFS[bird][c]
    z, m = next((z, m) for z, m in index if m[0].endswith("/" + stem + ".mat"))
    d = fetch(BUCKET + z + ".zip", [m])[0][1]
    e = song_env(d["sng"])
    return e[int(a * FE):int(b * FE)], d["sng"][int(a * FS):int(b * FS)]


def index():
    """Members of every zip, by bird: [(zip, member)], in time order within each zip."""
    from concurrent.futures import ThreadPoolExecutor
    zs = [(b, z) for b in BIRDS for z in BIRDS[b]["zips"]]
    with ThreadPoolExecutor(len(zs)) as p:
        got = list(p.map(lambda a: members(a[1]), zs))
    out = {b: [] for b in BIRDS}
    for (b, z), m in zip(zs, got):
        out[b] += [(z, x) for x in m]
    return out


def load(birds, idx, tm, floor=0.6, procs=12):
    """One pass over every file of the birds. Several processes, since most of the wait is network."""
    jobs = []
    for b in birds:
        days = sorted({when(m[0])[0] for _, m in idx[b]}, key=lambda d: date_of(b, d))
        opt = dict(floor=floor, silence=0.05 * float(np.percentile(tm[b][0][0], 95)), pads=set(days[:PAD_DAYS]))
        for z in BIRDS[b]["zips"]:
            for c in chunks([m for y, m in idx[b] if y == z]):
                jobs.append((b, BUCKET + z + ".zip", c, [t[0] for t in tm[b]], SYLLABLE.get(b), opt))
    out = {b: [] for b in birds}
    with get_context("spawn").Pool(procs) as p:
        for j, part in zip(jobs, p.imap(_job, jobs)):
            out[j[0]] += part
    return out


PAD_DAYS = 6                              # the youngest days read for the envelope around songs


# ---------------------------------------------------------------- bursts
def bursts(y, thr):
    """Bursts of one motif: (onsets, durations, cut) in seconds, crossings interpolated.
    cut marks bursts that run into the edge of the motif."""
    up = y > thr
    d = np.diff(up.astype(int))
    on, off = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
    ton = on + (thr - y[on]) / (y[on + 1] - y[on])
    tof = off + (y[off] - thr) / (y[off] - y[off + 1])
    cut0, cut1 = bool(up[0]), bool(up[-1])
    if cut0:
        ton = np.r_[0.0, ton]
    if cut1:
        tof = np.r_[tof, len(y) - 1.0]
    cut = np.zeros(len(ton), bool)
    if len(cut):
        cut[0] |= cut0; cut[-1] |= cut1
    return ton / FE, (tof - ton) / FE, cut


def burst_table(Y, thr="mean"):
    """Per-motif burst measures of one day. Y is motifs x time; the threshold is the day's."""
    t = {"mean": Y.mean(), "median": np.median(Y), "mean+sd": Y.mean() + Y.std()}[thr]
    T = Y.shape[1] / FE
    rows, alldur, alldur_in = [], [], []
    for y in Y:
        on, du, cut = bursts(y, t)
        inn = du[~cut]
        rows.append((du.mean() if len(du) else np.nan, inn.mean() if len(inn) else np.nan, len(du) / T,
                     len(inn) / T, 1 / np.diff(on).mean() if len(on) > 1 else np.nan))
        alldur.append(du); alldur_in.append(inn)
    r = np.array(rows)
    return dict(dur=r[:, 0], dur_in=r[:, 1], rate=r[:, 2], rate_in=r[:, 3], rate_ioi=r[:, 4],
                all=np.concatenate(alldur), all_in=np.concatenate(alldur_in))


# ---------------------------------------------------------------- selection
def motifs(bird, recs):
    """Flat list of motif matches. ok[e] is the validity of electrode e in that file.

    ASSUMPTION: the paper gives no rule for dead or overloaded recordings. A match is used for an
    electrode when the SD of the reference and the electrode's mean envelope are within a factor of 3
    of their medians over the bird. Sessions labelled "female" are left out, since every recording of
    the paper was made in the absence of a female (Methods, Subjects)."""
    out = []
    for x in recs:
        if x["ok"] and "female" not in x["folder"]:
            for h in x["hits"]:
                out.append(dict(h, md=x["md"], folder=x["folder"], refsd=x["refsd"], name=x["name"]))
    lvl = {e: np.array([h["ne"][e, "d", "long"].mean() for h in out]) for e in BIRDS[bird]["el"]}
    ref = np.array([h["refsd"] for h in out])
    good = lambda v: (v > np.median(v) / 3) & (v < np.median(v) * 3)
    g = {e: good(v) & good(ref) for e, v in lvl.items()}
    for i, h in enumerate(out):
        h["ok"] = {e: bool(g[e][i]) for e in g}
    return out


def days_of(bird, M, e, cut, c=0, minn=1, valid=True):
    n = {}
    for h in M:
        if h["c"] == c and h["r"] >= cut and (h["ok"][e] or not valid):
            n[h["md"]] = n.get(h["md"], 0) + 1
    return sorted([d for d in n if n[d] >= minn], key=lambda d: date_of(bird, d))


def day_table(M, md, e, cut, c=0, ref="d", order="long", thr="mean", valid=True, folder=None, split=None):
    """Burst measures of one day. With split (an hour), the recordings before and from that hour each get their
    own threshold (used for Blue-70 at 99 days, whose electrode level steps up at 14 h)."""
    H = [h for h in M if h["md"] == md and h["c"] == c and h["r"] >= cut
         and (h["ok"][e] or not valid) and (folder is None or h["folder"].startswith(folder))]
    if split is not None:
        late = [int(h["name"][3:5]) >= split for h in H]
        T = [burst_table(np.array([h["ne"][e, ref, order] for h, l in zip(H, late) if l == v]), thr) for v in (False, True)]
        return {k: np.concatenate([t[k] for t in T]) for k in T[0]}
    return burst_table(np.array([h["ne"][e, ref, order] for h in H]), thr) if H else None


def electrode(bird, M, e, cut, which="young", minn=1, c=0, ages=None, **k):
    """One electrode's burst measures: ms for durations and Hz for rates, with days and motif count.
    ages = (first, last) keeps only the days on which the bird was that old."""
    ds = [d for d in days_of(bird, M, e, cut, c, minn) if ages is None or ages[0] <= age(bird, d) <= ages[1]]
    ds = ds[:1] if which == "young" else ds
    if not ds:
        return None
    T = [day_table(M, d, e, cut, c, **k) for d in ds]
    v = {m: float(np.nanmean(np.concatenate([t[m] for t in T]))) for m in T[0]}
    for m in ("dur", "dur_in", "all", "all_in"):
        v[m] *= 1e3
    return dict(v, n=sum(len(t["dur"]) for t in T), days=ds)


# ---------------------------------------------------------------- song similarity
def scale_features(F):
    """Median and MAD of each feature over a list of motifs."""
    A = np.concatenate(F).astype(float)
    m = np.median(A, 0)
    return m, np.median(np.abs(A - m), 0) + 1e-9


def prepare(f, scale):
    """Features every 2 ms: entropy, FM, mean frequency and goodness, scaled; and whether the frame is sound
    (within 30 dB of the motif's loudest frame). Amplitude modulation is left out: with it, motifs of
    one bird were told from those of other birds less well."""
    f = f.astype(float)
    z = ((f[:, :5] - scale[0][:5]) / scale[1][:5])[::2][:, [0, 1, 2, 4]]
    return z, (f[:, 5] > f[:, 5].max() - 30)[::2]


def best_match(A, B, w=25):
    """For each 50 ms stretch of A that is at least 80% sound, its smallest mean squared feature
    distance to any stretch of B. w = 25 frames of 2 ms is 50 ms, the interval of Sound Analysis Pro."""
    (A, sa), (B, _) = A, B
    D = ((A[:, None] - B[None])**2).mean(2)
    n, m = len(A) - w + 1, len(B) - w + 1
    S = np.zeros((n, m))
    for k in range(w):
        S += D[k:k + n, k:k + m]
    c = np.r_[0, np.cumsum(sa.astype(float))]
    return (S.min(1) / w)[(c[w:] - c[:-w]) / w >= .8]


def _sim(a):
    """Mean percentage of the reference motifs matched, for one day's motifs. A pair of the same motif is skipped."""
    ref, tests, thr = a
    v = [np.mean(best_match(A, B) < thr) for A in ref for B in tests if not np.array_equal(A[0], B[0])]
    return 100 * float(np.nanmean(v))


def pmap(f, jobs, procs=4):
    with get_context("spawn").Pool(procs) as p:
        return p.map(f, jobs, chunksize=1)
