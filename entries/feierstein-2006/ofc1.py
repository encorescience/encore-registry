"""Loading and measures for the orbitofrontal recordings of CRCNS ofc-1.

Feierstein, Quirk, Uchida, Sosulski & Mainen (2006), Neuron 51:495-507, doi:10.1016/j.neuron.2006.06.032.

The data set is one archive, ofc-1/live/data.tar.gz, in the public bucket of CRCNS. It is read as a stream,
in memory, and its MD5 is compared with the one CRCNS publishes (checksums.md5). Each folder is a session of
one rat; `Sc<tetrode>_<unit>.mat` holds spike times (`TS`, in units of 0.1 ms) and `TrialEvents2.mat` the
trial events (seconds from `TrialStart`, which is on the clock of the spikes).

Where the parameters come from. "Criterion" is the claim's criterion in claims/feierstein-2006.yaml, which
cites the paper.

- Epochs, ROC preference, the permutation test (1000 iterations, p < 0.01, ties count as exceeding), at least
  ten trials per condition, baseline from 350 to 100 ms before odor port entry: header of the claims file.
- MAX_WATER_DELAY, 0.5 s: header of the claims file (Epoch Definitions). Three variants start the outcome epoch of
  error trials elsewhere, as other ways to read "the maximum delay" (Experimental Procedures, Epoch
  Definitions): `outcome_file_delay` at the files' own `MaxWaterDelay`; `outcome_observed` at the longest delay
  from goal port entry to water on the session's correct trials; and `outcome_p95` at the 95th percentile of
  those delays, as single trials reach several seconds (the percentile is a choice of this attempt).
- VIOLATION_LIMIT, 0.5% of intervals under 1 ms: the paper's isolation rule (header of the claims file; the
  refractory period of 1 ms is a standard choice). Units above it are kept, and left out in a variant.
- PSTHs, 2 ms bins and a Gaussian of 10 ms SD: Supplemental Data, PSTHs. The span, -0.5 to 1 s, is that of
  Figure 3C.
- Regression, 10 models, 90%/10% splits, 100 times: Supplemental Data, Regression analysis.
- Clean baseline: the paper asks for no port entry in the window. The files' `BaseStart` is moved later than
  0.6 s before the poke when a port event falls in that span, so a trial is kept when [BaseStart, BaseEnd]
  covers the window to within 10 ms (assumption, from how `BaseStart` behaves).
- Trials whose `TrialStart` breaks the time order are dropped, as their spikes cannot be aligned (a
  correction of the data).
- Of two units of a session that share most of their spikes, the one with fewer is dropped (protocol, author,
  step 1.2). DUPLICATE_SHARE, 0.5, is a standard choice: the pairs found are at 0.87 and 0.94, all others
  below 0.12.
- The trials of one session share their random relabellings across units (a computing shortcut that leaves
  each unit's test unchanged).
"""

from __future__ import annotations

import hashlib
import io
import multiprocessing
import re
import tarfile
import urllib.request
import zlib
from dataclasses import dataclass, field

import numpy as np
import pandas as pd
import scipy.io
from scipy import stats
from scipy.ndimage import gaussian_filter1d

DATASET = "crcns:ofc-1/unversioned"
BASE_URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/ofc-1/live/"
PAPER = "feierstein-2006"
MAX_WATER_DELAY = 0.5
MIN_TRIALS = 10
ALPHA = 0.01
N_ITER = 1000
DUPLICATE_SHARE = 0.5
VIOLATION_LIMIT = 0.005
SEED_STEPS = (0, 1000, 2000, 3000, 4000)
MAIN_EPOCHS = ("stimulus", "response", "outcome")


def seed_of(claim: str, step: int = 0) -> int:
    """The claim's seed (protocol, author, step 3), plus one of SEED_STEPS."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + step


# ---------------------------------------------------------------- running jobs side by side

_JOB = None


def _run_job(key):
    return _JOB(key)


def parallel(job, keys, workers=4) -> dict:
    """{key: job(key)}, computed in forked processes. Every job makes its own seeded generator, so the numbers
    are those of a plain loop."""
    global _JOB
    _JOB, keys = job, list(keys)
    try:
        with multiprocessing.get_context("fork").Pool(min(workers, len(keys))) as pool:
            return dict(zip(keys, pool.map(_run_job, keys, chunksize=1)))
    finally:
        _JOB = None


# ---------------------------------------------------------------- loading

@dataclass
class Session:
    rat: str
    name: str
    date: str
    protocol: str
    events: dict
    units: list                      # names, e.g. Sc1_2
    spikes: list                     # seconds, one array per unit
    n: int
    t: dict = field(default_factory=dict)       # derived trial arrays
    rates: dict = field(default_factory=dict)   # epoch -> units x trials, Hz (NaN where undefined)
    duplicate_of: dict = field(default_factory=dict)
    raw_events: dict = field(default_factory=dict)    # TrialEvents.mat, used only to check TrialEvents2.mat

    @property
    def key(self):
        return f"{self.rat}/{self.name}"


def _md5_published() -> str:
    text = urllib.request.urlopen(BASE_URL + "checksums.md5").read().decode()
    return next(line.split()[0] for line in text.splitlines() if line.endswith("data.tar.gz"))


def load():
    """All sessions, sorted by rat and date, what the archive's checksum check gave, and what the archive holds:
    its files by kind, files that no name pattern covers, and every variable of each kind of file."""
    blob = urllib.request.urlopen(BASE_URL + "data.tar.gz").read()
    check = {"md5_read": hashlib.md5(blob).hexdigest(), "md5_published": _md5_published(), "bytes": len(blob)}
    raw: dict = {}
    contents = {"files": {}, "not read": [], "variables": {}}
    with tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz") as tar:
        for member in tar:
            m = re.match(r"data/(\w+)/(\w+)/(\w+)\.mat$", member.name)
            if member.isfile() and not m:
                contents["not read"].append(member.name)
            if member.isfile() and m:
                mat = scipy.io.loadmat(io.BytesIO(tar.extractfile(member).read()), squeeze_me=True,
                                       struct_as_record=False)
                raw.setdefault(m.groups()[:2], {})[m.group(3)] = {k: v for k, v in mat.items() if k[0] != "_"}
                kind = re.sub(r"^Sc\d+_\d+$", "Sc<tetrode>_<unit>", m.group(3))
                contents["files"][kind] = contents["files"].get(kind, 0) + 1
                contents["variables"].setdefault(kind, set()).update(k for k in mat if k[0] != "_")
    sessions = []
    for (rat, name), files in raw.items():
        events = files["TrialEvents2"]
        order = sorted((f for f in files if f.startswith("Sc")),
                       key=lambda f: tuple(int(x) for x in f[2:].split("_")))
        digits = re.sub(r"\D", "", name)
        date = digits if rat in ("N1", "W1") else digits[4:] + digits[:4]
        s = Session(rat, name, date, str(events["protocol"]), events, order,
                    [np.atleast_1d(files[f]["TS"]).astype(float) / 1e4 for f in order], len(events["TrialStart"]))
        s.raw_events = files["TrialEvents"]
        _derive(s)
        sessions.append(s)
    return sorted(sessions, key=lambda s: (s.rat, s.date)), check, contents


def _in_order(ts):
    """Trials that belong to the longest strictly increasing run of start times."""
    idx = np.flatnonzero(np.isfinite(ts))
    best, back = np.ones(len(idx), int), np.full(len(idx), -1)
    for i in range(len(idx)):
        prior = np.flatnonzero(ts[idx[:i]] < ts[idx[i]])
        if len(prior):
            j = prior[np.argmax(best[prior])]
            best[i], back[i] = best[j] + 1, j
    keep = np.zeros(len(ts), bool)
    j = int(np.argmax(best)) if len(idx) else -1
    while j >= 0:
        keep[idx[j]] = True
        j = back[j]
    return keep


def _derive(s: Session):
    e, n = s.events, s.n
    get = lambda k: np.asarray(e[k], float) if k in e else np.full(n, np.nan)
    start = get("TrialStart")
    t = s.t
    t["ordered"] = _in_order(start)
    start = np.where(t["ordered"], start, np.nan)
    t["start"] = start
    for new, old in (("poke_in", "OdorPokeIn"), ("odor_on", "OdorValveOn"), ("poke_out", "OdorPokeOut"),
                     ("port_in", "WaterPokeIn"), ("port_out", "WaterPokeOut"), ("water_on", "WaterValveOn"),
                     ("base_start", "BaseStart"), ("base_end", "BaseEnd")):
        t[new] = get(old) + start
    t["port_last_out"] = np.fmax(get("WaterPokeLastOut") + start, t["port_out"])
    t["valve"], t["category"], t["choice"] = get("OdorValveID"), get("OdorCategory"), get("choice")
    t["correct"], t["error"] = get("Correct") > 0, get("Error") > 0
    t["left"], t["right"] = t["choice"] == 1, t["choice"] == 2
    t["chose"] = t["left"] | t["right"]
    t["A"], t["B"] = t["category"] == 1, t["category"] == 2          # left-rewarded, right-rewarded
    t["block1"] = get("block") == 1 if "block" in e else np.zeros(n, bool)
    t["valves_left"] = sorted(set(t["valve"][t["A"]]))
    t["valves_right"] = sorted(set(t["valve"][t["B"]]))
    k = len(t["valves_left"]) + len(t["valves_right"])
    s.kind = ("mixture" if s.protocol == "binmix" else "no events" if not t["chose"].any() else
              {2: "two odors", 4: "four odors", 6: "six odors"}[k])
    if s.kind == "mixture":
        pure = np.zeros(n, bool)
        pure[np.atleast_1d(e["pure_trials"]).astype(int) - 1] = True
        t["pure"] = pure
        t["single_pair"] = pure
        t["choice_probability"] = np.ones(n, bool)
    else:
        t["pure"] = np.ones(n, bool)
        t["single_pair"] = {"two odors": np.ones(n, bool), "four odors": t["block1"]}.get(s.kind, np.zeros(n, bool))
        t["choice_probability"] = t["single_pair"]
    # the trial before
    prev = lambda x, fill: np.r_[[fill], x[:-1]]
    t["prev_left"], t["prev_right"] = prev(t["left"], False), prev(t["right"], False)
    t["prev_exit"] = prev(t["port_last_out"], np.nan)
    # A variant, and an assumption for the example panels only: not a selection the paper states.
    t["after_choice"] = t["poke_in"] - prev(t["port_out"], np.nan) > 0
    clean = (t["base_start"] <= t["poke_in"] - 0.35 + 0.01) & (t["base_end"] >= t["poke_in"] - 0.1 - 0.01)
    no_water = t["port_in"] + MAX_WATER_DELAY
    file_delay = float(np.asarray(e["MaxWaterDelay"]).ravel()[0])
    out_on = np.where(t["correct"], t["water_on"], np.where(t["error"], no_water, np.nan))
    out_file = np.where(t["correct"], t["water_on"], np.where(t["error"], t["port_in"] + file_delay, np.nan))
    seen = (t["water_on"] - t["port_in"])[t["correct"]]
    s.longest_delay = float(np.nanmax(seen)) if np.isfinite(seen).any() else np.nan
    s.p95_delay = float(np.nanpercentile(seen, 95)) if np.isfinite(seen).any() else np.nan
    out_seen, out_p95 = (np.where(t["correct"], t["water_on"], np.where(t["error"], t["port_in"] + d, np.nan))
                         for d in (s.longest_delay, s.p95_delay))
    nan = np.where(clean, 0.0, np.nan)
    windows = {
        "baseline": (t["poke_in"] - 0.35 + nan, t["poke_in"] - 0.1),
        "stimulus": (t["odor_on"], t["poke_out"]), "response": (t["poke_out"], t["port_in"]),
        "outcome": (out_on, out_on + 0.5), "outcome_file_delay": (out_file, out_file + 0.5),
        "stimulus_start": (t["odor_on"], t["odor_on"] + 0.25), "response_start": (t["poke_out"], t["poke_out"] + 0.25),
        "outcome_start": (out_on, out_on + 0.25),
        "outcome_observed": (out_seen, out_seen + 0.5),
        "outcome_p95": (out_p95, out_p95 + 0.5),
        "stimulus_end": (t["poke_out"] - 0.25, t["poke_out"]), "response_end": (t["port_in"] - 0.25, t["port_in"]),
        "return": (t["prev_exit"], t["poke_in"]), "return_250": (t["poke_in"] - 0.25, t["poke_in"]),
        "return_500": (t["poke_in"] - 0.5, t["poke_in"]),
    }
    s.windows = windows
    for name, (a, b) in windows.items():
        s.rates[name] = window_rates(s.spikes, a, b)
    s.duplicate_of = _duplicates(s)
    s.keep = np.array([u not in s.duplicate_of for u in s.units])
    s.violations = np.array([(np.diff(x) < 0.001).mean() for x in s.spikes])


def window_rates(spikes, a, b):
    """Spikes per second in [a, b) of each trial; NaN where a bound is missing or the window is empty."""
    ok = np.isfinite(a) & np.isfinite(b) & (b - a > 1e-9)
    out = np.full((len(spikes), len(a)), np.nan)
    for i, x in enumerate(spikes):
        out[i, ok] = (np.searchsorted(x, b[ok]) - np.searchsorted(x, a[ok])) / (b[ok] - a[ok])
    return out


def shared_spikes(x, y, within=5e-4):
    """Share of the spikes of x with a spike of y within 0.5 ms, and the share expected by chance."""
    i = np.searchsorted(y, x)
    near = np.minimum(np.abs(y[np.clip(i, 0, len(y) - 1)] - x), np.abs(y[np.clip(i - 1, 0, len(y) - 1)] - x))
    return float((near <= within).mean()), float(len(y) * 2 * within / (y[-1] - y[0]))


def unit_pairs(s: Session):
    for i in range(len(s.units)):
        for j in range(len(s.units)):
            if (len(s.spikes[i]), i) < (len(s.spikes[j]), j):
                yield (i, j) + shared_spikes(s.spikes[i], s.spikes[j])


def _duplicates(s):
    return {s.units[i]: s.units[j] for i, j, share, chance in unit_pairs(s) if share - chance > DUPLICATE_SHARE}


def unit_table(sessions) -> pd.DataFrame:
    """One row per unit counted (duplicates left out), in the order of every result below."""
    return pd.DataFrame([{"rat": s.rat, "session": s.key, "kind": s.kind, "unit": u, "tetrode": int(u[2:].split("_")[0])}
                         for s in sessions for u, k in zip(s.units, s.keep) if k])


# ---------------------------------------------------------------- ROC and permutation

def roc_permutation(x, n_a, rng, n_iter=N_ITER):
    """ROC preference of rows of x, group A in the first n_a columns, with three permutation p values.

    p: absolute selectivity, ties exceed (the reading used). p_strict: ties do not exceed.
    p_signed: signed preference in its own direction.
    """
    n = x.shape[1]
    n_b = n - n_a
    ranks = stats.rankdata(x, axis=1)
    offset, scale = n_a * (n_a + 1) / 2, n_a * n_b
    area = (ranks[:, :n_a].sum(1) - offset) / scale
    order = np.argpartition(rng.random((n_iter, n)), n_a - 1, axis=1)[:, :n_a]
    pick = np.zeros((n_iter, n))
    np.put_along_axis(pick, order, 1.0, axis=1)
    random = (pick @ ranks.T - offset) / scale
    d, r = np.abs(area - 0.5), np.abs(random - 0.5)
    signed = np.where(area >= 0.5, (random >= area - 1e-12).mean(0), (random <= area + 1e-12).mean(0))
    return 2 * (area - 0.5), (r >= d - 1e-12).mean(0), (r > d + 1e-12).mean(0), signed


def compare(sessions, seed, epoch, groups, after_choice=False, min_trials=MIN_TRIALS) -> pd.DataFrame:
    """Preference of every unit for group A over B in one epoch; `groups(s)` gives the two trial masks."""
    rng = np.random.default_rng(seed)
    rows = []
    for s in sessions:
        m = int(s.keep.sum())
        block = {k: np.full(m, np.nan) for k in ("pref", "p", "p_strict", "p_signed")}
        a, b = groups(s)
        x = s.rates[epoch][s.keep]
        ok = np.isfinite(x).all(0) & (s.t["after_choice"] if after_choice else True)
        a, b = np.flatnonzero(a & ok), np.flatnonzero(b & ok)
        if m and min(len(a), len(b)) >= min_trials:
            block["pref"], block["p"], block["p_strict"], block["p_signed"] = roc_permutation(
                x[:, np.r_[a, b]], len(a), rng)
        block.update(n_a=np.full(m, len(a)), n_b=np.full(m, len(b)))
        rows.append(pd.DataFrame(block))
    out = pd.concat(rows, ignore_index=True)
    out["tested"] = out.pref.notna()
    out["sig"] = out.p < ALPHA
    return out


# trial groups. `correct_only` is the open detail TRIALS of the claims file.

def g_stimulus(correct_only):
    """Odor A against B, pure odors, one pair (Supplemental Data, Selectivity in multiple-odor ...)."""
    def f(s):
        k = s.t["single_pair"] & (s.t["correct"] if correct_only else s.t["chose"])
        return s.t["A"] & k, s.t["B"] & k
    return f


def g_category(correct_only, after_block=False):
    """All left odors against all right odors."""
    def f(s):
        k = s.t["correct"] if correct_only else s.t["chose"]
        k = k & ~s.t["block1"] if after_block else k
        return s.t["A"] & k, s.t["B"] & k
    return f


def g_direction(correct_only):
    """Left against right movement; trials of the 50/50 mixture belong to no side and are out."""
    def f(s):
        k = s.t["correct"] if correct_only else (s.t["correct"] | s.t["error"])
        return s.t["left"] & k, s.t["right"] & k
    return f


def g_outcome(side=None):
    """Correct against error trials, both sides, or choices of one side."""
    def f(s):
        k = np.ones(s.n, bool) if side is None else s.t[side]
        return s.t["correct"] & k, s.t["error"] & k
    return f


def g_return(s):
    """Leftward against rightward return: the previous choice was right against left."""
    k = s.t["chose"]
    return s.t["prev_right"] & k, s.t["prev_left"] & k


def share(sel, denominator):
    n, d = int(np.sum(sel & denominator)), int(np.sum(denominator))
    return n, d, (100 * n / d if d else np.nan)


# ---------------------------------------------------------------- epoch modulation

MOD_WINDOWS = {"a": ("stimulus_start", "response_start", "outcome_start"),
               "b": ("stimulus_end", "response_end", "outcome_start"),
               "c": MAIN_EPOCHS}
MOD_COMBOS = [(w, b, m) for w in "abc" for b in ("all", "type") for m in ("i", "ii")]


def epoch_modulation(sessions, seed, after_choice=False) -> dict:
    """combo -> units x 3 booleans. Combos: windows a, b, c; baseline of all trials or of the trial type;
    trial types with fewer than ten trials (or ten baselines) left out (i) or kept (ii). after_choice, a
    variant: only trials that follow a goal port entry."""
    rng = np.random.default_rng(seed)
    names = sorted({e for v in MOD_WINDOWS.values() for e in v})
    out = {c: [] for c in MOD_COMBOS}
    for s in sessions:
        m = int(s.keep.sum())
        hit = {c: np.zeros((m, 3), bool) for c in MOD_COMBOS}
        base = s.rates["baseline"][s.keep]
        used = (s.t["correct"] | s.t["error"]) & (s.t["after_choice"] if after_choice else True)
        base_ok = np.isfinite(base).all(0) & used
        for odor in "AB":
            for result in ("correct", "error"):
                kind = s.t[odor] & s.t[result] & used
                for which in ("all", "type"):
                    b = np.flatnonzero(base_ok & (kind if which == "type" else True))
                    for e in names:
                        x = s.rates[e][s.keep]
                        a = np.flatnonzero(kind & np.isfinite(x).all(0))
                        if min(len(a), len(b)) < 1 or m == 0:
                            continue
                        _, p, _, _ = roc_permutation(np.c_[x[:, a], base[:, b]], len(a), rng)
                        enough = min(len(a), len(b)) >= MIN_TRIALS
                        for w, epochs in MOD_WINDOWS.items():
                            if e in epochs:
                                j = epochs.index(e)
                                hit[w, which, "ii"][:, j] |= p < ALPHA
                                if enough:
                                    hit[w, which, "i"][:, j] |= p < ALPHA
        for c in MOD_COMBOS:
            out[c].append(hit[c])
    return {c: np.concatenate(v) for c, v in out.items()}


# ---------------------------------------------------------------- odors of one side

def _largest(x, groups):
    """The largest |preference| between any two groups of columns, per row."""
    largest = np.zeros(len(x))
    for i in range(len(groups)):
        for j in range(i + 1, len(groups)):
            idx, n = np.r_[groups[i], groups[j]], len(groups[i])
            r = stats.rankdata(x[:, idx], axis=1)[:, :n].sum(1)
            largest = np.maximum(largest, np.abs(2 * ((r - n * (n + 1) / 2) / (n * len(groups[j])) - 0.5)))
    return largest


def _odor_test(x, groups, rng):
    """Two odors, ROC with permutation; three or more, Kruskal-Wallis. Also the largest pairwise |preference|."""
    m = len(x)
    if len(groups) == 2:
        _, p, _, _ = roc_permutation(x[:, np.concatenate(groups)], len(groups[0]), rng)
    else:
        p = np.ones(m)
        for i in range(m):
            if np.ptp(x[i, np.concatenate(groups)]) > 0:
                p[i] = stats.kruskal(*[x[i, g] for g in groups]).pvalue
    return p, _largest(x, groups)


def within_side(sessions, seed, epoch, trials="correct", after_block=False, by="odor") -> pd.DataFrame:
    """Per unit and side, the test among the odors of a side.

    by="odor": trials of the side's odors, whatever the choice (stimulus claim). by="movement": trials that
    share a response direction; with trials="all" these include errors, whose odors belong to the other side.
    An odor needs ten trials; a side is tested when all its own odors have them (by="movement" with errors:
    odors with fewer trials are left out).
    """
    rng = np.random.default_rng(seed)
    rows = []
    for s in sessions:
        m = int(s.keep.sum())
        r = {f"{k}_{side}": np.full(m, np.nan) for k in ("p", "size") for side in ("left", "right")}
        if s.kind in ("four odors", "six odors"):
            x = s.rates[epoch][s.keep]
            ok = np.isfinite(x).all(0) & (s.t["correct"] if trials == "correct" else s.t["chose"])
            ok &= ~s.t["block1"] if after_block else True
            for side in ("left", "right"):
                own = s.t[f"valves_{side}"]
                if by == "odor":
                    groups = [np.flatnonzero(ok & (s.t["valve"] == v)) for v in own]
                    good = all(len(g) >= MIN_TRIALS for g in groups)
                else:
                    odors = own if trials == "correct" else s.t["valves_left"] + s.t["valves_right"]
                    groups = [np.flatnonzero(ok & s.t[side] & (s.t["valve"] == v)) for v in odors]
                    if trials == "correct":
                        good = all(len(g) >= MIN_TRIALS for g in groups)
                    else:
                        groups = [g for g in groups if len(g) >= MIN_TRIALS]
                        good = len(groups) >= 2
                if good:
                    r[f"p_{side}"], r[f"size_{side}"] = _odor_test(x, groups, rng)
        rows.append(pd.DataFrame(r))
    return pd.concat(rows, ignore_index=True)


def excess_size(sessions, seed, epoch, trials="correct", after_block=True, n_iter=N_ITER) -> pd.DataFrame:
    """Size of the modulation between and within sides, each less its mean under random relabelling.

    The largest of several |preference| values over few trials is above zero by chance. Per unit: |preference|
    between sides, and per side the largest pairwise |preference| among its odors (trials sharing a direction,
    on correct trials), each with the mean of the same number over n_iter random orders of the trials used.
    """
    rng = np.random.default_rng(seed)
    rows = []
    for s in sessions:
        m = int(s.keep.sum())
        r = {k: np.full(m, np.nan) for k in ("between", "between_chance", "left", "left_chance", "right", "right_chance")}
        if s.kind in ("four odors", "six odors"):
            x = s.rates[epoch][s.keep]
            ok = np.isfinite(x).all(0) & (s.t["correct"] if trials == "correct" else s.t["chose"])
            block = ~s.t["block1"] if after_block else np.ones(s.n, bool)
            tests = {"between": [np.flatnonzero(ok & s.t[k]) for k in ("left", "right")]}
            for side in ("left", "right"):
                tests[side] = [np.flatnonzero(ok & block & s.t[side] & (s.t["valve"] == v)) for v in s.t[f"valves_{side}"]]
            for k, groups in tests.items():
                if min(len(g) for g in groups) < MIN_TRIALS:
                    continue
                every, ends = np.concatenate(groups), np.cumsum([0] + [len(g) for g in groups])
                parts = [np.arange(a, b) for a, b in zip(ends[:-1], ends[1:])]
                r[k] = _largest(x[:, every], parts)
                r[k + "_chance"] = np.mean([_largest(x[:, rng.permutation(every)], parts) for _ in range(n_iter)], axis=0)
        rows.append(pd.DataFrame(r))
    return pd.concat(rows, ignore_index=True)


def choice_probability_null(sessions, seed, epoch, groups, need_both=False, n_iter=N_ITER) -> dict:
    """Mean choice probability over units when left and right are assigned at random within each stimulus.

    For each unit the area is taken per stimulus and the higher is kept, as in the paper (Experimental
    Procedures, Choice Probability). "folded" takes the area as never below 0.5 (reading b), "signed" as it is.
    Returns the observed means and n_iter random ones, over the units of one reading.
    """
    rng = np.random.default_rng(seed)
    seen, null = {"signed": [], "folded": []}, {"signed": [], "folded": []}
    for s in sessions:
        x, areas = s.rates[epoch][s.keep], []
        for g in groups:
            a, b = g(s)
            ok = np.isfinite(x).all(0)
            a, b = np.flatnonzero(a & ok), np.flatnonzero(b & ok)
            if len(x) and min(len(a), len(b)) >= MIN_TRIALS:
                n_a, n = len(a), len(a) + len(b)
                ranks = stats.rankdata(x[:, np.r_[a, b]], axis=1)
                pick = np.zeros((n_iter + 1, n))
                pick[0, :n_a] = 1
                np.put_along_axis(pick[1:], np.argpartition(rng.random((n_iter, n)), n_a - 1, axis=1)[:, :n_a], 1.0, axis=1)
                areas.append((pick @ ranks.T - n_a * (n_a + 1) / 2) / (n_a * (n - n_a)))
        if len(areas) >= (2 if need_both else 1):
            for k, f in (("signed", lambda v: v), ("folded", lambda v: np.maximum(v, 1 - v))):
                top = np.max([f(v) for v in areas], axis=0)
                seen[k].append(top[0]); null[k].append(top[1:])
    return {k: (np.concatenate(seen[k]), np.concatenate(null[k], axis=1).mean(1)) for k in seen}


# ---------------------------------------------------------------- PSTH

PSTH_BIN, PSTH_SPAN = 0.002, (-0.5, 1.0)


def psth(spikes, times):
    """Trial average in 2 ms bins, smoothed with a Gaussian of 10 ms SD; padded so that edges are not affected."""
    pad = 0.05
    edges = np.arange(round((PSTH_SPAN[0] - pad) / PSTH_BIN), round((PSTH_SPAN[1] + pad) / PSTH_BIN) + 1) * PSTH_BIN
    count = np.zeros(len(edges) - 1)
    for t0 in times:
        i, j = np.searchsorted(spikes, [t0 + edges[0], t0 + edges[-1]])
        count += np.histogram(spikes[i:j] - t0, edges)[0]
    rate = gaussian_filter1d(count / len(times) / PSTH_BIN, 0.010 / PSTH_BIN)
    centre = (edges[:-1] + edges[1:]) / 2
    k = (centre > PSTH_SPAN[0]) & (centre < PSTH_SPAN[1])
    return centre[k], rate[k]


# ---------------------------------------------------------------- regression on choices

def choice_vector(s):
    return np.where(s.t["left"], 1.0, np.where(s.t["right"], -1.0, 0.0))


def regression_design(s, n_back=9):
    """Response rates (units x trials) and choices 0 to n_back trials back, for trials with a response epoch."""
    c = choice_vector(s)
    lagged = np.stack([np.r_[np.zeros(k), c[:s.n - k]] for k in range(n_back + 1)], 1)
    y = s.rates["response"][s.keep]
    ok = np.isfinite(y).all(0) & s.t["chose"] & (np.arange(s.n) >= n_back)
    return lagged[ok], y[:, ok]


def cross_validated_r2(x, y, rng, folds, intercept):
    """units x 10 models x 100 repeats of held-out R2 (1 - squared error over variance of the held-out rates).

    The models are nested, so one QR decomposition per split gives the least squares fit of all ten.
    """
    n = len(x)
    size = int(round(n / 10))
    if folds == "random":
        tests = [rng.permutation(n)[:size] for _ in range(100)]
    else:
        tests = [part for _ in range(10) for part in np.array_split(rng.permutation(n), 10)]
    out = np.full((len(y), 10, 100), np.nan)
    for r, test in enumerate(tests):
        train = np.setdiff1d(np.arange(n), test, assume_unique=True)
        yt, yv = y[:, train].T, y[:, test].T
        var = ((yv - yv.mean(0)) ** 2).sum(0)
        design = np.c_[np.ones(n), x] if intercept else x
        q, upper = np.linalg.qr(design[train])
        if np.abs(np.diag(upper)).min() < 1e-6:
            raise ValueError("collinear choices")
        basis, weight = np.linalg.solve(upper.T, design[test].T).T, q.T @ yt
        fitted = np.cumsum(basis[:, :, None] * weight[None], axis=1)[:, int(intercept):]
        sse = ((yv[:, None] - fitted) ** 2).sum(0)
        with np.errstate(divide="ignore", invalid="ignore"):
            out[:, :, r] = np.where(var > 0, 1 - sse / var, np.nan).T
    return out


def best_model(r2, sem_n):
    """One standard error rule: the smallest model whose mean R2 is within 1 SEM of the largest (1 to 10)."""
    mean, sd = np.nanmean(r2, 2), np.nanstd(r2, 2, ddof=1)
    top = np.argmax(mean, 1)
    i = np.arange(len(mean))
    floor = mean[i, top] - sd[i, top] / np.sqrt(sem_n)
    return np.argmax(mean >= floor[:, None], 1) + 1
