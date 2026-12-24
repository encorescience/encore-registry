"""Loading and measures for the prefrontal recordings of CRCNS pfc-4 (vibrotactile discrimination).

Romo, Brody, Hernandez & Lemus (1999), Nature 399, 470-473, doi:10.1038/20939.

The data set (crcns:pfc-4, version `unversioned`, doi 10.6080/K0V40S4D) is one archive,
pfc-4/live/data.tar.gz, with one MATLAB file per run. `load` streams it from the public bucket and
reads each file in memory; nothing is written to disk. Times in the files are in milliseconds.

Where the parameters come from ("criterion" is claims/romo-1999.yaml, claim setb-monotonic-fraction,
which cites the paper's Methods, "Data analysis"; page numbers are the paper's):

- Gaussian kernel of 150 ms in the delay and 50 ms in stimulus periods, each period computed apart
  from the others and corrected for edge effects: Methods, p. 473, and the criterion.
- Linear fit of the mean against base frequency, slope P < 0.01, goodness of fit Q > 0.05, linear or
  sigmoidal by the higher Q: Methods, p. 473. The open details (1) to (6) are arguments of `mark`
  and `Settings`, with the criterion's first reading as the default.
- Four-parameter logistic, division by the kernel's mass inside the period, 10-ms time step: standard
  choices named in the criterion.
- Early, persistent, late (`timing_group`): main text, p. 472, and criterion of setb-timing-groups.
- Soft and hard sigmoid (`soft`): the two operational readings of the criterion of setb-smooth-shape.

Choices the paper and the criterion do not make (assumptions, each with a variant in the notebook):

- KERNEL_CUT. The kernel is cut at 4 standard deviations. Without a cut no s.e.m. is ever exactly
  zero, and the criterion's rule for "no spikes near that time in any trial" would have no meaning.
- Trials without a single spike. A unit that fires throughout and then has no spike in whole trials
  (each 8 to 13 s long), often for tens of trials in a row, was not being recorded. Such trials are
  left out when the unit has at least MIN_MEAN_COUNT spikes in its mean non-empty trial (a Poisson
  unit at that rate would have an empty trial with probability below 0.007), and kept as zero
  otherwise. The files do not mark them.
- Bounds of the logistic. The midpoint lies within the range of base frequencies used, and the width
  between 0.2 Hz and five times that range (where the logistic is a straight line over the range).
"""

from __future__ import annotations

import hashlib
import io
import itertools
import tarfile
import zlib
from dataclasses import dataclass, replace

import numpy as np
import pandas as pd
import requests
import scipy.io
from numba import njit
from scipy import stats
from scipy.optimize import brentq

DATASET = "pfc-4"
VERSION = "unversioned"
BASE_URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/pfc-4/live/"
MD5 = "a8b1607706ee9cf04f7832b6f602655b"      # of data.tar.gz, from the data set's checksums.md5

# Stimulus sets as (base, comparison) in Hz, from Figure 1b and 1c as the claims file lists them.
SET_A = {(10, 18), (14, 22), (18, 26), (22, 30), (26, 34), (18, 10), (22, 14), (26, 18), (30, 22), (34, 26)}
SET_B = {(10, 18), (14, 22), (18, 26), (24, 32), (30, 38), (34, 44), (10, 6), (14, 8), (18, 10), (24, 16),
         (30, 22), (34, 26)}
SET_B42 = (SET_B - {(34, 44)}) | {(34, 42)}   # the same design with 42 for 44 Hz; not the paper's set

N_ELECTRODES = 7            # cells 8 and 9 of `spikes` are auxiliary (data descriptor)
DELAY_S = 3.0
SIGMA_DELAY, SIGMA_STIM = 0.150, 0.050
KERNEL_CUT = 4.0
MIN_MEAN_COUNT = 5.0
P_SLOPE, Q_FIT = 0.01, 0.05
MIN_TRIALS = 2              # per base frequency, for an s.e.m. (criterion, open detail 5)


def seed(claim: str, extra: int = 0) -> int:
    """The seed the protocol fixes for a claim."""
    return zlib.crc32(f"romo-1999/{claim}".encode()) + extra


# --- loading ------------------------------------------------------------------

def published_md5() -> str:
    """The MD5 of data.tar.gz that the data set's checksums.md5 gives today."""
    text = requests.get(BASE_URL + "checksums.md5", timeout=60).text
    return next(line.split()[0] for line in text.splitlines() if line.endswith("data.tar.gz"))


def stimulus_set(pairs: set) -> str:
    return {frozenset(SET_A): "A", frozenset(SET_B): "B", frozenset(SET_B42): "B42"}.get(frozenset(pairs), "other")


class _Hashed:
    """A stream that hashes what is read from it."""

    def __init__(self, raw):
        self.raw, self.md5, self.size = raw, hashlib.md5(), 0

    def read(self, n=-1):
        data = self.raw.read(n)
        self.md5.update(data)
        self.size += len(data)
        return data


LOADED = {}      # filled by `load`: MD5 and size of the streamed bytes, each file's header row, one raw example


def load() -> tuple[pd.DataFrame, dict]:
    """All trials (one row each) and all spike trains, {(file, row): [9 arrays of ms]}."""
    response = requests.get(BASE_URL + "data.tar.gz", stream=True, timeout=300)
    response.raise_for_status()
    rows, spikes = [], {}
    stream = _Hashed(response.raw)
    headers = {}
    with tarfile.open(fileobj=stream, mode="r|gz") as archive:
        for member in archive:
            if not member.isfile():
                continue
            result = scipy.io.loadmat(io.BytesIO(archive.extractfile(member).read()))["result"]
            names = [str(c.squeeze()) for c in result[0]]
            file = member.name.split("/")[-1][:-4]
            region = "/".join(member.name.split("/")[1:-1])
            headers[file] = tuple(names)
            LOADED.setdefault("example", (member.name, names, result[1]))
            for i, cells in enumerate(result[1:]):
                row = {"file": file, "region": region, "row": i}
                for name, value in zip(names, cells):
                    if name == "spikes":
                        spikes[file, i] = [np.asarray(v, float).ravel() for v in value.ravel()]
                    else:
                        row[name] = float(value.ravel()[0]) if value.size == 1 else np.nan
                rows.append(row)
    while stream.read(1 << 20):      # what follows the end of the tar, so that the hash covers every byte
        pass
    LOADED.update(md5=stream.md5.hexdigest(), size=stream.size, headers=headers)
    trials = pd.DataFrame(rows)
    trials["monkey"] = trials.region.str[:5].str.upper()
    trials["session"] = trials.file.str[:6]
    sets = {f: stimulus_set(set(zip(t.f1.astype(int), t.f2.astype(int)))) for f, t in trials.groupby("file")}
    trials["set"] = trials.file.map(sets)
    trials["delay"] = (trials.SO2 - trials.SF1) / 1000
    trials["valid"] = trials.delay.between(2.9, 3.2) & (trials.SF1 > trials.SO1)
    return trials.sort_values(["file", "row"], ignore_index=True), spikes


# --- spike densities ----------------------------------------------------------

def _mass(t, lo, hi, sigma, cut):
    """Kernel mass inside [lo, hi] for a kernel centred on t and cut at `cut` standard deviations."""
    a = np.clip((lo - t) / sigma, -cut, cut)
    b = np.clip((hi - t) / sigma, -cut, cut)
    return stats.norm.cdf(b) - stats.norm.cdf(a)


def densities(trains, durations, times, sigma=SIGMA_DELAY, cut=KERNEL_CUT) -> np.ndarray:
    """Spike density (spikes/s) of each trial at `times` (s). `trains`: spike times (s) within
    [0, duration] of one period, so that periods are computed apart from each other."""
    out = np.zeros((len(trains), len(times)), np.float64)
    for i, (train, end) in enumerate(zip(trains, durations)):
        if len(train):
            u = (times[:, None] - train[None, :]) / sigma
            k = np.exp(-0.5 * u * u) * (np.abs(u) <= cut)
            out[i] = k.sum(1) / (sigma * np.sqrt(2 * np.pi)) / _mass(times, 0.0, end, sigma, cut)
    return out


@dataclass
class Neuron:
    file: str
    electrode: int
    monkey: str
    region: str
    set: str
    session: str
    base: np.ndarray          # base frequency per trial, Hz
    hit: np.ndarray
    recorded: np.ndarray      # False where the unit was taken as not recorded (see the module's docstring)
    trains: list              # delay spikes per trial, seconds from the end of the base stimulus
    delays: np.ndarray

    @property
    def key(self):
        return self.file, self.electrode


def neurons(trials: pd.DataFrame, spikes: dict, sets=("A", "B", "B42")) -> tuple[list[Neuron], pd.DataFrame]:
    """Every electrode with a spike in a run of the given sets, and a table of what was dropped."""
    out, dropped = [], []
    for file, t in trials[trials.set.isin(sets) & trials.valid].groupby("file"):
        first = t.iloc[0]
        for e in range(N_ELECTRODES):
            whole = [spikes[file, r][e] for r in t.row]
            counts = np.array([len(w) for w in whole])
            info = {"file": file, "electrode": e + 1, "monkey": first.monkey, "set": first.set}
            if counts.sum() == 0:
                dropped.append(info | {"why": "no spikes on the electrode"})
                continue
            lost = (counts == 0) & (counts[counts > 0].mean() >= MIN_MEAN_COUNT)
            trains = [w[(w >= a) & (w < b)] / 1000 - a / 1000 for w, a, b in zip(whole, t.SF1, t.SO2)]
            out.append(Neuron(file, e + 1, first.monkey, first.region, first.set, first.session,
                              t.f1.to_numpy(), t.hit.to_numpy() == 1, ~lost, trains, t.delay.to_numpy()))
    return out, pd.DataFrame(dropped)


# --- the marking procedure ----------------------------------------------------

@dataclass(frozen=True)
class Settings:
    """One set of readings; the defaults are the criterion's first readings."""
    correct_only: bool = False       # open detail 1
    slope_test: str = "sem"          # open detail 2: "sem" or "residuals"
    literal_dof: bool = False        # open detail 3: False, points minus parameters; True, 2 and 4
    drop_zero_sem: bool = False      # open detail 4: False, time not marked; True, condition left out
    step: float = 0.010              # s
    cut: float = KERNEL_CUT
    keep_empty: bool = False         # True keeps trials in which the unit was taken as not recorded
    midpoint_margin: float = 0.0     # how far the midpoint may lie outside the base range, in ranges

    def times(self):
        return np.arange(0, DELAY_S + self.step / 2, self.step)


MAIN = Settings()
READINGS = {"main": MAIN, "1b correct trials": replace(MAIN, correct_only=True),
            "2b t test on residuals": replace(MAIN, slope_test="residuals"),
            "3b literal dof": replace(MAIN, literal_dof=True),
            "4b drop zero-s.e.m.": replace(MAIN, drop_zero_sem=True)}
VARIANTS = {"50 ms step": replace(MAIN, step=0.050), "kernel cut at 3 sd": replace(MAIN, cut=3.0),
            "kernel cut at 6 sd": replace(MAIN, cut=6.0), "empty trials kept": replace(MAIN, keep_empty=True),
            "midpoint one range outside": replace(MAIN, midpoint_margin=1.0)}


def combinations() -> dict:
    """All 16 combinations of the readings of open details 1 to 4. The criterion runs the readings one at a
    time, so the combined ones are variants; they show whether any reaches the paper's chance rate."""
    out = {}
    for one, two, three, four in itertools.product((False, True), repeat=4):
        name = "+".join(n for n, on in (("1b", one), ("2b", two), ("3b", three), ("4b", four)) if on) or "main"
        out[name] = replace(MAIN, correct_only=one, slope_test="residuals" if two else "sem", literal_dof=three,
                            drop_zero_sem=four)
    return out


@njit(cache=False)
def _fit_at(x, y, w, m, s):
    """Weighted least squares of y on baseline + amplitude * logistic((x - m)/s): chi-squared, amplitude."""
    sw = sg = sgg = sy = sgy = syy = 0.0
    for i in range(len(x)):
        g = 1.0 / (1.0 + np.exp(-(x[i] - m) / s))
        sw += w[i]; sg += w[i] * g; sgg += w[i] * g * g
        sy += w[i] * y[i]; sgy += w[i] * g * y[i]
    det = sw * sgg - sg * sg
    if det <= 1e-12 * sw * sgg:
        return np.inf, 0.0
    b = (sw * sgy - sg * sy) / det
    a = (sy - b * sg) / sw
    c = 0.0
    for i in range(len(x)):
        r = y[i] - a - b / (1.0 + np.exp(-(x[i] - m) / s))
        c += w[i] * r * r
    return c, b


@njit(cache=False)
def fit_logistic(x, Y, W, lo, hi, smax):
    """Least-squares logistic at each row of Y: chi-squared, midpoint, width. A grid over midpoint and
    log width, then a shrinking pattern search from its best point."""
    nt = Y.shape[0]
    out = np.empty((nt, 3))
    nm, ns, smin = 33, 25, 0.2
    ls0, ls1 = np.log(smin), np.log(smax)
    for t in range(nt):
        best, bm, bs = np.inf, 0.0, 0.0
        for i in range(nm):
            m = lo + (hi - lo) * i / (nm - 1)
            for j in range(ns):
                ls = ls0 + (ls1 - ls0) * j / (ns - 1)
                c, _ = _fit_at(x, Y[t], W[t], m, np.exp(ls))
                if c < best:
                    best, bm, bs = c, m, ls
        dm, ds = (hi - lo) / (nm - 1), (ls1 - ls0) / (ns - 1)
        for _ in range(200):
            moved = False
            for a in (-1, 0, 1):
                for b in (-1, 0, 1):
                    if a == 0 and b == 0:
                        continue
                    m, ls = min(max(bm + a * dm, lo), hi), min(max(bs + b * ds, ls0), ls1)
                    c, _ = _fit_at(x, Y[t], W[t], m, np.exp(ls))
                    if c < best - 1e-12:
                        best, bm, bs, moved = c, m, ls, True
            if not moved:
                dm, ds = dm / 2, ds / 2
                if dm < 1e-3 and ds < 1e-3:
                    break
        out[t, 0], out[t, 1], out[t, 2] = best, bm, np.exp(bs)
    return out


def condition_stats(D: np.ndarray, base: np.ndarray, freqs: np.ndarray):
    """Mean and s.e.m. over trials per base frequency: arrays (time, frequency)."""
    onehot = (base[:, None] == freqs[None, :]).astype(float)
    n = onehot.sum(0)
    mean = D.T @ onehot / n
    var = (np.square(D).T @ onehot / n - mean ** 2) * n / (n - 1)
    zero = (np.abs(D).T @ onehot) == 0
    return np.where(zero, 0, mean), np.where(zero, 0, np.sqrt(np.clip(var, 0, None) / n)), n


def fits(freqs, mean, sem, s: Settings, need_sigmoid: str = "marked"):
    """Slope test and both fits at each time (row). `need_sigmoid`: "marked" fits the logistic at every
    time whose slope is significant (needed for shapes); "minimal" only where the line fails."""
    ok = sem > 1e-9
    usable = ok.all(1) if not s.drop_zero_sem else ok.sum(1) >= 3
    w = np.where(ok, 1 / np.where(ok, sem, 1) ** 2, 0.0) * usable[:, None]
    n_used = np.where(usable, ok.sum(1), 0)
    x = freqs.astype(float)
    with np.errstate(all="ignore"):
        S, Sx, Sxx, Sy, Sxy = w.sum(1), (w * x).sum(1), (w * x * x).sum(1), (w * mean).sum(1), (w * x * mean).sum(1)
        delta = S * Sxx - Sx ** 2
        slope = (S * Sxy - Sx * Sy) / delta
        icept = (Sxx * Sy - Sx * Sxy) / delta
        chi_lin = (w * (mean - icept[:, None] - slope[:, None] * x) ** 2).sum(1)
        se = np.sqrt(S / delta)
        if s.slope_test == "sem":
            p = 2 * stats.norm.sf(np.abs(slope / se))
            stat = slope / se
        else:                            # ordinary line through the means, t test on its residuals
            k = ok.astype(float)
            n = k.sum(1)
            mx, my = (k * x).sum(1) / n, (k * mean).sum(1) / n
            dx = k * (x - mx[:, None])
            sxx = (dx * dx).sum(1)
            slope = (dx * (mean - my[:, None])).sum(1) / sxx
            res = k * (mean - my[:, None] - slope[:, None] * (x - mx[:, None]))
            stat = slope / np.sqrt((res ** 2).sum(1) / (n - 2) / sxx)
            p = 2 * stats.t.sf(np.abs(stat), n - 2)
        q_lin = stats.chi2.sf(chi_lin, 2 if s.literal_dof else np.maximum(n_used - 2, 1))
    significant = usable & (p < P_SLOPE)
    todo = significant & (True if need_sigmoid == "marked" else ~(q_lin > Q_FIT))
    chi_sig, mid, width = (np.full(len(mean), np.nan) for _ in range(3))
    q_sig = np.zeros(len(mean))
    if todo.any():
        span = x.max() - x.min()
        f = fit_logistic(x, mean[todo], w[todo], x.min() - s.midpoint_margin * span,
                         x.max() + s.midpoint_margin * span, 5 * span)
        chi_sig[todo], mid[todo], width[todo] = f.T
        dof = np.full(todo.sum(), 4) if s.literal_dof else n_used[todo] - 4
        q_sig[todo] = np.where(dof > 0, stats.chi2.sf(f[:, 0], np.maximum(dof, 1)), 0.0)
    marked = significant & ((np.nan_to_num(q_lin) > Q_FIT) | (q_sig > Q_FIT))
    return {"marked": marked, "significant": significant, "slope": slope, "stat": stat, "p": p, "q_lin": q_lin,
            "q_sig": q_sig, "mid": mid, "width": width, "usable": usable}


# "Approximately linear" (criterion of setb-smooth-shape, open detail 1), as a half-width in units of the
# logistic's width: (a) slope at least half its maximum; (b) within 5% of the amplitude of the tangent.
HALF_WIDTH = {"a": 2 * np.arccosh(np.sqrt(2)),
              "b": brentq(lambda u: u / 4 - (1 / (1 + np.exp(-u)) - 0.5) - 0.05, 0.1, 10)}


def soft(mid, width, freqs, rule: str):
    lo = np.maximum(mid - HALF_WIDTH[rule] * width, freqs.min())
    hi = np.minimum(mid + HALF_WIDTH[rule] * width, freqs.max())
    return (hi - lo) >= (freqs.max() - freqs.min()) / 2


class Prepared:
    """A neuron's delay densities under one set of readings, ready for true or shuffled labels."""

    def __init__(self, neuron: Neuron, s: Settings = MAIN):
        keep = np.ones(len(neuron.base), bool)
        if not s.keep_empty:
            keep &= neuron.recorded
        if s.correct_only:
            keep &= neuron.hit
        self.neuron, self.s, self.keep = neuron, s, keep
        self.base = neuron.base[keep]
        self.freqs = np.unique(neuron.base)
        self.n = np.array([(self.base == f).sum() for f in self.freqs])
        self.enough = bool((self.n >= MIN_TRIALS).all())
        if self.enough:
            self.times = s.times()
            idx = np.flatnonzero(keep)
            self.D = densities([neuron.trains[i] for i in idx], neuron.delays[idx], self.times, cut=s.cut)
            self.rate = np.array([len(neuron.trains[i]) / neuron.delays[i] for i in idx])

    def mark(self, base=None, need_sigmoid="marked"):
        mean, sem, _ = condition_stats(self.D, self.base if base is None else base, self.freqs)
        return fits(self.freqs, mean, sem, self.s, need_sigmoid)

    def shuffled(self, rng):
        return self.mark(rng.permutation(self.base), need_sigmoid="minimal")


def timing_group(times, marked) -> str:
    """Main text, p. 472: signal in the first, middle and last second of the delay."""
    first = marked[times < 1].any()
    middle = marked[(times >= 1) & (times < 2)].any()
    last = marked[times >= 2].any()
    if first and not last:
        return "early"
    if first and middle and last:
        return "persistent"
    if last and not first:
        return "late"
    return "none"


def sign_of(slope, marked) -> str:
    """Criterion of seta-sign: the sign of the slope at the significant times."""
    up, down = (slope[marked] > 0).any(), (slope[marked] < 0).any()
    return "changes" if up and down else "positive" if up else "negative"


def fano(p: "Prepared") -> float:
    """Variance over mean of the delay spike count within base frequencies (1 for a Poisson unit)."""
    counts = np.array([len(p.neuron.trains[i]) for i in np.flatnonzero(p.keep)])
    if counts.sum() == 0:
        return np.nan
    within = sum(((counts[p.base == f] - counts[p.base == f].mean()) ** 2).sum() for f in p.freqs)
    return within / (len(counts) - len(p.freqs)) / counts.mean()


def summarise(prepared: Prepared) -> dict:
    """One neuron's row: whether it is marked, its sign, timing group and times per shape."""
    n = prepared.neuron
    row = {"file": n.file, "electrode": n.electrode, "monkey": n.monkey, "region": n.region, "set": n.set,
           "session": n.session, "trials": int(prepared.keep.sum()), "min_trials": int(prepared.n.min()),
           "lost_trials": int((~n.recorded).sum()), "enough": prepared.enough}
    if not prepared.enough:
        return row
    f = prepared.mark()
    m = f["marked"]
    row |= {"rate": prepared.rate.mean(), "marked": bool(m.any()), "n_times": int(m.sum()),
            "usable": float(f["usable"].mean())}
    if m.any():
        row["sign"] = sign_of(f["slope"], m)
        row["group"] = timing_group(prepared.times, m)
        linear = m & (f["q_lin"] >= f["q_sig"])
        row["linear"] = int(linear.sum())
        for rule in "ab":
            is_soft = m & ~linear & soft(f["mid"], f["width"], prepared.freqs, rule)
            row[f"soft_{rule}"], row[f"hard_{rule}"] = int(is_soft.sum()), int((m & ~linear & ~is_soft).sum())
        row["mask"] = m
    return row


# --- whole populations --------------------------------------------------------

def permutations(population: list[Neuron], s: Settings, seeds) -> list[list[np.ndarray]]:
    """Per neuron, one permutation of its kept trials per seed. Each seed's generator runs through the
    neurons in order, so the result does not depend on how the work is split."""
    sizes = [int(((n.recorded | s.keep_empty) & (n.hit | (not s.correct_only))).sum()) for n in population]
    per_seed = []
    for value in seeds:
        rng = np.random.default_rng(value)
        per_seed.append([rng.permutation(k) for k in sizes])
    return [list(p) for p in zip(*per_seed)] if per_seed else [[] for _ in population]


def _one(job):
    neuron, s, perms = job
    p = Prepared(neuron, s)
    row = summarise(p)
    row["shuffled"] = []
    if p.enough:
        row["wilcoxon_p"], row["fano"] = first_last_test(p), fano(p)
        for order in perms:
            f = p.mark(p.base[order], need_sigmoid="minimal")
            m = f["marked"]
            row["shuffled"].append(
                {"marked": bool(m.any()), "share_of_times": float(m.mean()), "mask": m,
                 "group": timing_group(p.times, m) if m.any() else None,
                 "sign": sign_of(f["slope"], m) if m.any() else None, "longest": longest_run(m)})
        row["longest"] = longest_run(row["mask"]) if row["marked"] else 0
    return row


def analyse(population: list[Neuron], s: Settings = MAIN, seeds=(), workers: int = 4) -> pd.DataFrame:
    """`summarise` for every neuron, with its labels shuffled once under each seed."""
    import multiprocessing as mp
    jobs = list(zip(population, [s] * len(population), permutations(population, s, seeds)))
    with mp.get_context("fork").Pool(workers) as pool:
        table = pd.DataFrame(pool.map(_one, jobs, chunksize=16))
    table["marked"] = table["marked"].eq(True)
    return table


def longest_run(mask) -> int:
    best = run = 0
    for v in mask:
        run = run + 1 if v else 0
        best = max(best, run)
    return best


def first_last_test(p: Prepared) -> float:
    """Paired Wilcoxon signed-rank P of spike counts in the first against the last second of the delay
    (criterion of firing-depends-on-time)."""
    n, idx = p.neuron, np.flatnonzero(p.keep)
    a = np.array([(n.trains[i] < 1).sum() for i in idx])
    b = np.array([(n.trains[i] >= n.delays[i] - 1).sum() for i in idx])
    return float(stats.wilcoxon(a, b).pvalue) if (a != b).any() else 1.0


def untuned_units(bases, rates, gain_cv: float, rng) -> list[Neuron]:
    """Synthetic Poisson units whose rate does not depend on the base frequency, one per entry of `bases`
    (its trials' base frequencies) and `rates` (spikes/s). With gain_cv > 0 each trial's rate is multiplied
    by a gamma variable of mean 1 and that coefficient of variation. A control of the procedure, not data."""
    out = []
    for i, (base, rate) in enumerate(zip(bases, rates)):
        k = len(base)
        gain = rng.gamma(1 / gain_cv ** 2, gain_cv ** 2, k) if gain_cv else np.ones(k)
        trains = [np.sort(rng.uniform(0, DELAY_S, c)) for c in rng.poisson(rate * DELAY_S * gain)]
        out.append(Neuron(f"synthetic{i}", 1, "none", "none", "B", "none", base, np.ones(k, bool), np.ones(k, bool),
                          trains, np.full(k, DELAY_S)))
    return out


def time_course(masks: np.ndarray, times: np.ndarray, width: float = 0.05) -> np.ndarray:
    """Neurons with a significantly monotonic time in each bin of the delay (Figure 3g)."""
    bins = np.minimum((times / width + 1e-6).astype(int), int(round(DELAY_S / width)) - 1)
    return np.array([masks[:, bins == b].any(1).sum() for b in range(bins.max() + 1)])


def whole_delay_fit(n: Neuron, s: Settings = MAIN, order_rng=None):
    """Figure 2e and 2f: mean and s.e.m. over trials of the rate in the whole delay, with both fits."""
    keep = n.recorded & (n.hit if s.correct_only else True)
    base, freqs = n.base[keep], np.unique(n.base)
    if min((base == f).sum() for f in freqs) < MIN_TRIALS:
        return None
    rate = np.array([len(n.trains[i]) / n.delays[i] for i in np.flatnonzero(keep)])[:, None]
    if order_rng is not None:
        base = order_rng.permutation(base)
    mean, sem, _ = condition_stats(rate, base, freqs)
    f = fits(freqs, mean, sem, s)
    passes = bool(f["significant"][0] and f["q_sig"][0] > Q_FIT)
    out = {"file": n.file, "electrode": n.electrode, "monkey": n.monkey, "set": n.set, "passes": passes,
           "slope": f["slope"][0], "p": f["p"][0], "q_sig": f["q_sig"][0], "q_lin": f["q_lin"][0],
           "mid": f["mid"][0], "width": f["width"][0], "freqs": freqs, "mean": mean[0], "sem": sem[0]}
    for rule in "ab":
        out[f"soft_{rule}"] = passes and bool(soft(f["mid"], f["width"], freqs, rule)[0])
    return out


def logistic_curve(row, x):
    """The weighted least-squares logistic of a `whole_delay_fit` row at frequencies x."""
    g = lambda v: 1 / (1 + np.exp(-(v - row["mid"]) / row["width"]))
    A = np.column_stack([np.ones(len(row["freqs"])), g(row["freqs"])]) / row["sem"][:, None]
    a, b = np.linalg.lstsq(A, row["mean"] / row["sem"], rcond=None)[0]
    return a + b * g(x)
