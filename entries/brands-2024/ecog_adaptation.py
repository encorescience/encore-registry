"""Load OPENNEURO:ds004194 snapshot 3.0.0 and compute the measures of Brands et al. (2024).

Where each method comes from. "Methods" and "Results" are those of doi:10.1371/journal.pcbi.1012161,
"claims" is claims/brands-2024.yaml, whose header letters (B), (E), (V), (C), (P), (S), (T), (M), (R) are
used here, and "code" is github.com/ABra1993/tAdaptation_ECoG at commit
09cd778fac545d406cba39ba408f0f00fbe39975, the repository the paper links.

(B) The broadband is the authors' own output of their step, derivatives/ECoGBroadband.
(E) Epochs of 819 samples with the onset at index 102, second onsets as in `TWO` (code, timepoints_*.txt).
    Exclusion above mean + 2 SD of the trial maxima (Methods, Trial selection; code for "mean plus").
    Percent signal change per run against 100 to 0 ms before onset (Methods), 200 to 0 ms as a variant (code).
(V), (C), (P), (S), (T) See the functions.
(M), (R) are in dn_models.py.

Standard choices that cannot change a result: files are fetched in parallel; ties in argmax take the first.
"""
import io
import json
import re
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy.ndimage import gaussian_filter1d
from scipy.signal import savgol_filter
from scipy.stats import norm

DATASET, TAG = "ds004194", "3.0.0"   # openneuro:ds004194/3.0.0, doi:10.18112/openneuro.ds004194.v3.0.0
SUBJECTS = ["sub-p11", "sub-p12", "sub-p13", "sub-p14"]
CATS = ["BODIES", "BUILDINGS", "FACES", "OBJECTS", "SCENES", "SCRAMBLED"]
AREAS = ["V1-V3", "VOTC", "LOTC"]
MS = np.array([17, 33, 67, 134, 267, 533])     # nominal durations and ISIs (Methods, Experimental procedure)
FS, NT, ON = 512, 819, 102
T = (np.arange(NT) - ON) / FS
ONE = [(102, 110), (102, 118), (102, 136), (102, 170), (102, 238), (102, 374)]      # code, timepoints_onepulse.txt
TWO = [(102, 170, 178, 246), (102, 170, 186, 255), (102, 170, 204, 272),
       (102, 170, 238, 306), (102, 170, 306, 374), (102, 170, 442, 511)]            # code, timepoints_twopulse.txt
WIN = 300                                      # AUC window, samples from onset (code, time_window.txt)
BRANDS = "derivatives/Brandsetal2024TemporalAdaptationECoG/"
V13 = {"V1", "V2", "V3", "V1v", "V1d", "V2v", "V2d", "V3v", "V3d"}
VOT = {"hV4", "VO1", "VO2"}
NOT_LOT = {"none", "SPL1", "FEF"}


def seed(claim):
    """The registry's seed of a claim (protocol, author, step 3)."""
    return zlib.crc32(f"brands-2024/{claim}".encode())


SEED_STEPS = [0, 1000, 2000, 3000, 4000]


# ---------------------------------------------------------------- archive
_files = {}


def files():
    """Every file of the snapshot: {name: {size, id, url}}."""
    if not _files:
        q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, TAG))
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=300)
        r.raise_for_status()
        for f in r.json()["data"]["snapshot"]["files"]:
            if not f["directory"]:
                _files[f["filename"]] = dict(size=int(f["size"]), id=f["id"], url=f["urls"][0])
    return _files


READ = {}     # name -> id of every file read


def fetch(name):
    f = files()[name]
    for attempt in range(5):
        try:
            r = requests.get(f["url"], timeout=300)
            r.raise_for_status()
            READ[name] = f["id"]
            return r.content
        except requests.RequestException:
            if attempt == 4:
                raise


def fetch_all(names, workers=16):
    with ThreadPoolExecutor(workers) as ex:
        return dict(zip(names, ex.map(fetch, names)))


def table(raw, sep="\t", **kw):
    return pd.read_csv(io.BytesIO(raw), sep=sep, **kw)


# ---------------------------------------------------------------- recordings
def area_of(benson, wang):
    """Methods, Electrode localization: V1-V3, then VOTC, then LOTC, by either atlas."""
    labels = {benson, wang}
    if labels & V13:
        return "V1-V3"
    if labels & VOT:
        return "VOTC"
    if labels - NOT_LOT:
        return "LOTC"
    return "none"


def runs_of(sub):
    """Six-category runs in the order of the authors' events.txt: the repeated-image task, then the others."""
    out = [n for n in files() if n.startswith(f"derivatives/ECoGBroadband/{sub}/") and "task-sixcat" in n
           and n.endswith("_ieeg.eeg")]
    task = lambda n: re.search(r"task-(\w+?)_run-(\d+)", n).groups()
    return sorted(out, key=lambda n: (task(n)[0] != "sixcatloctemporal", task(n)))


class Subject:
    """Epochs of one patient. `x` holds the six-category trials (electrode, trial, sample), raw broadband."""

    def __init__(self, sub):
        self.sub = sub
        eeg = runs_of(sub)
        side = [n.replace("_ieeg.eeg", s) for n in eeg for s in ("_ieeg.vhdr", "_events.tsv", "_channels.tsv")]
        meta = fetch_all(side + [BRANDS + f"data_subjects/{sub}/electrodes.txt"])
        el = table(meta[BRANDS + f"data_subjects/{sub}/electrodes.txt"], sep=",", keep_default_na=False)
        self.names = el.name.tolist()
        self.benson, self.wang = el.benson14_varea.tolist(), el.wang15_mplbl.tolist()
        self.area = [area_of(b, w) for b, w in zip(self.benson, self.wang)]
        ev, blocks = [], []
        for n in eeg:                                   # one recording in memory at a time
            h = meta[n.replace(".eeg", ".vhdr")].decode()
            chans = re.findall(r"^Ch\d+=([^,]+),", h, re.M)
            assert "IEEE_FLOAT_32" in h and "MULTIPLEXED" in h and "SamplingInterval=1.953125e+03" in h
            cols = [chans.index(c) for c in self.names]
            raw = np.frombuffer(fetch(n), "<f4").reshape(-1, len(chans))
            e = table(meta[n.replace("_ieeg.eeg", "_events.tsv")])
            task, run = re.search(r"task-(\w+?)_run-(\d+)", n).groups()
            e["task"], e["run"] = task, f"{task}-{run}"
            start = e.event_sample.to_numpy() - 1 - ON          # event_sample counts from 1
            idx = start[:, None] + np.arange(NT)
            blocks.append(raw[idx][:, :, cols].transpose(2, 0, 1))
            ev.append(e)
        self.x = np.concatenate(blocks, axis=1)
        self.ev = pd.concat(ev, ignore_index=True)
        name = self.ev.trial_name.str
        self.ev["cat"] = name.split("-").str[0]
        self.ev["level"] = name.split("-").str[-1].astype(int) - 1
        self.ev["kind"] = np.where(self.ev.task != "sixcatloctemporal", "different",
                                   np.where(name.contains("ONEPULSE"), "one", "two"))
        peak = self.x.max(axis=2).astype(float)
        self.excluded = peak > (peak.mean(1) + 2 * peak.std(1))[:, None]

    def psc(self, base=51):
        """Percent signal change per run against the `base` samples before onset (51: 100 ms; 102: 200 ms)."""
        y = self.x.copy()
        y[self.excluded] = np.nan
        for r in self.ev.run.unique():
            k = np.flatnonzero(self.ev.run == r)
            b = np.nanmean(np.nanmean(y[:, k, ON - base:ON].astype(float), axis=2), axis=1)
            y[:, k] = (y[:, k] - b[:, None, None]) / np.abs(b)[:, None, None]
        return y


# ---------------------------------------------------------------- selection
def onset(mean, rule="methods"):
    """(V) Response onset of a mean time course, in samples after stimulus onset, or None.

    methods: z-scored over the epoch, the first of the 150 samples after onset that starts a run of at least
    60 samples above 0.85. code: Savitzky-Golay (101, 3), threshold norm.ppf(0.85), and only the first
    crossing is tried, within the 150 samples (utils.stimulus_onset)."""
    m = savgol_filter(mean, 101, 3) if rule == "code" else mean
    above = (m - m.mean()) / m.std() > (norm.ppf(0.85) if rule == "code" else 0.85)
    if rule == "code":
        w = above[ON:ON + 150]
        if not w.any():
            return None
        i = int(np.argmax(w))
        return i if w[i:i + 60].all() else None
    for i in range(150):
        if above[ON + i:ON + i + 60].all():
            return i
    return None


def zscore(y, how):
    """(V) y: duration trials of one electrode (trial, sample). a: over the samples of the mean response, the
    whole epoch; a2: the same from onset to the end of the longest stimulus; b: the code's, over trials."""
    if how == "b":
        return float(np.mean((np.nanmean(y, 0) / np.nanstd(y, 0, ddof=1))[ON:374]))
    m = np.nanmean(y, 0)
    m = m if how == "a" else m[ON:374]
    return float(m.mean() / m.std())


# (C) Samples over which d' is taken. The Methods say "over time" and no more; the code uses the whole epoch. The two other
# windows are readings of "over time" added after the first verification round.
DWIN = {"": slice(None), "_on": slice(ON, None), "_533": slice(ON, 374)}


def dprime(y, cats, how, scrambled_in_other, ncat=6):
    """(C) Equation 1 for each category. y: duration trials (trial, sample). a: means and SDs over the samples of
    the mean time courses; b: over the time-averaged responses of single trials (code)."""
    d = []
    for c in CATS[:ncat]:
        other = (cats != c) if scrambled_in_other else (cats != c) & (cats != "SCRAMBLED")
        p, q = y[cats == c], y[other]
        ax = 0 if how == "a" else 1
        p, q = np.nanmean(p, ax), np.nanmean(q, ax)
        d.append((np.nanmean(p) - np.nanmean(q)) / (np.sqrt(np.nanvar(p) + np.nanvar(q)) / 2))
    return np.array(d)


def authors_lists():
    """The electrode lists the authors deposited."""
    names = {"visual": "electrodes_visuallyResponsive_manuallyAssigned.txt",
             0.5: "electrodes_categorySelective_0-5.txt", 0.75: "electrodes_categorySelective_0-75.txt",
             1.0: "electrodes_categorySelective_1-0.txt"}
    raw = fetch_all([BRANDS + "data_subjects/" + v for v in names.values()])
    return {k: table(raw[BRANDS + "data_subjects/" + v], sep=" ", index_col=0, keep_default_na=False)
            for k, v in names.items()}


# ---------------------------------------------------------------- time courses per electrode
def reduce_electrode(y, ev):
    """Mean time courses of one electrode from its percent-signal-change trials (trial, sample).

    cond: the 72 time courses for the models (kind, category, level, sample). The rest is per set of trials,
    0 all, 1 preferred, 2 non-preferred category, for four definitions of the preferred category (P):
    "peak", the largest maximum of the category's mean response over duration trials (Results, "eliciting the maximum
    response"), "mean", the largest time average of it, "dprime", the largest d' (code), and "dprime_a", the largest
    d' over the samples of the mean responses (claims (C), readings a and i). Scrambled
    is never preferred and counts among the non-preferred (code). one and two are the means per duration and
    per ISI; mix is the mean per ISI with the different-image pairs included (code, for the first response)."""
    kind, cat, lev = ev.kind.to_numpy(), ev.cat.to_numpy(), ev.level.to_numpy()
    mean = lambda k: np.nanmean(y[k], axis=0) if np.isfinite(y[k, 0]).any() else np.full(NT, np.nan)
    out = {"cond": np.array([[[mean((kind == k) & (cat == c) & (lev == j)) for j in range(6)] for c in CATS]
                             for k in ("one", "two")])}
    one = kind == "one"
    resp = np.array([mean(one & (cat == c)) for c in CATS[:5]])
    pref = {"peak": int(resp[:, ON:].max(1).argmax()), "mean": int(resp[:, ON:].mean(1).argmax()),
            "dprime": int(dprime(y[one], cat[one], "b", True, 5).argmax()),
            "dprime_a": int(dprime(y[one], cat[one], "a", False, 5).argmax())}
    out["pref"] = pref
    sets = {("all", 0): np.ones(len(ev), bool)}
    for how, c in pref.items():
        sets[how, 1], sets[how, 2] = cat == CATS[c], cat != CATS[c]
    for key, m in sets.items():
        out[key] = {"one": np.array([mean(m & one & (lev == j)) for j in range(6)]),
                    "two": np.array([mean(m & (kind == "two") & (lev == j)) for j in range(6)]),
                    "mix": np.array([mean(m & (kind != "one") & (lev == j)) for j in range(6)])}
    return out


def first_response(one, two, how="a"):
    """(S) First response: the 134 ms duration trials and the repetition trials of each ISI up to the second
    onset. a: plain mean of the conditions available at each sample; b: the code's running average.
    one, two: (electrode, level, sample)."""
    f = one[:, 3].copy()
    if how == "b":
        for i in range(6):
            s = slice(ON, TWO[i][2])
            f[:, s] = np.nanmean([f[:, s], two[:, i, s]], axis=0)
        return f
    stack = np.concatenate([f[:, None], two], axis=1)
    for i in range(6):
        stack[:, i + 1, :ON] = np.nan
        stack[:, i + 1, TWO[i][2]:] = np.nan
    return np.nanmean(stack, axis=1)


# ---------------------------------------------------------------- (T) bootstrap and test
def weights(n, rng, reps=1000):
    """Resamples of n electrodes with replacement, as the share of each electrode in each resample. With reps 0,
    the plain mean over the electrodes as the only row."""
    if reps == 0:
        return np.full((1, n), 1.0 / n)
    k = rng.integers(0, n, (reps, n))
    w = np.zeros((reps, n))
    np.add.at(w, (np.arange(reps)[:, None], k), 1.0 / n)
    return w


def boot_mean(w, x):
    """Mean time course of each resample; an electrode without trials in a condition is left out of it (code)."""
    ok = np.isfinite(x[..., :1])
    shape = x.shape[1:]
    num = w @ np.where(ok, x, 0).reshape(len(x), -1)
    den = w @ np.broadcast_to(ok, x.shape).reshape(len(x), -1).astype(float)
    return (num / den).reshape((len(w),) + shape)


def ci(v, axis=0):
    """Median and 68% interval over resamples."""
    return np.nanpercentile(v, [50, 16, 84], axis=axis)


def sign_p(d):
    """Two-tailed sign test of the Methods: the smaller of the shares of differences below and above zero."""
    return float(min((d < 0).mean(), (d > 0).mean()))


ALPHA, ALPHA3 = 0.025, 0.008      # Methods, Bootstrapping procedure and statistical testing


# ---------------------------------------------------------------- (S) summary metrics on (resample, ..., sample)
def time_to_peak(x):
    """Seconds from onset to the maximum while the 533 ms stimulus is on (code)."""
    return x[..., ON:374].argmax(-1) / FS


def fwhm(x, rule="methods"):
    """Seconds from the first sample above half maximum to the first below it after the peak.

    methods: half of the maximum. code: half way between the minimum and maximum of the 300 samples after onset.
    The peak is searched in those 300 samples (code). A response that never falls below half is given the end
    of the epoch and counted by `open_width`."""
    w = x[..., ON:ON + WIN]
    pk = w.argmax(-1)
    half = w.max(-1) / 2 if rule == "methods" else (w.max(-1) + w.min(-1)) / 2
    above = x[..., ON:] > half[..., None]
    i = np.arange(above.shape[-1])
    rise = above.argmax(-1)
    fell = ~above & (i > pk[..., None])
    fall = np.where(fell.any(-1), fell.argmax(-1), above.shape[-1] - 1)
    return (fall - rise) / FS


def open_width(x):
    w = x[..., ON:ON + WIN]
    late = np.arange(NT - ON) > w.argmax(-1)[..., None]
    return float((~((x[..., ON:] <= w.max(-1)[..., None] / 2) & late).any(-1)).mean())


def recovery(first, two):
    """AUC of each second response over the AUC of the first. first (rep, sample), two (rep, ISI, sample)."""
    a1 = np.trapezoid(first[:, ON:ON + WIN], axis=-1)
    a2 = [np.trapezoid(two[:, i, TWO[i][2]:TWO[i][2] + WIN] - first[:, TWO[i][2]:TWO[i][2] + WIN], axis=-1)
          for i in range(6)]
    return np.stack(a2, -1) / a1[:, None]


def log_fit(r):
    """Equation 8, y = c + a log(x), x in seconds: returns c (long-term recovery) and a for each row."""
    x = np.log(np.array([17, 33, 67, 133, 267, 533]) / 1000)      # code, cond_temp.txt
    a, c = np.polyfit(x, r.T, 1)
    return c, a


class Boot:
    """Bootstrapped area time courses and their metrics. sets: {area: dict(one=, two=, first=)} by electrode."""

    def __init__(self, sets, sd, reps=1000, same=False):
        rng = np.random.default_rng(sd)
        self.m, w = {}, None
        for k, s in sets.items():
            n = len(next(iter(s.values())))
            w = w if (same and w is not None) else weights(n, rng, reps)
            m = {}
            if "one" in s:
                o = boot_mean(w, s["one"])
                m["one"] = o
                m["ttp"] = time_to_peak(o[:, 5])
                m["fwhm"], m["fwhm_code"] = fwhm(o), fwhm(o, "code")
            if "two" in s:
                f, t = boot_mean(w, s["first"]), boot_mean(w, s["two"])
                m["first"], m["two"] = f, t
                m["rec"] = recovery(f, t)
                m["avg"] = m["rec"].mean(1)
                m["long"], m["slope"] = log_fit(m["rec"])
            self.m[k] = m

    def med(self, q):
        return {k: np.median(m[q], axis=0) for k, m in self.m.items()}

    def p(self, q, a, b, j=None):
        x, y = self.m[a][q], self.m[b][q]
        return sign_p(x - y) if j is None else sign_p(x[:, j] - y[:, j])


def shown_curves(one):
    """Time courses as drawn in Figure 4A: each bootstrapped area mean over its maximum across the six durations,
    averaged over resamples and smoothed with a Gaussian of SD 10 samples (legend and code). -> (duration, sample)"""
    return gaussian_filter1d((one / one[..., ON:].max((1, 2), keepdims=True)).mean(0), 10, axis=-1)


def judged(claim, builds, judges):
    """Apply a criterion. builds: {reading: seed -> bootstrap}, the main reading first; judges: {reading of the
    measure: bootstrap -> (outcome R, P or N, {quantity: value})}. Every reading is judged under the claim's seed and the
    four further ones. Prints the outcome under each seed, the values under the claim's own, and for the main
    reading the range over the five. Returns {(reading, measure): outcomes}."""
    out, main = {}, None
    for b, build in builds.items():
        boots = [build(seed(claim) + k) for k in SEED_STEPS]
        for j, judge in judges.items():
            res = [judge(x) for x in boots]
            out[b, j] = "".join(r[0] for r in res)
            print(f"{b + (' | ' + j if j else ''):58s} {out[b, j]}  " + "  ".join(f"{k} {v:.4g}" for k, v in res[0][1].items()))
            main = main or res
    print("range over the five seeds, first row: " + "  ".join(
        f"{k} {min(r[1][k] for r in main):.4g} to {max(r[1][k] for r in main):.4g}" for k in main[0][1]))
    return out


# ---------------------------------------------------------------- (B) broadband from the re-referenced voltage
BANDS = [70, 80, 90, 100, 130, 140, 150, 160, 190]        # lower edges, 10 Hz wide (bidsEcogBroadband.m, Example 2)


def broadband(x, bands=BANDS):
    """Broadband of ECoG_utils at commit 1dd4ea48 (ecog_extractBroadband.m, butterpass_eeglabdata_nyu.m): per
    band a causal Butterworth filter, 3 dB in the band and 60 dB at half its lower and twice its upper edge (matched
    at the stop band), moved back by its mean group delay in the band; squared magnitude of the analytic signal;
    geometric mean over bands. x: (sample, channel)."""
    from scipy.signal import butter, hilbert, sosfilt, sosfreqz
    total = 0
    for lo in bands:
        p = np.tan(np.pi * np.array([lo, lo + 10]) / FS)
        s = np.tan(np.pi * np.array([lo / 2, min(2 * (lo + 10), FS / 2 - 1e-6)]) / FS)
        nat = np.min(np.abs((s ** 2 - p[0] * p[1]) / (s * (p[1] - p[0]))))
        order = int(np.ceil(np.log10((1e6 - 1) / (10 ** 0.3 - 1)) / (2 * np.log10(nat))))
        w0 = nat / (1e6 - 1) ** (1 / (2 * order))
        h = w0 * (p[1] - p[0]) / 2
        edge = np.sqrt(h * h + p[0] * p[1]) + np.array([-h, h])
        sos = butter(order, 2 * np.arctan(edge) / np.pi, "band", output="sos")
        f, H = sosfreqz(sos, 8192, fs=FS)
        delay = -np.gradient(np.unwrap(np.angle(H)), f) * FS / (2 * np.pi)
        shift = int(round(delay[(f >= lo) & (f <= lo + 10)].mean()))
        y = np.roll(sosfilt(sos, x, axis=0), -shift, axis=0)
        total = total + np.log(np.abs(hilbert(y, axis=0)) ** 2)
    return np.exp(total / len(bands))


# ---------------------------------------------------------------- one patient, reduced to what the notebook uses
def clock_check(s, y, rows):
    """Per run, do the trials' ISI labels fit the recording? Trials of 17 and 533 ms ISI are told apart by the nearer of
    two templates, the mean responses to each in the other runs, over the responsive electrodes. Returns the share
    right with the run's own labels and with the labels moved by one trial. Then, with all trials and the templates of
    all twelve conditions from the other runs, the squared error of the run for its own labels and for labels moved
    by 1 to 10 trials either way: the number of moves that fit as well or better (0 when the labels are right), and how
    far the own error lies below the mean of the moved ones, in their SDs."""
    z = y[rows]
    z = np.nanmean(z / np.nanmax(np.abs(np.nanmean(z, 1)), axis=1)[:, None, None], axis=0)
    out = []
    lev, two = s.ev.level.to_numpy(), (s.ev.kind != "one").to_numpy()
    for r in s.ev.run.unique():
        here = (s.ev.run == r).to_numpy()
        tem = [np.nanmean(z[~here & two & (lev == k)], 0) for k in (0, 5)]
        idx = np.flatnonzero(here)
        right = []
        for move in (0, 1):
            l, t = np.roll(lev[idx], move), np.roll(two[idx], move)
            k = t & np.isin(l, (0, 5)) & np.isfinite(z[idx, 0])
            d = [((z[idx][k] - m) ** 2)[:, ON:].sum(1) for m in tem]
            right.append(float(((d[1] < d[0]) == (l[k] == 5)).mean()))
        cond = lev + 6 * two
        tem = np.array([np.nanmean(z[~here & (cond == c)], 0)[ON:] for c in range(12)])
        good = np.isfinite(z[idx, 0])
        cost = {m: float(((z[idx][good][:, ON:] - tem[np.roll(cond[idx], m)[good]]) ** 2).mean()) for m in range(-10, 11)}
        moved = np.array([v for m, v in cost.items() if m])
        out.append((s.sub, r, int(k.sum()), *right, int((moved <= cost[0]).sum()), float((moved.mean() - cost[0]) / moved.std())))
    return out


def summarize(sub):
    """Everything the notebook needs from one patient, so that the epochs need not stay in memory."""
    import warnings
    warnings.simplefilter("ignore")            # means over conditions with no trial left are NaN, by design
    lists = authors_lists()
    vis = lists["visual"]
    s = Subject(sub)
    b = BRANDS + f"data_subjects/{sub}/"
    theirs = table(fetch(b + "excluded_epochs.txt"), sep=" ", index_col=0).to_numpy()
    status = table(fetch(b + "channels.txt"), sep=",", keep_default_na=False).status.tolist()
    mine = [i for i, n in enumerate(s.names) if any(((L.subject == sub) & (L.electrode == n)).any() for L in lists.values())]
    one = (s.ev.kind == "one").to_numpy()
    cats = s.ev.cat[one].to_numpy()
    out = dict(sub=sub, n=len(s.names), trials=s.ev.groupby(["task", "run", "kind"]).size(),
               excluded=100 * s.excluded.mean(), same_exclusions=bool((theirs == s.excluded).all()),
               raw=(float(s.x.min()), float(np.median(s.x)), float(s.x.max())), red={}, sel=[], fit_input=[])
    lev = s.ev.groupby(["kind", "level"])
    out["timing"] = pd.concat([lev.duration.agg(["min", "max"]), lev.ISI.agg(["min", "max"])], axis=1,
                              keys=["duration", "ISI"])
    chan = mine[0]
    text = pd.read_csv(io.BytesIO(fetch(b + f"epochs_b/epochs_b_channel{chan + 1}.txt")), header=None).to_numpy()
    out["epoch_diff"] = (s.names[chan], text.shape, float(np.abs(text.T / s.x[chan] - 1).max()))
    # The authors' model input, model_fit/*/data.txt, against the same means with the electrode's own exclusions and
    # with, besides, those of the electrode whose row number is the position in the electrode list.
    inputs = fetch_all([BRANDS + f"model_fit/visuallyResponsive/{sub}_{e}/data.txt" for e in vis.electrode[vis.subject == sub]], 8)
    for base in (51, 102):
        y = s.psc(base)
        for i, n in enumerate(s.names):
            t = y[i, one]
            m = np.nanmean(t, 0)
            r = dict(sub=sub, el=n, area=s.area[i], benson=s.benson[i], wang=s.wang[i], base=base, status=status[i],
                     onset=onset(m), onset_code=onset(m, "code"))
            for h in ("a", "a2", "b"):
                r["z_" + h] = zscore(t, h)
            for h in "ab":
                for k in (0, 1):
                    for w, part in DWIN.items():
                        r[f"d_{h}{k}{w}"] = dprime(t[:, part], cats, h, k)
            least = t[cats == CATS[int(np.argmin(r["d_b1"]))]]            # the code's rule: onset and z-score on the
            o = onset(np.nanmean(least, 0), "code")                       # least preferred category
            q = np.nanmean(least, 0) / np.nanstd(least, 0, ddof=1)
            r["onset_least"], r["z_least"] = o, np.nan if o is None else float(np.mean(q[ON + o:375]))
            out["sel"].append(r)
            if base == 51 and i not in mine and s.area[i] != "none" and r["onset"] is not None and r["z_b"] > 0.2:
                mine.append(i)                                            # passes (V), not in the authors' lists
        for i in mine:
            out["red"][sub, s.names[i], base] = reduce_electrode(y[i], s.ev)
        if base == 102:
            for row in vis.index[vis.subject == sub]:
                i = s.names.index(vis.electrode[row])
                raw = inputs[BRANDS + f"model_fit/visuallyResponsive/{sub}_{s.names[i]}/data.txt"]
                a = table(raw, sep=" ").iloc[:, 3:].to_numpy(float)
                own = out["red"][sub, s.names[i], base]["cond"].reshape(72, NT)
                z = y[i].copy()
                z[s.excluded[row]] = np.nan
                both = reduce_electrode(z, s.ev)["cond"].reshape(72, NT)
                used = (s.ev.kind != "different").to_numpy()
                out["fit_input"].append((sub, s.names[i], row, np.abs(a - own).max(), np.abs(a - both).max(),
                                         np.corrcoef(a.ravel(), own.ravel())[0, 1],
                                         int((s.excluded[row] & ~s.excluded[i] & used).sum())))
        if base == 51:
            rows = [s.names.index(e) for e in vis.electrode[(vis.subject == sub) & (vis.varea != "none")]]
            out["clock"] = clock_check(s, y, rows)
            own = y[rows]
            out["psc"] = (float(np.nanmin(own)), float(np.nanmedian(own)), float(np.nanmax(own)))
        del y
    out["read"] = dict(READ)
    return out
