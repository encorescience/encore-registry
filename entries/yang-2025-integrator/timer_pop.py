"""Pseudo-population modes of Yang et al. (2025): Methods, Dimensionality reduction, and Correlation in
neural population activity.

Modes: ramp = mean rate 0.5 to 0.2 s before lick minus 0 to 1 s before cue; middle = 0.8 to 0.5 s before
lick; cue = 0 to 0.3 s after cue; Gram-Schmidt in the order ramp, middle, cue. Trial-history mode: each
unit's Spearman correlation of its rate 0 to 1 s before the cue with the lick time predicted by the
session's two-lag regression; not orthogonalized. 50 unperturbed trials with lick at 1 to 3 s define the
modes; other trials are projected. The paper also asks for no lick in the 3 s before the cue, which the
files do not record (only the first lick after the cue), so that rule is not applied.
Units need more than 10 trials in each of the six lick-time ranges.

Everything the results need is a sum over units (inner products of mode vectors, of a mode vector with
the mean activity, sums of squares), so each session's share is computed once per draw and added up.
The 50 trials are drawn per session, not per unit (cannot change the result in expectation; standard)."""
import numpy as np

import timer_behaviour as B
import timer_cells as C

RANGES = [(0.80, 1.10), (1.10, 1.25), (1.25, 1.40), (1.40, 1.55), (1.55, 1.70), (1.70, 2.00)]
MID = np.array([(a + b) / 2 for a, b in RANGES])
TG = np.round(np.arange(-1.0, 2.0001, 0.05), 3)       # end of the 200-ms causal boxcar, s from cue
I0 = int(np.argmin(np.abs(TG)))                        # its value is the mean over -0.2 to 0 s
MODES = ["ramp", "middle", "cue", "history"]


def range_of(lick):
    r = np.full(len(lick), -1)
    for i, (a, b) in enumerate(RANGES):
        r[(lick >= a) & (lick < b)] = i
    return r


def prepare(s, min_trials=10):
    """Arrays of one session for the pseudo-population, or None without qualifying units."""
    t = s.trials
    if not len(s.units):
        return None
    ctrl = (t.cue & (t.stim == 0) & t.lick.notna() & ~t.NoLick.astype(bool)).values
    r = np.where(ctrl, range_of(t.lick.values), -1)
    n = np.array([(s.present[:, r == i]).sum(1) for i in range(6)])
    u = np.where((n > min_trials).all(0))[0]
    if not len(u):
        return None
    _, pred = B.fit_history(t)
    pred = pred.reindex(t.index).values
    k = np.where(ctrl & (t.lick.values < 5))[0]
    lk = t.lick.values * 1000
    c = np.cumsum(s.binned(-1200, 2000, 50), 2)
    c = np.concatenate([np.zeros_like(c[:, :, :1]), c], 2)
    F = ((c[:, :, 4:] - c[:, :, :-4]) / 0.2)[np.ix_(u, k)]
    win = [s.window(lk - 500, lk - 200) / 0.3, s.window(lk - 800, lk - 500) / 0.3, s.window(0, 300) / 0.3,
           s.window(-1000, 0)]
    V = np.stack([w[np.ix_(u, k)] for w in win], 2)
    P = s.present[np.ix_(u, k)].astype(np.float32)
    lick = t.lick.values[k]
    return dict(name=s.name, mouse=s.mouse, area=s.area, F=F * P[..., None], V=np.nan_to_num(V) * P[..., None], P=P,
                r=r[k], defpool=np.where((lick >= 1) & (lick < 3))[0], pred=pred[k], lick=lick, nu=len(u))


def split(p, rng, n_def=50):
    """50 random trials for the modes and, per range, the remaining trials (at least 5 where possible)."""
    for _ in range(30):
        d = rng.choice(p["defpool"], min(n_def, len(p["defpool"]) // 2), replace=False)
        rest = np.setdiff1d(np.arange(len(p["r"])), d)
        rr = [rest[p["r"][rest] == i] for i in range(6)]
        if min(len(x) for x in rr) >= 5:
            break
    return d, rr, rest


def share(p, claim, n_draw, boot=True, n_avg=None, history="50", step=0, chunk=125):
    """Per draw, this session's share of: gram (4x4), proj (4 modes x 6 ranges x time), sq (6 x time; sum of
    squares after subtracting the value at the cue), iti (4 x 6; rate 0 to 1 s before the cue on each mode),
    and the ramp and history vectors. history: "50" (the mode-defining trials) or "half" (half of all
    trials, the others projected)."""
    rng = np.random.default_rng([B.seed(claim, step), int.from_bytes(p["name"].encode(), "little") % 2 ** 32])
    nu, nt, nT = p["F"].shape
    Fr, out = p["F"].transpose(0, 2, 1).reshape(nu * nT, nt), []
    for start in range(0, n_draw, chunk):
        m = min(chunk, n_draw - start)
        Wd, Wr, hist = np.zeros((nt, m), np.float32), np.zeros((nt, m * 6), np.float32), np.zeros((m, nu))
        for j in range(m):
            d, rr, rest = split(p, rng)
            if history == "half":
                h = rng.permutation(nt)[: nt // 2]
                keep = np.setdiff1d(np.arange(nt), h)
                rr = [keep[p["r"][keep] == i] for i in range(6)]
                d = np.intersect1d(h, p["defpool"])
                d = d if len(d) <= 50 else rng.choice(d, 50, replace=False)
            else:
                h = d
            h = h[np.isfinite(p["pred"][h])]
            if boot:
                d, h = rng.choice(d, len(d)), rng.choice(h, len(h))
            np.add.at(Wd[:, j], d, 1)
            for i, x in enumerate(rr):
                if not len(x):
                    continue
                if n_avg:
                    x = rng.choice(x, min(n_avg, len(x)), replace=False)
                elif boot:
                    x = rng.choice(x, len(x))
                np.add.at(Wr[:, j * 6 + i], x, 1)
            z = C.zrank(p["V"][:, h, 3]) @ C.zrank(p["pred"][h])
            hist[j] = z
        den = np.maximum(p["P"] @ Wd, 1)
        M = np.einsum("utk,tj->ujk", p["V"], Wd, optimize=True) / den[..., None]
        rate_iti = M[..., 3]
        vec = np.stack([M[..., 0] - rate_iti, M[..., 1] - rate_iti, M[..., 2] - rate_iti, hist.T], 2)   # u, draw, mode
        dr = np.maximum(p["P"] @ Wr, 1)
        A = (Fr @ Wr).reshape(nu, nT, m, 6) / dr.reshape(nu, 1, m, 6)
        I = (p["V"][..., 3] @ Wr).reshape(nu, m, 6) / dr.reshape(nu, m, 6)
        out.append((np.einsum("ujk,ujl->jkl", vec, vec), np.einsum("ujk,uTjr->jkrT", vec, A, optimize=True),
                    np.einsum("uTjr->jrT", (A - A[:, I0:I0 + 1]) ** 2), np.einsum("ujk,ujr->jkr", vec, I),
                    vec[..., 0].T.astype(np.float32), vec[..., 3].T.astype(np.float32)))
    return [np.concatenate(x) for x in zip(*out)]


def _one(i, prep, counts, **kw):
    return share(prep[i], n_draw=counts[i], **kw)


def population(prep, claim, n_iter=1000, boot=True, step=0, workers=4, vectors=False, **kw):
    """Sum the shares over sessions. boot: mice, then sessions, then trials with replacement; otherwise
    every session once per iteration (only the random split of trials changes)."""
    rng = B.rng_for(claim, step)
    mice = {}
    for i, p in enumerate(prep):
        mice.setdefault(p["mouse"], []).append(i)
    names = list(mice)
    draw = []
    for it in range(n_iter):
        if boot:
            for m in rng.choice(len(names), len(names)):
                x = mice[names[m]]
                draw += [(it, x[k]) for k in rng.choice(len(x), len(x))]
        else:
            draw += [(it, i) for i in range(len(prep))]
    draw = np.array(draw)
    counts = np.bincount(draw[:, 1], minlength=len(prep))
    use = np.where(counts > 0)[0]
    parts = C.pmap(_one, list(use), workers=workers, prep=prep, counts=counts, claim=claim, boot=boot, step=step, **kw)
    res = None
    vec = [[] for _ in range(n_iter)]
    for i, pt in zip(use, parts):
        its = draw[draw[:, 1] == i, 0]
        if res is None:
            res = [np.zeros((n_iter,) + x.shape[1:]) for x in pt[:4]]
        for a, b in zip(res, pt[:4]):
            np.add.at(a, its, b)
        if vectors:
            for j, it in enumerate(its):
                vec[it].append((pt[4][j], pt[5][j]))
    return dict(zip(("gram", "proj", "sq", "iti"), res), vec=vec)


def orthonormal(gram):
    """Coefficients (iterations x 4 x 4) that turn the raw vectors into the ramp mode, the middle mode
    orthogonal to it, the cue mode orthogonal to both, and the history mode (normalized only)."""
    n = len(gram)
    K = np.zeros((n, 4, 4))
    for i in range(n):
        G = gram[i]
        for k in range(3):
            c = np.zeros(4)
            c[k] = 1
            for j in range(k):
                c = c - (K[i, j] @ G @ c) * K[i, j]
            K[i, k] = c / np.sqrt(c @ G @ c)
        K[i, 3, 3] = 1 / np.sqrt(G[3, 3])
    return K


def activity(res):
    """Mean activity along the modes: (iterations, mode, range, time) and before the cue (iterations, mode, range)."""
    K = orthonormal(res["gram"])
    return np.einsum("ikl,ilrT->ikrT", K, res["proj"]), np.einsum("ikl,ilr->ikr", K, res["iti"])


def explained(res, time_mean=False):
    """Fraction of the square sum along ramp, middle and cue modes, 0.2 s after the cue to the range's middle
    lick time, per iteration, averaged over ranges. time_mean: mean over time of the ratio instead of the
    ratio of sums over time."""
    act, _ = activity(res)
    d = (act - act[..., I0:I0 + 1]) ** 2
    out = []
    for r in range(6):
        k = (TG >= 0.2 - 1e-9) & (TG <= MID[r])
        num, den = d[:, :3, r][..., k], res["sq"][:, r][:, k]
        out.append((num / den[:, None]).mean(2) if time_mean else num.sum(2) / den.sum(1)[:, None])
    out = np.array(out)                      # range, iteration, mode
    return out.sum(2).mean(0), out.mean(0)


def scaling(act, early=1, late=4):
    """Extended Data Fig. 3k,l. Area between the traces of the 1.10-1.25 s and 1.55-1.70 s ranges, original
    minus warped, per mode. Reading a: warped traces on a common cue-to-lick axis, areas over each version's
    own span (cue to the earlier lick; the mean of the two lick times). Reading b: the later trace is laid
    on the earlier lick time and both areas run from the cue to the earlier lick."""
    le, ll = MID[early], MID[late]
    t = np.linspace(0, le, 60)
    f = lambda y, x: np.array([[np.interp(x, TG, y[i, m]) for m in range(y.shape[1])] for i in range(len(y))])
    E, L = act[:, :, early], act[:, :, late]
    e, lo, lw = f(E, t), f(L, t), f(L, t * ll / le)
    orig = np.abs(e - lo).mean(2) * le
    warp = np.abs(e - lw).mean(2)
    return dict(a=orig - warp * (le + ll) / 2, b=orig - warp * le), orig, warp * le


def correlation_points(prep, zscore=False):
    """Fig. 3c,d: mean activity per range (200-ms bins ending every 50 ms), Pearson's correlation of the
    population vectors with the reference range (1.40 to 1.55 s) and, for each time from cue to lick, the
    reference time of the highest correlation when it is above 0.8. Slope of reference time on time."""
    M = []
    for p in prep:
        w = np.array([p["r"] == i for i in range(6)], np.float32).T
        den = np.maximum(p["P"] @ w, 1)
        M.append(np.einsum("utT,tr->urT", p["F"], w) / den[..., None])
    M = np.concatenate(M)
    if zscore:
        k = TG <= 1.4
        M = (M - M[..., k].mean((1, 2), keepdims=True)) / np.maximum(M[..., k].std((1, 2), keepdims=True), 1e-6)
    z = lambda x: (x - x.mean(0)) / x.std(0)
    ref_t = np.where((TG >= 0) & (TG <= MID[3]))[0]
    out = {}
    for r in range(6):
        ti = np.where((TG >= 0) & (TG <= MID[r]))[0]
        R = z(M[:, 3][:, ref_t]).T @ z(M[:, r][:, ti]) / len(M)
        pk, mx = TG[ref_t[R.argmax(0)]], R.max(0)
        ok = mx > 0.8
        slope = np.polyfit(TG[ti][ok], pk[ok], 1)[0] if ok.sum() > 2 else np.nan
        out[r] = dict(slope=slope, n_bins=len(ti), n_above=int(ok.sum()), rmax=(mx.min(), mx.max()), time=TG[ti], peak=pk)
    return out, len(M)
