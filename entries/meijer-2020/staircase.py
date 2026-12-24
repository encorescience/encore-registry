"""Loading and measures for EBRAINS HT6M-VF (Meijer et al. 2020, Cell Reports 31, 107636).

Every file `subN_areaX.mat` holds one MATLAB struct, `StareCase`, with all recording days of one
mouse and area joined end to end. `load_all` streams the nine files and keeps, per trial, the
imaging frames around stimulus onset.

Where the parameters come from ("M" and "O" numbers are those of the opening comment of
claims/meijer-2020.yaml, which cites the paper):

- Response window, 0 to 500 ms, maximum dF/F0 per trial (M2; Methods, Two-photon calcium imaging).
  Frame k is at k / SamplingFreq after the first frame of the trial; the window keeps the frames at
  0 to 500 ms, both included (a standard choice).
- Responsive neurons (M3), preferred direction (M4, O3), contrast bins (M5), staircase trials (M6).
- Shuffles and bootstraps, 500 (Methods, Neuronal d' and Hit-miss reportability of neurons).
- Recording days are not marked in the files. `find_blocks` finds the joins between recordings and
  `infer_days` groups the blocks, an inference of this entry (see its docstring).
"""
import io
import time
import zlib
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from types import SimpleNamespace

import fsspec
import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import optimize, special, stats

DATASET, VERSION = "ht6m-vf", "v1"             # EBRAINS HT6M-VF, doi:10.25493/HT6M-VF, its only version
KG_ID = "97d45335-6757-4a42-9824-2d652d9a9721"
BASE = (f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
        "/hbp-d000049/Starecase/Starecase/")
RECORDINGS = [(1, "V1"), (2, "V1"), (3, "V1"), (4, "V1"), (6, "V1"),
              (2, "AL"), (3, "AL"), (4, "AL"), (5, "AL")]
FLAGS = ["NeuronSelect", "ModFull", "ModThreshold", "DPv", "DPa", "DPav"]
PRE, POST = 16, 80        # frames kept before and from stimulus onset (about -0.6 to 3 s)
PAPER_KEY = "meijer-2020"


def seed(claim, extra=0):
    """Seed of a claim's generator (protocol, "Take every random seed from the claim")."""
    return zlib.crc32(f"{PAPER_KEY}/{claim}".encode()) + extra


def read_struct(sub, area):
    """The StareCase struct of one file, streamed into memory."""
    for attempt in range(6):                    # the data proxy sometimes answers with an error
        try:
            with fsspec.open(f"{BASE}sub{sub}/sub{sub}_area{area}.mat").open() as f:
                raw = f.read()
            break
        except Exception:
            if attempt == 5:
                raise
            time.sleep(5 * 2 ** attempt)
    return sio.loadmat(io.BytesIO(raw), struct_as_record=False, squeeze_me=True)["StareCase"]


def find_blocks(dff, onsets):
    """First trial and first frame of each separately recorded block.

    At a join between two recordings the trace of every neuron jumps in one frame, while the
    baseline is being rebuilt. A join is taken where, in a gap of more than 450 frames between two
    onsets, the mean absolute frame-to-frame change over neurons exceeds 4.6 times its median. All
    blocks found this way but four hold exactly 90 or 96 trials, which is the check on the rule.
    """
    m = np.abs(np.diff(dff, axis=0)).mean(1)
    med = np.median(m)
    trials, frames = [0], [0]
    for k in np.flatnonzero(np.diff(onsets) > 450):
        a = onsets[k] + 30
        seg = m[a:onsets[k + 1]]
        if seg.max() > 4.6 * med:
            trials.append(k + 1)
            frames.append(a + int(seg.argmax()) + 1)
    return np.array(trials), np.array(frames)


def infer_days(dff, frames):
    """Group consecutive blocks into recording days; returns the day of each block and the distances.

    Each block has a noise profile, the log median absolute frame-to-frame change of every neuron,
    relative to the other neurons. It is stable within a day and shifts when the plane is found again
    on another day. The blocks are cut into 3 to 6 runs (the paper has "3-6 recording days per
    imaging location") with the highest mean silhouette. The days are inferred, not given. Also
    returns the best cut into each number of days, {number: (silhouette, day of each block)}, which
    shows how sure the choice is and serves to repeat day-based results under other cuts.
    """
    ends = np.r_[frames[1:], len(dff)]
    prof = np.array([np.log(np.median(np.abs(np.diff(dff[a:b], axis=0)), axis=0))
                     for a, b in zip(frames, ends)])
    prof -= prof.mean(1, keepdims=True)
    dist = np.sqrt(((prof[:, None] - prof[None]) ** 2).mean(2))
    n, cuts_by_k = len(dist), {}
    for k in range(3, 7):
        best = None
        for cuts in combinations(range(1, n), k - 1):
            lab = np.zeros(n, int)
            for c in cuts:
                lab[c:] += 1
            means = np.stack([dist[:, lab == j].sum(1) for j in range(k)], 1)
            size = np.bincount(lab)
            own = means[np.arange(n), lab] / np.maximum(size[lab] - 1, 1)
            other = means / size
            other[np.arange(n), lab] = np.inf
            other = other.min(1)
            sil = np.where(size[lab] > 1, (other - own) / np.maximum(own, other), 0).mean()
            if best is None or sil > best[0]:
                best = (sil, lab)
        cuts_by_k[k] = best
    return max(cuts_by_k.values(), key=lambda x: x[0])[1], dist, cuts_by_k


def load_one(rec):
    """One recording, reduced to its trials (see load_all)."""
    sub, area = rec
    s = read_struct(sub, area)
    st, n_frames = s.StimType, len(s.StimType)
    on = np.flatnonzero((st >= 0) & (np.r_[-1, st[:-1]] < 0))
    off = np.flatnonzero((st >= 0) & (np.r_[st[1:], -1] < 0)) + 1
    fs = float(s.SamplingFreq)
    t = pd.DataFrame(dict(number=s.TrialNumber[on], type=st[on], hit=s.Response[on] == 1,
                          contrast=s.Visual[on], db=s.Audio[on], direction=s.Orientation[on],
                          onset=on, frames=off - on))
    lick = [np.flatnonzero(s.Lick[a:b]) for a, b in zip(on, off)]
    t["rt"] = [x[0] / fs if len(x) else np.nan for x in lick]
    b_trial, b_frame = find_blocks(s.dFoF, on)
    b_day, dist, cuts = infer_days(s.dFoF, b_frame)
    t["block"] = np.searchsorted(b_trial, np.arange(len(on)), side="right") - 1
    t["day"] = b_day[t.block]
    idx = np.clip(on[:, None] + np.arange(-PRE, POST), 0, n_frames - 1)
    snip = s.dFoF[idx].astype(np.float32)                                # trial, frame, neuron
    pup = np.asarray(s.Pupil, float)
    parts = [slice(a, b) for a, b in zip(b_frame, np.r_[b_frame[1:], n_frames])]
    moments = dict(                              # count, mean and variance of each block
        dff=(np.array([p.stop - p.start for p in parts]), np.array([s.dFoF[p].mean(0) for p in parts]),
             np.array([s.dFoF[p].var(0) for p in parts])),
        pupil=tuple(np.array(x) for x in zip(*[
            (len(q), q.mean() if len(q) else 0.0, q.var() if len(q) else 0.0)
            for p in parts for q in [pup[p][np.isfinite(pup[p])]]])))
    return regroup(SimpleNamespace(
        sub=sub, area=area, name=f"sub{sub} {area}", fs=fs, trials=t, snip=snip, moments=moments,
        pupil_raw=pup[idx], n=s.dFoF.shape[1], n_frames=n_frames, day_cuts=cuts,
        ids=np.asarray(s.NeuronID), thr_vis=float(s.ThresholdVis), thr_aud=float(s.ThresholdAud),
        flags={f: np.asarray(getattr(s, f)).astype(bool) for f in FLAGS},
        fields=list(s._fieldnames), block_trials=np.diff(np.r_[b_trial, len(on)]),
        block_dist=dist, dff_range=np.percentile(s.dFoF[::50], [0, 1, 50, 99, 100]),
        pupil_nan=float(np.isnan(pup).mean())), b_day)


def regroup(rec, block_day):
    """A copy of a recording with `block_day` as the day of each block. The trials' days and the mean
    and SD that z-score the dF/F0 trace and the pupil follow it. One group for all blocks z-scores over
    the whole file, one group per block over each separately recorded block."""
    block_day = np.asarray(block_day)
    out = SimpleNamespace(**vars(rec))
    out.block_day = block_day
    out.trials = rec.trials.assign(day=block_day[rec.trials.block])

    def pool(n, m, v):
        g = [block_day == d for d in range(block_day.max() + 1)]
        w = lambda x, k: np.tensordot(n[k] / max(n[k].sum(), 1), x[k], 1)
        mu = np.array([w(m, k) for k in g])
        return mu, np.sqrt([w(v + m ** 2, k) - u ** 2 for k, u in zip(g, mu)])

    out.day_mean, out.day_sd = pool(*rec.moments["dff"])
    mu, sd = pool(*rec.moments["pupil"])
    d = out.trials.day.values[:, None]
    with np.errstate(all="ignore"):
        out.pupil = ((rec.pupil_raw - mu[d]) / sd[d]).astype(np.float32)
    return out


def load_all(recs=RECORDINGS, workers=3):
    """All recordings. `snip` is dF/F0 per trial, frame (from -PRE to POST - 1) and neuron."""
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(load_one, recs))


def window(rec, ms=500):
    """Frames of `snip` from stimulus onset to `ms` after it, both included."""
    return slice(PRE, PRE + int(np.floor(ms / 1000 * rec.fs)) + 1)


def responses(rec, ms=500, z=False):
    """Maximum dF/F0 per trial and neuron (M2); with z, of the trace z-scored per day (O10a)."""
    x = rec.snip[:, window(rec, ms)].max(1).astype(float)
    if z:
        d = rec.trials.day.values
        x = (x - rec.day_mean[d]) / rec.day_sd[d]
    return x


def preferred(rec, R, reading="a"):
    """Preferred direction (O3), the largest mean response in (a) 100% contrast visual trials or
    (b) all visual-only trials."""
    t = rec.trials
    use = t.type.eq(11) if reading == "a" else t.type.isin([1, 11])
    dirs = np.array([90, 210, 330])
    m = np.array([R[(use & t.direction.eq(d)).values].mean(0) for d in dirs])
    return dirs[m.argmax(0)]


def responsive(rec, R, sd="a", pref="a", days="a"):
    """Responsive neurons (M3), overall and per high intensity type (11 visual, 22 auditory, 33 both).

    `sd` is O2: (a) over blank trials, (b) over the high intensity trials compared. `pref` is O3.
    `days` is O1: (a) trials pooled, (b) the excess in SDs computed per day and averaged."""
    t = rec.trials
    pd_ = preferred(rec, R, pref)
    match = t.direction.values[:, None] == pd_[None]
    groups = [np.ones(len(t), bool)] if days == "a" else [t.day.values == d for d in t.day.unique()]
    out = {}
    for typ in (11, 22, 33):
        z = []
        for g in groups:
            blank = R[g & t.type.eq(0).values]
            k = (g & t.type.eq(typ).values)[:, None] & (match if typ != 22 else True)
            k = np.broadcast_to(k, R.shape)
            x = np.where(k, R, np.nan)
            with np.errstate(all="ignore"):
                s = blank.std(0, ddof=1) if sd == "a" else np.nanstd(x, axis=0, ddof=1)
                z.append((np.nanmean(x, axis=0) - blank.mean(0)) / s)
        out[typ] = np.nanmean(z, axis=0) >= 1
    out["any"] = out[11] | out[22] | out[33]
    out["pref"] = pd_
    return out


# ---------------------------------------------------------------- behaviour

def fit_logit(x, y):
    """Logistic regression of 0/1 on x, by iteratively reweighted least squares (MATLAB glmfit's
    method). Returns intercept, slope and whether it converged with a finite slope."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    X = np.c_[np.ones(len(x)), x - x.mean()]
    b = np.zeros(2)
    ok = False
    for _ in range(60):
        p = special.expit(X @ b)
        w = np.maximum(p * (1 - p), 1e-9)
        try:
            step = np.linalg.solve(X.T @ (w[:, None] * X), X.T @ (y - p))
        except np.linalg.LinAlgError:
            break
        b = b + np.clip(step, -5, 5)
        if np.abs(step).max() < 1e-8:
            ok = True
            break
    return b[0] - b[1] * x.mean(), b[1], ok and abs(b[1]) < 200


def curve_threshold(b0, b1, lo, hi, reading="a"):
    """Threshold of a logistic curve (O7), on the axis of the fit.

    (a) midpoint between the values the curve attains at the ends of the tested range [lo, hi];
    (b) the 50% point."""
    if reading == "b":
        return -b0 / b1
    y = special.expit(b0 + b1 * np.array([lo, hi])).mean()
    return (special.logit(y) - b0) / b1


def psychometric(t, kind, reading="a", blanks=False, high=True, keep=None, false_alarms=True,
                 limits=None):
    """Psychometric fit of one mouse (Methods, Behavioral analysis).

    kind "V", "A" (unisensory), "VA" (audiovisual by contrast) or "AV" (audiovisual by dB). `blanks`
    is O7 (ii), blank trials at 0.1% or 60 dB. `high` keeps the 100% / 90 dB trials. `keep` selects
    audiovisual trials. `limits` gives the range over which the curve's lowest and highest values are
    taken, in place of that of the trials fitted. Returns the threshold (% or dB), the slope on the axis of the fit, the
    steepest gradient of the curve over the tested range, and the fit."""
    vis = kind in ("V", "VA")
    low, top = {"V": (1, 11), "A": (2, 22)}.get(kind, (3, 33))
    k = t.type.eq(low) | (t.type.eq(top) & high)
    if keep is not None:
        k &= keep
    x = np.log10(t.contrast[k]) if vis else t.db[k]
    y = t.hit[k]
    if blanks:
        b = t.type.eq(0) & (true_series(t) if false_alarms else ~t.hit)
        x = np.r_[x, np.full(b.sum(), -1.0 if vis else 60.0)]
        y = np.r_[y, t.hit[b]]
    b0, b1, ok = fit_logit(x, y)
    lo, hi = (np.min(x), np.max(x)) if limits is None else limits
    th = curve_threshold(b0, b1, lo, hi, reading)
    p = special.expit(b0 + b1 * np.linspace(lo, hi, 400))
    return SimpleNamespace(threshold=10 ** th if vis else th, slope=b1,
                           steepest=(b1 * p * (1 - p)).max(), ok=ok, b=(b0, b1), n=len(x),
                           range=(lo, hi))


def true_series(t):
    return pd.Series(True, index=t.index)


def mouse_trials(recs):
    """Trials per mouse, V1 and AL recordings merged ("data from all recording days was merged")."""
    out = {}
    for r in recs:
        out.setdefault(r.sub, []).append(r.trials.assign(area=r.area))
    return {s: pd.concat(x, ignore_index=True) for s, x in sorted(out.items())}


# ---------------------------------------------------------------- tests

def bh(p):
    """Benjamini-Hochberg adjusted p values (O9)."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    out = np.empty(len(p))
    out[o] = np.minimum(q, 1)
    return out


def ranksum(x, y):
    """Two-sided Wilcoxon rank-sum test (normal approximation with ties, as MATLAB for large n)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    small = min(len(x), len(y)) < 10 and len(x) + len(y) < 20        # MATLAB ranksum's rule
    return stats.mannwhitneyu(x, y, alternative="two-sided",
                              method="exact" if small else "asymptotic").pvalue


# ---------------------------------------------------------------- single neurons

def day_groups(t, days):
    return [np.ones(len(t), bool)] if days == "a" else [t.day.values == d for d in t.day.unique()]


def mean_response(rec, R, trials, pref=None, days="a"):
    """Mean response per neuron over `trials` (boolean), in its preferred direction if given; O1 (b)
    averages the means of the days."""
    t = rec.trials
    k = np.broadcast_to(np.asarray(trials)[:, None], R.shape)
    if pref is not None:
        k = k & (t.direction.values[:, None] == pref[None])
    with np.errstate(all="ignore"):
        m = [np.where(k[g], R[g], np.nan) for g in day_groups(t, days)]
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return np.nanmean([np.nanmean(x, axis=0) for x in m], axis=0)


def mean_trace_max(rec, trials, pref, ms=500):
    """Maximum in the window of each neuron's trial-averaged trace (fig2a reading ii)."""
    x = rec.snip[:, window(rec, ms)]
    out = np.full(rec.n, np.nan)
    for d in (90, 210, 330):
        k, j = np.asarray(trials) & (rec.trials.direction.values == d), pref == d
        if k.any() and j.any():
            out[j] = x[k][:, :, j].mean(0).max(0)
    return out


def neurometric(rec, R, pref, sel, low=1, high=11, days="a", hits=False):
    """Thresholds (% contrast) of the selected neurons (Methods, Neurometric psychophysics).

    Five points: three equally populated contrast bins of the staircase trials (type `low`), blank
    trials at 0.1% and 100% trials; trials in the preferred direction. The four-parameter cumulative
    Gaussian (Equation 2) is started from the best point of a grid over its mean and SD. Returns the
    thresholds (10**mean, midway between the two boundaries) and whether each fit converged."""
    t = rec.trials
    hit = t.hit.values if hits else np.ones(len(t), bool)
    blank = mean_response(rec, R, t.type.eq(0).values, None, days)
    top = mean_response(rec, R, t.type.eq(high).values & hit, pref, days)
    th, ok = np.full(rec.n, np.nan), np.zeros(rec.n, bool)
    gm, gs = np.meshgrid(np.linspace(-1, 2, 46), np.geomspace(0.03, 2, 14), indexing="ij")
    c = t.contrast.values
    for d in (90, 210, 330):
        k = np.flatnonzero(t.type.eq(low).values & hit & (t.direction.values == d))
        k = k[np.argsort(c[k], kind="stable")]
        bins = np.array_split(k, 3)
        x = np.r_[-1, [np.log10(c[b].mean()) for b in bins], 2]
        flags = [np.isin(np.arange(len(t)), b) for b in bins]
        ys = np.array([mean_response(rec, R, f, None, days) for f in flags])
        P = stats.norm.cdf((x[:, None, None] - gm) / gs)
        Pc = P - P.mean(0)
        for j in np.flatnonzero(sel & (pref == d)):
            y = np.r_[blank[j], ys[:, j], top[j]]
            if not np.isfinite(y).all():
                continue
            yc = y - y.mean()
            slope = np.tensordot(yc, Pc, 1) / np.maximum((Pc ** 2).sum(0), 1e-12)
            sse = (yc ** 2).sum() - slope ** 2 * (Pc ** 2).sum(0)
            i = np.unravel_index(sse.argmin(), sse.shape)
            g0 = y.mean() - slope[i] * P[(slice(None),) + i].mean()
            f = lambda q: q[0] + (q[1] - q[0]) * special.ndtr((x - q[2]) / np.exp(q[3])) - y
            try:
                fit = optimize.least_squares(f, [g0, g0 + slope[i], gm[i], np.log(gs[i])],
                                             method="lm", max_nfev=400)
            except ValueError:
                continue
            ok[j] = fit.status > 0 and abs(fit.x[2]) < 300
            th[j] = 10 ** fit.x[2] if ok[j] else np.nan
    return th, ok


def dprime(x, lab):
    """(mean AV - mean V) / sqrt((varV + varAV) / 2), Equation 5 with its sign reversed (O5a).
    x is trials by neurons; lab is permutations by trials, 1 for audiovisual."""
    lab = np.atleast_2d(lab).astype(float)
    x = x - x.mean(0)
    n1 = lab.sum(1)[:, None]
    n0 = lab.shape[1] - n1
    s1, q1 = lab @ x, lab @ x ** 2
    s0, q0 = x.sum(0) - s1, (x ** 2).sum(0) - q1
    m1, m0 = s1 / n1, s0 / n0
    v1, v0 = (q1 - n1 * m1 ** 2) / (n1 - 1), (q0 - n0 * m0 ** 2) / (n0 - 1)
    return (m1 - m0) / np.sqrt((v1 + v0) / 2)


def modulation(rec, R, pref, trials_v, trials_av, rng=None, n=500, index="a", signed=False):
    """Modulation index of every neuron in its preferred direction, and its significance.

    `index` O5: (a) d', (b) (AV - V) / (AV + V) of the means. A neuron is modulated when its
    absolute d' exceeds the 95th percentile of `n` shuffles of the V and AV labels (Methods), of the
    shuffled absolute d' ("permutation testing of the absolute d'", "5% significance") or, with
    `signed`, of the shuffled d' itself, which passes about 10% of unmodulated neurons."""
    val, sig = np.full(rec.n, np.nan), np.zeros(rec.n, bool)
    dirs = rec.trials.direction.values
    for d in (90, 210, 330):
        j = np.flatnonzero(pref == d)
        a, b = np.flatnonzero(trials_v & (dirs == d)), np.flatnonzero(trials_av & (dirs == d))
        if len(j) == 0 or len(a) < 2 or len(b) < 2:
            continue
        x = R[np.r_[a, b]][:, j]
        lab = np.r_[np.zeros(len(a)), np.ones(len(b))]
        obs = dprime(x, lab)[0]
        if index == "a":
            val[j] = obs
        else:
            v, av = x[lab == 0].mean(0), x[lab == 1].mean(0)
            val[j] = (av - v) / (av + v)
        if rng is not None:
            perm = rng.permuted(np.tile(lab, (n, 1)), axis=1)
            null = dprime(x, perm)
            sig[j] = np.abs(obs) > np.percentile(null if signed else np.abs(null), 95, axis=0)
    return val, sig


def auc_reportability(rec, R, pref, trials, rng=None, n=500, days="a", shuffled=False):
    """Hit against miss area under the ROC curve per neuron, in its preferred direction.

    Returns the AUC, the 2.5th and 5th percentiles of `n` bootstraps (trials resampled with
    replacement within hits and misses, O6 a and b), and the 95th and 97.5th percentiles of `n`
    label shuffles (O6 c and d). `days` "b" averages the AUC of the days. `shuffled` permutes the
    hit labels first, for the false-positive rate."""
    t = rec.trials
    hit, dirs = t.hit.values.copy(), t.direction.values
    out = np.full((5, rec.n), np.nan)
    for d in (90, 210, 330):
        j = np.flatnonzero(pref == d)
        obs, boot, shuf = [], [], []
        for g in day_groups(t, days):
            k = np.flatnonzero(trials & (dirs == d) & g)
            h = hit[k]
            if shuffled:
                h = rng.permutation(h)
            n1, n0 = h.sum(), (~h).sum()
            if len(j) == 0 or min(n1, n0) < 2:
                continue
            x = R[k][:, j]
            gt = (x[h][:, None] > x[~h][None]).astype(np.float32)
            gt += 0.5 * (x[h][:, None] == x[~h][None])
            obs.append(gt.mean((0, 1)))
            if rng is not None:
                w1 = rng.multinomial(n1, np.full(n1, 1 / n1), n).astype(np.float32) / n1
                w0 = rng.multinomial(n0, np.full(n0, 1 / n0), n).astype(np.float32) / n0
                part = np.tensordot(w1, gt, 1)                         # n, misses, neurons
                boot.append(np.einsum("bm,bmj->bj", w0, part))
                rk = stats.rankdata(x, axis=0)
                L = rng.permuted(np.tile(h, (n, 1)), axis=1).astype(float)
                shuf.append((L @ rk - n1 * (n1 + 1) / 2) / (n1 * n0))
        if obs:
            out[0, j] = np.mean(obs, 0)
            if rng is not None:
                out[1:3, j] = np.percentile(np.mean(boot, 0), [2.5, 5], axis=0)
                out[3:5, j] = np.percentile(np.mean(shuf, 0), [95, 97.5], axis=0)
    return out


def hit_significant(a, rule="a"):
    """Significant hit neurons from auc_reportability's output, under a reading of O6."""
    return {"a": a[1] > 0.5, "b": a[2] > 0.5, "c": a[0] > a[4], "d": a[0] > a[3]}[rule]


# ---------------------------------------------------------------- population decoding

def gauss_loo(x, y, groups=None, extra=None):
    """Leave-one-out Gaussian maximum-likelihood decoder of two classes (O8, Equation 3).

    x is trials by neurons, y 0/1. No class prior. `groups` (a label per trial) fits one decoder per
    group (O1 b). Returns the log likelihood ratio of class 1 per trial; `extra` trials, never used
    for training, are decoded with all training trials."""
    llr = np.zeros(len(x))
    ex = None if extra is None else np.zeros(len(extra[0]))
    groups = np.zeros(len(x)) if groups is None else groups
    eg = None if extra is None else (np.zeros(len(extra[0])) if extra[1] is None else extra[1])
    for g in np.unique(groups):
        k = np.flatnonzero(groups == g)
        tot = np.zeros(len(k))
        ext = None if extra is None else np.zeros((eg == g).sum())
        for c, sign in ((0, -1), (1, 1)):
            inc = (y[k] == c)
            z = x[k][inc]
            n = len(z)
            if n < 3:
                return np.full(len(x), np.nan), ex
            s, q = z.sum(0), (z ** 2).sum(0)
            own = inc[:, None]
            nn = n - own
            m = (s - own * x[k]) / nn
            v = np.maximum(((q - own * x[k] ** 2) - nn * m ** 2) / (nn - 1), 1e-9)
            tot += sign * (-0.5 * np.log(v) - (x[k] - m) ** 2 / (2 * v)).sum(1)
            if extra is not None:
                m, v = z.mean(0), np.maximum(z.var(0, ddof=1), 1e-9)
                e = extra[0][eg == g]
                ext += sign * (-0.5 * np.log(v) - (e - m) ** 2 / (2 * v)).sum(1)
        llr[k] = tot
        if extra is not None:
            ex[eg == g] = ext
    return llr, ex


def presence_decoder(rec, R, sel, kind="V", hits=True, days="a", blanks="all", pref=None, directions="all"):
    """Decode stimulus presence (Methods, Decoding stimulus presence) from the selected neurons.

    kind "V", "AV" or "A". Classes are blank trials and staircase trials (hits only, or misses only
    with hits=False). The 100% / 90 dB trials of the same kind are decoded with the same
    likelihoods. `blanks` "cr" keeps only blank trials without a lick. Returns a table of decoded
    stimulus trials with their intensity and a boolean `present`, and the blank trials' rate.

    `directions` says which gratings a neuron's likelihood of "present" is made from, which the paper does
    not state: "all" three together, "each" direction with a decoder of its own (blank trials against
    the trials of that direction), or "pref", as "each" with only the neurons that prefer the
    direction (`pref`). With the last two the blank rate is the mean over the directions."""
    t = rec.trials
    low, high = {"V": (1, 11), "AV": (3, 33), "A": (2, 22)}[kind]
    b = t.type.eq(0) & (~t.hit if blanks == "cr" else true_series(t))
    s = t.type.eq(low) & (t.hit if hits else ~t.hit)
    h = t.type.eq(high) & (t.hit if hits else ~t.hit)
    k = np.r_[np.flatnonzero(b), np.flatnonzero(s)]
    y = np.r_[np.zeros(b.sum()), np.ones(s.sum())]
    grp = t.day.values if days == "b" else np.zeros(len(t))
    if directions != "all":
        out, rate = [], []
        for d in (90, 210, 330):
            j = sel & (pref == d) if directions == "pref" else sel
            m = t.direction.eq(d)
            kd, hd = np.r_[np.flatnonzero(b), np.flatnonzero(s & m)], (h & m).values
            yd = np.r_[np.zeros(b.sum()), np.ones((s & m).sum())]
            if not j.any():
                continue
            llr, ex = gauss_loo(R[kd][:, j], yd, grp[kd], (R[hd][:, j], grp[hd]))
            if not np.isfinite(llr).all():
                continue
            rate.append((llr[yd == 0] > 0).mean())
            out.append(pd.DataFrame(dict(intensity=np.r_[t.contrast[s & m], t.contrast[hd]],
                                         high=np.r_[np.zeros((s & m).sum()), np.ones(hd.sum())] > 0,
                                         present=np.r_[llr[yd == 1], ex] > 0)))
        return pd.concat(out, ignore_index=True), float(np.mean(rate))
    x = R[:, sel]
    llr, ex = gauss_loo(x[k], y, grp[k], (x[h.values], grp[h.values]))
    c = t.db if kind == "A" else t.contrast
    res = pd.DataFrame(dict(intensity=np.r_[c[s], c[h]], high=np.r_[np.zeros(s.sum()), np.ones(h.sum())] > 0,
                            present=np.r_[llr[y == 1], ex] > 0))
    return res, float((llr[y == 0] > 0).mean())


def decoder_threshold(res, blank_rate=None, n_blank=0, reading="a", high=True, log=True):
    """Threshold of the logistic curve through the decoder's output (O7), and the fit."""
    r = res if high else res[~res.high]
    x = np.log10(r.intensity.values) if log else r.intensity.values
    y = r.present.values.astype(float)
    if n_blank:
        x = np.r_[x, np.full(n_blank, -1.0 if log else 60.0)]
        y = np.r_[y, np.arange(n_blank) < round(blank_rate * n_blank)]
    b0, b1, ok = fit_logit(x, y)
    th = curve_threshold(b0, b1, x.min(), x.max(), reading)
    return (10 ** th if log else th), (b0, b1, ok)


# ---------------------------------------------------------------- hit-miss decoding per frame

def stratified_folds(y, k=5, rng=None):
    """Fold of each trial, stratified by class: in trial order (the scikit-learn default of
    StratifiedKFold) or, with a generator, shuffled."""
    f = np.empty(len(y), int)
    first = y[0]
    code = (np.asarray(y) != first).astype(int)              # classes numbered in order of appearance
    share = np.array([np.bincount(np.sort(code)[i::k], minlength=2) for i in range(k)])
    for c in (0, 1):
        i = np.flatnonzero(code == c)
        g = np.repeat(np.arange(k), share[:, c])
        f[i] = g if rng is None else rng.permutation(g)
    return f


def frame_scores(rec, trials, sel, frames, rng, size=30, groups=300, folds=None, within_day=False):
    """F1 for misses and ROC AUC of a Gaussian Naive Bayes hit-against-miss decoder (Methods, Hit-miss
    decoding), for `groups` random groups of `size` neurons at each imaging frame, averaged over 5 folds.

    The log likelihood ratio of Gaussian Naive Bayes is a sum over neurons, so each neuron is fitted
    once per fold and the groups are sums of columns. Priors are the class frequencies in the
    training trials and the variance floor is 1e-9 of the largest variance, as in scikit-learn.
    With `within_day`, decoders are fitted within each day and the scores averaged over the days
    with at least 10 hits and 10 misses. Returns F1 and AUC as arrays (frames, groups)."""
    t = rec.trials
    k = np.flatnonzero(trials)
    miss = ~t.hit.values[k]
    parts = [np.arange(len(k))]
    if within_day:
        d = t.day.values[k]
        parts = [np.flatnonzero(d == u) for u in np.unique(d)]
        parts = [p for p in parts if min(miss[p].sum(), (~miss[p]).sum()) >= 10]
        if not parts:
            return None
    cols = np.flatnonzero(sel)
    f1, auc = np.zeros((2, len(frames), groups))
    fold = [stratified_folds(miss[p].astype(int), rng=folds) for p in parts]
    for i, f in enumerate(frames):
        X = rec.snip[k, f][:, cols].astype(float)
        G = np.zeros((len(cols), groups))
        pick = np.argsort(rng.random((groups, len(cols))), 1)[:, :size]
        G[pick, np.arange(groups)[:, None]] = 1
        for p, fo in zip(parts, fold):
            x, y = X[p], miss[p]
            for v in range(5):
                te, tr = fo == v, fo != v
                ll = np.zeros((te.sum(), len(cols)))
                eps = 1e-9 * x[tr].var(0).max()
                for sign, c in ((1, y), (-1, ~y)):
                    z = x[tr & c]
                    m, s = z.mean(0), z.var(0) + eps
                    ll += sign * (-0.5 * np.log(s) - (x[te] - m) ** 2 / (2 * s))
                score = ll @ G + np.log((tr & y).sum() / (tr & ~y).sum())
                pred, yt = score > 0, y[te]
                tp = pred[yt].sum(0)
                den = pred.sum(0) + yt.sum()
                f1[i] += 2 * tp / den / 5 / len(parts)
                r = stats.rankdata(score, axis=0)[yt].sum(0)
                n1, n0 = yt.sum(), (~yt).sum()
                auc[i] += (r - n1 * (n1 + 1) / 2) / (n1 * n0) / 5 / len(parts)
    return f1, auc


def logistic_batch(X, y, Xt, C=1.0, steps=25):
    """L2-regularised logistic regression of many groups at once, by Newton's method on the objective of
    scikit-learn's LogisticRegression defaults (C = 1, free intercept). X is groups by trials by
    neurons; returns the decision values for Xt."""
    A = np.concatenate([X, np.ones(X.shape[:2] + (1,))], 2)
    At = A.transpose(0, 2, 1)
    w = np.zeros((len(X), A.shape[2], 1))
    pen = np.r_[np.ones(X.shape[2]), 0][:, None] / C
    y = y.astype(float)[None, :, None]
    for _ in range(steps):
        p = special.expit(A @ w)
        g = At @ (p - y) + pen * w
        H = At @ (A * np.maximum(p * (1 - p), 1e-10)) + np.eye(len(pen)) * (pen + 1e-10)
        d = np.linalg.solve(H, g)
        w -= d
        if np.abs(d).max() < 1e-5:
            break
    return (Xt @ w[:, :-1] + w[:, -1:])[:, :, 0]


def frame_scores_other(rec, trials, frames, rng, model="logistic", size=30, groups=300):
    """As frame_scores on all neurons, for logistic regression or a random forest (scikit-learn defaults)."""
    from sklearn.ensemble import RandomForestClassifier
    k = np.flatnonzero(trials)
    y = ~rec.trials.hit.values[k]
    fold = stratified_folds(y.astype(int))
    f1, auc = np.zeros((2, len(frames), groups))
    for i, f in enumerate(frames):
        X = rec.snip[k, f].astype(float)
        pick = np.argsort(rng.random((groups, rec.n)), 1)[:, :size]
        for v in range(5):
            te, tr = fold == v, fold != v
            if model == "logistic":
                score = logistic_batch(X[tr][:, pick].transpose(1, 0, 2), y[tr], X[te][:, pick].transpose(1, 0, 2)).T
            else:
                score = np.stack([RandomForestClassifier(random_state=int(rng.integers(2 ** 31))).fit(X[tr][:, g], y[tr])
                                  .predict_proba(X[te][:, g])[:, 1] - 0.5 for g in pick], 1)
            pred, yt = score > 0, y[te]
            f1[i] += 2 * pred[yt].sum(0) / (pred.sum(0) + yt.sum()) / 5
            n1, n0 = yt.sum(), (~yt).sum()
            auc[i] += (stats.rankdata(score, axis=0)[yt].sum(0) - n1 * (n1 + 1) / 2) / (n1 * n0) / 5
    return f1, auc


def area_coefficient(scores, mouse, area):
    """Linear mixed model score ~ area + (1 | mouse), fitted by restricted maximum likelihood.

    `scores` holds one row of group scores per recording. Returns the area coefficient (AL minus
    V1), its standard error and the two-sided p of its Z-test. Rows within a recording enter through
    their mean and sum of squares, which gives the same fit as the full table."""
    m = scores.shape[1]
    ybar, ssw = scores.mean(1), ((scores - scores.mean(1, keepdims=True)) ** 2).sum()
    X = np.c_[np.ones(len(area)), np.asarray(area) == "AL"].astype(float)
    Z = (np.asarray(mouse)[:, None] == np.unique(mouse)).astype(float)
    N = scores.size

    def fit(lt):
        V = np.eye(len(ybar)) / m + np.exp(lt) * Z @ Z.T
        Vi = np.linalg.inv(V)
        A = X.T @ Vi @ X
        b = np.linalg.solve(A, X.T @ Vi @ ybar)
        e = ybar - X @ b
        s2 = (ssw + e @ Vi @ e) / (N - 2)
        ll = -0.5 * ((N - 2) * np.log(s2) + np.linalg.slogdet(V)[1] + np.linalg.slogdet(A)[1])
        return ll, b, np.sqrt(s2 * np.linalg.inv(A)[1, 1])

    grid = np.linspace(-12, 8, 41)
    i = int(np.argmax([fit(g)[0] for g in grid]))
    r = optimize.minimize_scalar(lambda g: -fit(g)[0], bounds=(grid[max(i - 1, 0)], grid[min(i + 1, 40)]), method="bounded")
    _, b, se = fit(r.x)
    return b[1], se, 2 * stats.norm.sf(abs(b[1] / se))


# ---------------------------------------------------------------- the network model (ModelDB 263992)

MODEL = "https://raw.githubusercontent.com/ModelDBRepository/263992/4e6b1f61cca64ffbc105ece671466a0cbd9db1a6/"


def model_parameters():
    """The scalar parameters written in parameters.m and trial.m at the pinned commit."""
    import re
    import urllib.request
    text = {f: urllib.request.urlopen(MODEL + f).read().decode() for f in ("parameters.m", "trial.m", "main1.m")}
    num = lambda pat, f: float(re.search(pat, text[f]).group(1))
    p = {k: num(rf"par\.{k}=(-?[\d.e-]+)", "parameters.m") for k in ("n1", "n2", "dt", "triallength", "transient", "tauref", "taum", "tauc", "vr", "vrest", "vth", "vpeak", "taud", "Use")}
    p |= dict(bg_v1=num(r"input0=([\d.]+)\*ones", "trial.m"), bg_al=num(r"input0\(n1\+1:n,1\)=([\d.]+)", "trial.m"), sigma=num(r"sigma=([\d.]+);", "trial.m"), Cspont=num(r"Cspont=([\d.]+)", "trial.m"),
              J=num(r"G=([\d.]+);", "main1.m"), Tpulse=num(r"Tpulse=([\d.]+)", "main1.m"), runs=num(r"statistics=(\d+)", "main1.m"))
    return p, text


def simulate(p, inputs, rng, depression=True):
    """One run of trial.m for each value of `inputs` (mV), side by side. Returns the calcium signal
    (inputs, 2 areas, time steps). A line-by-line port, in the order of trial.m."""
    n1, n2, dt = int(p["n1"]), int(p["n2"]), p["dt"]
    n, k, steps = n1 + n2, len(inputs), int(round(p["triallength"] / dt))
    v = np.full((k, n), p["vrest"])
    x = np.ones((k, n1))
    spikes = np.zeros((k, n), bool)
    ref = np.full((k, n), 5e-3)
    bg = np.r_[np.full(n1, p["bg_v1"]), np.full(n2, p["bg_al"])]
    ext = np.zeros((k, n))
    ext[:, :n1] = np.asarray(inputs)[:, None]
    C = np.zeros((k, 2))
    out = np.zeros((k, 2, steps))
    amp = np.sqrt(dt) * p["sigma"] / np.sqrt(p["taum"])
    for i in range(1, steps):
        time_ = (i + 1) * dt
        on = p["transient"] + 1 < time_ <= p["transient"] + 1 + p["Tpulse"]
        v = v + dt / p["taum"] * (p["vrest"] - v + bg + (ext if on else 0)) + amp * rng.standard_normal((k, n))
        v[:, n1:] += p["J"] * (x * spikes[:, :n1]).sum(1, keepdims=True)
        if depression:
            x = x + dt * (1 - x) / p["taud"]
            x = x - p["Use"] * x * spikes[:, :n1]
        v[ref < p["tauref"]] = p["vr"]
        spikes = v > p["vth"]
        ref[spikes] = 0
        v[spikes] = p["vpeak"]
        busy = ref < p["tauref"]
        C = C + dt / p["tauc"] * (p["Cspont"] - C + np.c_[busy[:, :n1].mean(1), busy[:, n1:].mean(1)])
        out[:, :, i] = C
        ref += dt
    return out


def model_response(C, p):
    """Peak of (F - F0) / F0 as in main1.m, F0 the mean over 0.9 s after the transient."""
    a = int(round(p["transient"] / p["dt"])) - 1
    b, c = (int(round((p["transient"] + s) / p["dt"])) for s in (0.9, 3))
    F0 = C[:, :, a:b].mean(2)
    return (C[:, :, a:c].max(2) - F0) / F0, (C - F0[:, :, None]) / F0[:, :, None]
