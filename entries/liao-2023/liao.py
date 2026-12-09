"""Loading and per-file reduction of DANDI:000540 (Liao and Kleinfeld 2023).

Each NWB file holds one recording of up to about 7 minutes. The analysis reads the processed
36-column matrix (`processing/data_36columns`, 2 kHz), the behaviour masks
(`processing/behavioral_booleans`), the DeepLabCut torso track (`processing/torso_dlc`, 20 Hz),
the per-rat signal percentiles (`processing/signal_percentiles`), the arena ellipse (the comments of
`acquisition/ImageSeries`) and the trial epochs (`general/stimulus`). `reduce_file` turns one file
into small tables (sniff cycles, peaks, onset-triggered sums, multitaper cross-spectra, 20 Hz
tracking) that the notebook pools.

Where each parameter comes from:

- Column meanings of the 36-column matrix: not documented in the files. Identified in the notebook
  (sanity section) from the values: 0 time (s), 1 breathing, 2 to 5 EMG envelopes in the order of the
  module description, 8/9/10 head yaw/pitch/roll (deg), 17/18 torso yaw/pitch, 26/27/28 head
  yaw/pitch/roll velocity (exact time derivatives of 8/9/10, deg/s), 32 head-torso yaw velocity
  (derivative of 8 minus 17). An identification, checked in the notebook, not a documented fact.
- State thresholds, foraging pitch < -16.5 deg and rearing > 43.5 deg: claims file, opening comment
  (Figure 1F).
- Inspiration onsets, Hilbert transform peaks and troughs, onset at the 10% rise from each trough:
  STAR Methods, Data analysis ("the Hilbert transform was applied on the thermocouple signal to
  extract all the local peaks (maximal inhalation) and troughs (maximal exhalation), and the
  inspiration onsets were defined to be the 10 % rise times from each trough"). Increasing values
  are inhalation (Figure 1D legend).
- Peak rules: movement peaks height >= 75th percentile, prominence >= 0.5 SD; EMG peaks height
  between the 90th and 99.99th percentiles, prominence >= 0.5 SD, "calculated from all recording
  sessions in the same rat" (STAR Methods, Data analysis). The percentiles are read from the file's
  `signal_percentiles`, which are the same in every file of a rat (checked in the notebook).
- Multitaper: 4 s non-overlapping segments, half-bandwidth 1 Hz with 7 tapers or 2 Hz with 15
  tapers (Figure 2C, 5B legends; claims file, opening comment C). Signals are reduced to 200 Hz
  before the transform (a standard choice; every frequency analysed is below 30 Hz). The segment
  mean is removed (a standard choice).
- Onset-triggered windows of +-0.15 s at 1 kHz: a plotting choice (claims file, fig2d criterion:
  "plus and minus one sniff cycle").
- Rearing epochs shorter than 0.4 s flagged (Figure 2D legend).
- Video frame k is taken to be at k/20 s on the clock of the raw LabChart record, whose first
  sample is 0 s (the 36-column time starts at 3 s). An assumption; the notebook checks it with a
  lagged correlation of DLC speed and head angular speed.
"""
import json
import re

import h5py
import numpy as np
import remfile
import requests
from scipy.signal import find_peaks, hilbert, resample_poly, butter, sosfiltfilt
from scipy.signal.windows import dpss

DANDISET = "000540"
VERSION = "0.230515.0530"
API = "https://api.dandiarchive.org/api"
FS = 2000.0
FORAGE, REAR = -16.5, 43.5
P = "processing/"
M36 = P + "data_36columns/data_36columns/data_36columns/data"
BOOL = P + "behavioral_booleans/analysis/analysis/data"
DLC = P + "torso_dlc/torso_dlc/torso_dlc/data"
PCT = P + "signal_percentiles/processing/processing/data"
FMAX = 30.0  # highest frequency kept from the spectra (Hz)
FD = 200.0  # rate of the signals entering the spectra (Hz)
SEG = 4.0  # segment length (s)


def list_assets():
    """Every asset of the pinned version, as (path, asset_id, size)."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        r = requests.get(url, timeout=60).json()
        out += [(a["path"], a["asset_id"], a["size"]) for a in r["results"]]
        url = r["next"]
    return out


def s3_url(asset_id):
    return requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60).url


def open_nwb(asset_id):
    url = s3_url(asset_id)
    return h5py.File(remfile.File(url), "r"), url


def _s(x):
    return x.decode() if isinstance(x, bytes) else str(x)


def read_meta(path, asset_id):
    """Metadata and array shapes of one file (no bulk data)."""
    f, url = open_nwb(asset_id)
    g = f["general"]
    m = dict(path=path, asset_id=asset_id, subject=_s(g["subject/subject_id"][()]),
             subj_desc=_s(g["subject/description"][()]), weight=_s(g["subject/weight"][()]),
             sex=_s(g["subject/sex"][()]), start=_s(f["session_start_time"][()]),
             notes=_s(g["notes"][()]), stimulus=_s(g["stimulus"][()]),
             img_comments=_s(f["acquisition/ImageSeries"].attrs.get("comments", "")),
             emg_desc=_s(f[P + "data_36columns"].attrs["description"]),
             raw_desc=_s(f[P + "raw_labchart_data"].attrs["description"]),
             n36=f[M36].shape[0], raw_rate=float(f[P + "raw_labchart_data/raw_labchart_data/raw_labchart_data/starting_time"].attrs["rate"]),
             n_raw=f[P + "raw_labchart_data/raw_labchart_data/raw_labchart_data/data"].shape[0],
             sensor_cols=f[P + "raw_sensor_data/raw_sensor_data/raw_sensor_data/data"].shape[1],
             n_dlc=f[DLC].shape[0] if DLC in f else 0)
    m["t0_36"], m["t1_36"] = float(f[M36][0, 0]), float(f[M36][-1, 0])
    return m


def read_matrix(f, url):
    """The 36-column matrix, read in one HTTP range request (it is stored contiguous, uncompressed)."""
    d = f[M36]
    off, n = d.id.get_offset(), d.shape[0]
    assert d.chunks is None and d.compression is None
    b = requests.get(url, headers={"Range": f"bytes={off}-{off + n * 36 * 8 - 1}"}, timeout=600).content
    return np.frombuffer(b, dtype="<f8").reshape(n, 36)


def parse_ellipse(comments):
    v = dict(re.findall(r"(\w+):([-\d.eE]+)", comments))
    return {k: float(x) for k, x in v.items()}


def parse_trials(stimulus):
    """Trial epochs (video frames) from general/stimulus; rows with -1 or nan are left out."""
    rows = [r.strip() for r in stimulus.split("|")[1:] if r.strip()]
    out = []
    for r in rows:
        v = [float(x) for x in r.split(",")]
        if len(v) >= 2 and np.isfinite(v[0]) and np.isfinite(v[1]) and v[0] >= 0 and v[1] > v[0]:
            out.append(v)
    return out


def parse_unusable(notes):
    """(start_frame, end_frame) of the 'Unusable Behavior' annotations in general/notes."""
    return [(int(a), int(b)) for a, b in re.findall(r"Unusable Behavior,(\d+),(\d+)", notes)]


def percentiles(f):
    sp = f[PCT][:]
    return {_s(a): float(_s(b)) for a, b in sp}


def onsets_from_breathing(b):
    """Inspiration onsets: troughs and peaks from the Hilbert phase, onset at the 10% rise from each
    trough to the next peak (STAR Methods, Data analysis). Returns onset and peak sample indices."""
    x = b - np.mean(b)
    ph = np.angle(hilbert(x))
    trough = np.where((ph[:-1] > 2) & (ph[1:] < -2))[0] + 1  # phase wraps at the minimum
    peak = np.where((ph[:-1] < 0) & (ph[1:] >= 0))[0] + 1
    ons, pks = [], []
    j = 0
    for i in range(len(trough) - 1):
        t0, t1 = trough[i], trough[i + 1]
        while j < len(peak) and peak[j] <= t0:
            j += 1
        if j >= len(peak) or peak[j] >= t1:
            continue
        p = peak[j]
        lo = t0 + np.argmin(x[t0:p + 1])
        hi = lo + np.argmax(x[lo:p + 1])
        if hi <= lo:
            continue
        th = x[lo] + 0.1 * (x[hi] - x[lo])
        k = lo + np.argmax(x[lo:hi + 1] >= th)
        ons.append(k)
        pks.append(hi)
    return np.array(ons, int), np.array(pks, int)


def state_of(p):
    """0 foraging, 1 between, 2 rearing, by head pitch (deg)."""
    return np.where(p < FORAGE, 0, np.where(p > REAR, 2, 1))


def _tapers(nw, k, n):
    return dpss(n, nw, k)


TAP = {1: _tapers(4, 7, int(SEG * FD)), 2: _tapers(8, 15, int(SEG * FD))}
FREQ = np.fft.rfftfreq(int(SEG * FD), 1 / FD)
KF = FREQ <= FMAX
TAP5 = _tapers(10, 19, int(5 * FD))
FREQ5 = np.fft.rfftfreq(int(5 * FD), 1 / FD)
KF5 = FREQ5 <= FMAX


def mt_fft(seg, w):
    """Multitaper Fourier transforms of one segment (tapers x freqs), mean removed."""
    x = seg - seg.mean()
    return np.fft.rfft(TAP[w] * x[None, :], axis=1)[:, KF]


def reduce_file(rec):
    """Reduce one file to the tables the notebook pools. `rec` holds path, asset_id, emg_desc,
    stimulus, notes, img_comments (from read_meta)."""
    f, url = open_nwb(rec["asset_id"])
    a = read_matrix(f, url)
    bo = f[BOOL][:]
    dlc = f[DLC][:] if DLC in f else None
    pct = percentiles(f)
    f.close()
    n = a.shape[0]
    t = a[:, 0]
    usable = bo[:, 0] == 1
    has_torso = bool(bo[:, 1].any())
    pitch = a[:, 9]
    st = state_of(pitch)
    hty = a[:, 8] - a[:, 17]
    hty_c = hty - (hty[bo[:, 1] == 1].mean() if has_torso else 0.0)  # mean over the recording set to zero (Methods)
    out = dict(path=rec["path"], n=n, t0=float(t[0]), has_torso=has_torso,
               usable_frac=float(usable.mean()), torso_frac=float(bo[:, 1].mean()))
    # 100 Hz decimated pitch and head-torso yaw for the distributions (every 20th sample)
    sl = slice(0, n, 20)
    out["pitch100"] = pitch[sl].astype(np.float32)
    out["usable100"] = usable[sl]
    out["hty100"] = hty[sl].astype(np.float32) if has_torso else None
    out["torso100"] = (bo[sl, 1] == 1)
    # rearing epochs shorter than 0.4 s (Figure 2D legend)
    rear = st == 2
    short = np.zeros(n, bool)
    d = np.diff(np.r_[0, rear.astype(np.int8), 0])
    for s0, s1 in zip(np.where(d == 1)[0], np.where(d == -1)[0]):
        if (s1 - s0) / FS < 0.4:
            short[s0:s1] = True
    # breathing cycles
    ons, pks = onsets_from_breathing(a[:, 1])
    cyc = []
    cs_us = np.r_[0, np.cumsum(~usable)]
    for i in range(len(ons) - 1):
        o0, o1 = ons[i], ons[i + 1]
        seg = pitch[o0:o1]
        cyc.append((o0, o1, FS / (o1 - o0), (pks[i] - o0) / (o1 - o0), pitch[o0], seg.mean(), seg.min(), seg.max(),
                    cs_us[o1] - cs_us[o0] == 0, short[o0], bo[o0, 1] == 1))
    cyc = np.array(cyc, dtype=[("on", int), ("off", int), ("freq", float), ("insp", float), ("p_on", float),
                               ("p_mean", float), ("p_min", float), ("p_max", float), ("usable", bool),
                               ("short_rear", bool), ("torso", bool)])
    out["t_on"] = t[cyc["on"]] if len(cyc) else np.array([])
    out["cycles"] = cyc
    # cycle index and phase of every sample
    cidx = np.full(n, -1)
    phase = np.full(n, np.nan)
    for i, c in enumerate(cyc):
        cidx[c["on"]:c["off"]] = i
        phase[c["on"]:c["off"]] = 2 * np.pi * np.arange(c["off"] - c["on"]) / (c["off"] - c["on"])
    # EMG channels
    names = rec["emg_desc"].split("|")
    emg = [(k, nm) for k, nm in enumerate(names) if nm != "nan" and np.nanstd(a[:, 2 + k]) > 0]
    out["emg"] = [nm for _, nm in emg]
    pref = "d_" if has_torso else "h_"
    if not any(key.startswith(pref) for key in pct):
        pref = "h_" if pref == "d_" else "d_"

    def pk(name, sig, lo_pct, hi_pct=None):
        h = pct.get(f"{name}|pct{lo_pct}")
        sd = pct.get(f"{name}|pctstd")
        if h is None or sd is None:
            return np.array([], int)
        hgt = (h, pct[f"{name}|pct{hi_pct}"]) if hi_pct else h
        return find_peaks(sig, height=hgt, prominence=0.5 * sd)[0]

    # movement peaks (col 26 head yaw velocity = 1-based 27; col 32 head-torso = 33)
    peaks = []
    for kind, col in (("allo", 26), ("ego", 32)):
        if kind == "ego" and not has_torso:
            continue
        for sgn in (1, -1):
            name = f"{pref}{'-' if sgn < 0 else ''}{col + 1}"
            ix = pk(name, sgn * a[:, col], 75)
            for i in ix:
                peaks.append((kind, sgn, i, a[i, col], cidx[i], phase[i], pitch[i], st[i], usable[i], hty_c[i] if has_torso else np.nan))
    pkdt = [("kind", "U4"), ("sign", int), ("i", int), ("v", float), ("cyc", int), ("phase", float), ("pitch", float),
            ("state", int), ("usable", bool), ("hty", float)]
    out["move_peaks"] = np.array(peaks, dtype=pkdt)
    epk = []
    for k, nm in emg:
        # EMG percentiles are labelled x_3 to x_6 in most rats and only h_3 to h_6 in some (SLR099, SLR100)
        ename = f"x_{k + 3}" if f"x_{k + 3}|pct90" in pct else f"h_{k + 3}"
        ix = pk(ename, a[:, 2 + k], 90, 99.99)
        for i in ix:
            epk.append((nm, k, i, cidx[i], phase[i], st[i], usable[i]))
    out["emg_peaks"] = np.array(epk, dtype=[("muscle", "U4"), ("ch", int), ("i", int), ("cyc", int), ("phase", float),
                                            ("state", int), ("usable", bool)])
    # onset-triggered sums (+-0.15 s at 1 kHz), cycles of 4 to 14 Hz
    W = 300
    good = (cyc["freq"] >= 4) & (cyc["freq"] <= 14) & cyc["usable"] if len(cyc) else np.array([], bool)
    on = cyc["on"][good] if len(cyc) else np.array([], int)
    keep = (on - W >= 0) & (on + W < n)
    on = on[keep]
    cs = cyc[good][keep] if len(cyc) else cyc
    slow = {}
    sos5 = butter(3, 5, "low", fs=FS, output="sos")
    sigs = {"allo_yaw": a[:, 26], "pitch_v": a[:, 27], "roll_v": a[:, 28], "breath": a[:, 1]}
    if has_torso:
        sigs["ego_yaw"] = a[:, 32]
    for k, nm in emg:
        sigs[f"emg{k}"] = a[:, 2 + k]
    for key in ("allo_yaw", "ego_yaw"):
        if key in sigs:
            slow[key] = sosfiltfilt(sos5, sigs[key])
    idx = on[:, None] + np.arange(-W, W + 1, 2)[None, :]
    trig = {}
    for key, sig in sigs.items():
        X = sig[idx]
        variants = {"all": X}
        if key in slow:
            variants["cw_sample"] = np.maximum(X, 0)
            variants["ccw_sample"] = np.minimum(X, 0)
            sgn = slow[key][on]
            variants["cw_slow"] = np.where((sgn > 0)[:, None], X, np.nan)
            variants["ccw_slow"] = np.where((sgn < 0)[:, None], X, np.nan)
        for vname, V in variants.items():
            for rd, stv in (("b", state_of(cs["p_on"])), ("a", np.where(cs["p_max"] < FORAGE, 0, np.where(cs["p_min"] > REAR, 2, 1)))):
                for s in (0, 1, 2):
                    m = stv == s
                    if s == 2:
                        m = m & ~cs["short_rear"]
                    Vm = V[m]
                    okc = np.isfinite(Vm).all(1)
                    Vm = Vm[okc]
                    trig[(key, vname, rd, s)] = (Vm.sum(0), (Vm ** 2).sum(0), len(Vm))
    out["trig"] = trig
    # spectra at 200 Hz, 4 s segments
    dsig = {"breath": a[:, 1], "allo_yaw": a[:, 26], "pitch_v": a[:, 27], "roll_v": a[:, 28]}
    if has_torso:
        dsig["ego_yaw"] = a[:, 32]
    for k, nm in emg:
        dsig[f"emg{k}"] = a[:, 2 + k]
    pp = np.zeros(n)
    pp[ons] = 1.0
    D = {k: resample_poly(v, 1, 10) for k, v in dsig.items()}
    D["breath_pp"] = pp.reshape(-1)[: (n // 10) * 10].reshape(-1, 10).sum(1)
    L = int(SEG * FD)
    nseg = min(len(v) for v in D.values()) // L
    pitch_d = pitch[: nseg * L * 10].reshape(nseg, L * 10)
    us_d = usable[: nseg * L * 10].reshape(nseg, L * 10).all(1)
    seg_state_a = np.where(pitch_d.max(1) < FORAGE, 0, np.where(pitch_d.min(1) > REAR, 2, 1))
    seg_state_c = state_of(pitch_d.mean(1))
    pairs = [("breath", "ego_yaw", 2), ("breath_pp", "ego_yaw", 2), ("breath", "pitch_v", 2), ("breath_pp", "pitch_v", 2),
             ("breath", "roll_v", 2), ("breath", "ego_yaw", 1), ("breath", "allo_yaw", 2)]
    for k, _ in emg:
        pairs += [("breath", f"emg{k}", 1), ("breath_pp", f"emg{k}", 1), (f"emg{k}", "allo_yaw", 1), (f"emg{k}", "ego_yaw", 1)]
    for i1 in range(len(emg)):
        for i2 in range(i1 + 1, len(emg)):
            pairs.append((f"emg{emg[i1][0]}", f"emg{emg[i2][0]}", 2))
    pairs = [p for p in pairs if p[0] in D and p[1] in D]
    spec = {}
    for s in range(nseg):
        if not us_d[s]:
            continue
        J = {}
        for x1, x2, w in pairs:
            for x in (x1, x2):
                if (x, w) not in J:
                    J[(x, w)] = mt_fft(D[x][s * L:(s + 1) * L], w)
            J1, J2 = J[(x1, w)], J[(x2, w)]
            s12 = (np.conj(J1) * J2).mean(0)
            s11 = (np.abs(J1) ** 2).mean(0)
            s22 = (np.abs(J2) ** 2).mean(0)
            for rd, sst in (("a", seg_state_a[s]), ("c", seg_state_c[s])):
                key = (x1, x2, w, rd, int(sst))
                if key not in spec:
                    spec[key] = [np.zeros(KF.sum(), complex), np.zeros(KF.sum()), np.zeros(KF.sum()), 0]
                e = spec[key]
                e[0] += s12; e[1] += s11; e[2] += s22; e[3] += 1
    out["spec"] = spec
    # 5 s segments, half-bandwidth 2 Hz, 19 tapers: the second segment reading of Figure 2E (claims file)
    L5 = int(5 * FD)
    n5 = min(len(v) for v in D.values()) // L5
    p5 = pitch[: n5 * L5 * 10].reshape(n5, L5 * 10)
    u5 = usable[: n5 * L5 * 10].reshape(n5, L5 * 10).all(1)
    st5 = {"a": np.where(p5.max(1) < FORAGE, 0, np.where(p5.min(1) > REAR, 2, 1)), "c": state_of(p5.mean(1))}
    spec5 = {}
    for s in range(n5):
        if not u5[s]:
            continue
        for x1 in ("breath", "breath_pp"):
            J1 = np.fft.rfft(TAP5 * (D[x1][s * L5:(s + 1) * L5] - D[x1][s * L5:(s + 1) * L5].mean())[None, :], axis=1)[:, KF5]
            J2 = np.fft.rfft(TAP5 * (D["pitch_v"][s * L5:(s + 1) * L5] - D["pitch_v"][s * L5:(s + 1) * L5].mean())[None, :], axis=1)[:, KF5]
            for rd in ("a", "c"):
                key = (x1, "pitch_v", rd, int(st5[rd][s]))
                e = spec5.setdefault(key, [np.zeros(KF5.sum(), complex), np.zeros(KF5.sum()), np.zeros(KF5.sum()), 0])
                e[0] += (np.conj(J1) * J2).mean(0); e[1] += (np.abs(J1) ** 2).mean(0); e[2] += (np.abs(J2) ** 2).mean(0); e[3] += 1
    out["spec5"] = spec5
    # cross-correlation of yaw velocity (CW part, CCW part, sum) with breathing, 4 s segments, lags
    # +-0.15 s at 200 Hz: reading (b) of the Figure 2D measure (claims file)
    xcb = {}
    for key in ("ego_yaw", "allo_yaw"):
        if key not in D:
            continue
        v = D[key]
        parts = {"cw": np.maximum(v, 0), "ccw": np.minimum(v, 0), "sum": v}
        for s in range(nseg):
            if not us_d[s]:
                continue
            b = D["breath"][s * L:(s + 1) * L]; b = (b - b.mean()) / (b.std() + 1e-30)
            for pn, pv in parts.items():
                x = pv[s * L:(s + 1) * L]; x = (x - x.mean()) / (x.std() + 1e-30)
                c = np.correlate(x, b, "full")[L - 1 - 30:L + 30] / L  # positive lag: velocity later than breathing
                for rd, sst in (("a", seg_state_a[s]), ("c", seg_state_c[s])):
                    e = xcb.setdefault((key, pn, rd, int(sst)), [np.zeros(61), 0])
                    e[0] += c; e[1] += 1
    out["xcorr_breath"] = xcb
    # bilateral cross-correlation of left and right envelopes of the same muscle, foraging segments (reading a)
    xc = {}
    lags = np.arange(-100, 101)  # +-0.5 s at 200 Hz
    side = {}
    for k, nm in emg:
        side.setdefault(nm[1:], {}).setdefault(nm[0], k)
    for mus, sides in side.items():
        if "L" in sides and "R" in sides:
            xl, xr = D[f"emg{sides['L']}"], D[f"emg{sides['R']}"]
            acc_p, acc_p2, acc_c, cnt = np.zeros(len(lags)), np.zeros(len(lags)), np.zeros(len(lags)), 0
            for s in range(nseg):
                if not us_d[s] or seg_state_a[s] != 0:
                    continue
                l = xl[s * L:(s + 1) * L] - xl[s * L:(s + 1) * L].mean()
                r = xr[s * L:(s + 1) * L] - xr[s * L:(s + 1) * L].mean()
                full = np.correlate(l, r, "full")[L - 1 - 100:L + 100] / L
                p = full / (l.std() * r.std() + 1e-30)
                acc_p += p; acc_p2 += p ** 2; acc_c += full; cnt += 1
            xc[mus] = (acc_p, acc_p2, acc_c, cnt)
    out["xcorr"] = xc
    # envelope averages around head yaw peaks, normalised (median 0, 10-90 range 1; Figure S2D legend)
    ipsi = {}
    mp = out["move_peaks"]
    for kind in ("allo", "ego"):
        sel = mp[(mp["kind"] == kind) & mp["usable"]]
        for k, nm in emg:
            e = a[:, 2 + k]
            q10, q50, q90 = np.percentile(e, [10, 50, 90])
            en = (e - q50) / (q90 - q10)
            for sgn in (1, -1):
                ii = sel["i"][(sel["sign"] == sgn)]
                ii = ii[(ii - 400 >= 0) & (ii + 400 < n)]
                if len(ii) == 0:
                    continue
                X = en[ii[:, None] + np.arange(-400, 401, 4)[None, :]]
                ipsi[(kind, nm, sgn)] = (X.sum(0), (X ** 2).sum(0), len(X))
    out["ipsi"] = ipsi
    # 20 Hz tracking: frame k at k/20 s on the LabChart clock (assumption; checked in the notebook)
    if dlc is None:
        out["track"] = None
        return out
    fr = dlc[:, 0]
    tf = fr / 20.0
    ii = np.round((tf - t[0]) * FS).astype(int)
    inside = (ii >= 0) & (ii < n)
    trk = np.full((len(fr), 6), np.nan)  # x, y, pitch, usable, head angular speed, state
    trk[:, 0], trk[:, 1] = dlc[:, 1], dlc[:, 2]
    trk[inside, 2] = pitch[ii[inside]]
    trk[inside, 3] = usable[ii[inside]]
    hspeed = np.sqrt(a[:, 26] ** 2 + a[:, 27] ** 2 + a[:, 28] ** 2)
    trk[inside, 4] = hspeed[ii[inside]]
    trk[inside, 5] = st[ii[inside]]
    out["track"] = trk
    out["frames"] = fr
    out["track_like"] = dlc[:, 3]
    # tracking at each movement peak (frame nearest the peak)
    fpk = np.round((t[mp["i"]]) * 20).astype(int) if len(mp) else np.array([], int)
    out["peak_frame"] = fpk
    return out


def _meta_safe(pa):
    path, aid = pa
    for _ in range(3):
        try:
            return read_meta(path, aid)
        except Exception as e:  # network errors are retried, then raised
            err = e
    raise err


def _reduce_safe(rec):
    for _ in range(3):
        try:
            return reduce_file(rec)
        except (OSError, requests.RequestException) as e:
            err = e
    raise err


def read_all_meta(procs=16):
    """Metadata of every NWB file of the pinned version (one process per file, h5py is not thread-safe)."""
    from multiprocessing import Pool
    nwb = [(p, a) for p, a, _ in list_assets() if p.endswith(".nwb")]
    with Pool(procs) as pool:
        return pool.map(_meta_safe, nwb)


def reduce_all(metas, procs=8):
    """reduce_file over all files, 8 processes (about 0.6 GB of memory each)."""
    from multiprocessing import Pool
    with Pool(procs, maxtasksperchild=5) as pool:
        return pool.map(_reduce_safe, metas, chunksize=1)
