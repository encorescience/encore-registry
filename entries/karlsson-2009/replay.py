"""Loading and replay measures for Karlsson & Frank (2009) on CRCNS hc-6 (crcns:hc-6/unversioned).

The data set holds one gzip-compressed tar file per animal
(https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-6/live/data/<Ani>.tar.gz).
A tar.gz cannot be read at random, so each file is streamed from the start with
fsspec and tarfile, and only the members needed are decompressed into memory.
Nothing is written to disk.

Where each parameter comes from:

- Animals Con (animal 1), Bon (animal 2) and Fra (animal 3), as the schedule of
  Supplementary Fig. 2 shows: the days whose epochs follow the paper's schedule
  (Rest 1, E1, Rest 2, E1, Rest 3, E2, Rest 4), E1 being the task's "TrackB" and E2
  "TrackA" (data check in the notebook). A Rest 1 typed "failed sleep" (Fra file day 4)
  counts as a rest.
- Linear position, rate maps (2 cm bins, 4 cm Gaussian, SWR times excluded),
  place cell (peak >= 3 Hz): Methods, Analysis of neural data, paragraph 1, as
  in the claims file's header.
- SWR detection (150-250 Hz, Hilbert envelope, 4 ms Gaussian, mean + 3 SD for
  >= 15 ms on at least one tetrode, extended to the mean, combined across
  tetrodes): Methods paragraph 2. Envelope statistics per session (O4 a) or per
  day (O4 b): the claims file's readings.
- Tetrodes used for SWRs: "one channel from each tetrode in the CA3 and CA1
  cell layers" (Methods paragraph 2). The data set gives an area per tetrode
  but no layer; a tetrode is taken as in the cell layer on a day when it has at
  least one clustered unit that day (assumption, stated in the record).
- LFP artefacts: tetrode-epochs whose envelope SD is over 3 times the tetrode's
  median over the day are not used, and epochs where most tetrodes are so flagged
  are excluded (artefact_flags; standard choice, the paper describes none).
- Speed: the data set's own smoothed velocity, the pos column "smooth-v" (the
  Frank laboratory's smoothing, its filter given in pos.arg), at the 30 Hz position
  samples (claims file, O2: a standard smoothing of about 0.5 s or less).
- Decoder: 15 ms bins, bins without spikes dropped, Poisson likelihood from the
  linear rate maps, uniform prior: Methods paragraph 4.
- Replay significance: Methods paragraph 5. The paper draws 10,000 samples from
  each bin's posterior and regresses location on bin number. With equal numbers
  of samples per bin, that R2 converges to cov(t, mu_t)^2 / (var(t) var(x)),
  where mu_t is the posterior mean of bin t and var(x) the variance of the
  pooled samples, which shuffling the bin order does not change. The R2 is
  computed from this limit, so the only random part is the 10,000 shuffles of
  the bin order (standard choice: the Monte Carlo error of the paper's 10,000
  samples per bin is far below anything that could change p). A shuffle whose R2
  ties the event's counts against it (shuffle_p, assumption).
- Pairwise measure: Methods paragraph 6, as in the claims file's header.
"""

import io
import re
import tarfile

import fsspec
import numpy as np
import scipy.io as sio
from scipy import signal
from scipy.fft import next_fast_len
from scipy.ndimage import gaussian_filter1d

BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-6/live/data/"
ANIMALS = {"Con": "con", "Bon": "bon", "Fra": "fra"}
E1, E2 = "TrackB", "TrackA"
SCHEDULE = ["sleep", E1, "sleep", E1, "sleep", E2, "sleep"]
EPOCH_NAMES = ["Rest1", "E1a", "Rest2", "E1b", "Rest3", "E2", "Rest4"]

BIN_CM = 2.0
SMOOTH_CM = 4.0
PLACE_HZ = 3.0
SPEED_CUT = 2.0
DEC_BIN = 0.015


def _open(animal):
    f = fsspec.open(BASE + animal + ".tar.gz", block_size=2**22).open()
    return tarfile.open(fileobj=f, mode="r|gz")


def _load(tf, m):
    return sio.loadmat(io.BytesIO(tf.extractfile(m).read()), squeeze_me=True,
                       struct_as_record=False)


def _empty(x):
    return isinstance(x, np.ndarray) and x.size == 0


def _day(v, day):
    v = np.atleast_1d(v)
    return np.atleast_1d(v[day - 1])


def read_meta(animal):
    """Stream the animal's tar file and return task, positions, spikes and cell info.

    Only the days that follow the paper's schedule are kept. The stream stops as
    soon as everything needed is read (the EEG files are skipped)."""
    pre = ANIMALS[animal]
    out = {"task": {}, "pos": {}, "spikes": {}, "cellinfo": None, "tetinfo": None}
    want_types = ("task", "pos", "spikes", "cellinfo", "tetinfo")
    tf = _open(animal)
    for m in tf:
        if not m.isfile() or "/EEG/" in m.name:
            continue
        base = m.name.split("/")[-1]
        mm = re.match(pre + r"(task|pos|spikes|cellinfo|tetinfo)(\d*)\.mat$", base, re.I)
        if not mm:
            continue
        kind, day = mm.group(1).lower(), mm.group(2)
        d = _load(tf, m)
        if kind in ("cellinfo", "tetinfo"):
            out[kind] = d[kind]
        else:
            out[kind][int(day)] = _day(d[kind], int(day))
    # keep the days with the paper's schedule
    days = []
    out["schedule"] = {}
    for day, eps in sorted(out["task"].items()):
        kinds = []
        for t in eps:
            if _empty(t):
                kinds.append(None)
            elif getattr(t, "type", None) == "run":
                kinds.append(getattr(t, "environment", "run"))
            else:
                kinds.append(getattr(t, "type", None))
        exday = [int(getattr(t, "experimentday", 0)) for t in eps if not _empty(t)]
        out["schedule"][day] = {"epochs": kinds, "experiment day": max(exday) if exday else None,
                                "spikes": day in out["spikes"], "pos": day in out["pos"]}
        # Fra file day 4 (experiment day 9, in the paper's Supplementary Fig. 2) has Rest 1
        # typed "failed sleep"; it is a rest session in the box like the others
        if [("sleep" if k == "failed sleep" else k) for k in kinds] == SCHEDULE:
            days.append(day)
    out["days"] = days
    return out


def unit_table(meta, day):
    """Units of a day: (tetrode, unit, area, spikewidth, meanrate over the day)."""
    rows = {}
    ci = _day(meta["cellinfo"], day)
    for ep, e in enumerate(ci):
        if _empty(e):
            continue
        for ti, t in enumerate(np.atleast_1d(e)):
            if _empty(t):
                continue
            for ui, c in enumerate(np.atleast_1d(t)):
                if _empty(c):
                    continue
                r = rows.setdefault((ti + 1, ui + 1), {"area": getattr(c, "area", ""),
                                                       "spikewidth": [], "n": 0, "dur": 0.0})
                sw = getattr(c, "spikewidth", np.nan)
                r["spikewidth"].append(float(sw) if np.size(sw) == 1 else np.nan)
    return rows


# ---------------------------------------------------------------- position

def _project(p, a, b):
    ab = b - a
    L = np.hypot(*ab)
    s = np.clip(((p - a) @ ab) / (L ** 2), 0, 1)
    proj = a + s[:, None] * ab
    return s * L, np.hypot(*(p - proj).T)


def _polys(task, mirror_w=None):
    polys = []
    for c in task.linearcoord:
        c = np.asarray(c, float)
        q = np.median(c, axis=2) if c.ndim == 3 else c
        if mirror_w is not None:
            q = q.copy()
            q[:, 0] = mirror_w - q[:, 0]
        polys.append(q)
    return polys


def _lin(xy, polys):
    best_d = np.full(len(xy), np.inf)
    lin = np.zeros(len(xy))
    arm = np.zeros(len(xy), int)
    for k, poly in enumerate(polys):
        cum = 0.0
        for s in range(len(poly) - 1):
            d_along, d_perp = _project(xy, poly[s], poly[s + 1])
            better = d_perp < best_d
            best_d[better] = d_perp[better]
            lin[better] = cum + d_along[better]
            arm[better] = 0 if s == 0 else (k + 1)
            cum += np.hypot(*(poly[s + 1] - poly[s]))
    return lin, arm, best_d


def linearize(pos, task):
    """Linear position along the W-track from the centre well.

    task.linearcoord holds two polylines (centre well, junction, outer corner,
    outer well; left and right), constant over frames. In some animals they are
    mirrored in x with respect to the positions (finding in the notebook): when
    the median distance of the positions from the track is over 10 cm as
    stored, the polylines are mirrored about x = 320 * cmperpixel (the video
    width of 320 pixels), and the mirrored version is used if it fits better.
    Returns a dict with time, linear distance from the centre well (cm), arm
    (0 centre arm, 1 and 2 the outer arms, including their half of the base),
    distance from the track, segment lengths and whether the mirror was used."""
    t = pos.data[:, 0]
    xy = pos.data[:, 1:3]
    polys = _polys(task)
    lin, arm, dist = _lin(xy, polys)
    mirrored = False
    if np.median(dist) > 10:
        w = 320 * float(pos.cmperpixel)
        p2 = _polys(task, w)
        l2, a2, d2 = _lin(xy, p2)
        if np.median(d2) < np.median(dist):
            polys, lin, arm, dist, mirrored = p2, l2, a2, d2, True
    seglen = [[float(np.hypot(*(p[s + 1] - p[s]))) for s in range(len(p) - 1)] for p in polys]
    return {"t": t, "lin": lin, "arm": arm, "dist": dist, "seglen": seglen,
            "mirrored": mirrored, "polys": polys}


def speed(pos):
    """Speed (cm/s) and immobility time (s) at each position sample.

    Speed is the data set's own smoothed velocity (pos column "smooth-v", the
    Frank laboratory's Gaussian smoothing, filter in pos.arg). Immobility time
    is the time since speed last reached 2 cm/s (claims file, O2), as the data
    set's own "q-time" column, where present, defines it."""
    t = pos.data[:, 0]
    fields = str(pos.fields).split()
    v = pos.data[:, fields.index("smooth-v")] if "smooth-v" in fields else pos.data[:, 4]
    moving = v >= SPEED_CUT
    last = np.where(moving, t, -np.inf)
    last = np.maximum.accumulate(last)
    imm = t - np.where(np.isfinite(last), last, t[0])
    return t, v, imm


# ---------------------------------------------------------------- SWRs

_SOS = {}


def _ripple_env(x, fs):
    key = round(fs)
    if key not in _SOS:
        _SOS[key] = signal.butter(4, [150, 250], btype="band", fs=fs, output="sos")
    y = signal.sosfiltfilt(_SOS[key], x.astype(np.float64))
    n = next_fast_len(len(y))
    env = np.abs(signal.hilbert(y, n)[: len(y)])
    return gaussian_filter1d(env, 0.004 * fs).astype(np.float32)


def _band_env(x, fs, lo, hi, step):
    # theta/delta envelopes: band-pass, Hilbert, 1 s Gaussian; decimated by step
    sos = signal.butter(2, [lo, hi], btype="band", fs=fs, output="sos")
    y = signal.sosfiltfilt(sos, x.astype(np.float64))
    n = next_fast_len(len(y))
    env = np.abs(signal.hilbert(y, n)[: len(y)])
    k = len(env) // step
    env = env[: k * step].reshape(k, step).mean(axis=1)  # 10 Hz block means
    return gaussian_filter1d(env, 1.0 * fs / step).astype(np.float32)


def _events(env, fs, mean, sd, nsd, min_dur=0.015):
    """Indices (start, end) where env stays above mean + nsd*sd for >= min_dur,
    extended to where env returns to the mean."""
    above = env > mean + nsd * sd
    d = np.diff(np.r_[0, above.astype(np.int8), 0])
    st, en = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
    keep = (en - st) >= min_dur * fs
    st, en = st[keep], en[keep]
    if not len(st):
        return np.zeros((0, 2), int)
    over = env > mean
    d2 = np.diff(np.r_[0, over.astype(np.int8), 0])
    ost, oen = np.flatnonzero(d2 == 1), np.flatnonzero(d2 == -1)
    i = np.searchsorted(ost, st, side="right") - 1
    return np.unique(np.c_[ost[i], oen[i]], axis=0)


def merge(iv):
    if not len(iv):
        return np.zeros((0, 2))
    iv = iv[np.argsort(iv[:, 0])]
    out = [list(iv[0])]
    for a, b in iv[1:]:
        if a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return np.array(out)


def swr_tetrodes(meta, day):
    """CA1 and CA3 tetrodes with at least one clustered unit on the day."""
    tets = {}
    for ep in _day(meta["cellinfo"], day):
        if _empty(ep):
            continue
        for ti, t in enumerate(np.atleast_1d(ep)):
            if _empty(t):
                continue
            for c in np.atleast_1d(t):
                if not _empty(c) and str(getattr(c, "area", "")) in ("CA1", "CA3"):
                    tets[ti + 1] = str(c.area)
    return tets


ART_SD = 3.0


def artefact_flags(store):
    """Tetrode-epochs whose ripple-envelope SD is more than ART_SD times the median SD of
    the same tetrode's epochs that day. The paper describes no artefact rejection; in the
    flagged epochs large artefacts inflate the SD 3 to 15 fold on every tetrode, so that
    almost no SWR passes the threshold (finding in the notebook). Standard choice: such a
    tetrode-epoch is not used for detection or for the day's statistics, and an epoch with
    more than half of its tetrodes flagged is excluded from the analyses."""
    sd = {k: float(np.std(v[2])) for k, v in store.items()}
    flag = set()
    for tet in {k[1] for k in store}:
        med = np.median([sd[k] for k in sd if k[1] == tet])
        flag |= {k for k in sd if k[1] == tet and sd[k] > ART_SD * med}
    eps = {}
    for (ep, tet) in store:
        eps.setdefault(ep, []).append((ep, tet) in flag)
    bad = sorted(ep for ep, f in eps.items() if np.mean(f) > 0.5)
    return flag, bad


def _day_events(store, readings=(("session", 3), ("day", 3), ("session", 2))):
    """SWR intervals (s) per epoch for each reading of the envelope statistics, the
    tetrode-epochs flagged as artefact and the epochs excluded for artefacts."""
    out = {r: {} for r in readings}
    flag, bad = artefact_flags(store)
    stats = {}
    for tet in {k[1] for k in store}:
        eps = sorted(k[0] for k in store if k[1] == tet and k not in flag)
        allv = np.concatenate([store[(e, tet)][2] for e in eps]).astype(np.float64)
        stats[tet] = (float(allv.mean()), float(allv.std()))
    for (ep, tet), (t0, fs, env) in store.items():
        if (ep, tet) in flag:
            continue
        env = env.astype(np.float64)
        for r in readings:
            mean, sd = (float(env.mean()), float(env.std())) if r[0] == "session" else stats[tet]
            ev = _events(env, fs, mean, sd, r[1])
            out[r].setdefault(ep, []).append(t0 + ev / fs)
    for r in readings:
        for ep in out[r]:
            out[r][ep] = merge(np.concatenate(out[r][ep]))
    return out, sorted(flag), bad


def read_eeg(animal, meta):
    """Stream the EEG files of the analysed days and detect SWRs.

    Returns, per day, the SWR intervals of each reading (envelope statistics per
    session or per day, 3 SD; per session at 2 SD), the tetrodes used, and the
    theta/delta ratio (10 Hz) for each CA3 tetrode used, per epoch."""
    pre = ANIMALS[animal]
    days = set(meta["days"])
    sel = {d: swr_tetrodes(meta, d) for d in days}
    res = {d: {"tetrodes": sel[d], "td": {}} for d in days}
    # the EEG members are not in day order in every file (Fra), so each day's
    # envelopes are kept (float32, decimated to 500 Hz after the 4 ms smoothing)
    # until all of its files have been read
    store = {d: {} for d in days}
    expected = {d: 7 * len(sel[d]) for d in days}
    tf = _open(animal)
    for m in tf:
        if not m.isfile() or "/EEG/" not in m.name:
            continue
        mm = re.match(pre + r"eeg(\d+)-(\d+)-(\d+)\.mat$", m.name.split("/")[-1], re.I)
        if not mm:
            continue
        day, ep, tet = map(int, mm.groups())
        if day not in days or tet not in sel[day] or ep > 7:
            continue  # epochs past the seven of the task (Bon day 5) are not analysed
        e = _load(tf, m)["eeg"]
        while isinstance(e, np.ndarray):
            e = [x for x in e.ravel() if not _empty(x)][-1]
        fs = float(e.samprate)
        x = np.asarray(e.data)
        dec = 3
        env = _ripple_env(x, fs)
        res[day].setdefault("filestats", {})[(ep, tet)] = (
            float(env.mean()), float(env.std()), float(env.max()),
            float(np.mean(np.abs(x.astype(np.int32)) >= 32000)), len(x) / fs)
        store[day][(ep, tet)] = (float(e.starttime), fs / dec, env[::dec].astype(np.float32))
        if sel[day][tet] == "CA3":
            step = int(round(fs / 10))
            th = _band_env(x, fs, 6, 12, step)
            de = _band_env(x, fs, 0.5, 4, step)
            res[day]["td"][(ep, tet)] = (float(e.starttime), fs / step, th / de)
        if len(store[day]) == expected[day]:
            res[day]["swr"], res[day]["art_flag"], res[day]["art_epochs"] = _day_events(store[day])
            store[day] = {}
    for day in days:
        if store[day]:
            res[day]["swr"], res[day]["art_flag"], res[day]["art_epochs"] = _day_events(store[day])
        res[day]["n_files"] = expected[day]
    return res


# ---------------------------------------------------------------- one day

def _spk(u):
    d = np.asarray(u.data)
    if d.size == 0:
        return np.zeros(0), np.zeros(0)
    d = d.reshape(-1, d.shape[-1]) if d.ndim > 1 else d.reshape(1, -1)
    return d[:, 0].astype(float), d[:, 5].astype(float)


def _has_pos(p):
    if _empty(p):
        return False
    try:
        d = np.asarray(p.data)
    except (AttributeError, TypeError):
        return False
    return d.ndim == 2 and len(d) > 1


def build_day(meta, eeg, day):
    """Positions, units and SWRs of one analysed day, epochs numbered 1 to 7."""
    eps = {}
    missing = []
    for ep in range(1, 8):
        p = meta["pos"][day][ep - 1]
        if not _has_pos(p):
            # no positions (Fra file day 4, Rest 1 "failed sleep"): the epoch is not analysed
            missing.append(ep)
            eps[ep] = {"t": np.zeros(2), "v": np.zeros(2), "imm": np.zeros(2), "dt": 1.0,
                       "xy": np.zeros((2, 2))}
            continue
        t, v, imm = speed(p)
        e = {"t": t, "v": v, "imm": imm, "dt": float(np.median(np.diff(t))),
             "xy": p.data[:, 1:3]}
        if ep in (2, 4, 6):
            L = linearize(p, meta["task"][day][ep - 1])
            e.update(L)
            lc = L["seglen"][0][0]
            tot = [sum(s) for s in L["seglen"]]
            e["Lc"], e["Ltot"] = lc, tot
            e["lay"] = np.where(L["arm"] == 2, tot[0] + (L["lin"] - lc), L["lin"])
        eps[ep] = e
    units = {}
    sp = meta["spikes"][day]
    for ep in range(1, 8):
        ee = sp[ep - 1]
        if _empty(ee):
            continue
        for ti, tt in enumerate(np.atleast_1d(ee)):
            if _empty(tt):
                continue
            for ui, u in enumerate(np.atleast_1d(tt)):
                if _empty(u):
                    continue
                times, amp = _spk(u)
                r = units.setdefault((ti + 1, ui + 1), {"spk": {}, "amp": {}})
                r["spk"][ep], r["amp"][ep] = times, amp
                sw = getattr(u, "spikewidth", np.nan)
                r["width"] = float(sw) if np.size(sw) == 1 else np.nan
                r["fields"] = str(getattr(u, "fields", ""))
    ci = _day(meta["cellinfo"], day)
    for (ti, ui), r in units.items():
        area = ""
        for ep in ci:
            try:
                c = np.atleast_1d(np.atleast_1d(ep)[ti - 1])[ui - 1]
                area = str(c.area)
                break
            except (IndexError, AttributeError, TypeError):
                continue
        r["area"] = area
        n = sum(len(x) for x in r["spk"].values())
        dur = sum(eps[e]["t"][-1] - eps[e]["t"][0] for e in r["spk"])
        r["rate"] = n / dur if dur > 0 else np.nan
    return {"eps": eps, "units": units, "swr": eeg[day].get("swr", {}),
            "art_flag": eeg[day].get("art_flag", []), "art_epochs": eeg[day].get("art_epochs", []),
            "missing_epochs": missing,
            "tetrodes": eeg[day]["tetrodes"], "td": eeg[day].get("td", {}),
            "filestats": eeg[day].get("filestats", {})}


def in_intervals(t, iv):
    """Boolean mask of times t inside any of the sorted, merged intervals."""
    if not len(iv):
        return np.zeros(len(t), bool)
    i = np.searchsorted(iv[:, 0], t, side="right") - 1
    ok = i >= 0
    out = np.zeros(len(t), bool)
    out[ok] = t[ok] <= iv[i[ok], 1]
    return out


def rate_maps(D, uids, eps, swr, coord="lin"):
    """Linear rate maps (Hz) of the units on the given run epochs pooled.

    2 cm bins over [0, L], spike counts and occupancy smoothed with a 4 cm SD
    Gaussian, SWR times excluded (Methods paragraph 1). coord 'lin' is distance
    from the centre well (O3 a); 'lay' the arms laid end to end (O3 b)."""
    e0 = D["eps"][eps[0]]
    L = min(e0["Ltot"]) if coord == "lin" else e0["Ltot"][0] + e0["Ltot"][1] - e0["Lc"]
    nb = int(L // BIN_CM)
    edges = np.arange(nb + 1) * BIN_CM
    occ = np.zeros(nb)
    cnt = np.zeros((len(uids), nb))
    for ep in eps:
        e = D["eps"][ep]
        x = np.clip(e[coord], 0, edges[-1] - 1e-6)
        keep = ~in_intervals(e["t"], swr.get(ep, np.zeros((0, 2))))
        occ += np.histogram(x[keep], edges)[0] * e["dt"]
        for k, u in enumerate(uids):
            s = D["units"][u]["spk"].get(ep, np.zeros(0))
            s = s[(s >= e["t"][0]) & (s <= e["t"][-1])]
            s = s[~in_intervals(s, swr.get(ep, np.zeros((0, 2))))]
            idx = np.clip(np.searchsorted(e["t"], s), 0, len(e["t"]) - 1)
            cnt[k] += np.histogram(x[idx], edges)[0]
    sig = SMOOTH_CM / BIN_CM
    occ_s = gaussian_filter1d(occ, sig, mode="nearest")
    cnt_s = gaussian_filter1d(cnt, sig, axis=1, mode="nearest")
    with np.errstate(invalid="ignore", divide="ignore"):
        rm = np.where(occ_s > 0, cnt_s / occ_s, 0.0)
    centers = edges[:-1] + BIN_CM / 2
    return rm, centers


def principal(D, rate_cut, areas=None):
    """Units kept as putative principal cells: mean rate over the day below
    rate_cut Hz (O5 b; the cut-off is the reading, shown over a range). With areas,
    only units whose area label is in areas (variant: CA1 and CA3, the paper's regions,
    which drops Fra's units labelled CA2 and DG)."""
    return sorted(u for u, r in D["units"].items() if r["rate"] < rate_cut
                  and (areas is None or r["area"] in areas))


# ---------------------------------------------------------------- decoding

def decode_event(rm, centers, spikes, start, end, out_mask=None):
    """Bayesian decoding of one event in 15 ms bins (Methods paragraph 4).

    rm: place-cell rate maps (C x B); spikes: list of spike-time arrays of the
    same cells. Returns the bin indices with spikes, the posterior mean and
    second moment of position per decoded bin, and, when out_mask is given, the
    posterior mass in out_mask per bin."""
    nb = max(1, int(np.ceil((end - start) / DEC_BIN - 1e-9)))
    n = np.zeros((len(spikes), nb))
    for i, s in enumerate(spikes):
        s = s[(s >= start) & (s < start + nb * DEC_BIN)]
        if len(s):
            np.add.at(n[i], ((s - start) // DEC_BIN).astype(int).clip(0, nb - 1), 1)
    has = n.sum(0) > 0
    idx = np.flatnonzero(has)
    lam = np.maximum(rm, 0.01) * DEC_BIN       # 0.01 Hz floor (standard choice)
    ll = n[:, idx].T @ np.log(lam) - lam.sum(0)[None, :]
    ll -= ll.max(1, keepdims=True)
    post = np.exp(ll)
    post /= post.sum(1, keepdims=True)
    mu = post @ centers
    ex2 = post @ centers ** 2
    mass = post[:, out_mask].sum(1) if out_mask is not None else None
    return idx, mu, ex2, mass, post


_PERMS = {}


def perms(seed, n, nshuf=10000):
    key = (seed, n)
    if key not in _PERMS:
        rng = np.random.default_rng(seed + 7919 * n)
        _PERMS[key] = np.argsort(rng.random((nshuf, n)), axis=1).astype(np.int16)
    return _PERMS[key]


def r2_and_cov(t, mu, ex2):
    t = np.asarray(t, float)
    tc = t - t.mean()
    vt = np.mean(tc ** 2)
    vx = np.mean(ex2) - np.mean(mu) ** 2
    cov = np.mean(tc * (mu - mu.mean()))
    if vt <= 0 or vx <= 0:
        return np.nan, 0.0, tc
    return cov ** 2 / (vt * vx), cov, tc


def shuffle_p(tc, mu, seed, ties="ge"):
    """Proportion of 10,000 bin-order shuffles with R2 at least the event's (ties="ge",
    main) or strictly above it (ties="gt", variant).

    A shuffle that reverses the bin order, or leaves it unchanged, gives exactly the
    event's R2, so with few decoded bins ties are frequent. Methods paragraph 5 says
    "greater than the R2 value of the actual event"; the Supplementary Fig. 14 legend says
    an event was significant if its R2 "was greater than 95% of the R2 values from the
    shuffled distributions", under which a tie counts against the event, and the paper puts
    chance at 5%. Counting only strict exceedances puts the chance level far above 5% for
    events of 3 or 4 decoded bins (notebook, chance-level cell), so ties count against the
    event (assumption, stated in the record). Shuffles of the same length share their
    permutations within one seed; the comparison uses a relative tolerance of 1e-9 for
    rounding."""
    n = len(mu)
    if n < 3:
        return 1.0
    P = perms(seed, n)
    m = mu - mu.mean()
    cov = np.mean(tc * m)
    cs = (m[P] * tc[None, :]).mean(1)
    c2, s2 = cov ** 2, cs ** 2
    tol = 1e-9 * max(c2, 1e-300)
    if ties == "ge":
        return float(np.mean(s2 >= c2 - tol))
    return float(np.mean(s2 > c2 + tol))


def identity_null(rm, cen, spikes, start, end, rng, seed, ties="ge"):
    """Chance level of the bin-order test on one event: the rate maps are given to the
    spike trains in a random order (cell-identity shuffle), which removes any relation
    between the decoded positions and the order of firing, and the event is decoded and
    tested as usual. Returns the bin-order p-value of the null event and its number of
    decoded bins."""
    perm = rng.permutation(len(spikes))
    idx, mu, ex2, _, _ = decode_event(rm[perm], cen, spikes, start, end)
    r2, cov, tc = r2_and_cov(idx, mu, ex2)
    return (shuffle_p(tc, mu, seed, ties) if np.isfinite(r2) else 1.0), len(idx)


def identity_test_p(rm, cen, spikes, start, end, rng, nshuf=1000):
    """Cell-identity shuffle test (Methods paragraph 5, last sentence: "We obtained
    similar results when we shuffled the identity of each cell"): the proportion of nshuf
    identity shuffles whose R2 is at least the event's (1,000 shuffles, standard choice)."""
    idx, mu, ex2, _, _ = decode_event(rm, cen, spikes, start, end)
    r2 = r2_and_cov(idx, mu, ex2)[0]
    if not np.isfinite(r2):
        return 1.0
    null = np.empty(nshuf)
    for k in range(nshuf):
        i2, m2, e2, _, _ = decode_event(rm[rng.permutation(len(spikes))], cen, spikes, start, end)
        null[k] = r2_and_cov(i2, m2, e2)[0]
    return float(np.mean(np.nan_to_num(null, nan=0.0) >= r2 - 1e-12))


# ---------------------------------------------------------------- events

E1_SOURCES = {  # O1: which E1 runs give the maps for events outside the E1 runs
    "a": {1: (2, 4), 3: (2, 4), 5: (2, 4), 6: (2, 4), 7: (2, 4)},
    "b": {1: (2, 4), 3: (2,), 5: (4,), 6: (4,), 7: (4,)},
}


def place_set(D, cells, eps, swr, loc):
    rm, cen = rate_maps(D, cells, eps, swr, loc)
    keep = rm.max(1) >= PLACE_HZ
    return [c for c, k in zip(cells, keep) if k], rm[keep], cen


def build_events(D, animal, day, envr="session", loc="lin", rate_cut=7.0, areas=None, swr_sd=3):
    """One row per SWR of the day, with the decoding of each environment.

    For E1, rows carry the result under both O1 readings ('E1a' pooled maps,
    'E1b' the closest E1 run before); in the E1 runs both are the run's own
    maps. For E2, the day's E2 run."""
    swr = D["swr"].get((envr, swr_sd), {})
    excl = D["swr"].get((envr, 3), {})
    cells = principal(D, rate_cut, areas)
    maps = {}
    for src in {(2,), (4,), (2, 4), (6,)}:
        maps[src] = place_set(D, cells, src, excl, loc)
    rows = []
    for ep in range(1, 8):
        if ep in D["art_epochs"] or ep in D["missing_epochs"]:
            continue  # epochs excluded for LFP artefacts (artefact_flags) or without positions
        e = D["eps"][ep]
        iv = swr.get(ep, np.zeros((0, 2)))
        if not len(iv):
            continue
        st, en = iv[:, 0], iv[:, 1]
        ok = (st >= e["t"][0]) & (en <= e["t"][-1])
        st, en = st[ok], en[ok]
        i0 = np.clip(np.searchsorted(e["t"], st), 0, len(e["t"]) - 1)
        i1 = np.clip(np.searchsorted(e["t"], en), 0, len(e["t"]) - 1)
        vstart = e["v"][i0]
        cs = np.r_[0, np.cumsum(e["v"])]
        vmean = (cs[i1 + 1] - cs[i0]) / (i1 + 1 - i0)
        imm = e["imm"][i0]
        lin = e["lin"][i0] if "lin" in e else np.full(len(st), np.nan)
        envs = {"E2": maps[(6,)]}
        if ep in (2, 4):
            envs["E1a"] = envs["E1b"] = maps[(ep,)]
        else:
            envs["E1a"] = maps[E1_SOURCES["a"][ep]]
            envs["E1b"] = maps[E1_SOURCES["b"][ep]]
        spk = {}
        for k in envs:
            pcs = envs[k][0]
            spk[k] = [D["units"][u]["spk"].get(ep, np.zeros(0)) for u in pcs]
        for j in range(len(st)):
            row = {"animal": animal, "day": day, "ep": ep, "start": st[j], "end": en[j],
                   "v_start": vstart[j], "v_mean": vmean[j], "imm": imm[j], "lin": lin[j]}
            done = {}
            for k in ("E1a", "E1b", "E2"):
                pcs, rm, cen = envs[k]
                key = id(rm)
                if key in done:
                    row.update({kk.replace(done[key], k): vv for kk, vv in row.items()
                                if kk.startswith(done[key] + "_")})
                    continue
                done[key] = k
                act = [i for i, s in enumerate(spk[k])
                       if np.any((s >= st[j]) & (s <= en[j]))]
                row[k + "_n"] = len(act)
                row[k + "_cells"] = [pcs[i] for i in act]
                if len(act) < 5:
                    continue
                idx, mu, ex2, mass, post = decode_event(rm, cen, spk[k], st[j], en[j])
                row[k + "_idx"], row[k + "_mu"], row[k + "_ex2"] = idx, mu, ex2
                if loc == "lay":  # posterior mass on each outer arm per bin
                    src = (ep,) if (k != "E2" and ep in (2, 4)) else (
                        (6,) if k == "E2" else E1_SOURCES[k[-1]][ep])
                    g = D["eps"][src[0]]
                    row[k + "_m1"] = post[:, (cen > g["Lc"]) & (cen <= g["Ltot"][0])].sum(1)
                    row[k + "_m2"] = post[:, cen > g["Ltot"][0]].sum(1)
                # spike sequence of the active place cells
                seq = sorted((float(t), pcs[i]) for i in act for t in spk[k][i]
                             if st[j] <= t <= en[j])
                row[k + "_seq"] = seq
            rows.append(row)
    return rows


def add_pvalues(df, seed, env, binr="index", ties="ge"):
    """Shuffle p-value, R2 and regression slope sign of each decoded event."""
    p = np.full(len(df), np.nan)
    r2 = np.full(len(df), np.nan)
    sl = np.full(len(df), np.nan)
    col = env + "_idx"
    if col not in df:
        return p, r2, sl
    for k, (idx, mu, ex2) in enumerate(zip(df[col], df[env + "_mu"], df[env + "_ex2"])):
        if not isinstance(idx, np.ndarray):
            continue
        t = idx if binr == "index" else np.arange(len(idx))
        r2[k], cov, tc = r2_and_cov(t, mu, ex2)
        sl[k] = np.sign(cov)
        p[k] = shuffle_p(tc, mu, seed, ties) if np.isfinite(r2[k]) else 1.0
    return p, r2, sl


# ---------------------------------------------------------------- pairwise

def peak_positions(D, cells, eps, swr):
    """Place field peak of each cell on the arms laid end to end, and its arm."""
    rm, cen = rate_maps(D, cells, eps, swr, "lay")
    e = D["eps"][eps[0]]
    return cen[np.argmax(rm, 1)], rm.max(1), e["Lc"], e["Ltot"][0]


def track_distance(a, b, Lc, L1):
    """Shortest path on the W between two positions on the laid-out arms:
    [0, Lc] centre arm, [Lc, L1] left arm, [L1, ...] right arm (starting at the
    junction)."""
    def to(x):  # (branch, distance from junction); branch 0 centre, 1 left, 2 right
        if x <= Lc:
            return 0, Lc - x
        if x <= L1:
            return 1, x - Lc
        return 2, x - L1
    ba, da = to(a)
    bb, db = to(b)
    return abs(da - db) if ba == bb else da + db


def pair_points(spikes, swr_iv, dist, same_swr=True, maxlag=0.5):
    """(|dt|, distance) points over all pairs of cells, each pair once.

    spikes: list of SWR spike-time arrays (sorted); dist: matrix of field
    distances. With same_swr, both spikes must be in the same SWR (O7 a)."""
    lab = []
    for s in spikes:
        i = np.searchsorted(swr_iv[:, 0], s, side="right") - 1 if len(swr_iv) else np.zeros(len(s), int)
        lab.append(i)
    X, Y = [], []
    for a in range(len(spikes)):
        sa = spikes[a]
        if not len(sa):
            continue
        for b in range(a + 1, len(spikes)):
            sb = spikes[b]
            if not len(sb):
                continue
            lo = np.searchsorted(sb, sa - maxlag, "left")
            hi = np.searchsorted(sb, sa + maxlag, "right")
            n = hi - lo
            if n.sum() == 0:
                continue
            ia = np.repeat(np.arange(len(sa)), n)
            ib = np.concatenate([np.arange(l, h) for l, h in zip(lo, hi) if h > l])
            dt = np.abs(sb[ib] - sa[ia])
            if same_swr:
                k = lab[a][ia] == lab[b][ib]
                dt = dt[k]
            X.append(np.full(len(dt), dist[a, b]))
            Y.append(dt)
    if not X:
        return np.zeros(0), np.zeros(0)
    return np.concatenate(X), np.concatenate(Y)


# ---------------------------------------------------------------- whole animal

DECODE_READINGS = [("session", "lin", 7.0, None), ("day", "lin", 7.0, None),
                   ("session", "lay", 7.0, None), ("day", "lay", 7.0, None),
                   ("session", "lin", 5.0, None), ("session", "lin", 10.0, None),
                   ("session", "lin", 7.0, ("CA1", "CA3"))]


def load_animal(animal):
    """Stream one animal (two passes over its tar file) and build, for each
    decoding reading (O4 envelope statistics, O3 location, O5 rate cut-off, and the
    variant with CA1 and CA3 units only), the
    table of SWRs with their decoding. Returns the days and the event rows."""
    import time
    t0 = time.time()
    meta = read_meta(animal)
    t1 = time.time()
    eeg = read_eeg(animal, meta)
    t2 = time.time()
    days = {d: build_day(meta, eeg, d) for d in meta["days"]}
    events = {r: [row for d in days for row in build_events(days[d], animal, d, *r)]
              for r in DECODE_READINGS}
    for d in days:
        days[d]["task"] = meta["task"][d]
        days[d]["pos_epochs"] = [(float(p.data[0, 0]), float(p.data[-1, 0])) if _has_pos(p)
                                 else None for p in meta["pos"][d]]
    return {"days": days, "events": events, "tetinfo": meta["tetinfo"], "schedule": meta["schedule"],
            "seconds": (t1 - t0, t2 - t1, time.time() - t2)}
