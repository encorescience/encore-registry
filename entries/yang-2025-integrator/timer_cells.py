"""Single-cell measures of Yang et al. (2025): Methods, Single-cell analyses and Single-cell ramping
characterization. Every function takes one Session and returns one DataFrame row per unit."""
import multiprocessing as mp

import numpy as np
import pandas as pd
from scipy import stats

import timer_io as io
from timer_behaviour import seed

_ARGS = {}


def _call(i):
    f, items, kw = _ARGS["job"]
    return f(items[i], **kw)


def pmap(f, items, workers=4, **kw):
    """Map over sessions in forked processes; the sessions are shared, not copied."""
    _ARGS["job"] = (f, items, kw)
    with mp.get_context("fork").Pool(workers) as p:
        return p.map(_call, range(len(items)), chunksize=1)


def table(rows):
    rows = [r for r in rows if r is not None and len(r)]
    return pd.concat(rows, ignore_index=True)


def sess_rng(claim, s, step=0):
    """One generator per claim and session, spawned from the claim's seed."""
    return np.random.default_rng([seed(claim, step), int.from_bytes(s.name.encode(), "little") % (2 ** 32)])


def groups(s, mask):
    """Units grouped by their trial range: (unit indices, trial indices) under a trial mask."""
    for (a, b), g in s.units.groupby(["first", "last"]):
        k = np.arange(len(s.trials))
        yield g.index.values, np.where(mask & (k >= a) & (k <= b))[0]


def base(s, ui):
    return s.units.loc[ui, ["session", "mouse"]].assign(area=s.area)


# --- polynomial characterization of the ramp ---------------------------------------------------

def ramping(s, claim, step=0, repeats=10, dt=10):
    """Trials with lick at 1.25 to 1.5 s, more than 50; PSTH with a 200-ms causal boxcar (here on a 10-ms
    grid); halves; polynomials of order 1 to 8; the most frequent best order of 10 repeats, fitted
    to the PSTH of all trials for monotonicity and peak time.
    Reading i: mean PSTH of the trials, from the cue to their mean lick time.
    Reading ii: each trial counts only up to its lick; to the last time with 10 trials left."""
    t = s.trials
    m = (t.cue & (t.stim == 0) & (t.lick >= 1.25) & (t.lick < 1.5)).values
    if m.sum() <= 50:
        return None
    rng, out = sess_rng(claim, s, step), []
    C = np.cumsum(s.binned(-200, 1500, dt), axis=2)
    k = 200 // dt
    P = (np.concatenate([C[:, :, k - 1:k], C[:, :, k:]], 2)
         - np.concatenate([np.zeros_like(C[:, :, :1]), C[:, :, :-k]], 2)) / 0.2
    tg = np.arange(P.shape[2]) * dt / 1000
    for ui, tr in groups(s, m):
        if len(tr) <= 50:
            continue
        X, lk = P[np.ix_(ui, tr)], t.lick.values[tr]
        halves = [rng.permutation(len(tr)) for _ in range(repeats)]
        row = base(s, ui).assign(n=len(tr))
        for name in ("i", "ii"):
            if name == "i":
                w = np.ones((len(tr), len(tg)))
                nt = int(np.searchsorted(tg, lk.mean(), "right"))
            else:
                w = (tg[None] <= lk[:, None]).astype(float)
                nt = int((w.sum(0) >= 10).sum())
            x = np.linspace(-1, 1, nt)
            H = [np.vander(x, o + 1) for o in range(1, 9)]
            fit = [A @ np.linalg.pinv(A) for A in H]
            avg = lambda ix: np.einsum("utb,tb->ub", X[:, ix, :nt], w[ix, :nt]) / np.maximum(w[ix, :nt].sum(0), 1)
            best = []
            for p in halves:
                a, b = avg(p[:len(p) // 2]), avg(p[len(p) // 2:])
                best.append(np.argmin([((a @ F.T - b) ** 2).mean(1) for F in fit], axis=0))
            best = np.array(best)
            order = np.array([np.bincount(best[:, j], minlength=8).argmax() for j in range(len(ui))])
            full = avg(np.arange(len(tr)))
            y = np.array([fit[o] @ full[j] for j, o in enumerate(order)])
            d = np.array([np.polyval(np.polyder(np.linalg.pinv(H[o]) @ full[j]), x) for j, o in enumerate(order)])
            pk = tg[y.argmax(1)]
            row[f"order_{name}"] = order + 1
            row[f"mono_{name}"] = (d > 0).all(1) | (d < 0).all(1)
            row[f"edge_{name}"] = (pk <= 0.1 + 1e-9) | (pk >= tg[nt - 1] - 0.1 - 1e-9)
        out.append(row)
    return table(out) if out else None


# --- temporal warping --------------------------------------------------------------------------

def warping(s, claim, step=0, n_boot=1000, min_trials=200, shuffle=False):
    """Across-trial variance of the spike rate in five 200-ms windows after the cue, original and with
    spike times scaled by 1 s / lick time; p is the fraction of bootstraps (trials) whose reduction is
    not above 0. `raw`: warped spikes per 200 warped ms, as the Methods' formula gives. `rate`: divided
    by the real time each warped window spans, so that warping keeps the rate. shuffle: each trial is
    warped with the lick time of another trial, a reference for a reduction that owes nothing to scaling."""
    t, out = s.trials, []
    ctrl = (t.cue & (t.stim == 0) & t.lick.notna() & ~t.NoLick.astype(bool)).values
    sets = {"a": ctrl & (t.lick >= t.DelayDuration).values, "b": ctrl}
    rng = sess_rng(claim, s, step)
    lk = t.lick.values * 1000
    if not len(s.units):
        return None
    ok = np.isfinite(lk) & (lk < 5000)
    lk = np.where(ok, lk, np.nan)
    if shuffle:
        i = np.where(ok & ctrl)[0]
        lk[i] = lk[rng.permutation(i)]
    O = np.stack([s.window(200 * i, 200 * i + 200) for i in range(5)], 2) / 0.2
    W = np.stack([s.window(lk * i / 5, lk * (i + 1) / 5) for i in range(5)], 2) / 0.2
    R = W / (lk / 1000)[None, :, None]
    for key, m in sets.items():
        for ui, tr in groups(s, m & ok):
            if len(tr) <= min_trials:
                continue
            w = rng.multinomial(len(tr), np.ones(len(tr)) / len(tr), n_boot).astype(np.float32)
            n = len(tr)

            def var(Z, w):
                Z = Z[np.ix_(ui, tr)].transpose(1, 0, 2).reshape(n, -1)
                return ((w @ Z ** 2) / n - (w @ Z / n) ** 2).reshape(len(w), len(ui), 5).mean(2)
            one = np.ones((1, n), np.float32)
            row = base(s, ui).assign(trials=key, n=n)
            for name, Z in (("raw", W), ("rate", R)):
                row[f"p_{name}"] = (var(O, w) - var(Z, w) <= 0).mean(0)
                row[f"red_{name}"] = (var(O, one) - var(Z, one))[0]
            out.append(row)
    return table(out) if out else None


def absolute_time(s, rng, width=50, stop=5000):
    """A session whose cells code time from the cue only: Poisson spikes at each unit's mean rate by time from
    the cue, taken over the control trials that have not licked yet; the lick times are the real ones."""
    t, n = s.trials, len(s.trials)
    m = (t.cue & (t.stim == 0) & t.lick.notna() & ~t.NoLick.astype(bool)).values
    X, e = s.binned(0, stop, width), np.arange(width, stop + 1, width) / 1000
    w = m[:, None] & (e[None] <= t.lick.values[:, None])
    p = s.present[:, :, None] & w[None]
    rate = (X * p).sum(1) / np.maximum(p.sum(1), 1)
    k = rng.poisson(rate[:, None, :] * (s.present & m[None])[..., None])
    row = np.repeat(np.arange(k.size), k.ravel())
    ut, b = np.divmod(row, k.shape[2])
    ms = b * width + rng.integers(0, width, len(b))
    o = np.lexsort((ms, ut))
    r = io.subset(s, np.ones(len(s.units), bool))
    r.t, r.ptr = ms[o].astype(np.int16), np.r_[0, np.cumsum(np.bincount(ut, minlength=len(s.units) * n))]
    return r


def warping_absolute(s, claim, step=0):
    """`warping` on the absolute-time version of a session: what the measure gives where nothing scales."""
    return warping(absolute_time(s, sess_rng(claim, s, step + 2)), claim, step) if len(s.units) else None


# --- rank correlations before the cue ----------------------------------------------------------

def zrank(x):
    r = stats.rankdata(x, axis=-1)
    r = r - r.mean(-1, keepdims=True)
    sd = np.sqrt((r ** 2).sum(-1, keepdims=True))
    return r / np.where(sd == 0, np.inf, sd)


def upcoming(s, claim, windows, step=0, n_shuf=1000, min_trials=100):
    """Spearman correlation of the rate in each window with the upcoming lick time, against trial
    shuffles; control trials with lick after 1 s. `two`: |rho| above the 95th percentile of |shuffled|.
    `pos` and `neg`: rho beyond the one-sided 5% point of the shuffles."""
    t, out = s.trials, []
    m = (t.cue & (t.stim == 0) & (t.lick > 1) & ~t.NoLick.astype(bool)).values
    rng = sess_rng(claim, s, step)
    if not len(s.units):
        return None
    C = [s.window(a, b) for a, b in windows]
    for ui, tr in groups(s, m):
        if len(tr) <= min_trials:
            continue
        y = zrank(t.lick.values[tr])
        null_y = np.array([rng.permutation(y) for _ in range(n_shuf)])
        for j, X in enumerate(C):
            z = zrank(X[np.ix_(ui, tr)])
            r, null = z @ y, z @ null_y.T
            q = np.sort(null, 1)
            qa = np.quantile(np.abs(null), 0.95, axis=1)
            out.append(base(s, ui).assign(window=j, n=len(tr), rho=r, two=np.abs(r) > qa,
                                          pos=r > q[:, int(.95 * n_shuf)], neg=r < q[:, int(.05 * n_shuf)]))
    return table(out) if out else None


def partial(rp, ru, pu):
    return (rp - ru * pu) / np.sqrt((1 - ru ** 2) * (1 - pu ** 2))


def previous_pairs(t, rewarded=True):
    """Indices of control trials whose previous cue trial was rewarded, with a lick after 1 s, and the
    previous lick time (Methods, Single-cell analyses, paragraph 5)."""
    c = t[t.cue]
    prev, rew = c.lick.shift(1), c.Rewarded.astype(bool).shift(1, fill_value=False)
    k = (c.stim == 0) & (c.lick > 1) & ~c.NoLick.astype(bool) & prev.notna() & (rew if rewarded else ~rew)
    return c.index.values[k.values], prev[k].values, c.lick[k].values


def previous(s, claim, windows, others, step=0, n_iter=1000, min_trials=50):
    """Partial Spearman correlation of the rate with the previous lick time given the upcoming one,
    against (shuffle) trials shuffled and (session) the lick times of other sessions, laid on this
    session's trials from a random start. `others`: list of (day, previous, upcoming)."""
    t, out = s.trials, []
    idx, P, U = previous_pairs(t)
    rng = sess_rng(claim, s, step)
    if not len(s.units) or len(idx) <= min_trials:
        return None
    C = [s.window(a, b) for a, b in windows]
    for ui, tr in groups(s, np.isin(np.arange(len(t)), idx)):
        n = len(tr)
        if n <= min_trials:
            continue
        sel = np.isin(idx, tr)
        zp, zu = zrank(P[sel]), zrank(U[sel])
        pool = [o for o in others if o[0] != s.day and len(o[1]) >= n]
        if not pool:
            continue
        NP, NU, SP, SU = [], [], [], []
        for _ in range(n_iter):
            q = rng.permutation(n)
            NP.append(zp[q]); NU.append(zu[q])
            o = pool[rng.integers(len(pool))]
            a = rng.integers(len(o[1]) - n + 1)
            SP.append(o[1][a:a + n]); SU.append(o[2][a:a + n])
        NP, NU, SP, SU = np.array(NP), np.array(NU), zrank(np.array(SP)), zrank(np.array(SU))
        for j, X in enumerate(C):
            z = zrank(X[np.ix_(ui, tr)])
            r = partial(z @ zp, z @ zu, zp @ zu)
            row = base(s, ui).assign(window=j, n=n, rho=r)
            for name, A, B in (("shuffle", NP, NU), ("session", SP, SU)):
                null = partial(z @ A.T, z @ B.T, (A * B).sum(1)[None])
                row[f"two_{name}"] = np.abs(r) > np.quantile(np.abs(null), 0.95, axis=1)
                row[f"pos_{name}"] = r > np.quantile(null, 0.95, axis=1)
            out.append(row)
    return table(out) if out else None


# --- photostimulation --------------------------------------------------------------------------

def photo_effect(s, code, onset, a=50, b=250, min_trials=10, stop_lick=True):
    """Two-sided rank-sum test of the spike count a to b ms after photostimulation onset (ms from the
    cue), control against stimulated trials; trials with a lick before onset left out; more than
    `min_trials` trials per condition. `rate_ctrl` and `rate_all` allow both readings of the 1-Hz rule
    (Methods: mean rate in the window; legends of Figs. 4c and 5e: in control trials)."""
    t = s.trials
    k = t.cue & ~(t.lick < onset / 1000) if stop_lick else t.cue
    X = s.window(onset + a, onset + b)
    out = []
    for ui, tr in groups(s, (k & ((t.stim == 0) | (t.stim == code))).values):
        st = t.stim.values[tr] == code
        c, p = X[np.ix_(ui, tr[~st])], X[np.ix_(ui, tr[st])]
        if min(c.shape[1], p.shape[1]) <= min_trials:
            continue
        pv = stats.mannwhitneyu(c, p, axis=1, alternative="two-sided", method="asymptotic").pvalue
        w = (b - a) / 1000
        out.append(base(s, ui).assign(p=np.where(np.isfinite(pv), pv, 1.0), rate_ctrl=c.mean(1) / w, rate_stim=p.mean(1) / w,
                                      rate_all=np.concatenate([c, p], 1).mean(1) / w, n_stim=st.sum(),
                                      cell_type=s.units.cell_type.values[ui]))
    return table(out) if out else None


def effect_counts(df, rate="rate_ctrl", min_rate=1.0):
    d = df[df[rate] > min_rate]
    sig = d.p < 0.05
    return dict(n=len(d), mice=d.mouse.nunique(), inhibited=int((sig & (d.rate_stim < d.rate_ctrl)).sum()),
                excited=int((sig & (d.rate_stim > d.rate_ctrl)).sum()))


def boot_mean(df, col, rng, n=1000):
    """Hierarchical bootstrap (mice, sessions, units) of the mean of a unit column."""
    tree = {m: [x[col].values.astype(float) for _, x in g.groupby("session")] for m, g in df.groupby("mouse")}
    mice, out = list(tree.values()), np.empty(n)
    for i in range(n):
        k = tot = 0
        for a in rng.integers(0, len(mice), len(mice)):
            x = mice[a]
            for b in rng.integers(0, len(x), len(x)):
                v = x[b]
                k += v[rng.integers(0, len(v), len(v))].sum()
                tot += len(v)
        out[i] = k / tot
    return out


def clock_check(s, lo=200, hi=600, ridge=1.0):
    """Do the spikes and the trial table share trials and the cue? (1) Leave-one-out ridge prediction of
    lick time from the counts 0.2 to 0.6 s after the cue: its correlation with lick time, against the
    same with the lick times moved by 10 or more trials. (2) Change of the summed count from 200 ms before the
    cue to 200 ms after it, signed-rank p."""
    t = s.trials
    u = np.where(s.present.mean(1) >= 0.8)[0]
    if len(u) < 2:
        return dict(name=s.name, area=s.area, units=len(u), r=np.nan, p=np.nan, cue=np.nan)
    k = np.where((t.cue & (t.stim == 0) & (t.lick > 0.6) & (t.lick < 5)).values & s.present[u].all(0))[0]
    X, y = np.sqrt(s.window(lo, hi)[np.ix_(u, k)]).T, np.log(t.lick.values[k])
    X = (X - X.mean(0)) / np.maximum(X.std(0), 1e-6)
    H = X @ np.linalg.solve(X.T @ X + ridge * len(k) * np.eye(len(u)), X.T) + 1 / len(k)
    h = np.diag(H)[:, None]
    n = len(k)
    Y = np.stack([np.roll(y, j) for j in np.r_[0, np.arange(10, n - 10)]], 1)
    P = (H @ Y - h * Y) / (1 - h)
    P, Z = P - P.mean(0), Y - Y.mean(0)
    r = (P * Z).sum(0) / np.sqrt((P ** 2).sum(0) * (Z ** 2).sum(0))
    d = (s.window(0, 200) - s.window(-200, 0))[np.ix_(u, k)].sum(0)
    return dict(name=s.name, area=s.area, units=len(u), r=r[0], p=(1 + np.sum(r[1:] >= r[0])) / len(r), cue=stats.wilcoxon(d).pvalue)
