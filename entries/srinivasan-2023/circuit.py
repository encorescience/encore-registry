"""The fly circuit model of Srinivasan et al. (2023), Figure 3, ported from the authors' R code to numpy.

Projection neurons (PNs) drive Kenyon cells (KCs); one inhibitory neuron (APL) sums the KCs and subtracts
from each of them: K = P s, APL = sum(K s_KA), K_out = max(K - APL g s_AK, 0) (Methods, Eqs 5 to 11).
Sources: code/circuits0.R (one synapse from APL to a KC, "single") and code/circuits.R (several independent
synapses, "multi") of figshare doi:10.6084/m9.figshare.23994708.

- PN rates: exponential, 50 PN types; the scale cancels, as the model is linear (createFlyCircuit).
- PN to KC: binomial number of claws out of 8, with p = 0.85 (Methods, Fig 3) or 0.715 (the code); the PN
  type of a claw from a geometric distribution with p = 0.07 (genFlyPNMBconn; the Methods print
  "hypergeometric ... n = 50 and a = 0.07"); strengths Gamma(4, 4). Claws on one type add up.
- Single: weights from KCs to APL are equal and set so that the top `gain` percent of the KCs stay active,
  averaged over the odors (init.FlyMBg of circuits0.R).
- Multi: the number of synapses per KC is Poisson; from APL to a KC it is correlated at 0.7 with the number
  from that KC to APL (genCorrVecsSpec); strengths uniform between 0.4 and 0.45; the gain is set on 400
  shuffled responses so that `gain` percent stay active (updateFbConnGain, calcAPLGain).
- Noise multiplies a quantity by 1 + N(0, sigma), drawn anew in each trial. A synapse has one draw per
  trial for all odors, and PNs, KCs and APL one per odor, as in the code. Noise in the APL to KC synapses is
  one draw per KC (single) or per synapse (multi, drawn as the sum's normal distribution, which is exact).
- A circuit is drawn once, and all parameter sets are run on it, as in exploreNoiseParams.

Where the choices of the model runs come from:
- Number of KCs: 150 (S1 Text, Parameter Exploration: "the number of KCs was 150"). The code of Fig 3C and Fig G uses
  100: createFlyCircuit(glomno = 50,kcno = 100,noodors = 6,aplCut = 10), and aplCut = 6 for Fig G, panel B
  (stochastic_code_simulation_figures.R:33 and 80). That is run as a variant.
- APL gain of Fig 3C: S1 Text says only that "the top 6-11% of cells were active", so 10 is the code's (line 33).
- Synapses: S1 Text uses "a synapse number of 15 or 20", and three kinds of strengths, uniform (0.4, 0.45), Gamma(1.16,
  0.12) and constant 0.4 (S1 Text, Parameters used in figures, item 9). The code's runs have 20 uniform ones:
  kcapl_conn_par=list(7,c(20,2,0.4,0.45)).
- Fig K: population().

A KC responds in a trial when its output is above 0; reliable is more than half of the 6 trials.
Trial results are percentages of the KCs.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor

import numpy as np

ODORS, TRIALS, PNS = 6, 6, 50
TARGET = np.array([0.72, 5.26, 7.23, 6.1, 29.0])       # ratio per trial, reliable and unreliable per trial and per odor
SEM = np.array([0.07, 0.70, 0.84, 1.90, 3.16])         # Figure 1C and 1D; 0.07 for the ratio is the code's
COMPONENTS = ("pn", "pn_kc", "apl_kc", "apl", "kc", "kc_apl")


class Circuit:
    def __init__(self, rng, kcs=150, model="single", claws=0.85, synapses=20, bottom=0.0, strengths="uniform"):
        self.n, self.model, self.rng, self.bottom = kcs, model, rng, bottom
        self.pn = rng.exponential(1.0, (ODORS, PNS)).astype("f4")
        cum = 1 - (1 - 0.07) ** (np.arange(1, PNS + 1) + 1)          # P(X <= i), cut at the 50th type
        cum /= cum[-1]
        self.index, self.weight = np.zeros((kcs, 8), int), np.zeros((kcs, 8), "f4")
        for i in range(kcs):
            kinds = np.searchsorted(cum, rng.random(max(rng.binomial(8, claws), 1)), side="right")
            for j, k in enumerate(np.unique(kinds)):
                self.index[i, j] = k
                self.weight[i, j] = rng.gamma(4, 4, (kinds == k).sum()).sum()
        self.kc = self._limit((self.pn[:, self.index] * self.weight).sum(-1))
        if model == "multi":
            count = rng.poisson(synapses, kcs)
            draw = {"uniform": lambda c: rng.uniform(0.4, 0.45, c), "gamma": lambda c: rng.gamma(1.16, 0.12, c), "constant": lambda c: np.full(c, 0.4)}[strengths]
            self.to_apl = np.array([draw(c).sum() for c in count], "f4")
            back = self._correlated(count, synapses)
            each = [draw(c) for c in back]
            self.from_apl = np.array([s.sum() for s in each], "f4")
            self.from_apl_sd = np.array([np.sqrt((s ** 2).sum()) for s in each], "f4")
        else:
            self.to_apl = self.from_apl = self.from_apl_sd = np.ones(kcs, "f4")
        self._gains = {}

    def _limit(self, kc):
        """Threshold on the KCs: the bottom percent of the noise-free responses (Eq 6; used for Fig K only)."""
        if not self.bottom:
            return kc
        if not hasattr(self, "threshold"):
            self.threshold = np.percentile(kc, self.bottom)
        return np.maximum(kc - self.threshold, 0)

    def _correlated(self, count, mean, rho=0.7):
        x = (count - count.mean()) / count.std()
        while True:
            y = rho * x + np.sqrt(1 - rho ** 2) * self.rng.standard_normal(self.n)
            if abs(np.corrcoef(x, y)[0, 1] - rho) <= 0.05:
                break
        y = np.floor(count.mean() + count.std() * y)
        y = y - min(y.min(), 0)
        return np.floor(y / y.mean() * mean).astype(int)

    def gain(self, percent) -> float:
        """Strength of the feedback that leaves `percent` of the KCs active without noise."""
        if percent not in self._gains:
            self._gains[percent] = self._single(percent) if self.model == "single" else self._multi(percent)
        return self._gains[percent]

    def _single(self, percent):
        k = int(self.n * percent / 100 + 1)
        return float(np.mean([np.sort(v)[::-1][k - 1] / v.sum() for v in self.kc]))

    def _multi(self, percent, shuffles=400):
        pool, target, lows, highs, closest = self.kc.ravel(), int(np.ceil(self.n * percent / 100)), [], [], []
        ok = self.from_apl > 0
        for _ in range(shuffles):
            v = self.rng.choice(pool, self.n, replace=False)
            q = np.zeros(self.n)
            q[ok] = v[ok] / self.from_apl[ok] / (v @ self.to_apl)
            grid = q.min() + (q.max() - q.min()) * 0.05 * np.arange(21)
            active = (q[None] > grid[:, None]).sum(1)
            hit = grid[active == target]
            if len(hit):
                lows.append(hit.min()); highs.append(hit.max())
            closest.append(grid[np.argmin(abs(active - target))])
        if not lows:
            return float(np.mean(closest))
        lows, highs = np.array(lows), np.array(highs)
        points = np.unique(np.r_[lows, highs])
        if len(points) < 2:
            return float(points[0])
        mids = (points[1:] + points[:-1]) / 2
        cover = ((lows[None] < mids[:, None]) & (highs[None] > mids[:, None])).sum(1)
        return float(mids[cover == cover.max()].mean())

    def simulate(self, gains, sigma, rng, output=False):
        """Active KCs, sets x trials x odors x KCs; with output=True, their rates after inhibition.
        gains: one per set. sigma: sets x components (COMPONENTS)."""
        m = len(gains)
        s = np.repeat(np.asarray(sigma, "f4"), TRIALS, 0)
        g = np.repeat(np.array([self.gain(v) for v in gains], "f4"), TRIALS)
        n = lambda *shape: rng.standard_normal((len(s), *shape), dtype="f4")
        pn = self.pn * (1 + s[:, 0, None, None] * n(ODORS, PNS))
        w = self.weight * (1 + s[:, 1, None, None] * n(self.n, 8))
        kc = np.einsum("tokc,tkc->tok", pn[:, :, self.index], w)
        if self.bottom:
            kc = np.maximum(kc - self.threshold, 0)
        if s[:, 4].any():
            kc *= 1 + s[:, 4, None, None] * n(ODORS, self.n)
        to_apl = self.to_apl * (1 + s[:, 5, None] * n(self.n)) if s[:, 5].any() else np.broadcast_to(self.to_apl, (len(s), self.n))
        apl = np.einsum("tok,tk->to", kc, to_apl)
        if s[:, 3].any():
            apl *= 1 + s[:, 3, None] * n(ODORS)
        back = self.from_apl + self.from_apl_sd * s[:, 2, None] * n(self.n)
        net = kc - (apl * g[:, None])[:, :, None] * back[:, None]
        return (np.maximum(net, 0) if output else net > 0).reshape(m, TRIALS, ODORS, self.n)


def features(active) -> np.ndarray:
    """The five features of Figure 1C and 1D for each set (TARGET). A ratio without unreliable cells is 0, as
    in the code (processNoiseSeqResults)."""
    rel = active.sum(1)
    reliable = rel > TRIALS / 2
    unreliable = (rel > 0) & ~reliable
    per_trial = [100 * (rel * k).mean((1, 2)) / TRIALS for k in (reliable, unreliable)]
    per_odor = [100 * k.mean((1, 2)) for k in (reliable, unreliable)]
    ratio = np.divide(per_trial[0], per_trial[1], out=np.zeros(len(rel)), where=per_trial[1] > 0)
    return np.stack([ratio, *per_trial, *per_odor], 1)


def explore(circuit, sets, seed, runs=8, workers=4, chunk=48):
    """Mean and SEM over runs of the five features of every parameter set. sets: rows of (gain, *COMPONENTS)."""
    sets = np.asarray(sets, float)
    for g in np.unique(sets[:, 0]):
        circuit.gain(g)                                            # in order, before the threads start
    parts = [np.arange(i, min(i + chunk, len(sets))) for i in range(0, len(sets), chunk)]
    streams = np.random.SeedSequence(seed).spawn(len(parts))

    def one(job):
        part, stream = job
        rng = np.random.Generator(np.random.SFC64(stream))
        rows = np.repeat(sets[part], runs, 0)
        f = features(circuit.simulate(rows[:, 0], rows[:, 1:], rng)).reshape(len(part), runs, 5)
        return f.mean(1), f.std(1, ddof=1) / np.sqrt(runs)

    with ThreadPoolExecutor(workers) as pool:
        out = list(pool.map(one, zip(parts, streams)))
    return np.concatenate([o[0] for o in out]), np.concatenate([o[1] for o in out])


def grid(gains, **levels) -> np.ndarray:
    """All combinations of APL gains and noise levels; a component that is not named has no noise."""
    axes = [np.atleast_1d(gains)] + [np.atleast_1d(levels.get(c, 0.0)) for c in COMPONENTS]
    return np.stack([a.ravel() for a in np.meshgrid(*axes, indexing="ij")], 1)


def successful(mean, sem, rule="S1 Text", odor_scale=1.0):
    """Sets that meet the five targets. "S1 Text": the mean of the runs lies in the target's mean +/- SEM.
    "code": the intervals of mean +/- SEM overlap (cirGetParamsTarget, intervalOverlap). odor_scale turns the
    percentages per odor into numbers of cells (kcs / 100), which is what the code compares with the target."""
    scale = np.array([1, 1, 1, odor_scale, odor_scale])
    margin = SEM + (sem * scale if rule == "code" else 0)
    return (np.abs(mean * scale - TARGET) <= margin).all(1)


def distance(mean, odor_scale=1.0):
    """Sum of the absolute errors, each over its target (S1 Text, Modeling and Theory)."""
    return (np.abs(mean * np.array([1, 1, 1, odor_scale, odor_scale]) - TARGET) / TARGET).sum(1)


def lowest_level(circuit, component, levels, gain, seed, runs=10, target=0.72, **others):
    """Lowest noise level of one component at which the mean ratio of reliable to unreliable cells per trial
    has come down to the target, and the ratios at all levels. Without noise there are no unreliable cells."""
    ratio = explore(circuit, grid(gain, **{component: levels}, **others), seed, runs)[0][:, 0]
    # one component varies, the others are single values, so the sets keep the order of the levels
    hit = np.flatnonzero((ratio > 0) & (ratio <= target))
    return (levels[hit[0]] if len(hit) else np.nan), ratio


def population(kcs, seed, gain=9, synapses=10, bottom=10.0):
    """The five properties of Fig K for one circuit: ratio per trial, reliable and unreliable percent per odor,
    and extended over normal training for dissimilar (r < 0.15) and similar (r > 0.3) odor pairs, as the ratio of
    the summed D (gain, the claim), of the D of unreliable cells only, and of the slopes of D on reliability
    (cirEvalSimResp takes column 3 of campComputeUD, which is the slope). D is the code's closed form (stoch.discrimination, "b").

    S1 Text gives the gain and the noise levels. The rest is that of the code for Fig K (stochastic_code_simulation_figures.R:157 to 159,
    stoch_code_figS11): 10 synapses, kcapl_conn_par=list(7,c(10,2,0.4,0.45)); a KC threshold at the bottom 10%,
    thresh = list(1,c(2,10)); similar above 0.3 and dissimilar below 0.15, cirEvalSimResp(test4,meas.sim = c(0.15,0.3)).
    The 15 and 20 synapses that S1 Text names for its other figures are run beside it."""
    import stoch
    rng = np.random.default_rng(seed)
    c = Circuit(rng, kcs, "multi", synapses=synapses, bottom=bottom)
    level = dict(apl=0.35, pn=0.1, pn_kc=0.1, apl_kc=0.1)
    out = c.simulate([gain], [[level.get(k, 0.0) for k in COMPONENTS]], rng, output=True)[0]     # trials, odors, KCs
    f = features((out > 0)[None])[0]
    size = out.reshape(-1, kcs).T
    r = stoch.Responses(size > 0, size, np.tile(np.arange(ODORS), TRIALS), range(ODORS))
    similarity = stoch.corr_trials(r)
    row = dict(kcs=kcs, ratio=f[0], reliable=f[3], unreliable=f[4])
    for name, pairs in (("dissimilar", stoch.pairs_where(similarity, lambda v: v < 0.15)),
                        ("similar", stoch.pairs_where(similarity, lambda v: v > 0.3))):
        row["pairs_" + name] = len(pairs)
        if not pairs:
            row["gain_" + name] = row["slope_" + name] = row["unreliable_gain_" + name] = np.nan
            continue
        d = stoch.discrimination(r, pairs, "b")
        row["gain_" + name] = d["extended"]["total"].mean() / d["normal"]["total"].mean()
        row["unreliable_gain_" + name] = d["extended"]["unreliable"].mean() / d["normal"]["unreliable"].mean()
        slope = {k: 0.0 for k in d}
        for a, b in pairs:
            on = r.rel[:, a] > 0
            for k, s in (("normal", r.p), ("extended", r.p / (r.p + stoch.EC50))):
                slope[k] += np.polyfit(r.rel[on, a], (r.p[:, a] * (s[:, a] - s[:, b]))[on], 1)[0]
        row["slope_" + name] = slope["extended"] / slope["normal"]
    return row
