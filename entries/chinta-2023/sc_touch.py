"""Load DANDI:000301 (Chinta & Pluta 2023) and compute the measures its reproduction uses.

load_all() streams the 14 files at the pinned version and returns, per mouse, spike times, the trial
table and the tracked whiskers. Nothing is written to disk.

Where the parameters come from. "Criterion" is claims/chinta-2023.yaml; "Methods" is the paper
(doi:10.1038/s41467-023-41755-z).

From the criteria, which cite the Methods:
- BASELINE_S, SUSTAINED_S, SUSTAINED_DELAY_S, ALPHA, the one-way ANOVA with Tukey's test and the classes
  of anova_tukey (Methods, Transient and sustained neuron classification).
- BIN_S, 50 ms, the bin of Fig. 2, for the population average on which the transient window is marked.
- decode: linear SVM, C = 1, all pairs voting, z-score from the training folds, 10 folds, 50 resamples,
  pseudo-populations (Methods, Surface movement statistical classifier; toolbox defaults).

Assumptions, for details the paper leaves open:
- Contact of a whisker with the surface (contact_index). The Methods (Transient and sustained neuron
  classification) say "Surface movement was defined as a GoW/LoW stimulus when at least one whisker
  gained or lost contact", found by "computerized whisker kinematic analysis and manual inspection of
  high-speed video" (Results). No threshold or list is given. Here a whisker touches the surface at a
  location when it bends as it protracts: its median curvature at the 90th to 98th percentile of its
  angle exceeds that at the 20th to 50th by more than CONTACT_THRESHOLD (1e-4 per pixel). Of 21
  whiskers in free air 19 are at or below 0.4, which bounds the threshold only from below. The value of 2
  and the percentiles are choices made here, and the notebook repeats the results from 0.5 to 7. The index
  is not checked against video, and counts cover tracked whiskers only.
- OUTSIDE, the six mice whose location 4 is taken as outside the whisker field, M40 to M45. The paper says
  that there were six and not which. Nine mice have a location 4. In M36 the whiskers still show contact
  there. In M37 and M38 they show none, so that the contact index gives the same class (a loss, and a gain
  on return) without the rule. In M42 and M43 one whisker keeps a high index there, and the rule decides.
  In the six the surface goes 1.2 to 1.4 units from home (surface_motion), in M36 to M38 0.6 to 0.72. The
  class of the movement to and from a location outside the field is fixed by the paper.
- PEAK_THRESHOLD, for the variant N of movement_classes only.
- transient_window: local minima on either side of the largest peak within 1 s, for the troughs the
  authors marked by eye. The search range of 1 s is a choice made here. classify offers two
  variants of the rule.
- touches, bouts, touch_score: onset of touch in M50 and M52, which the paper takes from high-speed video by
  a procedure it does not describe. None of the detectors is adopted. A touch is 3 frames with the curvature k robust s.d. above that of the same whisker at the same
  angle in free air. Rest is 0.5 s with the whisker within 5 degrees; whisking is
  a range over 15 degrees in 100 ms. External touches start during protraction (phase from -180 to 0),
  "without trials where the surface pushed against a protracted whisker" (Results).
- intact: M45 is trimmed from trial 175 (the files' control flag). M38 is taken as trimmed from trial 206,
  where its video ends and a pause of 96 s follows. It has no flag; it leaves 51 trials, as in M45, and the two mice have the 156
  units of the paper's trimming experiment. Its responses persist until about trial 234, so the notebook
  repeats the claim with that start.

Standard choices that cannot change an outcome: settle (0.2 s) after a movement, GLITCH (curvature of
tracking errors), the first label of each whisker for its angle and phase, and the size of thread pools.

Found in the files: whisker angles of M36 and M37 are in radians (RADIAN_FILES) and are converted here.
Surface positions are labelled mm and hold inches; they are used as stored.
"""
from __future__ import annotations

import re
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from functools import lru_cache

import h5py
import numpy as np
import remfile
from dandi.dandiapi import DandiAPIClient
from scipy import stats

DANDISET_ID = "000301"
DANDISET_VERSION = "0.230806.0034"

MAIN = ["M26", "M27", "M29", "M36", "M37", "M38", "M40", "M41", "M42", "M43", "M44", "M45"]
TOUCH = ["M50", "M52"]
RADIAN_FILES = ("M36", "M37")

MOTOR_HZ = 20000       # rate of the two series of the surface motor
ENCODER = "stimulus/presentation/surface motor encoder output: ticks and direction /data"
M38_TRIMMED = 206      # first trial taken as trimmed in M38 (assumption, see above)

BASELINE_S = 0.300
SUSTAINED_S = 0.300
SUSTAINED_DELAY_S = 1.0
BIN_S = 0.050
ALPHA = 0.05


def asset_urls() -> dict[str, str]:
    """Subject id -> streaming URL at the pinned version."""
    with DandiAPIClient() as client:
        ds = client.get_dandiset(DANDISET_ID, DANDISET_VERSION)
        return {a.path[4:7]: a.get_content_url(follow_redirects=1, strip_query=True)
                for a in ds.get_assets() if a.path.endswith(".nwb")}


def versions() -> list[str]:
    """Every published version of the dandiset in the archive."""
    with DandiAPIClient() as client:
        return [v.identifier for v in client.get_dandiset(DANDISET_ID).get_versions() if v.identifier != "draft"]


def load_session(mouse: str, url: str, whiskers: bool = True) -> dict:
    """Spikes, trials and (optionally) whisker angle, phase and curvature of one mouse."""
    with h5py.File(remfile.File(url), "r") as f:
        units = f["units"]
        index = np.r_[0, units["spike_times_index"][:]].astype(int)
        times = units["spike_times"][:]
        spikes = [times[a:b] for a, b in zip(index[:-1], index[1:])]
        electrodes = f["general/extracellular_ephys/electrodes"]
        table = {k: electrodes[k][:] for k in ("channel_number", "group_name", "x", "y", "z")}
        trials = {c: f["intervals/trials"][c][:] for c in f["intervals/trials"]}
        core = f["specifications/core"]
        schema = "".join(x[()].decode() if isinstance(x[()], bytes) else x[()] for v in core.values() for x in v.values())
        s = dict(mouse=mouse, spikes=spikes, trials=trials, electrodes=table,
                 electrode_text={k: str(electrodes[k].attrs["description"]) for k in ("x", "y", "z")},
                 schema_x=re.search(r"x coordinate of the channel location[^\"]*", schema)[0],
                 unit_channel=units["channel_number"][:],
                 session_start=f["session_start_time"][()].decode(),
                 description=f["general/experiment_description"][()].decode(),
                 subject={k: f["general/subject"][k][()].decode() for k in f["general/subject"]},
                 behavior=sorted(f["processing/behavior"]), unit_columns=sorted(units))
        if whiskers:
            b = f["processing/behavior"]
            get = lambda name: b[f"{name}/SpatialSeries/data"][:].astype("f4")
            ts = b["Whisker_angle L1/SpatialSeries"]
            s["t"] = ts["timestamps"][:]
            s["control"] = ts["control"][:]
            s["angle_unit"] = str(ts["data"].attrs["unit"])
            s["curvature_unit"] = str(b["Curvature W1/SpatialSeries/data"].attrs["unit"])
            label = b["Whisker_label 1/SpatialSeries/data"]
            s["label_unit"], xy = str(label.attrs["unit"]), label[:20000]
            s["label_range"] = (float(np.nanmin(xy)), float(np.nanmax(xy)))
            n = sum(k.startswith("Curvature") for k in b)
            s["n_whiskers"] = n
            s["n_labels"] = sum(k.startswith("Whisker_angle") for k in b)
            scale = 180 / np.pi if mouse in RADIAN_FILES else 1.0
            s["angle"] = [get(f"Whisker_angle L{4 * w + 1}") * scale for w in range(n)]
            s["phase"] = [get(f"Phase_angle L{4 * w + 1}") for w in range(n)]
            s["curvature"] = [get(f"Curvature W{w + 1}") for w in range(n)]
    s["trial_of_frame"] = (np.searchsorted(trials["start_time"], s["t"], side="right") - 1
                           if whiskers else None)
    return s


def surface_motion(job):
    """Position of the surface at home and away in every trial, and the ticks of its motor, for one mouse.

    Single samples are read from the 20 kHz series: 50 ms before each excursion, and halfway between its
    end and the return. Ticks are counted in 4 trials, in 1 s with the surface still and while it moves.
    """
    mouse, url = job
    with h5py.File(remfile.File(url), "r") as f:
        T = {c: f["intervals/trials"][c][:] for c in f["intervals/trials"]}
        location, encoder = f["stimulus/presentation/surface_location/data"], f[ENCODER]
        go, stop, back = (T[f"surface_{k}_time"] for k in ("excursion_start", "excursion_stop", "return_start"))
        moved = np.flatnonzero(T["surface_location"] > 0)
        at = lambda x: float(location[int(x * MOTOR_HZ)])
        ticks = {"still": 0, "moving": 0}
        for n in moved[2:12:3]:
            for name, a, b in (("still", go[n] - 1.2, go[n] - 0.2), ("moving", go[n] - 0.05, stop[n] + 0.05)):
                ticks[name] += int((np.diff(encoder[int(a * MOTOR_HZ):int(b * MOTOR_HZ), 0]) != 0).sum())
        return mouse, dict(trial=moved, location=T["surface_location"][moved].astype(int), home=np.array([at(x - 0.05) for x in go[moved]]),
                           away=np.array([at(x) for x in (stop[moved] + back[moved]) / 2]), exc_s=(stop - go)[moved],
                           ret_s=(T["surface_return_stop_time"] - back)[moved], ticks=ticks, unit=str(location.attrs["unit"]))


def contents(mouse):
    """Every group and dataset of a mouse's file with its shape and description; numbered names are collapsed."""
    seen = {}
    with h5py.File(remfile.File(asset_urls()[mouse]), "r") as f:
        def visit(name, o):
            if name.startswith("specifications"):
                return
            key = re.sub(r"(W|L|label |shank)\d+", r"\1#", name)
            text = " ".join(str(o.attrs[k]) for k in ("description", "unit") if k in o.attrs)
            seen.setdefault(key, f"{key} {getattr(o, 'shape', '')} {text}".strip())
        f.visititems(visit)
    return list(seen.values())


def surface_motions(workers=14):
    """surface_motion() of every mouse, in processes that mostly wait for the archive."""
    with ProcessPoolExecutor(workers) as pool:
        return dict(pool.map(surface_motion, sorted(asset_urls().items())))


def load_all(mice=None, whiskers: bool = True, workers: int = 14) -> dict[str, dict]:
    urls = asset_urls()
    mice = mice or sorted(urls)
    with ThreadPoolExecutor(workers) as pool:
        out = pool.map(lambda m: load_session(m, urls[m], whiskers), mice)
        return dict(zip(mice, out))


def counts(spikes, start, stop):
    """Units x events spike counts in [start, stop)."""
    start, stop = np.asarray(start), np.asarray(stop)
    return np.array([np.searchsorted(s, stop) - np.searchsorted(s, start) for s in spikes], float)


def binned(spikes, events, edges):
    """Units x events x bins rates (spikes/s)."""
    grid = np.asarray(events)[:, None] + np.asarray(edges)[None]
    c = np.array([np.searchsorted(s, grid) for s in spikes], float)
    return np.diff(c, axis=2) / np.diff(edges)


def intact(s, m38_trimmed=None):
    """Trials recorded with whiskers intact."""
    n = len(s["trials"]["start_time"])
    ok = np.ones(n, bool)
    if s["mouse"] == "M45":
        ok[175:] = False
    if s["mouse"] == "M38":
        ok[M38_TRIMMED if m38_trimmed is None else m38_trimmed:] = False
    return ok


def movements(s, trials=None):
    """{(kind, location): onset times}; kind 'exc' leaves the centre, 'ret' returns to it."""
    t = s["trials"]
    keep = intact(s) if trials is None else trials
    out = {}
    for loc in np.unique(t["surface_location"]):
        if loc == 0:
            continue
        m = (t["surface_location"] == loc) & keep
        out["exc", int(loc)] = t["surface_excursion_start_time"][m]
        out["ret", int(loc)] = t["surface_return_start_time"][m]
    return out


def onsets(s, classes, wanted):
    """Pooled onsets of the movements whose class is in `wanted`."""
    ev = movements(s)
    x = [ev[k] for k, c in classes.items() if c in wanted and k in ev]
    return np.concatenate(x) if x else np.array([])


def rate(s, events, start, stop):
    """Mean rate per unit from `start` to `stop` s after the events."""
    return counts(s["spikes"], np.asarray(events) + start, np.asarray(events) + stop).mean(1) / (stop - start)


def transient_window(s, events, search=1.0):
    """Local minima on either side of the largest peak of the 50 ms population average in 0 to `search` s."""
    edges = np.arange(-0.5, 1.5001, BIN_S)
    pop = binned(s["spikes"], events, edges).mean((0, 1))
    c = (edges[1:] + edges[:-1]) / 2
    after = np.flatnonzero((c > 0) & (c < search))
    p = after[np.argmax(pop[after])]
    a = p
    while a > 0 and c[a] > 0 and pop[a - 1] < pop[a]:
        a -= 1
    b = p
    while b < len(pop) - 1 and pop[b + 1] < pop[b]:
        b += 1
    return max(edges[a], 0.0), edges[b + 1], c, pop


def window_rates(s, events, window):
    """Units x events x 3 rates in baseline, transient and sustained windows."""
    ev = np.asarray(events)
    a, b = window
    w = [(-BASELINE_S, 0.0), (a, b), (b + SUSTAINED_DELAY_S, b + SUSTAINED_DELAY_S + SUSTAINED_S)]
    return np.stack([counts(s["spikes"], ev + x, ev + y) / (y - x) for x, y in w], 2)


@lru_cache(None)
def tukey_critical(k, df):
    """Critical value of the studentized range for k groups at ALPHA."""
    return stats.studentized_range.ppf(1 - ALPHA, k, df)


def anova_tukey(r):
    """One-way ANOVA (MATLAB anova1) over the 3 windows and Tukey's test (multcompare), per unit."""
    u, n, k = r.shape
    m = r.mean(1)
    sse = ((r - m[:, None]) ** 2).sum((1, 2))
    ssb = n * ((m - m.mean(1, keepdims=True)) ** 2).sum(1)
    df = k * (n - 1)
    mse = np.where(sse > 0, sse / df, np.nan)
    p = stats.f.sf(ssb / (k - 1) / mse, k - 1, df)
    crit = tukey_critical(k, df) * np.sqrt(mse / n)
    d = lambda i, j: m[:, i] - m[:, j]
    with np.errstate(invalid="ignore"):
        sustained = np.abs(d(0, 2)) > crit
        transient = (d(1, 0) > crit) & (d(1, 2) > crit)
        anova = p < ALPHA
    return dict(p=p, anova=anova, transient=transient, sustained=sustained,
                responsive=transient | sustained, means=m)


# ---------------------------------------------------------------- whisker contact

def location_of_frame(s, settle=0.2):
    """Location of the surface at each frame while it is still; -1 while it moves, and when trimmed."""
    tr, t, T = s["trial_of_frame"], s["t"], s["trials"]
    loc = T["surface_location"][tr]
    exc0, exc1 = T["surface_excursion_start_time"][tr], T["surface_excursion_stop_time"][tr]
    ret0, ret1 = T["surface_return_start_time"][tr], T["surface_return_stop_time"][tr]
    with np.errstate(invalid="ignore"):
        away = (t > exc1 + settle) & (t < ret0)
        home = (loc == 0) | (t < exc0) | (t > ret1 + settle)
    out = np.where(away, loc, np.where(home, 0, -1)).astype(int)
    out[~intact(s)[tr]] = -1
    return out


def contact_index(s):
    """{(whisker, location): curvature at 90th-98th percentile angles minus that at 20th-50th} x 1e4."""
    loc = location_of_frame(s)
    out = {}
    for w in range(s["n_whiskers"]):
        a, c = s["angle"][w], s["curvature"][w]
        for l in np.unique(loc[loc >= 0]):
            m = (loc == l) & np.isfinite(c)
            q = np.percentile(a[m], [20, 50, 90, 98])
            low, high = (a > q[0]) & (a < q[1]) & m, (a > q[2]) & (a < q[3]) & m
            out[w, int(l)] = 1e4 * float(np.median(c[high]) - np.median(c[low]))
    return out


def contact_changes(index, threshold):
    """{location: (whiskers gained, whiskers lost) by the excursion}; the return is the reverse."""
    whiskers = sorted({w for w, _ in index})
    out = {}
    for l in sorted({l for _, l in index} - {0}):
        now = [index[w, l] > threshold for w in whiskers]
        home = [index[w, 0] > threshold for w in whiskers]
        out[l] = (sum(n and not h for n, h in zip(now, home)), sum(h and not n for n, h in zip(now, home)))
    return out


# ---------------------------------------------------------------- decoder

def svm_predict(x, y, test):
    """Linear SVM, C = 1, all-pairs voting: the predictions of sklearn's SVC (libsvm), without its overhead."""
    from sklearn.svm import _libsvm
    _libsvm.set_verbosity_wrap(0)
    n = int(y.max()) + 1
    kernel = np.ascontiguousarray(x @ x.T)
    support, _, per_class, coef, intercept, *_ = _libsvm.fit(kernel, y.astype(float), svm_type=0,
                                                             kernel="precomputed", C=1.0, tol=1e-3)
    k = test @ x[support].T
    s = np.r_[0, np.cumsum(per_class)]
    votes, p = np.zeros((len(test), n)), 0
    for i in range(n):
        for j in range(i + 1, n):
            d = (k[:, s[i]:s[i + 1]] @ coef[j - 1, s[i]:s[i + 1]]
                 + k[:, s[j]:s[j + 1]] @ coef[i, s[j]:s[j + 1]] + intercept[p])
            p += 1
            votes[:, i] += d > 0
            votes[:, j] += d <= 0
    return votes.argmax(1)


def decode(rates, labels, rng, folds=10, resamples=50, pseudo=True, zscore="train"):
    """Accuracy per time bin. rates is trials x units x bins, labels the location of each trial.

    pseudo=True is the toolbox default (basic_DS): one trial of each location per fold, drawn for each
    neuron independently. pseudo=False keeps trials simultaneous, with as many per fold as the rarest
    location allows.
    """
    classes, labels = np.unique(labels, return_inverse=True)
    classes = np.arange(len(classes))
    n_tr, n_un, n_bin = rates.shape
    if zscore == "all":
        sd = rates.std(0)
        rates = (rates - rates.mean(0)) / np.where(sd > 0, sd, 1)
    per = 1 if pseudo else min((labels == c).sum() for c in classes) // folds
    y = np.repeat(classes, folds * per)
    fold = np.tile(np.repeat(np.arange(folds), per), len(classes))
    hits = np.zeros(n_bin)
    for _ in range(resamples):
        parts = []
        for c in classes:
            idx = np.flatnonzero(labels == c)
            if pseudo:
                pick = np.argsort(rng.random((n_un, len(idx))), axis=1)[:, :folds]
                parts.append(rates[idx[pick].T, np.arange(n_un)[None]])
            else:
                parts.append(rates[rng.permutation(idx)[:folds * per]])
        x = np.concatenate(parts)
        for k in range(folds):
            te = fold == k
            tr = ~te
            mu, sd = x[tr].mean(0), x[tr].std(0, ddof=1)
            z = (x - mu) / np.where(sd > 0, sd, 1) if zscore == "train" else x
            for b in range(n_bin):
                hits[b] += np.mean(svm_predict(z[tr, :, b], y[tr], z[te, :, b]) == y[te])
    return hits / (resamples * folds)


# ---------------------------------------------------------------- touch onsets (M50, M52)

GLITCH = 100e-4


def touch_score(s):
    """Per whisker, curvature in robust s.d. above the same whisker's free-whisking curvature at that angle."""
    loc = location_of_frame(s)
    out = []
    for w in range(s["n_whiskers"]):
        a, c = s["angle"][w], s["curvature"][w].astype(float)
        c = np.where(np.abs(c) < GLITCH, c, np.nan)
        free = (loc == 4) & np.isfinite(c)
        edges = np.percentile(a[free], np.linspace(0, 100, 31))
        mid = (edges[1:] + edges[:-1]) / 2
        b = np.clip(np.digitize(a, edges) - 1, 0, 29)
        med = np.array([np.median(c[free & (b == i)]) for i in range(30)])
        mad = np.array([np.median(np.abs(c[free & (b == i)] - med[i])) for i in range(30)]) * 1.4826
        out.append((c - np.interp(a, mid, med)) / np.interp(a, mid, mad))
    return out


def runs(mask, length):
    """First index of every run of at least `length` True values."""
    d = np.diff(np.r_[0, mask.astype(int), 0])
    a, b = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
    return a[b - a >= length], b[b - a >= length]


def in_touch(s, k):
    """Frames in which any whisker scores above k for at least 3 frames, with whisker index of the first."""
    mask = np.zeros(len(s["t"]), bool)
    for z in touch_score(s):
        a, b = runs(np.nan_to_num(z) > k, 3)
        for x, y in zip(a, b):
            mask[x:y] = True
    return mask


def whisk_range(s, frames=50):
    """Range of the first whisker's angle over the preceding and the following 100 ms."""
    from scipy.ndimage import maximum_filter1d, minimum_filter1d
    a = s["angle"][0]
    r = maximum_filter1d(a, frames, origin=0) - minimum_filter1d(a, frames, origin=0)
    return r


def bouts(s, rest_s=0.5, still_deg=5.0, move_deg=15.0):
    """Start of rest and restart of whisking after at least rest_s of rest, as frames, within one trial.

    Rest is found on a centered 100 ms range, which ends up to 50 ms before the whisker moves. The restart
    is therefore the first frame at which the whisker is more than still_deg from its median angle at rest.
    """
    r, angle = whisk_range(s), s["angle"][0]
    a, b = runs(r < still_deg, int(rest_s * 500))
    out = []
    for x, y in zip(a, b):
        stop = min(y + 250, len(r))
        up = np.flatnonzero(r[y:stop] > move_deg)
        left = np.flatnonzero(np.abs(angle[y:stop] - np.median(angle[x:y])) > still_deg)
        if len(up) and len(left) and s["trial_of_frame"][x] == s["trial_of_frame"][min(y + max(up[0], left[0]), len(r) - 1)]:
            out.append((x, y + left[0]))
    return np.array(out).reshape(-1, 2)


def protraction_peaks(s):
    """Frames of the peaks of protraction of the first whisker, at least 40 ms apart, over 5 degrees."""
    from scipy.signal import find_peaks
    return find_peaks(s["angle"][0], prominence=5, distance=20)[0]


def stop_onset(s, peak, margin=2.0):
    """First frame of the protraction ending at `peak` that is within `margin` degrees of its angle."""
    a, i = s["angle"][0], peak
    while i > 0 and a[i - 1] > a[peak] - margin and peak - i < 50:
        i -= 1
    return i


def touches(s, detector="position", k=3.0, rest_s=0.5):
    """External and self-generated touch onsets, and whisking onsets in air, as frame indices.

    External: first touch after the surface starts back from outside the whisker field. Self: first
    touch, within 1 s, of a bout that starts from rest with the surface in reach. Air: bouts that start
    from rest with it out of reach.
    "curvature": first of 3 frames above k robust s.d. of free whisking (touch_score); external touches
    are kept when the whisker that touches protracts at onset (phase between -180 and 0).
    "position": the surface stops the protraction. External: the first protraction peak after the return
    starts that falls short of the 5th percentile of the peaks in the 3 s before it. Self: the first
    peak that reaches the contact angle at home (25th percentile of the peaks there while whisking).
    Onset is when that protraction comes within 2 degrees of its peak, so all are during protraction.
    """
    t, T, tr = s["t"], s["trials"], s["trial_of_frame"]
    loc = location_of_frame(s, settle=0.0)
    a = s["angle"][0]
    peaks = protraction_peaks(s)
    if detector == "curvature":
        score = np.nan_to_num(np.array(touch_score(s)))
        mask = in_touch(s, k)
        onset = np.flatnonzero(np.diff(np.r_[0, mask.astype(int)]) == 1)
    else:
        moving = whisk_range(s) > 15
        home = peaks[(loc[peaks] == 0) & moving[peaks]]
        contact_angle = np.percentile(a[home], 25)
    external, pushed, missed = [], 0, 0
    for n in np.flatnonzero((T["surface_location"] == 4) & intact(s)):
        ret = T["surface_return_start_time"][n]
        if detector == "curvature":
            j = onset[(t[onset] > ret) & (tr[onset] == n)]
            if len(j) and s["phase"][int(np.argmax(score[:, j[0]]))][j[0]] >= 0:
                pushed += 1
                continue
        else:
            before = peaks[(t[peaks] > ret - 3) & (t[peaks] < ret) & (tr[peaks] == n)]
            after = peaks[(t[peaks] > ret) & (tr[peaks] == n)]
            if len(before) < 5:
                missed += 1
                continue
            j = after[a[after] < np.percentile(a[before], 5)]
            j = [stop_onset(s, j[0])] if len(j) else []
        if len(j):
            external.append(j[0])
        else:
            missed += 1
    self_, air = [], []
    for x, y in bouts(s, rest_s):
        if loc[y] == 4:
            air.append(y)
        elif loc[y] == 0 and intact(s)[tr[y]]:
            if detector == "curvature":
                if mask[x:y].mean() > 0.5:
                    continue
                j = onset[(onset >= y) & (onset < y + 500) & (tr[onset] == tr[y])]
            else:
                j = peaks[(peaks >= y) & (peaks < y + 500) & (tr[peaks] == tr[y]) & (a[peaks] >= contact_angle)]
                j = [stop_onset(s, j[0])] if len(j) else []
            if len(j):
                self_.append(j[0])
    return dict(external=np.array(external, int), self=np.array(self_, int), air=np.array(air, int),
                pushed=pushed, missed=missed)


def decode_job(job):
    """decode() on (rates, labels, seed, options), for a process pool."""
    rates, labels, seed, options = job
    return 100 * decode(rates, labels, np.random.default_rng(seed), **options)


# ---------------------------------------------------------------- movement classes

OUTSIDE = ("M40", "M41", "M42", "M43", "M44", "M45")   # mice whose location 4 is out of reach
CONTACT_THRESHOLD = 2.0
PEAK_THRESHOLD = 0.3


def movement_classes(s, reading="K", threshold=CONTACT_THRESHOLD):
    """{(kind, location): 'GoW' | 'LoW' | 'both' | 'none' | 'unknown'} for a mouse.

    K: whisker kinematics (contact_index), calibrated on free whisking; location 4 of the six OUTSIDE
       mice is a loss and its return a gain, as the paper fixes it.
    O: only what the paper fixes: movements to and from the location outside the whisker field.
    N: a location counts as a contact change when its movements raise the population rate by at least
       PEAK_THRESHOLD of baseline; the direction with the larger peak is the gain. Circular for any
       claim about whether contact changes drive the response, so a variant only.
    """
    locs = sorted({l for _, l in movements(s)})
    out = {}
    if reading == "K":
        for l, (gain, loss) in contact_changes(contact_index(s), threshold).items():
            name = lambda g, h: "both" if g and h else "GoW" if g else "LoW" if h else "none"
            out["exc", l], out["ret", l] = name(gain, loss), name(loss, gain)
        if s["mouse"] in OUTSIDE:
            out["exc", 4], out["ret", 4] = "LoW", "GoW"
        return out
    for l in locs:
        if l == 4 and s["mouse"] in OUTSIDE:
            out["exc", l], out["ret", l] = "LoW", "GoW"
        elif reading == "O":
            out["exc", l] = out["ret", l] = "unknown"
        else:
            peak = {}
            for kind in ("exc", "ret"):
                _, _, c, pop = transient_window(s, movements(s)[kind, l])
                base = pop[c < 0].mean()
                peak[kind] = (pop[(c > 0) & (c < 1)].max() - base) / base
            change = max(peak.values()) >= PEAK_THRESHOLD
            gain = max(peak, key=peak.get)
            for kind in peak:
                out[kind, l] = "none" if not change else "GoW" if kind == gain else "LoW"
    return out


def classify(s, classes, window="a", test="i", trials=None):
    """Transient window and per-neuron classes of a mouse from its GoW/LoW movements.

    window 'a': troughs around the population peak; 'b': 0 to 500 ms. Two variants that the criterion does
    not list test the rule for (a): 'type', the same rule for each movement type on its own, and 'early',
    the peak sought in the first 500 ms only. test 'i': each movement type alone, a neuron counting when
    any gives the response; 'ii': all GoW/LoW trials pooled. Mice with no GoW/LoW movement use all their
    movements (claims file). `trials` replaces the intact trials.
    """
    ev = movements(s, trials)
    keys = [k for k, c in classes.items() if c in ("GoW", "LoW", "both") and k in ev]
    fallback = not keys
    keys = keys or list(ev)
    pooled = np.concatenate([ev[k] for k in keys])
    win = (0.0, 0.5) if window == "b" else transient_window(s, pooled, 0.5 if window == "early" else 1.0)[:2]
    wins = {k: transient_window(s, ev[k])[:2] if window == "type" else win for k in ev}
    sets = [(ev[k], wins[k]) for k in keys] if test == "i" else [(pooled, win)]
    res = [anova_tukey(window_rates(s, e, w)) for e, w in sets]
    out = {k: np.any([r[k] for r in res], 0) for k in ("anova", "transient", "sustained", "responsive")}
    out.update(window=win, windows=wins, keys=keys, fallback=fallback, n=len(s["spikes"]))
    return out
