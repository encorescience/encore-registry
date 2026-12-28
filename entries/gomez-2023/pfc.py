"""Loading and measures for Gomez, Dooley & Blumberg (2023) on DRYAD:18931zd1w, version 212314.

The files are MATLAB 5 databases, one struct per recording. This module reads them in place and
computes the measures of the paper. Where a parameter comes from is given at each function:
"Methods" is the paper's Materials and methods, "code" is
https://github.com/lexjgomez/Gomez_et_al_2023 at commit 53d289b76363d841590cb78182402175c997887d,
"criterion" is the claim's criterion in claims/gomez-2023.yaml.

What the files leave to the reader (shown in the notebook's data check):
- `ranges.nTimes` holds the periods of a state (start, end), and is what the code reads. In
  `ranges.times` and `ranges.level`, level 1 marks the time OUTSIDE the state.
- Neurons1 and Raw1 are M1, Neurons2 and Raw2 are M2 or mPFC (the paper's unit counts fit this).
- `moveData` has no sampling rate; 100 samples/s (the video rate, Methods, Data acquisition) makes
  its length match the recording's.
"""

import hashlib
import zlib
from pathlib import Path

import numpy as np
import scipy.io as sio
from scipy import stats

VERSION = "212314"
DRYAD_ID = "18931zd1w"
# The workflow stages the pinned version here, checked against its digests (docs/archives/dryad.md).
DATA = Path("/tmp") / "dryad" / DRYAD_ID / VERSION
PAPER = "gomez-2023"
EVENTS = ["Twitch", "Wake", "Stim"]
FPS = 100.0  # Methods, Data acquisition: video at 100 frames/s


def sha256(name):
    return hashlib.sha256((DATA / name).read_bytes()).hexdigest()


def seed(claim, extra=0):
    """The seed the protocol sets for a claim, plus `extra`."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + extra


# ---------------------------------------------------------------- loading
def _mat(name):
    return sio.loadmat(DATA / name, squeeze_me=True, struct_as_record=False)


def _vec(x):
    return np.atleast_1d(np.asarray(x, dtype=float)).ravel()


def _ranges(r):
    """{type: (raw times, level, nTimes)} as stored."""
    out = {}
    for g in np.atleast_1d(r.ranges):
        n = getattr(g, "nTimes", None)
        n = None if n is None or np.size(n) == 0 else np.asarray(n, float).reshape(-1, 2)
        out[str(g.type)] = (_vec(g.times), _vec(g.level), n)
    return out


def _events(r):
    return {str(e.type): _vec(e.times) for e in np.atleast_1d(r.events)}


def _units(n):
    n = np.atleast_1d(n)
    return [_vec(u.times) for u in n], [str(u.type) for u in n]


def _record(r, **extra):
    raw = _ranges(r)
    rec = dict(name=str(r.name), events=_events(r), raw_ranges=raw,
               ranges={k: v[2] for k, v in raw.items()}, **extra)
    for f in ("age", "sex"):
        if hasattr(r, f):
            v = getattr(r, f)
            rec[f] = int(v) if f == "age" else str(v)
    if hasattr(r, "Neurons1"):
        rec["units"], rec["unit_types"] = map(list, zip(_units(r.Neurons1), _units(r.Neurons2)))
    if hasattr(r, "Raw1_Onset"):
        rec["bursts"] = [_vec(r.Raw1_Onset), _vec(r.Raw2_Onset)]
        rec["end"] = float(r.endTime)
    return rec


def load_main():
    """Experiment 1, spike times: {"M1-M2": [...], "M1-mPFC": [...]}."""
    out = {}
    for key, f in (("M1-M2", "M1_M2_Database.mat"), ("M1-mPFC", "M1_PFC_Database.mat")):
        out[key] = [_record(r, set=key) for r in _mat(f)["Database"]]
        for r in out[key]:
            r["group"] = "P8" if r["age"] < 10 else "P12"  # code: age < 10
    return out


def load_bursts():
    """Experiment 1, the paper's own spindle-burst onsets at P8. `pup` is the name without the
    rfa/pfc suffix, which is the name used in the spike databases."""
    s = _mat("SpindleBursts_Main.mat")["SpindleBursts_Main"]
    out = {"M1-M2": [_record(r, set="M1-M2") for r in s.M1_M2],
           "M1-mPFC": [_record(r, set="M1-mPFC") for r in s.M1_PFC]}
    for rs in out.values():
        for r in rs:
            r["pup"] = r["name"].removesuffix("rfa").removesuffix("pfc")
    return out


def periods_from_level(times, level):
    """Periods of a state from `times` and `level`: from each level 0 to the next level 1. Used only
    for SpindleBursts_Urethane.mat, whose nTimes are empty."""
    out = [(t, u) for t, u, l in zip(times[:-1], times[1:], level[:-1]) if l == 0]
    if level[0] == 1 and times[0] > 0:
        out.insert(0, (0.0, times[0]))
    return np.array(out)


def load_urethane():
    """Experiment 2: {"Urethane": [...], "Saline": [...]}, with `pre` and `post`, the two 30 min
    recordings without the stimulations (claims file, conventions), `move` and `move_baseline` (the
    file's moveBL, the baseline of Methods, Analysis of changes in movement quantity), and the
    paper's spindle-burst onsets."""
    a = _mat("Urethane_Database.mat")["Urethane_Database"]
    b = _mat("SpindleBursts_Urethane.mat")["SpindleBursts_Urethane"]
    out = {}
    for g in ("Urethane", "Saline"):
        sb = {str(r.name): _record(r) for r in getattr(b, g)}
        recs = []
        for r in getattr(a, g):
            rec = _record(r, set=g)
            rec["pup"] = rec["name"].removesuffix("ureth").removesuffix("sal")
            m = np.atleast_1d(r.moveData)[0]
            rec["move"], rec["move_baseline"] = _vec(m.values), float(r.moveBL)
            for k, w in (("pre", "BehaviorPRE"), ("post", "BehaviorPOST")):
                n = rec["ranges"][w]
                rec[k + "_all"] = n
                rec[k] = n[[np.argmax(np.diff(n, axis=1).ravel())]]  # the 30 min period
            rec["bursts"] = sb[rec["pup"]]["bursts"]
            rec["burst_record"] = sb[rec["pup"]]
            recs.append(rec)
        out[g] = recs
    return out


# ---------------------------------------------------------------- periods and rates
def in_periods(t, periods):
    """Mask of the times strictly inside any period (code: FiringRates, Spindles_by_State)."""
    t = np.asarray(t)
    m = np.zeros(len(t), bool)
    for a, b in periods:
        m |= (t > a) & (t < b)
    return m


def duration(periods):
    return float(np.diff(periods, axis=1).sum())


def rate(t, periods):
    """Events inside the periods over their summed duration, per second. `t` is sorted, as every
    series in the files is (checked in the notebook)."""
    n = np.searchsorted(t, periods[:, 1], "left") - np.searchsorted(t, periods[:, 0], "right")
    return n.sum() / duration(periods)


def unit_rates(units, periods):
    return np.array([rate(u, periods) for u in units])


# ---------------------------------------------------------------- sensory responses
def peth(events, spikes, pre=0.5, window=1.0, step=0.01):
    """Perievent histogram in spikes/s: 1 s window, 0.5 s before the event, 10 ms bins (Methods,
    Analysis of sensory activity; code: lxcorrel)."""
    n = int(round(window / step))
    edges = np.round(-pre + step * np.arange(n + 1), 6)
    lo = np.searchsorted(spikes, events + edges[0])
    hi = np.searchsorted(spikes, events + edges[-1], side="right")
    d = np.concatenate([spikes[a:b] - e for a, b, e in zip(lo, hi, events)]) if len(events) else []
    return np.histogram(d, edges)[0] / len(events) / step


def is_responsive(h, first=50):
    """Mean of 0 to 200 ms above the mean of -500 to -200 ms by more than 2 SD of those 30 baseline
    bins (Methods, Analysis of sensory activity; code: Keep_Responsive, SD with n - 1). `first=49`
    gives the code's response window, which as indexed starts one bin before the event."""
    base = h[:30]
    return h[first:70].mean() > base.mean() + 2 * base.std(ddof=1)


def responsive(rec, area, event, first=50):
    """(mask of responsive units, histograms) of one area for one event type."""
    hs = np.array([peth(rec["events"][event], u) for u in rec["units"][area]])
    return np.array([is_responsive(h, first) for h in hs]), hs


def _count(spikes, a, b):
    return np.searchsorted(spikes, b) - np.searchsorted(spikes, a)


def activation_rate(rec, area, event, mask, denominator="responsive", at_least=False):
    """Percentage of events that activate the area (Methods, Analysis of sensory activity,
    paragraph 3): a responsive unit has an event response when its spikes from 0 to 300 ms exceed
    1.5 times those from -500 to -200 ms; the area is activated when more than 30% of its units do.
    Zero when the area has no responsive unit."""
    if not mask.any():
        return 0.0
    ev = rec["events"][event]
    hit = np.array([_count(u, ev, ev + 0.3) > 1.5 * _count(u, ev - 0.5, ev - 0.2)
                    for u, m in zip(rec["units"][area], mask) if m])
    frac = hit.sum(0) / (mask.sum() if denominator == "responsive" else len(mask))
    return 100 * np.mean(frac >= 0.3 - 1e-12 if at_least else frac > 0.3 + 1e-12)


# ---------------------------------------------------------------- spindle bursts and events
def preceded(bursts, events, window=0.5):
    """Fraction of bursts with an event in the 500 ms before their onset (Methods, Analysis of
    sensory activity, paragraph 4). NaN with no bursts."""
    if len(bursts) == 0:
        return np.nan
    events = np.sort(events)
    return np.mean(np.searchsorted(events, bursts, side="right")
                   > np.searchsorted(events, bursts - window))


def event_periods(rec, event):
    """The period matching an event type: AS, wake, or first to last stimulation (criterion of
    fig6s1-spindles-follow-events-m1-m2; the last is its stated assumption)."""
    if event == "Stim":
        s = rec["events"]["Stim"]
        return np.array([[s.min(), s.max()]])
    return rec["ranges"]["ActiveSleep" if event == "Twitch" else rec["wake_key"]]


class _Joined:
    """The periods of a state laid end to end, to redraw times within them."""

    def __init__(self, periods):
        self.p = periods[np.argsort(periods[:, 0])]
        self.len = np.diff(self.p, axis=1).ravel()
        self.start = np.r_[0, np.cumsum(self.len)]
        self.total = self.start[-1]

    def join(self, t):
        t = np.sort(t)
        i = np.searchsorted(self.p[:, 0], t, side="right") - 1
        return self.start[i] + (t - self.p[i, 0])

    def split(self, u):
        i = np.clip(np.searchsorted(self.start, u, side="right") - 1, 0, len(self.len) - 1)
        return self.p[i, 0] + (u - self.start[i])


def chance(bursts, events, periods, rng, how, n=100):
    """Mean fraction over n = 100 reshuffles of burst and event onsets within the periods (Methods).
    how = "uniform": both sets redrawn uniformly; "intervals": the intervals between onsets
    permuted, with those to the start and end of the joined periods (criterion, readings a and b)."""
    j = _Joined(periods)
    b, e = (j.join(x[in_periods(x, periods)]) for x in (bursts, events))
    if len(b) == 0:
        return np.nan

    def draw(x):
        if how == "uniform":
            return j.split(rng.uniform(0, j.total, len(x)))
        gaps = np.diff(np.r_[0, x, j.total])
        return j.split(np.cumsum(rng.permutation(gaps))[:-1])

    return np.mean([preceded(draw(b), draw(e)) for _ in range(n)])


# ---------------------------------------------------------------- Experiment 2
def movement(rec, period, baseline=None, above=True):
    """Movement in a period, in pixel changes per frame: the trace less its baseline, summed and
    divided by the period's length (Methods, Analysis of changes in movement quantity). `baseline`
    is the file's moveBL unless given. above=True counts only movement above the baseline (samples
    below it are zero), an ASSUMPTION: the Methods do not say what becomes of samples below the
    baseline, and in most urethane pups most of the trace after injection is below it. The stored
    baselines are multiples of ten, above the quietest windows, as a movement threshold would be.
    above=False subtracts it from all."""
    a, b = (int(round(x * FPS)) for x in period[0])
    x = rec["move"][a:b] - (rec["move_baseline"] if baseline is None else baseline)
    return np.maximum(x, 0).mean() if above else x.mean()


def quiet_baseline(rec, period):
    """Mean of the five 1 s windows of a period with the least movement: a variant of the baseline,
    "the mean pixel change across five 1-s windows during which no movement occurred" (Methods)."""
    a, b = (int(round(x * FPS)) for x in period[0])
    n = int(FPS)
    w = rec["move"][a:a + (b - a) // n * n].reshape(-1, n).mean(1)
    return np.sort(w)[:5].mean()


def discontinuity(rec, area, rng, n=7, draws=50):
    """Three measures of discontinuous activity before the stimulations, each higher when activity is
    less continuous. ASSUMPTION: the paper names no measure (criterion of continuity-p8-p12).
    1. the fraction of 1 s bins without a spike in n units; 2. the SD over the mean of the counts of
    n units in 1 s bins, both averaged over random draws of n = 7 units, the smallest area, as P12
    recordings hold more units; 3. the ISI at which each unit's survivor curve falls to 5%, the
    paper's own measure in Figure 7D, averaged over units."""
    end = rec["events"]["Stim"].min()
    units = [u[u < end] for u in rec["units"][area]]
    c = np.array([np.histogram(u, np.arange(int(end) + 1))[0] for u in units])
    x = np.array([c[rng.choice(len(c), n, replace=False)].sum(0) for _ in range(draws)])
    isi = [np.percentile(np.diff(u), 95) for u in units if len(u) > 20]
    return [(x == 0).mean(), (x.std(1) / x.mean(1)).mean(), np.mean(isi)]


def isis(units, period):
    """Interspike intervals of each unit inside the period."""
    a, b = period[0]
    return [np.diff(u[(u > a) & (u < b)]) for u in units]


# ---------------------------------------------------------------- statistics
def asin(p):
    """Arcsine of the square root (claims file, conventions), of a proportion. The paper does not give
    the form; this one gives its printed t values in Figures 5B, 5C, 6C and 6-S1 (notebook)."""
    return np.arcsin(np.sqrt(np.asarray(p, float)))


def paired(a, b):
    """Two-sided paired t test: t, p, df, Cohen's d (mean over SD of the differences)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    ok = np.isfinite(a) & np.isfinite(b)
    d = (a - b)[ok]
    if np.allclose(d, d[0]):
        return dict(t=np.nan, p=np.nan, df=len(d) - 1, d=np.nan)
    t, p = stats.ttest_1samp(d, 0)
    return dict(t=t, p=p, df=len(d) - 1, d=d.mean() / d.std(ddof=1))


def unpaired(a, b):
    """Two-sided unpaired t test with pooled variance: t, p, df, Cohen's d."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    t, p = stats.ttest_ind(a, b)
    n, m = len(a), len(b)
    return dict(t=t, p=p, df=n + m - 2, d=t * np.sqrt(1 / n + 1 / m))


def sem(x):
    x = np.asarray(x, float)
    return x.std(ddof=1) / np.sqrt(len(x))
