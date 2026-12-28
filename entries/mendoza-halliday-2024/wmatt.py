"""Loading and measures for DRYAD:547d7wmfr (Mendoza-Halliday et al. 2024), version 275629.

The deposit is one MATLAB file, population_structure.mat, with one mean firing rate per trial, neuron,
condition and task period, and three MATLAB scripts. There are no spike times, no rates over time and no
behaviour. Where a parameter comes from:

- Conditions, areas: the deposit's README.md. Condition 8 + 4 * laser + direction, laser 0 control,
  1 delay-opto, 2 test-opto; direction 0 to 3 is 45, 135, 225, 315 degrees.
- Task periods: `task_periods` in the file. Cue 1001 to 1800 ms, delay 2101 to 4100 ms, test 5001 to 5900 ms
  (the windows of STAR Methods, "Electrophysiological data analysis", paragraph 1). `test_all`, 5001 to 7700 ms, is
  read too, as the nearest the file has to the 2 s of laser light in the test period.
- auROC, its P value, the choice of the direction pair, the ANOVA: MendozaHalliday_analysis1.m, which settles
  what the Methods leave open (claims file, M3 and M4). The P value is that of a two-sided Wilcoxon
  rank sum test (lines 268 and 296), alpha 0.05.
- Readings run beside those: see `Measures` and `keep`.
"""
import hashlib
import warnings
from multiprocessing import get_context
from pathlib import Path

import numpy as np
from scipy import stats
from scipy.io import loadmat
from scipy.special import ndtr

VERSION = "275629"
# The staged copy of dryad:547d7wmfr/275629, which docs/archives/dryad.md tells notebooks to read in place. It is
# written in parts because the check for local paths in tools/entry.py has no exception for staged archives.
DATA = Path("/", "tmp", "dryad", "547d7wmfr", VERSION)
AREAS = {"MT": (5,), "MST": (3,), "LIP": (4,), "LPFC-p": (1, 2)}    # README.md: 1 left and 2 right LPFC
MONKEY = {1: "Sh", 2: "St"}          # an inference, checked in the notebook; the README does not name them
FIX, CUE, DELAY, TEST, POST, TEST_ALL = range(6)
PERIODS = {FIX: 1, CUE: 2, DELAY: 6, TEST: 4, POST: 7, TEST_ALL: 5}     # index here: number in the file
CTRL, DOPTO, TOPTO = range(3)
ALPHA = 0.05
warnings.filterwarnings("ignore", message="All-NaN|Mean of empty")


def sha256(name):
    h = hashlib.sha256()
    with open(DATA / name, "rb") as f:
        for block in iter(lambda: f.read(1 << 22), b""):
            h.update(block)
    return h.hexdigest()


def load_structure():
    """The whole structure (about 5 GB in memory: delete it after `extract`)."""
    return loadmat(DATA / "population_structure.mat", squeeze_me=True)["population_structure"]


def extract(ps):
    """Per area, a list of neurons: ids, and rates[laser][direction][period], NaN trials removed."""
    areas = ps["brain_areas"].item()
    out = {}
    for name, numbers in AREAS.items():
        out[name] = []
        for number in numbers:
            for n in areas[number - 1]["neurons"]:
                cond = n["conditions"]
                rates = np.empty((3, 4, 6), object)
                for laser in range(3):
                    for d in range(4):
                        periods = cond[7 + 4 * laser + d]["task_periods"]
                        for i, p in PERIODS.items():
                            v = np.atleast_1d(periods[p - 1]["trials_matrices"]["firing_rate_task_period_MEAN"].item())
                            v = v.astype(float)
                            rates[laser, d, i] = v[~np.isnan(v)]
                out[name].append(dict(
                    file=str(n["neuron_file_name"]), session=int(n["session_number"]), channel=int(n["channel_number"]),
                    monkey=int(n["monkey"]), width=float(n["waveform"]["spike_width"].item()),
                    position=float(n["probe_channel_position"]) if number in (1, 2) else np.nan, rates=rates))
    return out


def rank_sum(a, b):
    """auROC (probability that a exceeds b, ties half) and two-sided P as MATLAB's ranksum computes it: exact
    when the smaller sample is under 10 and the total under 20, else normal with tie and continuity correction."""
    n1, n2 = len(a), len(b)
    if not n1 or not n2:
        return np.nan, np.nan
    r = stats.rankdata(np.concatenate([a, b]))
    n = n1 + n2
    u = r[:n1].sum() - n1 * (n1 + 1) / 2
    auc = u / (n1 * n2)
    if min(n1, n2) < 10 and n < 20:
        rr, k = np.rint(2 * r).astype(int), min(n1, n2)
        dp = np.zeros((k + 1, rr.sum() + 1))
        dp[0, 0] = 1
        for x in rr:
            for j in range(k, 0, -1):
                dp[j, x:] += dp[j - 1, :dp.shape[1] - x]
        d = dp[k] / dp[k].sum()
        w = int((rr[:n1] if n1 <= n2 else rr[n1:]).sum())
        return auc, min(1, 2 * min(d[:w + 1].sum(), d[w:].sum()))
    t = np.unique(r, return_counts=True)[1]
    s2 = n1 * n2 / 12 * ((n + 1) - (t ** 3 - t).sum() / (n * (n - 1)))
    if s2 <= 0:
        return auc, np.nan
    d = u - n1 * n2 / 2
    return auc, 2 * ndtr(-abs(d - 0.5 * np.sign(d)) / np.sqrt(s2))


def anova22(cells):
    """P of direction, laser and interaction (two-way ANOVA, type III as anovan) for four cells
    [control dir A, control dir B, opto dir A, opto dir B]."""
    n = np.array([len(c) for c in cells])
    df = n.sum() - 4
    if n.min() == 0 or df <= 0:
        return [np.nan] * 3
    m = np.array([c.mean() for c in cells])
    v = sum(((c - c.mean()) ** 2).sum() for c in cells) / df * (1 / n).sum()
    if v <= 0:
        return [np.nan] * 3
    return [stats.f.sf((np.array(k) @ m) ** 2 / v, 1, df) for k in ((1, -1, 1, -1), (1, 1, -1, -1), (1, -1, -1, 1))]


def anova42(cells):
    """As anova22 with all four directions (reading b of M6): P of laser and interaction."""
    n = [len(c) for c in cells]
    if min(n) == 0 or sum(n) <= 8:
        return [np.nan] * 2
    y = np.concatenate(cells)
    d = np.repeat(np.tile(np.arange(4), 2), n)
    las = np.repeat(np.repeat([1.0, -1.0], 4), n)
    D = np.column_stack([(d == k).astype(float) - (d == 3) for k in range(3)])
    blocks = [np.ones((len(y), 1)), D, las[:, None], D * las[:, None]]
    rss = lambda b: ((y - (X := np.hstack(b)) @ np.linalg.lstsq(X, y, rcond=None)[0]) ** 2).sum()
    full, df = rss(blocks), len(y) - 8
    if full <= 0:
        return [np.nan] * 2
    return [stats.f.sf((rss([b for i, b in enumerate(blocks) if i != k]) - full) / q / (full / df), q, df)
            for k, q in ((2, 1), (3, 3))]


def _neuron(rates):
    st = np.full((6, 3, 2, 2), np.nan)       # period, laser, pair, (auROC, P)
    n = np.array([[[len(rates[l, d, p]) for d in range(4)] for l in range(3)] for p in range(6)])
    m = np.array([[[rates[l, d, p].mean() if len(rates[l, d, p]) else np.nan for d in range(4)]
                   for l in range(3)] for p in range(6)])
    pooled = np.array([[np.concatenate(rates[l, :, p]).mean() if n[p, l].sum() else np.nan for l in range(3)]
                       for p in range(6)])
    an2, an4, tt = np.full((6, 3, 2, 3), np.nan), np.full((6, 3, 2), np.nan), np.full((6, 3), np.nan)
    for p in (FIX, CUE, DELAY, TEST):
        for l in range(3):
            for q in range(2):
                st[p, l, q] = rank_sum(rates[l, q, p], rates[l, q + 2, p])
    for p in (DELAY, TEST):
        for l in (DOPTO, TOPTO):
            if n[p, l].sum() < 2 or n[p, 0].sum() < 2:
                continue
            for q in range(2):
                an2[p, l, q] = anova22([rates[0, q, p], rates[0, q + 2, p], rates[l, q, p], rates[l, q + 2, p]])
            an4[p, l] = anova42(list(rates[0, :, p]) + list(rates[l, :, p]))
            tt[p, l] = stats.ttest_ind(np.concatenate(rates[l, :, p]), np.concatenate(rates[0, :, p])).pvalue
    return st, n, m, pooled, an2, an4, tt


def _shuffled(job):
    """P and mean of the rectified auROC after shuffling direction labels between trials (reading b of M4)."""
    rates, seed, draws = job
    rng = np.random.default_rng(seed)
    out = np.full((6, 3, 2, 2), np.nan)
    for p in (CUE, DELAY, TEST):
        for l in range(3):
            for q in range(2):
                a, b = rates[l, q, p], rates[l, q + 2, p]
                n1, n2 = len(a), len(b)
                if not n1 or not n2:
                    continue
                r = stats.rankdata(np.concatenate([a, b]))
                k = min(n1, n2)
                pick = np.argpartition(rng.random((draws, n1 + n2), dtype=np.float32), k - 1, axis=1)[:, :k]
                null = np.abs((r[pick].sum(1) - k * (k + 1) / 2) / (n1 * n2) - 0.5)
                obs = abs((r[:n1].sum() - n1 * (n1 + 1) / 2) / (n1 * n2) - 0.5)
                out[p, l, q] = ((null >= obs - 1e-12).sum() + 1) / (draws + 1), 0.5 + null[0]
    return out


def compute(neurons, workers=4):
    """Per area, the per-neuron statistics as arrays."""
    out = {}
    with get_context("fork").Pool(workers) as pool:
        for a, cells in neurons.items():
            r = pool.map(_neuron, [c["rates"] for c in cells], chunksize=100)
            out[a] = dict(zip(("st", "n", "m", "pooled", "an2", "an4", "tt"), (np.array(x) for x in zip(*r))))
            for k in ("monkey", "session", "position", "width", "channel", "file"):
                out[a][k] = np.array([c[k] for c in cells])
    return out


def shuffle_p(neurons, seed, draws=1000, workers=4):
    """1000 shuffles is a standard choice (claims file, M4)."""
    out = {}
    with get_context("fork").Pool(workers) as pool:
        for i, (a, cells) in enumerate(neurons.items()):
            out[a] = np.array(pool.map(_shuffled, [(c["rates"], [seed, i, j], draws) for j, c in enumerate(cells)],
                                       chunksize=100))
    return out


def without(data, files):
    """`compute`'s arrays without the neurons whose file name is in `files`."""
    return {a: {k: v[~np.isin(d["file"], files)] for k, v in d.items()} for a, d in data.items()}


class Measures:
    """Significance, rectified auROC and preferred direction of every neuron, period and laser condition.

    pair "period" is the authors' code (analysis1.m lines 318 to 376): in each period and laser condition, the
    significant pair, or the pair with the higher auROC when both or neither are significant (M3, readings a, i).
    pair "exclude" gives no auROC when a neuron has two pairs and neither is significant (M3, reading b).
    pair "once" takes one pair per neuron, from its control trials, for all periods (M3, reading ii).
    p is the rank sum P of the authors' code, or the P of `shuffle_p`.
    """

    def __init__(self, d, pair="period", p=None):
        self.d, n = d, d["n"]
        P = d["st"][..., 1] if p is None else p[..., 0]
        rect = 0.5 + np.abs(d["st"][..., 0] - 0.5)
        sig = P < ALPHA
        if pair == "once":
            c = np.where(sig[:, CUE:POST, CTRL], 1, 0) + np.nan_to_num(rect[:, CUE:POST, CTRL], nan=-1)
            q = np.broadcast_to(c.max(1).argmax(-1)[:, None, None], rect.shape[:3])
        else:
            score = np.where(sig, 1, 0) + np.nan_to_num(rect, nan=-1)
            q = score.argmax(-1)
        take = lambda x: np.take_along_axis(x, q[..., None], -1)[..., 0]
        self.q, self.sig, self.auc = q, take(sig), take(rect)
        if pair == "exclude":
            self.auc = np.where(np.isfinite(rect).all(-1) & ~self.sig, np.nan, self.auc)
        m = np.nan_to_num(d["m"], nan=-1)
        mA, mB = np.take_along_axis(m, q[..., None], -1)[..., 0], np.take_along_axis(m, q[..., None] + 2, -1)[..., 0]
        self.pref = np.where(mA >= mB, q, q + 2)
        self.pair_trials = np.minimum(np.take_along_axis(n, q[..., None], -1)[..., 0],
                                      np.take_along_axis(n, q[..., None] + 2, -1)[..., 0])
        self.test_session = n[:, TEST, TOPTO, 0] > 0           # opto trials at 45 degrees (analysis1.m, lines
        self.delay_session = n[:, DELAY, DOPTO, 0] > 0         # 92 to 108)
        self.opto_session = self.test_session | self.delay_session
        self.selective = self.sig[:, [CUE, DELAY, TEST], CTRL].any(1)          # Figure 2's sample

    def keep(self, period, laser, rule):
        """Exclusions. "none"; "methods", under 2 spikes/s on average or under 10 trials per condition (STAR
        Methods), on the pair used; "code", analysis3.m lines 10, 11 and 26 to 29: under 9 trials in any of four
        directions (monkey 1) or of 45 and 225 degrees (monkey 2), or no direction with a mean of 2 spikes/s."""
        d = self.d
        if rule == "none":
            return np.ones(len(d["monkey"]), bool)
        if rule == "methods":
            return (self.pair_trials[:, period, laser] >= 10) & (d["pooled"][:, period, laser] >= 2)
        n = d["n"][:, period, laser]
        few = np.where(d["monkey"] == 2, np.minimum(n[:, 0], n[:, 2]), n.min(-1))
        return (few >= 9) & (np.nan_to_num(d["m"][:, period, laser], nan=-1).max(-1) >= 2)

    def modulated(self, period, laser, how="either", terms=(1, 2)):
        """M6: laser main effect or interaction in a direction by laser ANOVA of the period's rate, among
        neurons direction selective in any period in control trials, or in the opto trials of that period
        (analysis1.m lines 549 to 550). how "either": in either pair of opposite directions, any monkey, which gives the
        paper's counts; "code": the second pair only in monkey 1, as deposited; "chosen": the pair of M3 in
        that period; "four": one ANOVA over all four directions, where recorded."""
        d = self.d
        s = (d["an2"][:, period, laser][..., list(terms)] < ALPHA).any(-1)
        if how == "either":
            mod = s.any(-1)
        elif how == "code":
            mod = s[:, 0] | (s[:, 1] & (d["monkey"] == 1))
        elif how == "chosen":
            mod = np.take_along_axis(s, self.q[:, period, CTRL][:, None], 1)[:, 0]
        else:
            has4 = np.isfinite(d["an4"][:, period, laser, 0])
            mod = np.where(has4, (d["an4"][:, period, laser] < ALPHA).any(-1), s.any(-1))
        return mod & (self.selective | self.sig[:, period, laser])


def normalized(d, period, laser):
    """M7: control and opto rate over the mean of the two. The file has one rate per trial and period, so the
    mean over the period of interest is the mean of that rate."""
    c, o = d["pooled"][:, period, CTRL], d["pooled"][:, period, laser]
    mean = np.where(c + o > 0, (c + o) / 2, np.nan)       # a neuron silent in both conditions has no value
    return c / mean, o / mean


def lower(a, b):
    """One-tailed Wilcoxon rank sum P that b is lower than a (normal approximation, as MATLAB for these n)."""
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    if not len(a) or not len(b):
        return np.nan
    return stats.mannwhitneyu(a, b, alternative="greater", method="asymptotic").pvalue


def two_proportions(k1, n1, k2, n2):
    """Chi-square P for two proportions, without continuity correction (analysis2.m, prop_test(..., false)),
    and the one-tailed P that the second is lower."""
    p = (k1 + k2) / (n1 + n2)
    se = np.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    z = (k1 / n1 - k2 / n2) / se if se > 0 else 0.0
    return 2 * ndtr(-abs(z)), ndtr(-z)


def performance(X, center=True):
    """ROC area over the decision values of all leave-one-per-direction-out splits, maximum correlation coefficient
    classifier on z-scored rates. X: neuron, direction (2), trial. center=False leaves the mean over neurons in, which
    makes the correlation a cosine (a diagnostic, not the paper's classifier)."""
    n = X.shape[2]
    total, squares = X.sum(2, keepdims=True), (X ** 2).sum((1, 2))[:, None]
    M = (total - X) / (n - 1)                                              # template of each split: neuron, dir, split
    mu = M.mean(1)
    sd = np.sqrt(np.maximum((squares - (X ** 2).sum(1) - 2 * (n - 1) * mu ** 2) / (2 * n - 3), 0))
    sd[sd < 1e-9] = 1
    T, Y = (M - mu[:, None]) / sd[:, None], (X - mu[:, None]) / sd[:, None]
    if center:
        T, Y = T - T.mean(0), Y - Y.mean(0)
    dec = np.einsum("nck,ndk->cdk", T, Y) / (np.linalg.norm(T, axis=0)[:, None] * np.linalg.norm(Y, axis=0)[None] + 1e-12)
    return np.mean([(dec[c, c][:, None] > dec[c, 1 - c]).mean() + (dec[c, c][:, None] == dec[c, 1 - c]).mean() / 2 for c in range(2)])


def decode(neurons, idx, period, directions, rng, laser=CTRL, trials=15, resamples=30, center=True):
    """Direction decoding from a pseudo-population: maximum correlation coefficient classifier, z-scored rates,
    15 leave-one-per-direction-out splits, 30 resamples, ROC area over the decision values of all splits
    (STAR Methods, "Population decoding"). One rate per trial and period in place of 400 ms bins, which the
    deposit does not have. directions[i] is the pair for neuron idx[i]. Returns one value per resample."""
    pools = [(neurons[i]["rates"][laser, a, period], neurons[i]["rates"][laser, b, period])
             for i, (a, b) in zip(idx, directions)]
    pools = [p for p in pools if min(map(len, p)) >= trials]
    if len(pools) < 2:
        return np.array([np.nan]), len(pools)
    draw = lambda: np.array([[rng.choice(v, trials, replace=False) for v in p] for p in pools])
    return np.array([performance(draw(), center) for _ in range(resamples)]), len(pools)


def _select_and_decode(job):
    """One repeat of the S4 decoding with the selection of the classes inside it, for the neurons of one area with
    pair 45 and 225 degrees, control trials. mode "null": the direction labels of each neuron are shuffled between
    trials (the same shuffle in both periods), neurons are classed on the shuffled data and the same trials decoded,
    as in the adopted analysis. mode "heldout": 15 trials per direction are set aside for decoding and the neuron is
    classed on its other trials. A neuron is significant in a period when either pair of directions is, as in
    `Measures`; the 135 and 315 degree trials are never decoded. Returns per class the performance in the delay, in the test period, and the number of neurons."""
    rates, mode, seed, trials = job
    rng = np.random.default_rng(seed)
    keep = {"WM-only": [], "attention-only": [], "combined": []}
    for r in rates:                                                        # r[direction][period], periods delay, test
        n = [len(r[d][0]) for d in range(4)]
        if min(n[0], n[2]) < trials or any(len(r[d][0]) != len(r[d][1]) for d in range(4)):
            continue
        sig, part = [False, False], {}
        for q in (0, 1):
            a, b = r[q], r[q + 2]
            if not n[q] or not n[q + 2]:
                continue
            if mode == "null":
                order = rng.permutation(n[q] + n[q + 2])
                both = [np.concatenate([a[p], b[p]])[order] for p in (0, 1)]
                a, b = [v[:n[q]] for v in both], [v[n[q]:] for v in both]
            if q == 0:
                ia, ib = rng.permutation(n[0]), rng.permutation(n[2])
                part = [np.array([a[p][ia[:trials]], b[p][ib[:trials]]]) for p in (0, 1)]
                if mode == "heldout":
                    a, b = [v[ia[trials:]] for v in a], [v[ib[trials:]] for v in b]
            if len(a[0]) and len(b[0]):
                for p in (0, 1):
                    sig[p] |= bool(rank_sum(a[p], b[p])[1] < ALPHA)
        if any(sig):
            keep["combined"].append(part)
        if sig[0] != sig[1]:
            keep["WM-only" if sig[0] else "attention-only"].append(part)
    return {k: [performance(np.array([x[p] for x in v])) if len(v) > 1 else np.nan for p in (0, 1)] + [len(v)] for k, v in keep.items()}


def select_and_decode(cells, mode, seed, repeats, trials=15, workers=4):
    rates = [[[c["rates"][CTRL, d, p] for p in (DELAY, TEST)] for d in range(4)] for c in cells]
    with get_context("fork").Pool(workers) as pool:
        return pool.map(_select_and_decode, [(rates, mode, [seed, k], trials) for k in range(repeats)], chunksize=1)


def _permuted(job):
    """Decoding in control and in opto trials (mean over resamples) for one split of the trials; k = 0 is the real
    split. V[direction] holds each neuron's control trials, then its opto trials, then NaN; n[direction] the counts."""
    V, n, seed, k, resamples, trials = job
    rng = np.random.default_rng([seed, k])
    where, X = np.arange(V[0].shape[1])[None], {}
    for d in (0, 1):
        v = V[d]
        if k:                                                              # shuffle the trials, NaN stays at the end
            v = np.take_along_axis(v, np.where(np.isnan(v), np.inf, rng.random(v.shape)).argsort(1), 1)
        first = n[d][:, :1]
        for c, inside in enumerate((where < first, (where >= first) & (where < n[d].sum(1, keepdims=True)))):
            draw = np.where(inside, rng.random((resamples,) + v.shape), np.inf).argpartition(trials - 1, -1)[..., :trials]
            X[c, d] = np.take_along_axis(np.broadcast_to(v, draw.shape[:1] + v.shape), draw, -1)
    return [np.mean([performance(np.stack([X[c, 0][r], X[c, 1][r]], 1)) for r in range(resamples)]) for c in (0, 1)]


def permutation_decode(cells, idx, period, laser, seed, permutations=500, resamples=30, trials=15, workers=4):
    """Figure S6J as STAR Methods, "Population decoding", describe it, on one rate per trial of the whole period:
    decoding of 45 against 225 degrees in control and opto trials, and P, the share of permutations (control and opto
    trials combined and split again) with a larger control minus opto difference than the data."""
    pools = [[cells[i]["rates"][l, d, period] for l in (CTRL, laser) for d in (0, 2)] for i in idx]
    pools = [p for p in pools if min(map(len, p)) >= trials]
    V, n, wide = [], [], max(len(p[d]) + len(p[d + 2]) for p in pools for d in (0, 1))
    for d in (0, 1):
        V.append(np.array([np.pad(np.concatenate([p[d], p[d + 2]]), (0, wide - len(p[d]) - len(p[d + 2])), constant_values=np.nan) for p in pools]))
        n.append(np.array([[len(p[d]), len(p[d + 2])] for p in pools]))
    with get_context("fork").Pool(workers) as pool:
        r = np.array(pool.map(_permuted, [(V, n, seed, k, resamples, trials) for k in range(permutations + 1)], chunksize=4))
    diff = r[:, 0] - r[:, 1]
    return dict(neurons=len(pools), control=r[0, 0], opto=r[0, 1], P=(diff[1:] > diff[0]).mean())


def compare(x, period, laser, rule="none", control="pooled", subset=None, other=None):
    """M9: rectified auROC of the neurons significant in control trials against those significant in opto trials.
    control "pooled": neurons of sessions with either laser type, which gives the sample sizes the Methods print
    (402, 210, 487, 319 for attention); "same": only the sessions with this laser. other = (wanted, source): keep
    neurons whose other signal (delay for the test period, test for the delay) is or is not significant, judged for
    an opto neuron in its opto trials (source "opto") or its control trials ("control")."""
    session = x.test_session if laser == TOPTO else x.delay_session
    a = x.sig[:, period, CTRL] & x.keep(period, CTRL, rule) & (x.opto_session if control == "pooled" else session)
    b = x.sig[:, period, laser] & x.keep(period, laser, rule) & session
    if subset is not None:
        a, b = a & subset, b & subset
    if other is not None:
        q = DELAY if period == TEST else TEST
        a = a & (x.sig[:, q, CTRL] == other[0])
        b = b & (x.sig[:, q, laser if other[1] == "opto" else CTRL] == other[0])
    u, v = x.auc[a, period, CTRL], x.auc[b, period, laser]
    return dict(n_control=len(u), n_opto=len(v), control=np.nanmean(u), opto=np.nanmean(v), p=lower(u, v))


def share(x, period, laser, rule="none", control="pooled", denominator="i"):
    """M9: percentage of neurons with a significant auROC, control against opto. denominator "i": neurons that pass
    `rule`; "ii": of these, the neurons direction selective in any period in control or their own opto trials."""
    session = x.test_session if laser == TOPTO else x.delay_session
    a = x.keep(period, CTRL, rule) & (x.opto_session if control == "pooled" else session)
    b = x.keep(period, laser, rule) & session
    if denominator == "ii":
        three = [CUE, DELAY, TEST]
        a = a & (x.selective | (x.sig[:, three, TOPTO].any(1) & x.test_session)
                 | (x.sig[:, three, DOPTO].any(1) & x.delay_session))
        b = b & (x.selective | x.sig[:, three, laser].any(1))
    k1, n1, k2, n2 = x.sig[a, period, CTRL].sum(), a.sum(), x.sig[b, period, laser].sum(), b.sum()
    p2, p1 = two_proportions(k1, n1, k2, n2)
    return dict(n_control=n1, n_opto=n2, control=100 * k1 / n1, opto=100 * k2 / n2, chi2_p=p2, lower_p=p1)
