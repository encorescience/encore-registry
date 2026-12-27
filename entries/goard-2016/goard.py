"""Loading and measures for DRYAD:km140 (Goard, Pho, Woodson & Sur 2016, doi:10.7554/eLife.13764).

Where each parameter comes from is said beside it: "criterion" is the claim's criterion in
claims/goard-2016.yaml (which cites the paper), "Methods" and "legend" are the paper's own,
"assumption" is a choice the paper leaves open, "standard" a choice that cannot change a result.
"""
from __future__ import annotations

import io
import multiprocessing
import os
import re
import zipfile
import zlib
from pathlib import Path

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")  # many small matrix products, run in parallel processes

import numpy as np
import scipy.io
from scipy import stats

ZIP = str(Path("/tmp") / "dryad" / "km140" / "464" / "Goard_DFF_data.zip")  # staged from Dryad, version 464
REGIONS = ("V1", "PPC", "fMC")
DELAYS = (0, 3, 6)
DT = 0.2  # s per sample: "stack rate of 5 Hz" (Methods, 2-Photon imaging)
ONSET = 4  # index of the sample at stimulus onset. Not in the files: an assumption read from the data
#            (cell `finding-trial-timing`): V1 is raised at sample 5 in every session and its rise
#            extrapolates to 4.4 samples, so a stimulus at sample 5 would follow its own response
N_BASE = 5  # samples of baseline, 0 to 4: "the 1 s before stimulus onset" (Methods) at 5 Hz. The last
#             of them is the sample at onset, which is not raised yet in any region
STIM = 2.0  # s, Results, paragraph 1
RESP = 1.5  # s, Results, paragraph 1
NSAMP = {0: 38, 3: 53, 6: 68}


def set_onset(sample):
    """Move stimulus onset to another sample, to run every measure under the other reading."""
    global ONSET, LAST
    ONSET, LAST = sample, sample + 50


def times(delay):
    """Time from stimulus onset of each sample of a trial, in s."""
    return (np.arange(NSAMP[delay]) - ONSET) * DT


def epoch(delay, name):
    """Boolean mask of the samples of an epoch (Results, paragraph 1)."""
    if name == "baseline":
        return np.arange(NSAMP[delay]) < N_BASE
    t = times(delay) + 1e-9
    lo, hi = {
        "stim": (0.0, STIM),
        "delay": (STIM, STIM + delay),
        "resp": (STIM + delay, STIM + delay + RESP),
        "task": (0.0, STIM + delay + RESP),
        "post": (0.0, 1e9),
    }[name]
    return (t >= lo) & (t < hi)


SEEDS = (0, 1000, 2000, 3000, 4000)  # docs/protocol.md: the claim's seed and four more


def rng_for(claim, offset=0, second=0):
    """The claim's generator (docs/protocol.md, "Take every random seed from the claim")."""
    return np.random.default_rng(zlib.crc32(f"goard-2016/{claim}".encode()) + offset + second)


def parallel(fn, tasks, n=4):
    """Run fn(*task) for every task in forked processes, in order."""
    with multiprocessing.get_context("fork").Pool(n) as pool:
        return pool.starmap(fn, tasks, chunksize=1)


# ---------------------------------------------------------------- loading


def load_sessions(path=ZIP):
    """Every session, read from the zip in memory. dF/F is in percent, neurons x samples x trials."""
    out = []
    with zipfile.ZipFile(path) as z:
        for region in REGIONS:
            names = [n for n in z.namelist() if f"/DFF_data_{region}_session" in n]
            names.sort(key=lambda n: int(re.search(r"session(\d+)", n)[1]))
            for n in names:
                m = scipy.io.loadmat(io.BytesIO(z.read(n)))
                m = {k.lower(): v for k, v in m.items()}  # the README capitalises two names
                s = dict(region=region, number=int(re.search(r"session(\d+)", n)[1]))
                s["name"] = f"{region}-{s['number']}"
                s["dff"] = {d: m[f"dff_{d}s_delay"].astype("f4") for d in DELAYS}
                s["stim"] = {d: m[f"stim_id_{d}s_delay"].ravel().astype(int) for d in DELAYS}
                s["correct"] = {d: m[f"correct_{d}s_delay"].ravel().astype(int) for d in DELAYS}
                s["n"] = s["dff"][0].shape[0]
                s["enh_list"] = m["enhanced_neurons"].ravel().astype(int) - 1  # MATLAB indices
                s["sup_list"] = m["suppressed_neurons"].ravel().astype(int) - 1
                out.append(s)
    return out


TYPES = {"hit": (1, 1), "miss": (1, 0), "cr": (0, 1), "fa": (0, 0)}  # (stimulus, correct), README


def trials(s, delay, kind):
    """Mask of the trials of one type."""
    stim, correct = TYPES[kind]
    return (s["stim"][delay] == stim) & (s["correct"][delay] == correct)


# ---------------------------------------------------------------- behaviour


def rates(s, delays=DELAYS):
    """Hit rate, false alarm rate and the two denominators."""
    n = {k: sum(int(trials(s, d, k).sum()) for d in delays) for k in TYPES}
    go, nogo = n["hit"] + n["miss"], n["cr"] + n["fa"]
    return n["hit"] / go, n["fa"] / nogo, go, nogo


def dprime(hr, fa, go, nogo, half_trial):
    """d-prime. Rates of 0 or 1 give nan, or are moved half a trial (criterion, readings a, b)."""
    if half_trial:
        hr = np.clip(hr, 0.5 / go, 1 - 0.5 / go)
        fa = np.clip(fa, 0.5 / nogo, 1 - 0.5 / nogo)
    elif hr in (0, 1) or fa in (0, 1):
        return np.nan
    return stats.norm.ppf(hr) - stats.norm.ppf(fa)


# ---------------------------------------------------------------- selection


_WCRIT = {}


def _signrank_crit(n, alpha=0.05):
    """Largest W with two-sided p < alpha under the exact null (normal above 50 trials)."""
    if n not in _WCRIT:
        if n <= 50:
            c = np.zeros(n * (n + 1) // 2 + 1)
            c[0] = 1
            for k in range(1, n + 1):
                c[k:] = c[k:] + c[:-k].copy()
            p = 2 * np.cumsum(c) / 2.0**n
            ok = np.flatnonzero(p < alpha)
            _WCRIT[n] = ok[-1] if ok.size else -1
        else:
            sd = np.sqrt(n * (n + 1) * (2 * n + 1) / 24)
            _WCRIT[n] = n * (n + 1) / 4 + stats.norm.ppf(alpha / 2) * sd
    return _WCRIT[n]


def signed_rank_sign(x, alpha=0.05):
    """Two-sided Wilcoxon signed-rank test over the last axis: +1, -1 or 0 (not significant).

    Ties are ranked in arbitrary order. The deposited dF/F has almost none (cell of
    fig1-responsive-neurons)."""
    n = x.shape[-1]
    if n < 6:  # no two-sided p can be below 0.05
        return np.zeros(x.shape[:-1], "i1")
    r = np.argsort(np.argsort(np.abs(x), -1), -1) + 1
    wpos = np.where(x > 0, r, 0).sum(-1)
    wneg = n * (n + 1) // 2 - wpos
    c = _signrank_crit(n, alpha)
    return np.where(wneg <= c, 1, np.where(wpos <= c, -1, 0)).astype("i1")


def significance(s, pairing):
    """Sign of significance per neuron and sample, for hit and CR trials of each delay.

    pairing "trial": each trial's sample against that trial's mean baseline; "mean": against the
    mean baseline over trials (criterion of fig1-responsive-neurons, reading 1).
    """
    out = {}
    for d in DELAYS:
        for kind in ("hit", "cr"):
            x = s["dff"][d][:, :, trials(s, d, kind)]
            if x.shape[-1] == 0:
                out[d, kind] = np.zeros(x.shape[:2], "i1")
                continue
            b = x[:, epoch(d, "baseline")].mean(1, keepdims=True)
            if pairing == "mean":
                b = b.mean(-1, keepdims=True)
            out[d, kind] = signed_rank_sign(x - b)
    return out


def ranksum(a, b):
    """Two-sided Wilcoxon rank-sum p, normal approximation corrected for ties (many latencies are 0)."""
    return stats.mannwhitneyu(a, b, alternative="two-sided", method="asymptotic").pvalue


def _count(mask, consecutive):
    if not consecutive:
        return mask.sum(1)
    run = np.zeros(mask.shape[0], int)
    best = run.copy()
    for j in range(mask.shape[1]):
        run = np.where(mask[:, j], run + 1, 0)
        best = np.maximum(best, run)
    return best


def select(sig, consecutive, window, need=10, delays_needed=2):
    """Enhanced and suppressed masks, and the significant samples in each direction (Methods)."""
    passed, total = {}, {}
    for sign in (1, -1):
        ok, tot = [], 0
        for kind in ("hit", "cr"):
            n = [_count(sig[d, kind][:, epoch(d, window)] == sign, consecutive) >= need for d in DELAYS]
            ok.append(np.sum(n, 0) >= delays_needed)
            tot = tot + sum((sig[d, kind][:, epoch(d, window)] == sign).sum(1) for d in DELAYS)
        passed[sign], total[sign] = ok[0] | ok[1], tot
    return passed[1], passed[-1], total[1], total[-1]


# ---------------------------------------------------------------- neurons


def neuron_table(sessions, flip=None):
    """Per region: trial-averaged traces of every listed neuron, with its group and session.

    The groups are the authors' lists deposited with the data ("only neurons with significant
    enhanced/suppressed responses were included in anlayses in paper", README). A neuron on both
    lists is put in one: enhanced when its response to its preferred trial type, integrated from
    stimulus onset to the end of the trial, is positive. This is an assumption (the paper does not
    say how such neurons were assigned); it concerns 62 of 2957 neurons.

    With `flip`, a generator, the sign of every trial's baseline-subtracted trace is drawn at random
    before averaging, which removes the response and keeps the noise and its correlation in time.
    """
    tab = {}
    for region in REGIONS:
        parts = []
        for i, s in enumerate(sessions):
            if s["region"] != region:
                continue
            idx = np.union1d(s["enh_list"], s["sup_list"])
            p = dict(session=np.full(idx.size, i), cell=idx)
            p["on_enh"], p["on_sup"] = np.isin(idx, s["enh_list"]), np.isin(idx, s["sup_list"])
            for d in DELAYS:
                for kind in TYPES:
                    x = s["dff"][d][idx][:, :, trials(s, d, kind)].astype(float)
                    k = x.shape[-1]
                    if flip is not None and k:
                        x = x - x[:, epoch(d, "baseline")].mean(1, keepdims=True)
                        x = x * flip.choice([-1.0, 1.0], k)[None, None]
                    p["n", d, kind] = np.full(idx.size, k)
                    p["raw", d, kind] = x.mean(-1) if k else np.full(x.shape[:2], np.nan)
                    b = x[:, epoch(d, "baseline")]
                    # single-trial baseline sums, for the baseline SD over single trials
                    p["b", d, kind] = np.stack([b.sum((1, 2)), (b**2).sum((1, 2))], 1)
            parts.append(p)
        t = {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
        for d in DELAYS:
            for kind in TYPES:
                raw = t["raw", d, kind]
                t[d, kind] = raw - raw[:, epoch(d, "baseline")].mean(1, keepdims=True)
        full = {k: np.mean([t[d, k][:, epoch(d, "post")].sum(1) for d in DELAYS], 0) for k in ("hit", "cr")}
        pref = np.where(np.abs(full["hit"]) >= np.abs(full["cr"]), full["hit"], full["cr"])
        t["enh"] = np.where(t["on_enh"] & t["on_sup"], pref > 0, t["on_enh"])
        t["n"] = t["enh"].size
        tab[region] = t
    return tab


def response(t, delay, kind, how):
    """Response of each neuron in the direction of its group (suppression counts as positive).

    how "integral": baseline-subtracted dF/F integrated from stimulus onset to the end of the
    response epoch (%·s); "peak": its largest value there.
    """
    y = t[delay, kind][:, epoch(delay, "task")] * np.where(t["enh"], 1, -1)[:, None]
    return y.sum(1) * DT if how == "integral" else y.max(1)


def mean_response(t, kind, how, delays=DELAYS):
    return np.mean([response(t, d, kind, how) for d in delays], 0)


def prefers_hit(t, how="integral", delays=DELAYS):
    """Preferred trial type is hit and not CR (criterion of fig5b-go-preference)."""
    return mean_response(t, "hit", how, delays) > mean_response(t, "cr", how, delays)


def preferred_trace(t, delay, how="integral", raw=False):
    key = ("raw", delay) if raw else (delay,)
    return np.where(prefers_hit(t, how)[:, None], t[key + ("hit",)], t[key + ("cr",)])


def normalized(t, how="integral"):
    """Preferred traces per delay over the neuron's extreme across delays (Methods).

    Enhanced neurons are divided by the maximum, suppressed by the size of the minimum, so that
    their sign stays negative (criterion of fig3a-six-response-types).
    """
    tr = {d: preferred_trace(t, d, how) for d in DELAYS}
    top = np.max([tr[d].max(1) for d in DELAYS], 0)
    low = -np.min([tr[d].min(1) for d in DELAYS], 0)
    scale = np.where(t["enh"], top, low)
    return {d: tr[d] / scale[:, None] for d in DELAYS}


def selectivity(t, how, delays, opposite):
    """SI = (Rpref - Rnonpref) / (Rpref + Rnonpref); `opposite` "zero" or "drop" (criterion, 3)."""
    h, c = mean_response(t, "hit", how, delays), mean_response(t, "cr", how, delays)
    p, q = np.maximum(h, c), np.minimum(h, c)
    bad = p <= 0  # no response in the direction of the neuron's own group
    q = np.maximum(q, 0) if opposite == "zero" else np.where(q < 0, np.nan, q)
    with np.errstate(invalid="ignore", divide="ignore"):
        si = (p - q) / (p + q)
    si[bad] = np.nan
    return si


# ---------------------------------------------------------------- latency


def latency(t, delay, sd_from="mean trace", which="preferred", how="integral"):
    """Onset latency in ms (Methods, Analysis of task-driven responses, paragraph 3).

    The mean trace is interpolated to 1000 Hz; the latency is the first of 1000 consecutive
    samples from stimulus onset on beyond 1 SD from the mean baseline, above it for enhanced and
    below it for suppressed neurons. nan when there is none.
    """
    if which == "preferred":
        y = preferred_trace(t, delay, how)
        hit = prefers_hit(t, how)
        pick = lambda a, b: np.where(hit[:, None], a, b)
        bs = pick(t["b", delay, "hit"], t["b", delay, "cr"])
        n = np.where(hit, t["n", delay, "hit"], t["n", delay, "cr"])
    else:
        nh, nc = t["n", delay, "hit"], t["n", delay, "cr"]
        y = (t[delay, "hit"] * nh[:, None] + t[delay, "cr"] * nc[:, None]) / (nh + nc)[:, None]
        bs, n = t["b", delay, "hit"] + t["b", delay, "cr"], nh + nc
    if sd_from == "mean trace":
        sd = y[:, epoch(delay, "baseline")].std(1, ddof=1)
    else:
        m = n * epoch(delay, "baseline").sum()
        sd = np.sqrt((bs[:, 1] - bs[:, 0] ** 2 / m) / (m - 1))
    y = y * np.where(t["enh"], 1, -1)[:, None]
    ts = times(delay) * 1000
    fine = np.arange(0, ts[-1] + 1)
    out = np.full(len(y), np.nan)
    for i in range(len(y)):
        above = np.interp(fine, ts, y[i]) > sd[i]
        c = np.concatenate([[0], np.cumsum(above)])
        full = np.flatnonzero(c[1000:] - c[:-1000] == 1000)
        if full.size:
            out[i] = full[0]
    return out


def first_mode(x, how="kernel", bin_ms=100):
    """First mode of a latency distribution, ms (criterion of fig5d-latency-order, reading 1).

    "kernel": Gaussian kernel at MATLAB ksdensity's normal-reference bandwidth (the paper's
    analysis was in MATLAB); "half": half of it; "sd": the same rule with the SD in place of the
    robust spread; "histogram": centre of the first peak of a histogram.
    """
    x = x[np.isfinite(x)]
    if x.size < 3:
        return np.nan
    if how == "histogram":
        h, e = np.histogram(x, np.arange(0, x.max() + 2 * bin_ms, bin_ms))
        h = np.concatenate([[0], h, [0]])
        i = np.flatnonzero((h[1:-1] > h[:-2]) & (h[1:-1] >= h[2:]))[0]
        return (e[i] + e[i + 1]) / 2
    spread = np.std(x, ddof=1) if how == "sd" else np.median(np.abs(x - np.median(x))) / 0.6745
    if spread == 0:
        spread = np.std(x, ddof=1)
    bw = spread * (4 / (3 * x.size)) ** 0.2 * (0.5 if how == "half" else 1)
    g = np.arange(-500, x.max() + 500, 1.0)
    dens = np.zeros(g.size)
    for v in x:
        dens += np.exp(-0.5 * ((g - v) / bw) ** 2)
    i = np.flatnonzero((dens[1:-1] > dens[:-2]) & (dens[1:-1] >= dens[2:]))[0] + 1
    return g[i]


# ---------------------------------------------------------------- delay modulation


def delay_slopes(t, window, how="integral"):
    """Slope of integrated preferred dF/F against delay (Methods, paragraph 3).

    window "trial": stimulus onset to the end of the response epoch of each delay; "fixed":
    stimulus onset to 9.5 s for every delay, as far as the recorded trial reaches.
    """
    r = []
    for d in DELAYS:
        y = preferred_trace(t, d, how)
        tt = times(d) + 1e-9
        m = epoch(d, "task") if window == "trial" else (tt >= 0) & (tt < STIM + 6 + RESP)
        r.append(y[:, m].sum(1) * DT)
    x = np.array(DELAYS) - np.mean(DELAYS)
    return (np.stack(r, 1) * x).sum(1) / (x**2).sum()


def dmi(slopes, enhanced):
    pos, neg = (slopes > 0).sum(), (slopes < 0).sum()
    return (pos - neg if enhanced else neg - pos) / (pos + neg)


# ---------------------------------------------------------------- clustering


def cluster(norm, delays, k=6, n_pc=20):
    """Ward clusters on the first 20 principal components, then one Pearson reassignment (Methods).

    Returns the labels before and after reassignment and the share of variance explained."""
    from scipy.cluster.hierarchy import fcluster, linkage

    x = np.concatenate([norm[d] for d in delays], 1)
    xc = x - x.mean(0)
    u, sv, _ = np.linalg.svd(xc, full_matrices=False)
    var = (sv[:n_pc] ** 2).sum() / (sv**2).sum()
    lab = fcluster(linkage(u[:, :n_pc] * sv[:n_pc], "ward"), k, "maxclust") - 1
    means = np.stack([x[lab == j].mean(0) for j in range(k)])
    z = lambda a: (a - a.mean(1, keepdims=True)) / a.std(1, keepdims=True)
    new = np.argmax(z(x) @ z(means).T, 1)
    return lab, new, var


CLASS_NAMES = ("Stim only", "Stim+Resp", "Resp only", "Delay", "Supp. Delay early", "Supp. Delay late")


def name_clusters(norm, labels, k=6):
    """Name clusters from the 6 s average traces, writing down the paper's inspection (Figure 3B).

    A cluster is suppressed when its task average is negative. Of two suppressed clusters the one
    lower in the response than in the delay epoch is "late" (response-driven), the other "early".
    Of the enhanced ones, "Delay" has the largest mean in the last second of the delay; of the
    rest, "Stim only" has a larger mean in the stimulus than in the response epoch, and of those
    that respond at the spout, "Resp only" has the smaller stimulus mean. Returns {cluster: name},
    with None where the pattern does not fit.
    """
    y = np.stack([norm[6][labels == j].mean(0) for j in range(k)])
    m = {e: y[:, epoch(6, e)].mean(1) for e in ("stim", "delay", "resp", "task")}
    late = y[:, epoch(6, "delay") & (times(6) >= STIM + 6 - 1 - 1e-9)].mean(1)
    out = dict.fromkeys(range(k))
    sup = [j for j in range(k) if m["task"][j] < 0]
    enh = [j for j in range(k) if m["task"][j] >= 0]
    for j in sup:
        name = "Supp. Delay late" if m["resp"][j] < m["delay"][j] else "Supp. Delay early"
        if name not in out.values():
            out[j] = name
    if enh:
        j = max(enh, key=lambda j: late[j])
        out[j] = "Delay"
        rest = sorted((j for j in enh if out[j] is None), key=lambda j: m["stim"][j] - m["resp"][j])
        stim = [j for j in rest if m["stim"][j] > m["resp"][j]]
        other = sorted((j for j in rest if j not in stim), key=lambda j: m["stim"][j])
        if stim:
            out[stim[-1]] = "Stim only"
        if other:
            out[other[0]] = "Resp only"
        if len(other) > 1:
            out[other[1]] = "Stim+Resp"
    return out


# ---------------------------------------------------------------- population analyses (6 s delay)

LAST = ONSET + 50  # the sample at 10.0 s, the end of the axis of Figure 6D (claims file)
PAIRS = {  # (correct trials, error trials); Methods, Population encoding, paragraph 1
    "stimulus": (("cr", "miss"), ("hit", "fa")),
    "choice": (("hit", "miss"), ("cr", "fa")),
}


def population(sessions, table, region, enhanced=True, rule="experiment", signal="dff"):
    """6 s delay trials of the sessions that enter the population analyses.

    rule "experiment": at least three miss and three false alarm trials over the experiment, and
    one of each at 6 s; "6 s": at least three of each among the 6 s trials. The paper says "only
    experiments that had at least three error trials of each type".
    signal "dff": the deposited dF/F; "norm": baseline subtracted, over the neuron's extreme.
    """
    t = table[region]
    out = []
    norm_scale = None
    if signal == "norm":
        tr = {d: preferred_trace(t, d) for d in DELAYS}
        up = np.max([tr[d].max(1) for d in DELAYS], 0)
        dn = -np.min([tr[d].min(1) for d in DELAYS], 0)
        norm_scale = np.where(t["enh"], up, dn)
    for i in np.unique(t["session"]):
        s = sessions[i]
        n6 = {k: int(trials(s, 6, k).sum()) for k in TYPES}
        n = {k: sum(int(trials(s, d, k).sum()) for d in DELAYS) for k in ("miss", "fa")}
        ok = min(n6["miss"], n6["fa"]) >= 3 if rule == "6 s" else min(n.values()) >= 3 and min(n6.values()) >= 1
        sel = (t["session"] == i) & (t["enh"] == enhanced)
        if not ok or not sel.any():
            continue
        x = s["dff"][6][t["cell"][sel]][:, : LAST + 1].transpose(2, 0, 1)  # trials, neurons, samples
        if signal == "norm":
            x = (x - x[:, :, :N_BASE].mean(2, keepdims=True)) / norm_scale[sel][None, :, None]
        kind = np.full(x.shape[0], "    ", dtype="<U4")
        for k in TYPES:
            kind[trials(s, 6, k)] = k
        out.append(dict(name=s["name"], x=x.astype("f4"), kind=kind, counts=n6))
    return out


def _distances(correct, error):
    """Euclidean distance of each correct trial to the mean of the other correct trials, and of
    each error trial to the mean of all correct trials. Inputs trials x neurons x samples."""
    tot, k = correct.sum(0), len(correct)
    dc = np.sqrt(((correct - (tot - correct) / (k - 1)) ** 2).sum(1))
    de = np.sqrt(((error - tot / k) ** 2).sum(1))
    return dc, de


def _auroc(dc, de):
    gt = (de[:, None] > dc[None]).sum((0, 1)) + 0.5 * (de[:, None] == dc[None]).sum((0, 1))
    return gt / (len(dc) * len(de))


def _both(dist):
    """auROC of two trial pairs: averaged, and with their distances pooled (reading 2)."""
    mean = np.mean([_auroc(*d) for d in dist], 0)
    pooled = _auroc(np.concatenate([d[0] for d in dist]), np.concatenate([d[1] for d in dist]))
    return np.stack([mean, pooled])


def decode_pooled(pop, size, rng, shuffle, variables=("stimulus", "choice"), n_iter=1000):
    """auROC per draw: neurons pooled over sessions, trials drawn within each neuron's session.

    Returns {variable: draws x (averaged, pooled) x samples}. Trials per type: the fewest any
    session has. With shuffle, the labels of a pair's trials are shuffled within each session
    before the draw.
    """
    owner = np.concatenate([np.full(s["x"].shape[1], i) for i, s in enumerate(pop)])
    local = np.concatenate([np.arange(s["x"].shape[1]) for s in pop])
    size = min(size, owner.size)
    idx = [{k: np.flatnonzero(s["kind"] == k) for k in TYPES} for s in pop]
    k = {t: min(len(i[t]) for i in idx) for t in TYPES}
    out = {v: np.empty((n_iter, 2, LAST + 1), "f4") for v in variables}
    for it in range(n_iter):
        pick = rng.permutation(owner.size)[:size]
        groups = [(i, local[pick[owner[pick] == i]]) for i in np.unique(owner[pick])]
        if not shuffle:
            x = {}
            for t in TYPES:
                x[t] = np.concatenate(
                    [pop[i]["x"][rng.permutation(idx[i][t])[: k[t]]][:, c] for i, c in groups], 1
                )
        for v in variables:
            pairs = PAIRS[v]
            dist = []
            for a, b in pairs:
                if shuffle:
                    y = np.concatenate(
                        [
                            pop[i]["x"][
                                rng.permutation(np.concatenate([idx[i][a], idx[i][b]]))[: k[a] + k[b]]
                            ][:, c]
                            for i, c in groups
                        ],
                        1,
                    )
                    dist.append(_distances(y[: k[a]], y[k[a] :]))
                else:
                    dist.append(_distances(x[a], x[b]))
            out[v][it] = _both(dist)
    return out


def decode_within(pop, size, rng, shuffle, variables=("stimulus", "choice"), n_iter=1000):
    """As decode_pooled, with neurons drawn within a session, all its trials, and the auROC
    averaged over sessions (reading 1b). Sessions with fewer neurons than `size` use them all, so
    the population is then smaller than `size`; `at_least` leaves such sessions out."""
    out = {v: np.zeros((n_iter, 2, LAST + 1), "f4") for v in variables}
    for s in pop:
        idx = {k: np.flatnonzero(s["kind"] == k) for k in TYPES}
        n = s["x"].shape[1]
        fixed = n <= size and not shuffle  # nothing random: compute once
        for it in range(1 if fixed else n_iter):
            x = s["x"] if n <= size else s["x"][:, rng.permutation(n)[:size]]
            for v in variables:
                pairs = PAIRS[v]
                dist = []
                for a, b in pairs:
                    j = np.concatenate([idx[a], idx[b]])
                    if shuffle:
                        j = rng.permutation(j)
                    dist.append(_distances(x[j[: len(idx[a])]], x[j[len(idx[a]) :]]))
                r = _both(dist) / len(pop)
                if fixed:
                    out[v] += r
                else:
                    out[v][it] += r
    return out


def runs(mask, need=3):
    """Intervals (first, last time in s) of at least `need` consecutive samples from onset on."""
    t = times(6)[: LAST + 1]
    out, start = [], None
    for j in range(ONSET, LAST + 2):
        on = j <= LAST and mask[j]
        if on and start is None:
            start = j
        if not on and start is not None:
            if j - start >= need:
                out.append((round(float(t[start]), 1), round(float(t[j - 1]), 1)))
            start = None
    return out


# ---------------------------------------------------------------- targeted dimensionality reduction


class TDR:
    """Targeted dimensionality reduction after Mante et al. (2013), which the paper follows.

    Per neuron, dF/F is z-scored over the 6 s trials and samples; responses are regressed on
    stimulus and choice (each +1 or -1) at every sample; principal components are those of the
    trial-averaged hit and CR responses (Mante et al. use correct trials only, Extended Data
    Figure 4a); each axis is the regression vector at the sample where its norm is largest.
    The z-scoring and the sample of the axis are assumptions, and both can be changed: scale
    "centred" only subtracts each neuron's mean, and axis "mean" takes the regression vector
    averaged over the samples from stimulus onset on.
    """

    def __init__(self, pop, scale="z"):
        self.s = []
        for p in pop:
            x = p["x"]
            z = x - x.mean((0, 2), keepdims=True)
            if scale == "z":
                z = z / x.std((0, 2), keepdims=True)
            self.s.append((z.reshape(len(z), -1), z.shape[1], p["kind"]))
        self.nt = LAST + 1
        self.n = sum(a[1] for a in self.s)

    def stats(self, rng=None):
        """Regression vectors (stimulus, choice) and type averages, labels shuffled if rng given."""
        parts = []
        for z, n, kind in self.s:
            if rng is not None:
                kind = kind[rng.permutation(len(kind))]
            stim = np.where((kind == "hit") | (kind == "miss"), 1.0, -1.0)
            lick = np.where((kind == "hit") | (kind == "fa"), 1.0, -1.0)
            beta = np.linalg.pinv(np.stack([np.ones(len(z)), stim, lick], 1))[1:]
            avg = np.stack([(kind == k) / (kind == k).sum() for k in TYPES])
            w = np.concatenate([beta, avg]).astype("f4")
            parts.append((w @ z).reshape(6, n, self.nt))
        return np.concatenate(parts, 1)

    def distance(self, m, keep=None, axis="max"):
        """{(regression, components, axis kept): 2 x samples} hit minus CR along each axis."""
        if keep is not None:
            m = m[:, keep]
        b, (hit, miss, cr, fa) = m[:2], m[2:]
        c = np.concatenate([hit, cr], 1)
        c = c - c.mean(1, keepdims=True)
        val, vec = np.linalg.eigh(c.T @ c)
        out = {}
        for npc in (12, 20):  # Mante et al. 12; this paper's clustering 20 (criterion, reading 2)
            top = vec[:, ::-1][:, :npc]
            pcs = c @ top / np.sqrt(np.maximum(val[::-1][:npc], 1e-12))  # neurons x components
            coef = {
                "neurons": np.stack([pcs.T @ b[0], pcs.T @ b[1]]),
                "scores": np.stack(
                    [pcs.T @ (hit + miss - cr - fa) / 4, pcs.T @ (hit + fa - miss - cr) / 4]
                ),
            }
            diff = pcs.T @ (hit - cr)
            for how, q in coef.items():
                if axis == "max":
                    ax = [q[v][:, np.argmax((q[v] ** 2).sum(0))] for v in (0, 1)]
                else:
                    ax = [q[v][:, ONSET:].mean(1) for v in (0, 1)]
                for kept in (0, 1):
                    first = ax[kept] / np.linalg.norm(ax[kept])
                    second = ax[1 - kept] - first * (first @ ax[1 - kept])
                    second = second / np.linalg.norm(second)
                    u = (first, second) if kept == 0 else (second, first)
                    out[how, npc, ("stimulus", "choice")[kept]] = np.stack([a @ diff for a in u])
        return out


def tdr_run(pop, rng, n_perm=1000, scale="z", axis="max"):
    """Observed distances and the permuted ones, {reading: array}, {reading: perms x 2 x samples}."""
    m = TDR(pop, scale)
    obs = m.distance(m.stats(), axis=axis)
    null = {k: np.empty((n_perm, 2, m.nt), "f4") for k in obs}
    for i in range(n_perm):
        for k, v in m.distance(m.stats(rng), axis=axis).items():
            null[k][i] = v
    return obs, null


def at_least(pop, size=100):
    """The sessions of a population that have `size` neurons to draw."""
    return [s for s in pop if s["x"].shape[1] >= size]


# ---------------------------------------------------------------- Figure 6, every reading

RULES, SIGNALS = ("experiment", "6 s"), ("dff", "norm")
DRAWS, POOLING, BOUNDS = ("pooled", "within"), ("averaged", "one ROC"), (97.5, 95.0)
FIRST = ("experiment", "dff", "pooled", "averaged", 97.5)  # the first reading of each open point


def decode_task(pop, variable, claim, offset, how, size=100, n_iter=1000):
    """Mean auROC (2 x samples) and its two permutation bounds ({bound: 2 x samples})."""
    fn = decode_pooled if how == "pooled" else decode_within
    a = fn(pop, size, rng_for(claim, offset), False, (variable,), n_iter)[variable]
    b = fn(pop, size, rng_for(claim, offset, 1), True, (variable,), n_iter)[variable]
    return a.mean(0), {q: np.percentile(b, q, axis=0) for q in BOUNDS}


def decode_claim(pops, region, variable, claim, seeds=SEEDS, n_iter=1000, rules=RULES, draws=DRAWS):
    """{(rule, signal, draw, pooling, bound, seed offset): dict(auc, bound, runs, peak, t_peak)}."""
    keys = [(r, s, h, o) for r in rules for s in SIGNALS for h in draws for o in seeds]
    res = parallel(decode_task, [(pops[region, r, s], variable, claim, o, h, 100, n_iter) for r, s, h, o in keys])
    out = {}
    t = times(6)[: LAST + 1]
    for (r, s, h, o), (mean, bounds) in zip(keys, res):
        for i, pooling in enumerate(POOLING):
            for q in BOUNDS:
                m = mean[i]
                j = ONSET + int(np.argmax(m[ONSET:]))
                out[r, s, h, pooling, q, o] = dict(
                    auc=m, bound=bounds[q][i], runs=runs(m > bounds[q][i]), peak=float(m[j]), t_peak=round(float(t[j]), 1)
                )
    return out


def has_run(found, start, end):
    """An interval among `found` with both bounds inside (value, tolerance)."""
    ok = lambda x, e: abs(x - e[0]) <= e[1] + 1e-9
    return any(ok(a, start) and ok(b, end) for a, b in found)
