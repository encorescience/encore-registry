"""Single-session analyses of Yang et al. (2025): Methods, Single-session analyses.

Sessions with more than 300 trials and at least five units; activity in 50-ms bins from 1 s before the
cue; activity after the first lick is not used. "Activity at time t" is the 50-ms bin that ends at t, so
0.6 s is the last bin before a perturbation and 1.25 s the first after a 0.6-s one (the paper's time
points in Extended Data Figs. 7 and 8). `smooth=4` averages the four bins up to t (the 200-ms causal boxcar of
the paper's PSTHs) and is run as the second reading, because the Methods do not say whether single-trial
activity was smoothed.
Units present in at least 80% of the trials are used, on the trials all of them cover (a standard choice).
Modes: as in timer_pop, per session, from 50 random unperturbed trials; the rest are projected. The
projection is divided by its standard deviation over control time points from cue to lick (Methods,
two-dimensional plots); for ramp-mode levels the mean over 0.2 s before the cue is subtracted.
Decoder: kNN, k = 30, Mahalanobis distance on the principal components that explain 90% of variance, 100
random unperturbed test trials and all perturbed ones, the other unperturbed trials for training.
"""
import numpy as np
from scipy import stats

import timer_behaviour as B
import timer_cells as C

BW, START, STOP = 0.05, -1.0, 3.5
TB = np.round(np.arange(START + BW, STOP + 1e-9, BW), 3)     # end of each bin, s from the cue
MAX_LICK = 5.0
K = 30


def at(t):
    return int(np.argmin(np.abs(TB - t)))


def causal(X, k):
    if k <= 1:
        return X
    c = np.cumsum(np.concatenate([np.zeros_like(X[..., :1]), X], -1), -1)
    n = np.minimum(np.arange(1, X.shape[-1] + 1), k)
    lo = np.arange(1, X.shape[-1] + 1) - n
    return (c[..., 1:] - c[..., lo]) / n


def prepare(s, trials=None, smooth=1, code=2):
    """Rates (units x trials x bins) and trial table of one session; None when it does not qualify."""
    t = s.trials if trials is None else trials
    if len(t) <= 300 or len(s.units) < 5:
        return None
    u = np.where(s.present.mean(1) >= 0.8)[0]
    if len(u) < 5:
        return None
    ok = s.present[u].all(0) & t.cue.values
    lick = t.lick.where(~t.NoLick.astype(bool)).values
    X = causal(s.binned(-1000, 3500, 50)[u] / BW, smooth)
    ctrl = ok & (t.stim.values == 0) & (lick <= MAX_LICK)
    return dict(name=s.name, mouse=s.mouse, day=s.day, area=s.area, X=X, lick=lick, ctrl=np.where(ctrl)[0],
                stim=np.where(ok & (t.stim.values == code) & ~(lick < 0.6))[0], ok=ok, nu=len(u), t=t, smooth=smooth, u=u,
                win=[(s.window(lick * 1000 - a, lick * 1000 - b)[u] / 0.3) for a, b in ((500, 200), (800, 500))]
                + [s.window(0, 300)[u] / 0.3, s.window(-1000, 0)[u]])


def rng_of(p, claim, step=0):
    return np.random.default_rng([B.seed(claim, step), int.from_bytes(p["day"].encode(), "little") % 2 ** 32])


def modes(p, rng, history=False):
    """Ramp, middle and cue mode vectors (and the trial-history mode) from 50 control trials, and the rest."""
    lick = p["lick"]
    pool = p["ctrl"][(lick[p["ctrl"]] >= 1) & (lick[p["ctrl"]] < 3)]
    d = rng.choice(pool, min(50, len(pool) // 2), replace=False)
    base = p["win"][3][:, d].mean(1)
    out = []
    for k in range(3):
        v = np.nanmean(p["win"][k][:, d], 1) - base
        for w in out:
            v = v - (v @ w) * w
        out.append(v / np.linalg.norm(v))
    if history:
        _, pred = B.fit_history(p["t"])
        pr = pred.reindex(p["t"].index).values
        h = p["ctrl"][np.isfinite(pr[p["ctrl"]])]
        out.append((h, pr, np.intersect1d(d, h)))
    return out, np.setdiff1d(p["ctrl"], d)


def history_projection(p, h, pr, d, rng, twofold=False):
    """Amplitude 0 to 1 s before the cue along the trial-history mode, defined on the 50 trials `d` that
    define the other modes (Methods, Dimensionality reduction, paragraph 4) and applied to the rest. twofold: each
    half of all trials is projected on the mode of the other half and z-scored, as the two modes differ in scale. The sign is set so that higher activity goes with
    earlier predicted licks, as in the paper's figures."""
    amp = np.full(len(p["lick"]), np.nan)
    q = rng.permutation(h)
    for a, b in (((q[::2], q[1::2]), (q[1::2], q[::2])) if twofold else ((d, np.setdiff1d(h, d)),)):
        v = -C.zrank(p["win"][3][:, a]) @ C.zrank(pr[a])
        y = v / np.linalg.norm(v) @ p["win"][3][:, b]
        amp[b] = (y - y.mean()) / y.std() if twofold else y
    return amp


def ramp_projection(p, v, subtract=True):
    """Projection on one mode in control SD units, trials x bins; nan after the lick."""
    Y = np.einsum("u,utb->tb", v, p["X"])
    lk = np.where(np.isfinite(p["lick"]), p["lick"], np.inf)
    Y = np.where(TB[None] <= lk[:, None] + 1e-9, Y, np.nan)
    k = (TB > 0)
    Y = Y / np.nanstd(Y[p["ctrl"]][:, k])
    if subtract:
        b = (TB > -0.2 + 1e-9) & (TB <= 1e-9)
        Y = Y - np.nanmean(Y[p["ctrl"]][:, b])
    return Y


def faded_plane(s, p, vec, trials, tau, floor, rng, onset=0.6):
    """Plane coordinates (trials x bins x modes) of control trials whose spikes are thinned from the onset on, each kept with
    probability exp(-(time since the onset) / tau), but not below `floor`: activity that decays towards zero, or drops and
    then holds, and does not rewind. A tool of this
    notebook, not of the paper; scaled by the control SD of the real activity, as ramp_projection does."""
    N = s.binned(-1000, 3500, 50)[p["u"]]
    keep = np.maximum(np.exp(-np.clip(TB - BW / 2 - onset, 0, None) / tau), floor)
    N = rng.binomial(N[:, trials].astype(int), keep[None, None]).astype(np.float32)
    X = causal(N / BW, p["smooth"])
    lk = np.where(np.isfinite(p["lick"]), p["lick"], np.inf)
    out = []
    for v in vec:
        Y = np.einsum("u,utb->tb", v, p["X"])[p["ctrl"]]
        Y = np.where(TB[None] <= lk[p["ctrl"]][:, None] + 1e-9, Y, np.nan)
        Z = np.where(TB[None] <= lk[trials][:, None] + 1e-9, np.einsum("u,utb->tb", v, X), np.nan)
        out.append(Z / np.nanstd(Y[:, TB > 0]))
    return np.stack(out, 2)


def decode(p, test_ctrl, test, stop=3.0):
    """Decoded time to lick (trials in `test` x bins up to `stop`)."""
    train = np.setdiff1d(p["ctrl"], test_ctrl)
    X, lick = p["X"], p["lick"]
    m = TB[None] <= lick[train][:, None]
    A = X[:, train].transpose(1, 2, 0)[m]
    T = (lick[train][:, None] - TB[None])[m]
    mu = A.mean(0)
    ev, E = np.linalg.eigh(np.cov((A - mu).T))
    ev, E = ev[::-1], E[:, ::-1]
    k = int(np.searchsorted(np.cumsum(ev) / ev.sum(), 0.9) + 1)
    W = (E[:, :k] / np.sqrt(ev[:k])).astype(np.float32)
    A = (A - mu).astype(np.float32) @ W
    nb = at(stop) + 1
    Q = ((X[:, test][:, :, :nb].transpose(1, 2, 0) - mu).astype(np.float32) @ W).reshape(-1, k)
    a2, out = (A ** 2).sum(1), np.empty(len(Q))
    T = T.astype(np.float32)
    for i in range(0, len(Q), 1000):
        q = Q[i:i + 1000]
        D = a2[None] - 2 * q @ A.T
        out[i:i + 1000] = T[np.argpartition(D, K, axis=1)[:, :K]].mean(1)
    return out.reshape(len(test), nb)


def analyse(s, claim, code=2, step=0, smooth=1, trials=None, dec=True, fades=()):
    """Everything the perturbation claims need from one session: ramp activity and decoded time of
    perturbed trials and of 100 control test trials, on the same bins. fades: (time constant in s, floor) pairs for faded_plane."""
    p = prepare(s, trials, smooth, code)
    if p is None or len(p["stim"]) < 5 or len(p["ctrl"]) < 200:
        return None
    rng = rng_of(p, claim, step)
    vec, rest = modes(p, rng)
    test = rng.choice(rest, 100, replace=False)
    out = dict(name=s.name, mouse=s.mouse, nu=p["nu"], lick_c=p["lick"][test], lick_s=p["lick"][p["stim"]])
    nb = at(3.0) + 1
    Y = ramp_projection(p, vec[0])
    out["ramp_c"], out["ramp_s"] = Y[test][:, :nb], Y[p["stim"]][:, :nb]
    raw = [ramp_projection(p, v, False) for v in vec[:2]]
    out["plane_c"] = np.stack([y[rest][:, :nb] for y in raw], 2)
    out["plane_s"] = np.stack([y[p["stim"]][:, :nb] for y in raw], 2)
    for j, f in enumerate(fades):
        out.setdefault("plane_f", {})[f] = faded_plane(s, p, vec[:2], rest, *f, rng_of(p, claim, step + 2 + j))[:, :nb]
    if dec:
        T = decode(p, test, np.r_[test, p["stim"]])
        L = np.r_[out["lick_c"], out["lick_s"]]
        T = np.where(TB[None, :nb] <= np.where(np.isfinite(L), L, np.inf)[:, None], T, np.nan)
        out["dec_c"], out["dec_s"] = T[:100], T[100:]
        g = out["lick_c"] > 0.6
        out["decodability"] = np.corrcoef(T[:100][g, at(0.6)], out["lick_c"][g])[0, 1]
    return out


def colcorr(A, y):
    """Pearson's correlation of each column of A with y over the rows where A is present."""
    m = np.isfinite(A) & np.isfinite(y)[:, None]
    n = m.sum(0)
    A0, Y0 = np.where(m, A, 0), np.where(m, y[:, None], 0)
    a, b = A0 - m * (A0.sum(0) / np.maximum(n, 1)), Y0 - m * (Y0.sum(0) / np.maximum(n, 1))
    d = np.sqrt((a ** 2).sum(0) * (b ** 2).sum(0))
    return np.where((n >= 5) & (d > 0), (a * b).sum(0) / np.where(d > 0, d, 1), np.nan)


def bootstrap(res, rng, n=1000, after_lick=None):
    """Hierarchical bootstrap over mice, sessions, trials. In each iteration every perturbed trial with a
    lick is paired with the control test trial of its session whose decoded time at 0.6 s is closest
    (Methods, Single-session analyses, paragraph 3). Returns, per iteration and bin: matched control and
    perturbed means of decoded time and ramp activity over the pooled trials, and the mean over sessions of
    the correlation of decoded with actual lick time. after_lick=0 gives decoded time the value 0 from the
    lick on, for both kinds of trial, so that a bin does not lose its fast trials."""
    fill = (lambda x: x) if after_lick is None else (lambda x: np.where(np.isfinite(x), x, after_lick))
    i0, nb = at(0.6), at(3.0) + 1
    tree = {}
    for r in res:
        k, c = np.where((r["lick_s"] > 0.6) & (r["lick_s"] <= MAX_LICK))[0], np.where(r["lick_c"] > 0.6)[0]
        tree.setdefault(r["mouse"], {})[r["name"]] = dict(
            ds=fill(r["dec_s"][k]), rs=r["ramp_s"][k], ls=r["lick_s"][k], dc=fill(r["dec_c"][c]), rc=r["ramp_c"][c], lc=r["lick_c"][c])
    sizes = {m: {d: len(a["ls"]) for d, a in v.items()} for m, v in tree.items()}
    out = {k: np.full((n, nb), np.nan) for k in ("dec_c", "dec_s", "ramp_c", "ramp_s", "corr_c", "corr_s")}
    with np.errstate(all="ignore"):
        import warnings
        warnings.simplefilter("ignore")
        for it, parts in enumerate(B.draws(sizes, rng, n)):
            acc, cs, cc = [[], [], [], []], [], []
            for m, d, ix in parts:
                a = tree[m][d]
                jc = rng.integers(0, len(a["lc"]), len(a["lc"]))
                j = jc[np.abs(a["ds"][ix, i0][:, None] - a["dc"][jc, i0][None]).argmin(1)]
                for q, v in zip(acc, (a["dc"][j], a["ds"][ix], a["rc"][j], a["rs"][ix])):
                    q.append(v)
                cs.append(colcorr(a["ds"][ix], a["ls"][ix]))
                cc.append(colcorr(a["dc"][jc], a["lc"][jc]))
            for k, q in zip(("dec_c", "dec_s", "ramp_c", "ramp_s"), acc):
                out[k][it] = np.nanmean(np.concatenate(q), 0)
            out["corr_s"][it], out["corr_c"][it] = np.nanmean(cs, 0), np.nanmean(cc, 0)
    return out


def return_time(b, reading, offset=1.2):
    """Time after the perturbation's end (s), per bootstrap iteration; nan when it never happens by 3 s.
    b: mean decoded time of perturbed trials is back at or below its value at 0.6 s.
    a: the perturbed minus control difference stops changing (its change over two bins is within 10% of the
    control's own change over them)."""
    e = at(offset)
    if reading == "b":
        ok = b["dec_s"][:, e:] <= b["dec_s"][:, at(0.6)][:, None]
    else:
        d = b["dec_s"] - b["dec_c"]
        ok = np.abs(d[:, e:] - d[:, e - 2:-2]) <= 0.1 * np.abs(b["dec_c"][:, e:] - b["dec_c"][:, e - 2:-2])
    return np.where(ok.any(1), TB[e + ok.argmax(1)] - offset, np.nan)


def recovery(r, times=(0.6, 0.9, 1.25)):
    """Per session, perturbed trials with activity at the third time: across-trial correlation of ramp
    activity between the first time and the other two, mean change from the first to the third."""
    a, b, c = (r["ramp_s"][:, at(t)] for t in times)
    k = np.isfinite(a) & np.isfinite(b) & np.isfinite(c)
    if k.sum() < 5:
        return None
    f = lambda x, y: np.corrcoef(x, y)[0, 1] if x.std() > 0 and y.std() > 0 else np.nan
    return dict(session=r["name"], mouse=r["mouse"], units=r["nu"], n=int(k.sum()), r_during=f(a[k], b[k]), r_after=f(a[k], c[k]),
                diff_after=(c[k] - a[k]).mean(), before=a[k].mean(), during=b[k].mean(), after=c[k].mean())


def slope_correlation(r, level=2.0, end=1.2):
    """Extended Data Fig. 8d: rise over the first 0.6 s / 0.6 s against the rise from the end of silencing
    to the first bin where ramp activity reaches `level`, per second."""
    Y = r["ramp_s"]
    pre = (Y[:, at(0.6)] - Y[:, at(0.0)]) / 0.6
    e = at(end)
    x, y = [], []
    for i in range(len(Y)):
        k = np.where(Y[i, e + 1:] >= level)[0]
        if np.isfinite(pre[i]) and np.isfinite(Y[i, e]) and len(k) and Y[i, e] < level:
            x.append(pre[i])
            y.append((Y[i, e + 1 + k[0]] - Y[i, e]) / (BW * (k[0] + 1)))
    return (np.corrcoef(x, y)[0, 1] if len(x) >= 5 else np.nan), len(x)


def signed_rank(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    return len(x), np.median(x), x.mean(), stats.wilcoxon(x).pvalue


# --- simultaneous ALM and striatal recordings --------------------------------------------------

def time_to_75(Y, lick):
    """Time after the cue at which each trace first reaches 75% of its maximum between cue and lick."""
    out = np.full(len(Y), np.nan)
    k = TB > 0
    for i in range(len(Y)):
        y = Y[i, k & (TB <= lick[i] + 1e-9)]
        y = y[np.isfinite(y)]
        if len(y) >= 4 and y.max() > 0:
            out[i] = TB[k][np.where(y >= 0.75 * y.max())[0][0]]
    return out


def coupled(pair, claim, step=0, smooth_ramp=4, smooth_dec=1, n_boot=1000, twofold=False, shifts=0):
    """One simultaneous session: decoded-time correlation between areas against trial shuffle, ramp-slope
    correlation, history amplitude against striatal slope, and time to 75% of the mean ramp activity.
    t75_alm, t75_str: mean trace of the trials with a lick later than the session's median, up to the median, so
    that the same trials make up the whole trace (an assumption: the legend of Extended Data Fig. 4k does not say
    which trials are averaged). shifts: number of circular shifts by 10 trials or more (evenly spaced) of the history amplitude
    against the slope; the same bootstrap test on them gives the share of sessions expected to pass without a trial-by-trial
    relation, slow drifts kept. t75_all: mean trace of all trials, each up to its lick, up to the median lick."""
    a, b = pair
    pa, pb = prepare(a, smooth=smooth_dec), prepare(b, smooth=smooth_dec)
    if pa is None or pb is None:
        return None
    rng = rng_of(pa, claim, step)
    ctrl = np.intersect1d(pa["ctrl"], pb["ctrl"])
    pa["ctrl"] = pb["ctrl"] = ctrl
    if len(ctrl) < 200:
        return None
    test = rng.choice(ctrl, 100, replace=False)
    lick = pa["lick"]
    D = [decode(p, test, test) for p in (pa, pb)]
    nb = D[0].shape[1]
    inside = (TB[None, :nb] > 0) & (TB[None, :nb] <= lick[test][:, None])
    dec = [np.corrcoef(d[lick[test] > 0.6, at(0.6)], lick[test][lick[test] > 0.6])[0, 1] for d in D]

    def pooled(ix, jx):
        m = inside[ix] & inside[jx]
        return np.corrcoef(D[0][ix][m], D[1][jx][m])[0, 1]
    n = len(test)
    obs = pooled(np.arange(n), np.arange(n))
    boot, shuf = np.empty(n_boot), np.empty(n_boot)
    for i in range(n_boot):
        ix = rng.integers(0, n, n)
        boot[i], shuf[i] = pooled(ix, ix), pooled(ix, rng.permutation(ix))
    # ramp slopes and history amplitude on the trials not used for the modes
    qa, qb = (prepare(x, smooth=smooth_ramp) for x in (a, b))
    qa["ctrl"] = qb["ctrl"] = ctrl
    va, rest = modes(qa, rng, history=True)
    state = np.random.default_rng([B.seed(claim, step), 7])
    vb, restb = modes(qb, state)
    use = np.intersect1d(rest, restb)
    Ya, Yb = ramp_projection(qa, va[0]), ramp_projection(qb, vb[0])
    ta, tb = time_to_75(Ya[use], lick[use]), time_to_75(Yb[use], lick[use])
    amp = history_projection(qa, *va[3], rng, twofold)[use]

    def boot_r(x, y):
        k = np.where(np.isfinite(x) & np.isfinite(y))[0]
        r = np.corrcoef(x[k], y[k])[0, 1]
        ix = k[rng.integers(0, len(k), (n_boot, len(k)))]
        X, Z = x[ix], y[ix]
        X, Z = X - X.mean(1, keepdims=True), Z - Z.mean(1, keepdims=True)
        return r, (X * Z).sum(1) / np.sqrt((X ** 2).sum(1) * (Z ** 2).sum(1)), len(k)
    rs, bs, ns = boot_r(ta, tb)
    rh, bh, nh = boot_r(amp, tb)
    rha, bha, _ = boot_r(amp, ta)
    null = {}
    if shifts:
        own = rng_of(pa, claim, step + 1)
        ok = np.isfinite(amp) & np.isfinite(tb)
        x, y = amp[ok], tb[ok]
        R, P = [], []
        for h in np.unique(np.linspace(10, len(x) - 10, shifts).astype(int)):
            z = np.roll(y, h)
            R.append(np.corrcoef(x, z)[0, 1])
            ix = own.integers(0, len(x), (n_boot, len(x)))
            X, Z = x[ix], z[ix]
            X, Z = X - X.mean(1, keepdims=True), Z - Z.mean(1, keepdims=True)
            P.append(np.mean((X * Z).sum(1) >= 0))
        R, P = np.array(R), np.array(P)
        null = dict(shift_neg=np.mean(P < .05), shift_pos=np.mean(P > .95), p_shift=(1 + np.sum(R <= rh)) / (1 + len(R)),
                    p_shift_pos=(1 + np.sum(R >= rh)) / (1 + len(R)))
    med = np.median(lick[use])
    with np.errstate(all="ignore"):
        ma, mb = np.nanmean(Ya[use][lick[use] > med], 0), np.nanmean(Yb[use][lick[use] > med], 0)
        t75 = [time_to_75(y[None], np.array([med]))[0] for y in (ma, mb)]
        t75all = [time_to_75(np.nanmean(Y[use], 0)[None], np.array([med]))[0] for Y in (Ya, Yb)]
    return dict(day=a.day, mouse=a.mouse, units_alm=pa["nu"], units_str=pb["nu"], dec_alm=dec[0], dec_str=dec[1], r_dec=obs,
                shuf_lo=np.quantile(shuf, .025), shuf_hi=np.quantile(shuf, .975), p_dec=np.mean(boot - shuf <= 0),
                r_slope=rs, p_slope=np.mean(bs <= 0), r_hist=rh, p_hist=np.mean(bh >= 0), r_hist_alm=rha, p_hist_alm=np.mean(bha >= 0),
                n=ns, t75_alm=t75[0], t75_str=t75[1], t75_all_alm=t75all[0], t75_all_str=t75all[1], t75_trial_alm=np.nanmedian(ta), t75_trial_str=np.nanmedian(tb), **null)


# --- vector fields in the ramp-middle plane ----------------------------------------------------

def vector_angles(r, onset=0.6, size=0.5, min_points=1, sham=None, backwards=False, fade=None):
    """Extended Data Fig. 11, one session: angles (degrees) between control and inhibition vectors, and
    between the inhibition vector and the direction to zero, for each spatial bin with both vectors.
    The control field needs 30 points or more (Methods, Single-session analyses, paragraph 4: "if the spatial
    bin contained more than 30 data points"; legend: "black arrows ... for states with more than 30 data points");
    min_points is the minimum for the inhibition field, for which neither gives one.
    sham: a generator; control trials without inhibition then stand in for the inhibited ones, as many as there
    are, which shows the angle that noise alone gives where nothing is changed. backwards: the steps of the
    stand-in trials are then taken in reverse order of time, a perfect rewind that the measure should put near
    180 degrees. fade: the stand-in trials are the ones faded towards zero with this (time constant, floor) (faded_plane)."""
    pc, ps = r["plane_c"], r["plane_s"]
    if sham is not None:
        q = sham.permutation(np.flatnonzero(np.isfinite(pc[:, at(onset + 0.05)]).all(1)))[:len(ps)]
        ps, pc = (pc if fade is None else r["plane_f"][fade])[q], np.delete(pc, q, 0)
    def field(P, k0, k1):
        a, b = P[:, k0:k1], P[:, k0 + 1:k1 + 1]
        m = np.isfinite(a).all(2) & np.isfinite(b).all(2)
        return a[m], (b - a)[m]
    c0, c1 = at(0.05), pc.shape[1] - 1
    xc, vc = field(pc, c0, c1)
    xs, vs = field(ps, at(onset + 0.1) + 1, at(onset + 0.4))
    if backwards:
        xs, vs = xs + vs, -vs
    kc, ks = np.floor(xc / size).astype(int), np.floor(xs / size).astype(int)
    out = []
    for q in np.unique(ks, axis=0):
        i, j = (kc == q).all(1), (ks == q).all(1)
        if i.sum() <= 30 or j.sum() < min_points:
            continue
        a, b, z = vc[i].mean(0), vs[j].mean(0), -(q + 0.5) * size
        if not (a.any() and b.any()):
            continue
        ang = lambda u, v: np.degrees(np.arccos(np.clip(u @ v / np.linalg.norm(u) / np.linalg.norm(v), -1, 1)))
        if ang(a, z) < 30:
            continue
        out.append((ang(a, b), ang(b, z), 180 - ang(a, b), int(j.sum())))
    return np.array(out).reshape(-1, 4)



# --- when was the light on? ----------------------------------------------------------------------

ONSETS = np.round(np.arange(-1.5, 1.81, 0.1), 1)
DURATIONS = (0.3, 0.6, 0.9, 1.2)


def light_times(s, left=0.15, width=100):
    """For each cue trial with a photostimulation code in an ALM file, the onset (s from the cue) and duration
    at which a drop of the summed ALM rate to `left` of the control mean is most likely (Poisson), and the log
    likelihood gain over no drop. A tool of this notebook, not of the paper; it is checked on the sessions whose
    codes give the time of the light."""
    t = s.trials
    u = s.present.mean(1) >= 0.8
    if u.sum() < 5:
        return None
    X = s.binned(-1500, 3000, width)[u].sum(0)
    e = np.round(np.arange(-1.5, 3.0 - 1e-9, width / 1000), 2)
    m = X[(t.cue & (t.stim == 0)).values].mean(0)
    k = np.flatnonzero((t.cue & (t.stim > 0)).values)
    grid = [(a, d) for a in ONSETS for d in DURATIONS if a + d <= 3.0]
    W = np.array([(e >= a - 1e-6) & (e < a + d - 1e-6) for a, d in grid], float)      # models x bins
    L = (X[k] * np.log(left)) @ W.T + (m * (1 - left)) @ W.T
    b = L.argmax(1)
    g = np.array(grid)[b]
    return dict(name=s.name, mouse=s.mouse, trial=k, onset=g[:, 0], duration=g[:, 1], gain=L[np.arange(len(k)), b],
                stim=t.stim.values[k], lick=t.lick.where(~t.NoLick.astype(bool)).values[k])
