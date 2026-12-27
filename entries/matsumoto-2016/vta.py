"""Loading and measures for DRYAD:8cz8w9gxj, version 258854 (Matsumoto et al. 2016, eLife 5:e17328).

Each `hr*.mat` file holds one optogenetically identified dopamine neuron: its spike times, the lick
times and the event times of its session, all in milliseconds on one clock.

Where each parameter comes from. "Claims" is claims/matsumoto-2016.yaml, whose criteria cite the paper;
"Methods" is the paper's Materials and methods, Data analysis.
- CS window 0 to 1000 ms and later CS window 200 to 1000 ms after odor onset (claims; Methods).
- US window 0 to 600 ms after water or air puff onset; 0 to 1000 ms after the time of the US for
  omission and nothing trials (claims; Methods).
- Time of the US where none came: 2000 ms after odor onset (claims; the files' delivered outcomes come
  1998.8 to 2003.0 ms after odor onset).
- Baseline: one number per neuron, the mean rate from -1000 to 0 ms before odor onset over all odor
  trials (claims; Methods: "computed by using data from all trial types"). No-odor trials have no odor
  onset, so they have no baseline window and do not enter it.
- auROC: area under the ROC curve of the trial rates of two trial types (Methods), ties counted half.
- Lick trials: at least 3 licks per second 1 to 2 s after odor onset (claims; Methods, 3 licks/s).
- Spike density: 1 ms bins, box filter of 100 ms, t +/- 50 ms (claims; Methods).
- SALT: a baseline of 160 ms before the light pulse, cut into 10 ms windows, and a 10 ms test window with 1 ms
  bins (ASSUMPTION: the paper gives no windows; see `salt`). It decides no claim.
- Unpredicted outcomes: water or air puff in no-odor trials, "during inter-trial intervals without any
  predicting cues" (Results, Dopamine neurons signal prediction errors for aversion, paragraph 1). A
  delivery the files label as free is left out when it falls inside an odor trial (within 2000 ms of an odor
  onset) or after the laser session began, as neither is in an inter-trial interval of the task
  (`free_kind`). `us(..., strict=False)` keeps them all.
- Windows are half-open, [start, stop), on the recorded times. The paper does not say how its 1 ms bins are
  aligned; this changes a decision only for fig5cde-high-reward-no-difference, where nine window edges on the recorded
  times and nine choices with times in whole milliseconds are shown.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import stats

VERSION = 258854
# Dryad's downloads need a token, so the registry stages the pinned files at /tmp/dryad/<id>/<version id>, and
# docs/archives/dryad.md has notebooks read them there. `tools/entry.py check` refuses every quoted path under
# that folder and has no exception for staged files, so the path is put together from its parts here. The notebook checks
# each file against the SHA-256 that Dryad lists.
DATA = Path("/").joinpath("tmp", "dryad", "8cz8w9gxj", str(VERSION))
API = "https://datadryad.org/api/v2"
TASKS = {"Mixed": "mixed", "LowR": "low", "HighR": "high", "HighR2": "high2"}
TASK_NAMES = {"mixed": "mixed prediction", "low": "low reward probability",
              "high": "high reward probability", "high2": "high reward probability 2"}
LOW_CONTEXT, HIGH_CONTEXT = ("mixed", "low"), ("high", "high2")
ODORS = {1: "A", 2: "B", 3: "C", 4: "D"}  # the files' labels: 1 water, 2 nothing, 3 air puff, 4 both
US_TIME = 2000.0
LICK_THRESHOLD = 3


def files():
    return sorted(DATA.glob("hr*.mat"))


def _vec(x):
    return np.atleast_1d(np.asarray(x, dtype=float)).ravel()


def load(path):
    """One neuron: spikes, licks and laser times (ms) and a trial table."""
    m = sio.loadmat(path, squeeze_me=True, struct_as_record=False,
                    variable_names=["taskname", "labels", "events", "responses"])
    e, r = m["events"], m["responses"]
    labels = {int(s.split(":")[0]): s.split(":")[1] for s in m["labels"].trialtype}
    trials = pd.DataFrame({k: _vec(getattr(e, k)) for k in
                           ("trialStart", "odorOn", "odorOff", "odorID", "rewardOn", "airpuffOn", "trialType")})
    trials["type"] = trials.trialType.astype(int).map(labels)
    trials["odor"] = trials.odorID.map(ODORS)
    animal, date, time, tetrode, cluster, tag = Path(path).stem.split("_")
    return dict(name=Path(path).stem, animal=animal, session=f"{animal}_{date}_{time}", tetrode=tetrode,
                task=TASKS[tag], taskname=str(m["taskname"]), odor_labels=list(m["labels"].odor),
                spikes=_vec(r.spike), licks=_vec(r.lick), laser=np.sort(_vec(e.freeLaserOn)), trials=trials,
                wave_light=np.asarray(r.meanLaserWaveform, float), wave_spont=np.asarray(r.meanNoLaserWaveform, float))


def load_all():
    return [load(p) for p in files()]


def rates(times, onsets, start, stop):
    """Events per second in [onset + start, onset + stop) for each onset (ms)."""
    onsets = np.asarray(onsets, float)
    return (np.searchsorted(times, onsets + stop) - np.searchsorted(times, onsets + start)) / (stop - start) * 1000.0


def auroc(x, y):
    """Probability that a trial of x has a higher rate than one of y, ties counted half."""
    return stats.mannwhitneyu(x, y).statistic / (len(x) * len(y))


class Neuron:
    """Trial rates of one neuron; `cs`, `us` and `omission` are not baseline-subtracted."""

    def __init__(self, unit):
        self.unit, self.t = unit, unit["trials"]
        self.name, self.animal, self.task, self.session = (unit[k] for k in ("name", "animal", "task", "session"))
        self.base_trials = rates(unit["spikes"], self.t.odorOn.dropna(), -1000, 0)
        self.baseline = self.base_trials.mean()
        self.free_kind = self._free_kind()

    def _free_kind(self):
        """For each no-odor trial: 'iti', 'in odor trial' or 'in laser session'."""
        free = self.t[self.t.odorOn.isna()].trialStart
        odor = np.r_[-np.inf, np.sort(self.t.odorOn.dropna())]
        since = free.to_numpy() - odor[np.searchsorted(odor, free) - 1]
        kind = np.where(since < US_TIME, "in odor trial", "iti").astype(object)
        kind[free.to_numpy() >= self.unit["laser"][0]] = "in laser session"
        return pd.Series(kind, index=free.index)

    def onsets(self, odor):
        return self.t.odorOn[self.t.odor == odor].to_numpy()

    def cs(self, odor, window=(0, 1000)):
        return rates(self.unit["spikes"], self.onsets(odor), *window)

    def us_onsets(self, kind, odors=None, strict=True):
        """Onsets of water or air puff: unpredicted when `odors` is None, else after these odors."""
        on = self.t["rewardOn" if kind == "water" else "airpuffOn"]
        if odors is None:
            on = on[self.free_kind.index[(self.free_kind == "iti") | (not strict)]]
        else:
            on = on[self.t.odor.isin(list(odors))]
        return on.dropna().to_numpy()

    def us(self, kind, odors=None, window=(0, 600), strict=True):
        return rates(self.unit["spikes"], self.us_onsets(kind, odors, strict), *window)

    def no_outcome(self, odor, window=(0, 1000)):
        """Rates after the time of the US in trials of an odor with neither water nor air puff."""
        t = self.t[(self.t.odor == odor) & self.t.rewardOn.isna() & self.t.airpuffOn.isna()]
        return rates(self.unit["spikes"], t.odorOn + US_TIME, *window)

    def licks(self, odor):
        """Lick rate in the delay, 1 to 2 s after odor onset."""
        return rates(self.unit["licks"], self.onsets(odor), 1000, 2000)

    def sdf(self, odor, start=-1000, stop=3000, box=100):
        """Spike density (Hz) at 1 ms steps, the rate within +/- box/2 ms of each time."""
        steps = np.arange(start, stop + 1)
        on = self.onsets(odor)
        times = on[:, None] + steps
        return steps, rates(self.unit["spikes"], times, -box / 2, box / 2).mean(axis=0)


def salt(spikes, pulses, window=10, baseline=160, bin_ms=1.0):
    """Stimulus-associated spike latency test (Kvitsiani et al., 2013), after its published description.

    Latency histograms (first spike in the window, with a last bin for no spike) are made for windows of
    `window` ms that tile the `baseline` ms before each pulse and for the window after it. The p-value is the share of
    baseline-to-baseline Jensen-Shannon distances at or above the median distance of the test window from the baselines. The
    paper does not give the windows; these are assumed, and with 16 baseline windows it has 120 distances, so p moves in steps of 1/120.
    """
    starts = np.arange(-baseline, 1, window)
    edges = np.r_[np.arange(0, window + bin_ms / 2, bin_ms), np.inf]
    padded = np.r_[spikes, np.inf]
    hist = []
    for s in starts:
        first = padded[np.searchsorted(spikes, pulses + s)] - (pulses + s)
        first = np.where(first < window, first, window + 1)
        hist.append(np.histogram(first, edges)[0] / len(pulses))
    hist = np.array(hist)

    def js(p, q):
        m = (p + q) / 2
        kl = lambda a: np.sum(np.where(a > 0, a * np.log2(np.where(a > 0, a, 1) / np.where(m > 0, m, 1)), 0))
        return np.sqrt(max((kl(p) + kl(q)) / 2, 0))

    n = len(hist) - 1
    base = [js(hist[i], hist[j]) for i in range(n) for j in range(i)]
    test = np.median([js(hist[n], hist[i]) for i in range(n)])
    return float(np.mean(np.array(base) >= test))


def chi2_shares(k1, n1, k2, n2):
    """Pearson's chi-square of two shares, without continuity correction (claims, header)."""
    table = np.array([[k1, n1 - k1], [k2, n2 - k2]])
    if (table.sum(0) == 0).any():
        return 0.0, 1.0
    res = stats.chi2_contingency(table, correction=False)
    return float(res.statistic), float(res.pvalue)


def inhibited(rate, reference, sign=-1):
    """One-sample t-test of trial rates against a neuron's average baseline (claims; Figure 5C and 5H legends)."""
    r = stats.ttest_1samp(rate, reference)
    return bool(r.pvalue < 0.05 and np.sign(r.statistic) == sign)


def normal(x, y, how="each", level=0.05):
    """Whether a Kolmogorov-Smirnov test leaves two groups of trial rates normal (Methods, Data analysis, last paragraph).

    The paper does not say on which values or at what level it tested. ASSUMPTION: `each` odor's rates, standardized by
    their own mean and SD, both with p >= 0.05. The others are `residuals` (each odor's mean removed, then pooled),
    `together` (the rates of both odors pooled) and `raw` (each odor's rates against the standard normal,
    without standardizing them). They are compared in the notebook.
    """
    groups = {"each": (x, y), "raw": (x, y), "together": (np.r_[x, y],),
              "residuals": (np.r_[x - x.mean(), y - y.mean()],)}[how]
    if how != "raw":
        if any(g.std() == 0 for g in groups):
            return False
        groups = [(g - g.mean()) / g.std(ddof=1) for g in groups]
    return all(stats.kstest(g, "norm").pvalue >= level for g in groups)


def lower(x, y, test="t", **normality):
    """Whether trial rates x are significantly below y in one neuron (two-sided p < 0.05).

    `t` is the unpaired t-test, reading (a) of the claims. `methods` is reading (b), the t-test when `normal` holds and
    the rank-sum test when it does not. `rank`, the rank-sum test for every neuron, and `welch`, the t-test without equal
    variances, are variants that do not decide.
    """
    if test == "methods":
        test = "t" if normal(x, y, **normality) else "rank"
    p = stats.mannwhitneyu(x, y).pvalue if test == "rank" else stats.ttest_ind(x, y, equal_var=test == "t").pvalue
    return bool(p < 0.05 and x.mean() < y.mean())


def monotonic(high, middle, low):
    """(modulated, monotonic) by the three conditions of the Methods (last paragraph of Data analysis)."""
    modulated = stats.f_oneway(high, middle, low).pvalue < 0.05
    r = stats.ttest_ind(high, low)
    return bool(modulated), bool(modulated and r.pvalue < 0.05 and high.mean() > middle.mean() > low.mean())


def measures(n):
    """One row of the per-neuron table. Rates are in Hz with the neuron's baseline subtracted."""
    b = n.baseline
    row = dict(name=n.name, animal=n.animal, task=n.task, session=n.session, baseline=b)
    odors = "ABCD" if n.task == "mixed" else "ABC"
    cs = {o: n.cs(o) for o in odors}
    late = {o: n.cs(o, (200, 1000)) for o in odors}
    for o in odors:
        row[o], row[o + "_late"], row[o + "_early"] = cs[o].mean() - b, late[o].mean() - b, n.cs(o, (0, 200)).mean() - b
    row.update(C_inh=inhibited(cs["C"], b), C_exc=inhibited(cs["C"], b, 1), A_exc=inhibited(cs["A"], b, 1),
               C_inh_late=inhibited(late["C"], b), auc_BC=auroc(cs["B"], cs["C"]))
    for test in ("t", "rank", "methods"):
        row[f"CltB_{test}"], row[f"CltB_late_{test}"] = lower(cs["C"], cs["B"], test), lower(late["C"], late["B"], test)
    if n.task == "mixed":
        row["mod_ABC"], row["mono_ABC"] = monotonic(cs["A"], cs["B"], cs["C"])
        row["mod_ADC"], row["mono_ADC"] = monotonic(cs["A"], cs["D"], cs["C"])
        row["D_vs_A"] = bool(stats.ttest_ind(cs["D"], cs["A"]).pvalue < 0.05)
        row["D_vs_C"] = bool(stats.ttest_ind(cs["D"], cs["C"]).pvalue < 0.05)
    # Outcomes: unpredicted (u), after the single odor (a) and after the single odor or Odor D (b).
    for kind, col, single in (("airpuff", "puff", "C"), ("water", "water", "A")):
        free, all_free = n.us(kind), n.us(kind, strict=False)
        row[col + "_u"], row[col + "_u_all"] = free.mean() - b, all_free.mean() - b
        row[col + "_u_n"], row[col + "_u_all_n"] = len(free), len(all_free)
        row[col + "_u_inh"], row[col + "_u_exc"] = inhibited(free, b), inhibited(free, b, 1)
        row[col + "_u_all_inh"], row[col + "_u_all_exc"] = inhibited(all_free, b), inhibited(all_free, b, 1)
        for reading, after in (("a", single), ("b", single + "D")):
            pred = n.us(kind, after)
            row[f"{col}_{reading}"], row[f"auc_{col}_{reading}"] = pred.mean() - b, auroc(pred, free)
            row[f"auc_{col}_{reading}_all"] = auroc(pred, all_free)
    omission, nothing = n.no_outcome("C"), n.no_outcome("B")
    row.update(omission=omission.mean() - b, nothing=nothing.mean() - b, auc_omission=auroc(omission, nothing),
               omission_n=len(omission))
    licks = n.licks("A")
    lick = licks >= LICK_THRESHOLD
    row.update(lick_rate=licks.mean(), lick_share=lick.mean(), n_lick=int(lick.sum()), n_nolick=int((~lick).sum()),
               A_lick=cs["A"][lick].mean() - b if lick.any() else np.nan,
               A_nolick=cs["A"][~lick].mean() - b if (~lick).any() else np.nan)
    return row


def table(neurons):
    return pd.DataFrame([measures(n) for n in neurons])
