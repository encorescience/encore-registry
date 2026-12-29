"""Behavioural measures and the hierarchical bootstrap for Yang et al. (2025).

Hierarchical bootstrap (Methods, Behavioural analysis): mice, then sessions of each mouse, then
trials of each session, each with replacement, 1,000 iterations. The interval is the 2.5 to 97.5
percentiles and p is the fraction of iterations on the null side (claims file, header, readings a
and b). A median is taken over the pooled trials (reading "pooled") or as the mean over sessions of
the session medians (reading "session").
"""
import zlib

import numpy as np
import pandas as pd

PAPER = "yang-2025-integrator"
SEED_STEPS = (0, 1000, 2000, 3000, 4000)
NO_LICK_S = 5.0     # Methods, Behavioural analysis: no response within 5 s of the cue
ONSET_S = 0.6       # Methods: first lick after photostimulation onset, both conditions


def seed(claim, step=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + step


def rng_for(claim, step=0):
    return np.random.default_rng(seed(claim, step))


def draws(tree, rng, n=1000):
    """Yield per iteration a list of (mouse, session, trial indices) drawn hierarchically.
    `tree` maps mouse -> {session: number of trials}."""
    mice = list(tree)
    for _ in range(n):
        out = []
        for m in rng.choice(len(mice), len(mice)):
            sess = list(tree[mice[m]])
            for k in rng.choice(len(sess), len(sess)):
                nt = tree[mice[m]][sess[k]]
                out.append((mice[m], sess[k], rng.integers(0, nt, nt)))
        yield out


def summary(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    lo, hi = np.percentile(x, [2.5, 97.5])
    le, ge = np.mean(x <= 0), np.mean(x >= 0)
    return dict(mean=x.mean(), lo=lo, hi=hi, p_le0=le, p_ge0=ge, p_two=min(1, 2 * min(le, ge)))


def fmt(d, unit="s"):
    return (f"{d['mean']:+.3f} {unit} (95% CI {d['lo']:+.3f} to {d['hi']:+.3f}; one-sided p(<=0) = {d['p_le0']:.4f}, "
            f"p(>=0) = {d['p_ge0']:.4f}, two-sided p = {d['p_two']:.4f})")


def day_tables(sessions):
    """One trial table per mouse and day. Where a day has an ALM and a striatal file the trials are the
    same (checked in the notebook); the table whose photostimulation codes are the more specific is kept."""
    out = {}
    for s in sessions:
        t = s.trials
        rank = int(((t.stim == 1) | (t.stim == 2)).sum() > 0)
        if s.day not in out or rank > out[s.day][0]:
            out[s.day] = (rank, s.mouse, s.experiment, t)
    return {d: dict(mouse=m, experiment=e, trials=t) for d, (_, m, e, t) in sorted(out.items())}


def opto_arrays(days, chosen, stim_code):
    """mouse -> {day: array(trials, 2)} of lick time (nan when no lick) and stimulated (0/1),
    cue trials that are unperturbed or carry `stim_code`."""
    tree = {}
    for d in chosen:
        t = days[d]["trials"]
        t = t[t.cue & ((t.stim == 0) | (t.stim == stim_code))]
        a = np.c_[t.lick.where(~t.NoLick.astype(bool)).values, (t.stim == stim_code).values.astype(float)]
        tree.setdefault(days[d]["mouse"], {})[d] = a
    return {m: v for m, v in tree.items() if v}


def shift_stats(parts, onset=ONSET_S):
    """[pooled shift, mean of session shifts, no-lick difference (licks before onset left out),
    no-lick difference (all trials), control no-lick rate]"""
    def meds(a):
        ok = a[:, 0] >= onset
        c, s = a[ok & (a[:, 1] == 0), 0], a[ok & (a[:, 1] == 1), 0]
        return (np.median(c) if len(c) else np.nan), (np.median(s) if len(s) else np.nan)

    def nolick(a, drop):
        k = ~(a[:, 0] < onset) if drop else np.ones(len(a), bool)
        no = ~(a[:, 0] <= NO_LICK_S)
        c, s = no[k & (a[:, 1] == 0)], no[k & (a[:, 1] == 1)]
        return (c.mean() if len(c) else np.nan), (s.mean() if len(s) else np.nan)
    al = np.concatenate(parts)
    c, s = meds(al)
    per = np.array([meds(p) for p in parts])
    n1, n2 = nolick(al, True), nolick(al, False)
    return np.array([s - c, np.nanmean(per[:, 1] - per[:, 0]), n1[1] - n1[0], n2[1] - n2[0], n1[0]])


def boot_shift(tree, rng, n=1000, onset=ONSET_S):
    sizes = {m: {d: len(a) for d, a in v.items()} for m, v in tree.items()}
    return np.array([shift_stats([tree[m][d][ix] for m, d, ix in it], onset) for it in draws(sizes, rng, n)])


def engaged(t):
    """Methods, Behavioural analysis: from the first five consecutive cue trials with licks to 20 trials
    before the last three consecutive no-lick trials without photostimulation. Boolean per trial."""
    lick = t.lick.notna().values & ~t.NoLick.values.astype(bool)
    ci = np.where(t.cue.values)[0]
    start, end = len(t), len(t)
    for i in range(len(ci) - 4):
        if lick[ci[i:i + 5]].all():
            start = ci[i]
            break
    cj = np.where(t.cue.values & (t.stim.values == 0))[0]
    no = t.NoLick.values.astype(bool)[cj]
    for i in range(len(cj) - 3, -1, -1):
        if no[i:i + 3].all():
            end = cj[i] - 20
            break
    k = np.arange(len(t))
    return (k >= start) & (k < end)


def history_table(t, coding=(1, 0)):
    """Regressors of the two-lag model of Fig. 2d: T and T x R at lags 1 and 2, consecutive cue trials
    (no-cue trials skipped), all with a lick; the predicted trial unperturbed. R is coding[0] for a
    rewarded trial and coding[1] for an unrewarded one."""
    c = t[t.cue]
    T = c.lick.where(~c.NoLick.astype(bool)).values
    R = np.where(c.Rewarded.astype(bool), coding[0], coding[1]).astype(float)
    y, X = T[2:], np.c_[T[1:-1], T[1:-1] * R[1:-1], T[:-2], T[:-2] * R[:-2]]
    ok = np.isfinite(y) & np.isfinite(X).all(1) & (c.stim.values[2:] == 0)
    return X, y, ok, c.index.values[2:]


def fit_history(t, coding=(1, 0)):
    X, y, ok, idx = history_table(t, coding)
    A = np.c_[X, np.ones(len(X))]
    beta = np.linalg.lstsq(A[ok], y[ok], rcond=None)[0]
    good = np.isfinite(X).all(1)
    return beta, pd.Series(A[good] @ beta, index=idx[good])


def switch_curves(t):
    """Lick time against trial number around each delay switch: two lists (short to long, long to short)
    of arrays of 40 trials, 10 before and 30 after; unperturbed cue trials with a lick, nan otherwise."""
    c = t[t.cue]
    T = c.lick.where(~c.NoLick.astype(bool) & (c.stim == 0)).values
    d = c.DelayDuration.values
    up, down = [], []
    for k in np.where(np.diff(d) != 0)[0] + 1:
        w = np.full(40, np.nan)
        nxt = np.where(np.diff(d[k:]) != 0)[0]
        stop = min(k + 30, k + nxt[0] + 1 if len(nxt) else len(d))
        lo = max(0, k - 10)
        w[10 - (k - lo):10] = T[lo:k]
        w[10:10 + stop - k] = T[k:stop]
        (up if d[k] > d[k - 1] else down).append(w)
    return up, down
