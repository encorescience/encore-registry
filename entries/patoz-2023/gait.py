"""Loading and gait measures for PhysioNet gaitpdb 1.0.0 (Patoz et al. 2023).

Where each choice comes from. "Paper" is doi:10.3389/fnins.2023.1119390, section of Materials and
methods named; O1 to O8 are the open details listed in the opening comment of claims/patoz-2023.yaml.

- Fz of a foot is the sum of its eight sensors, values under 20 N are set to 0, then a fourth-order
  Butterworth low-pass at 15 Hz (Paper, Data processing). O2: forward and backward ("zero", first
  reading) or one forward pass ("forward").
- The first 5 s are discarded (Paper, Data processing).
- Foot-strike and toe-off are crossings of 20 N by Fz (Paper, Temporal variables), taken as written:
  every crossing counts (clean=False, the main analysis). Some insoles register 20 to 100 N in swing, and
  the paper does not say what it did with the false contacts this gives. A stride is kept only when its
  stance holds one toe-off and then one foot-strike of the other foot, as the definitions of single and
  double support need. VARIANT clean=True: contacts shorter than MIN_CONTACT are dropped, then gaps
  shorter than MIN_GAP are filled. The turns are always looked for with clean=True.
- Turns (O1). The paper removed them by hand and gives no rule. ASSUMPTION: see find_turns.
- Variables: Paper, Temporal variables and Force related variables, with the readings O5 and O6.
- g = 9.81 m/s2 and the sample standard deviation (n - 1) are standard choices.
"""
import hashlib
import io
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy import stats
from scipy.signal import butter, filtfilt, lfilter

BASE = "https://physionet.org/files/gaitpdb/1.0.0/"
SUMS_SHA256 = "44903ce52d5428ba218a9cdfd60d5646ab6674df4926233c756ae7c3c7cd50ec"
FS = 100.0  # Hz (format.txt; Paper, Experimental procedure)
THRESHOLD = 20.0  # N (Paper, Data processing and Temporal variables)
CUTOFF, ORDER = 15.0, 4  # Hz, order (Paper, Data processing)
SKIP = 5.0  # s (Paper, Data processing)
CORRIDOR = 25.0  # m (Paper, Experimental procedure)
G = 9.81
MIN_CONTACT, MIN_GAP = 0.30, 0.10  # s, variant, see above
Z_TURN, Z_EDGE, APART = 5.0, 3.0, 0.6  # assumption, see find_turns; the notebook varies all three

_session = requests.Session()
_sums = {}
_kept = {}  # files already read, in memory, so that no file is fetched twice


def fetch(path):
    """A file of version 1.0.0 as bytes, checked against the version's SHA256SUMS.txt."""
    if not _sums:
        raw = _session.get(BASE + "SHA256SUMS.txt", timeout=60).content
        assert hashlib.sha256(raw).hexdigest() == SUMS_SHA256
        for line in raw.decode().splitlines():
            digest, name = line.split(maxsplit=1)
            _sums[name.strip()] = digest
    if path in _kept:
        return _kept[path]
    for attempt in range(4):
        try:
            r = _session.get(BASE + path, timeout=60)
            r.raise_for_status()
            break
        except requests.RequestException:
            if attempt == 3:
                raise
    assert hashlib.sha256(r.content).hexdigest() == _sums[path], path
    _kept[path] = r.content
    return r.content


def file_list():
    """Every file of the version with its SHA-256, by name."""
    fetch("format.txt")
    return dict(sorted(_sums.items()))


def demographics():
    """demographics.txt, one row per participant. Rows are padded with empty tabs, so it is split here."""
    lines = [s.rstrip("\r").split("\t") for s in fetch("demographics.txt").decode().split("\n") if s.strip()]
    columns = lines[0][:20]
    d = pd.DataFrame([s[:20] for s in lines[1:]], columns=columns)
    for c in columns[2:]:
        d[c] = pd.to_numeric(d[c].str.strip(), errors="coerce")
    d["raw_id"] = d["ID"]
    d["ID"] = d["ID"].replace({"Juc010": "JuCo10"})  # misspelled in the file
    d["group"] = np.where(d["Group"] == 1, "PD", "CO")  # 1 for every ..Pt.., 2 for every ..Co..
    d["sex"] = d["Gender"].map({1: "M", 2: "F"})  # as demographics.html has them
    d["height_cm"] = np.where(d["Height"] > 3, d["Height"], 100 * d["Height"])  # Ju in cm, others in m
    return d.set_index("ID")


def read_walk(name):
    """All 19 columns of one recording: time, 8 left sensors, 8 right sensors, left and right totals."""
    return np.loadtxt(io.BytesIO(fetch(name + ".txt")))


def read_feet(name):
    """Left and right Fz (N), each the sum of the foot's eight sensors, before any processing."""
    a = read_walk(name)
    return a[:, 1:9].sum(axis=1), a[:, 9:17].sum(axis=1)


def read_many(names, reader=read_feet):
    with ThreadPoolExecutor(4) as pool:
        return dict(zip(names, pool.map(reader, names)))


def lowpass(x, how="zero"):
    b, a = butter(ORDER, CUTOFF / (FS / 2))
    x = np.where(x < THRESHOLD, 0.0, x)
    return filtfilt(b, a, x) if how == "zero" else lfilter(b, a, x)


def contacts(f, clean=False):
    """Foot-strike and toe-off sample of every complete contact: first sample at or above 20 N, first below."""
    e = np.diff((f >= THRESHOLD).astype(int))
    on, off = np.where(e == 1)[0] + 1, np.where(e == -1)[0] + 1
    if len(on) == 0:
        return on, off
    off = off[off > on[0]]
    on = on[: len(off)]
    if clean:
        long = off - on >= round(MIN_CONTACT * FS)  # contacts too short for a step are dropped
        on, off = on[long], off[long]
        gap = on[1:] - off[:-1] >= round(MIN_GAP * FS)  # then gaps too short for a swing are filled
        on, off = on[np.r_[True, gap]], off[np.r_[gap, True]]
    return on, off


def find_turns(feet_events, speed, z_turn=Z_TURN, z_edge=Z_EDGE, apart=APART, half=None, first=0.0):
    """Time windows (s) of the turns, from the stride pattern (O1, ASSUMPTION).

    For each foot's strides, the stride, stance and swing times are compared with the walk's median, in
    units of 1.4826 MAD (at least one sample, 10 ms); a stride's disturbance z is the largest of the three.
    A turn is a peak of z of at least z_turn, and turns are at least `apart` corridor lengths apart at the
    participant's speed, the largest peaks being taken first. It covers the strides around the peak, of
    either foot, that follow each other with z of at least z_edge. So a disturbance between two turns stays
    in the data. Disturbed strides that reach the end of the recording (stopping) are removed too.

    The defaults are this attempt's own choice. Two variants test the rule itself. half: a turn covers a fixed
    time, this many seconds on each side of its peak, however regular the strides there are, so that what is
    removed does not depend on how irregular it is. first: strides that begin before this time (s) are not
    used to find turns, so that the start of the walk cannot be taken for one.
    """
    rows = []
    for on, off in feet_events:
        t, st, sw = np.diff(on), (off - on)[:-1], on[1:] - off[:-1]
        z = np.zeros(len(t))
        for x in (t, st, sw):
            med = np.median(x)
            z = np.maximum(z, np.abs(x - med) / max(1.4826 * np.median(np.abs(x - med)), 1.0))
        rows += list(zip(on[:-1] / FS, on[1:] / FS, z))
    s = np.array(sorted(r for r in rows if r[0] >= first))
    windows, centres = [], []
    apart_s = apart * CORRIDOR / speed
    disturbed = s[:, 2] >= z_edge

    def grow(i):
        lo = hi = i
        while lo > 0 and disturbed[lo - 1]:
            lo -= 1
        while hi < len(s) - 1 and disturbed[hi + 1]:
            hi += 1
        return s[lo:hi + 1, 0].min(), s[lo:hi + 1, 1].max()

    for i in np.argsort(-s[:, 2]):
        if s[i, 2] < z_turn:
            break
        c = s[i, :2].mean()
        if all(abs(c - q) >= apart_s for q in centres):
            centres.append(c)
            windows.append(grow(i) if half is None else (c - half, c + half))
    if disturbed[-1]:
        windows.append(grow(len(s) - 1))
    return sorted(windows), sorted(centres)


def covered(windows, start, end):
    """Seconds between start and end that lie in any of the windows, overlaps counted once."""
    total, reached = 0.0, start
    for lo, hi in sorted(windows):
        lo, hi = max(lo, reached), min(hi, end)
        if hi > lo:
            total, reached = total + hi - lo, hi
    return total


def local_max(f):
    """Samples of the local maxima of f (a flat top counts once, at its first sample)."""
    d = np.sign(np.diff(f))
    keep = np.where(d != 0)[0]
    s = d[keep]
    k = np.where((s[:-1] > 0) & (s[1:] < 0))[0]
    return keep[k] + 1


def stride_table(left, right, mass, speed, filt="zero", turns="a", clean=False, last=False, curves=False,
                 detector=None):
    """One row per stride that is kept, with every variable of the paper. Times in ms, forces in BW.

    turns: "a" removes the strides that overlap a turn window, "b" also the stride of each foot before and
    after it, "keep" removes none. detector: options of find_turns other than its defaults. A stride is kept
    only if both feet's events around it are complete.
    """
    f = [lowpass(left, filt), lowpass(right, filt)]
    tot = f[0] + f[1]
    ev = [contacts(x, clean) for x in f]
    if last:  # variant: toe-off is the last sample at or above 20 N, not the first below it
        ev = [(on, off - 1) for on, off in ev]
    peaks = [local_max(x) for x in f]
    windows, centres = find_turns([contacts(x, True) for x in f], speed, **(detector or {}))
    bw = mass * G
    rows, cf, ct = [], [], []
    total = removed_events = in_turns = 0
    for k in (0, 1):
        on, off = ev[k]
        con, coff = ev[1 - k]
        a, b = on[:-1] / FS, on[1:] / FS
        hit = np.zeros(len(a), bool)
        if turns != "keep":
            for lo, hi in windows:
                hit |= (a < hi) & (b > lo)
            if turns == "b":
                hit = hit | np.r_[hit[1:], False] | np.r_[False, hit[:-1]]
        after = a >= SKIP
        total += int(after.sum())
        in_turns += int((after & hit).sum())
        for i in np.where(after & ~hit)[0]:
            s, e, nxt = on[i], off[i], on[i + 1]
            to = coff[(coff > s) & (coff < e)]  # contralateral toe-off, then foot-strike, in this stance
            fs = con[(con > s) & (con < e)]
            if len(to) != 1 or len(fs) != 1 or fs[0] <= to[0]:
                removed_events += 1
                continue
            to, fs = to[0], fs[0]
            stride = nxt - s
            r = dict(foot="LR"[k], start=s / FS, stride=stride, single=fs - to, double=to - s, stance=e - s)
            own = peaks[k][(peaks[k] > s) & (peaks[k] < e)]
            half = s + (e - s) / 2
            for name, cand in (("1", own[own < half]), ("2", own[own >= half])):  # O5 (a)
                if len(cand):
                    p = cand[np.argmax(f[k][cand])]
                    r["peak" + name], r["t_peak" + name] = f[k][p] / bw, p - s
            if len(own):  # O5 (b), and the front foot's first local maximum of the Methods
                r["peak1_b"], r["t_peak1_b"] = f[k][own[0]] / bw, own[0] - s
                r["peak2_b"], r["t_peak2_b"] = f[k][own[-1]] / bw, own[-1] - s
                r["front"] = f[k][own[0]] / bw
                j = np.where((con < s) & (coff == to))[0]  # the back foot, whose toe-off ends this double support
                back = peaks[1 - k][(peaks[1 - k] > con[j[0]]) & (peaks[1 - k] < to)] if len(j) else []
                if len(back):
                    r["back"] = f[1 - k][back[-1]] / bw
                    r["delta"], r["gwt"] = r["front"] - r["back"], own[0] - back[-1]
            p = s + np.argmax(tot[s:e])  # O6 (a): over stance; time from (i) latest strike, (ii) own strike
            r["tot"], r["t_tot"], r["t_tot_ii"] = tot[p] / bw, p - (fs if p >= fs else s), p - s
            p = s + np.argmax(tot[s:to + 1])  # O6 (b): over the double support that begins the stance
            r["tot_b"], r["t_tot_b"] = tot[p] / bw, p - s
            rows.append(r)
            if curves:
                x = np.linspace(s, e, 101)
                grid = np.arange(s, e + 1)
                cf.append(np.interp(x, grid, f[k][s:e + 1]) / bw)
                ct.append(np.interp(x, grid, tot[s:e + 1]) / bw)
    t = pd.DataFrame(rows)
    times = ["stride", "single", "double", "stance", "gwt"] + [c for c in t if c.startswith("t_")]
    for c in times:
        if c not in ("stride", "gwt"):
            t[c + "_pct"] = 100 * t[c] / t["stride"]
    t[times] *= 1000 / FS
    end = len(left) / FS
    info = dict(turns=len(centres), centres=centres, windows=windows, strides_after_5s=total, in_turns=in_turns,
                analysed_s=end - SKIP, window_s=covered(windows, SKIP, end),
                kept=len(t), bad_events=removed_events)
    if curves:
        each = {"Fz": np.array(cf), "Ftot": np.array(ct)}  # one row per stride of t
        info["curves"] = mean_curves(each, t.foot.values)
        if curves == "each":
            info["each_curve"] = each
    return t, info


def mean_curves(each, foot):
    """Mean over the stances of each foot, then over the feet (P6 of the claims file)."""
    return {q: np.array([c[foot == side].mean(axis=0) for side in "LR"]).mean(axis=0) for q, c in each.items()}


def summarise(t):
    """One value per participant and variable: mean, CV and SI, with readings O3 and O4."""
    v = [c for c in t.columns if c not in ("foot", "start")]
    left, right = t[t.foot == "L"], t[t.foot == "R"]
    ml, mr, sl, sr = left[v].mean(), right[v].mean(), left[v].std(), right[v].std()
    # O4 (a): each right stride with the left stride that starts next, within that right stride
    j = np.searchsorted(left.start.values, right.start.values, side="right")
    ok = j < len(left)
    r, l = right[v].values[ok], left[v].values[j[ok]]
    near = left.start.values[j[ok]] < right.start.values[ok] + right.stride.values[ok] / 1000
    r, l = r[near], l[near]
    si = 100 * np.abs(r - l) / (0.5 * (np.abs(r) + np.abs(l)))
    out = {("mean", c): (ml[c] + mr[c]) / 2 for c in v}
    out |= {("cv_a", c): 50 * (sl[c] / ml[c] + sr[c] / mr[c]) for c in v}
    out |= {("cv_b", c): 100 * t[c].std() / t[c].mean() for c in v}
    # share of the pooled variance that comes from the difference between the feet's means, not from stride to stride
    n = {k: x[v].count() for k, x in (("L", left), ("R", right))}
    within = ((n["L"] - 1) * sl**2 + (n["R"] - 1) * sr**2) / (n["L"] + n["R"] - 1)
    out |= {("between", c): 100 * (1 - within[c] / t[c].var()) for c in v}
    out |= {("si_a", c): np.nanmean(si[:, i]) for i, c in enumerate(v)}
    out |= {("si_b", c): 100 * abs(mr[c] - ml[c]) / (0.5 * (abs(mr[c]) + abs(ml[c]))) for c in v}
    out[("n", "strides_foot")] = len(t) / 2
    out[("n", "pairs")] = len(r)
    return out


def analyse(walks, people, curves=False, **options):
    """Per-participant table for the recordings in walks (participant -> (left, right) in N)."""
    rows, infos = {}, {}
    for pid, (left, right) in walks.items():
        p = people.loc[pid]
        t, info = stride_table(left, right, p["Weight"], p["speed"], curves=curves, **options)
        rows[pid], infos[pid] = summarise(t), info
    m = pd.DataFrame(rows).T
    m.columns = pd.MultiIndex.from_tuples(m.columns)
    return m.astype(float), infos


def sweep(walk, person, detectors):
    """summarise() with the number of turns, and the mean force curves, of one recording under each set of find_turns options.

    The turns only decide which strides are kept, so the strides are measured once and then selected.
    """
    left, right = walk
    t, info = stride_table(left, right, person["Weight"], person["speed"], turns="keep", curves="each")
    events = [contacts(lowpass(x), True) for x in (left, right)]
    a = np.round(t.start.values * FS)
    b = a + np.round(t.stride.values * FS / 1000)
    out, curves = {}, {}
    for name, options in detectors.items():
        windows, centres = find_turns(events, person["speed"], **options)
        hit = np.zeros(len(t), bool)
        for lo, hi in windows:
            hit |= (a / FS < hi) & (b / FS > lo)
        out[name] = summarise(t[~hit].reset_index(drop=True)) | {("n", "turns"): len(centres)}
        curves[name] = mean_curves({q: c[~hit] for q, c in info["each_curve"].items()}, t.foot.values[~hit])
    return out, curves


def ttest(m, group):
    """Unpaired two-sided Student's t-test, PD against control (Paper, Statistical analysis)."""
    a, b = m[group == "PD"].dropna(), m[group == "CO"].dropna()
    t, p = stats.ttest_ind(a, b)
    d = a.mean() - b.mean()
    half = stats.t.ppf(0.975, len(a) + len(b) - 2) * d / t if t else np.nan
    return dict(PD=a.mean(), PD_sd=a.std(), CO=b.mean(), CO_sd=b.std(), diff=d, ci_low=d - abs(half),
                ci_high=d + abs(half), t=t, p=p, nPD=len(a), nCO=len(b))
