"""Evoked responses, unisensory removal, cluster permutation tests and temporal response functions.

Each function follows the claims file's shared methods, which cite the paper; the argument names carry
the readings (zero of the epoch, baseline, permutation scheme, TRF readings R1 to R8).
"""
import mne
import numpy as np
from numba import get_num_threads, njit, prange
from scipy import stats
from threadpoolctl import threadpool_limits

from mcd import CODE_SEQ, FIRST

SF, PRE, NT = 250, 50, 501              # epoch -200 to 1800 ms at 250 Hz
TIMES = (np.arange(NT) - PRE) * 4       # ms
TASKS = ("CJ", "TOJ", "A", "V")         # tens digit of the event code: 1, 2, 4, 5
TENS = {1: 0, 2: 1, 4: 2, 5: 3}
THR = 2.6                               # Methods, MEG spatio-temporal clusters
# Peak-to-peak limits (Methods, MEG data processing): 2e-11 T; 9e-9 read as T/m and as T/cm.
LIM_MAG, LIM_GRAD = 2e-11, {"T/m": 9e-9, "T/cm": 9e-7}


def annotate(meta):
    m = meta.copy()
    m["task"] = (m.code // 10).map(TENS)
    m["seq"] = (m.code % 10).map(CODE_SEQ)
    m["keep"] = (m.ptp_mag <= LIM_MAG) & (m.ptp_grad <= LIM_GRAD["T/m"])
    return m


def start(seq, zero):
    """First sample of the epoch. zero: 'event' is the first sound or flash, 'trigger' the event code."""
    return int(round(FIRST[seq] / 4)) if zero == "event" else 0


def cut(x, seq, zero="event", base=False):
    """Trials of one sequence (trial, sensor, 531) to float32 epochs (trial, sensor, 501)."""
    s = start(seq, zero)
    y = x[..., s:s + NT].astype(np.float32)
    if base:
        y -= y[..., :PRE + 1].mean(-1, keepdims=True)
    return y


def evoked(data, zero="event", base=False, blocks=None):
    """(participant, [CJ, TOJ, A, V], sequence, sensor, time), fT, over the kept trials."""
    E = np.zeros((len(data), 4, 6, 102, NT), np.float32)
    for i, (m, X) in enumerate(data):
        for t in range(4):
            for q in range(1, 7):
                j = np.flatnonzero((m.task == t) & (m.seq == q) & m.keep)
                E[i, t, q - 1] = cut(X[j], q, zero, base).mean(0)
    return E


def uni_beta(E):
    """beta_A, beta_V per participant, task and sensor: (participant, 2, sensor, 2), no intercept."""
    A, V = E[:, 2].astype(float), E[:, 3].astype(float)
    ip = lambda a, b: np.einsum("iqst,iqst->is", a, b)
    aa, av, vv = ip(A, A), ip(A, V), ip(V, V)
    det = aa * vv - av ** 2
    out = np.empty((len(E), 2, 102, 2))
    for t in (0, 1):
        y = E[:, t].astype(float)
        ya, yv = ip(y, A), ip(y, V)
        out[:, t, :, 0] = (vv * ya - av * yv) / det
        out[:, t, :, 1] = (aa * yv - av * ya) / det
    return out


def remove_uni(E):
    """Equations 8 and 9: (participant, [CJ, TOJ], sequence, sensor, time)."""
    b = uni_beta(E)
    return (E[:, :2] - b[:, :, None, :, 0, None] * E[:, None, 2] - b[:, :, None, :, 1, None] * E[:, None, 3]).astype(np.float32)


def remove_uni_by_run(data, E, zero="event", base=False):
    """Variant of `remove_uni`: equations 8 and 9 fitted to the evoked responses of each AV run apart, and the
    cleaned responses averaged over the runs of a task with equal weight."""
    out = np.zeros_like(E[:, :2])
    for i, (m, X) in enumerate(data):
        for t in (0, 1):
            runs = sorted(m.run[m.task == t].unique())
            for r in runs:
                F = E[i:i + 1].copy()
                for q in range(1, 7):
                    F[0, t, q - 1] = cut(X[np.flatnonzero((m.task == t) & (m.run == r) & (m.seq == q) & m.keep)], q, zero, base).mean(0)
                out[i, t] += remove_uni(F)[0, t] / len(runs)
    return out


# ---- clusters ------------------------------------------------------------------------------------
def adjacency():
    """MNE's magnetometer neighbours, as padded neighbour lists (a standard choice)."""
    a, names = mne.channels.read_ch_adjacency("neuromag306mag")
    a = a.toarray() > 0
    np.fill_diagonal(a, False)
    nb = -np.ones((102, a.sum(1).max()), np.int64)
    for i in range(102):
        j = np.flatnonzero(a[i])
        nb[i, :len(j)] = j
    return nb, names


@njit(cache=False)
def _find(p, i):
    while p[i] != i:
        p[i] = p[p[i]]
        i = p[i]
    return i


@njit(cache=False)
def label(t, nb, thr):
    """Labels (0 for none) of clusters of t > thr and of t < -thr, over sensors and time."""
    S, T = t.shape
    sg = np.zeros(S * T, np.int8)
    p = np.arange(S * T)
    for s in range(S):
        for k in range(T):
            v = t[s, k]
            sg[s * T + k] = 1 if v > thr else (-1 if v < -thr else 0)
    for s in range(S):
        for k in range(T):
            i = s * T + k
            if sg[i] == 0:
                continue
            if k and sg[i - 1] == sg[i]:
                a, b = _find(p, i), _find(p, i - 1)
                if a != b:
                    p[a] = b
            for q in nb[s]:
                if q < 0 or q > s:
                    continue
                j = q * T + k
                if sg[j] == sg[i]:
                    a, b = _find(p, i), _find(p, j)
                    if a != b:
                        p[a] = b
    lab = np.zeros(S * T, np.int64)
    m = np.zeros(S * T, np.int64)
    n = 0
    for i in range(S * T):
        if sg[i]:
            r = _find(p, i)
            if m[r] == 0:
                n += 1
                m[r] = n
            lab[i] = m[r]
    return lab.reshape(S, T), n


@njit(cache=False, parallel=True)
def max_stat(ts, nb, thr):
    """Largest absolute cluster sum of each permuted map (permutation, sensor, time)."""
    out = np.zeros(len(ts))
    for i in prange(len(ts)):
        lab, n = label(ts[i], nb, thr)
        c = np.zeros(n + 1)
        for s in range(ts.shape[1]):
            for k in range(ts.shape[2]):
                c[lab[s, k]] += ts[i, s, k]
        for j in range(1, n + 1):
            out[i] = max(out[i], abs(c[j]))
    return out


def tmap(D):
    """One-sample t over the first axis."""
    return (D.mean(0) / (D.std(0, ddof=1) / np.sqrt(len(D)))).astype(np.float32)


def flip_null(D, nb, seed, n=10000, thr=THR, batch=200):
    """P1: sign flips of the paired differences. D: (observation, sensor, time)."""
    rng = np.random.default_rng(seed)
    N, sh = len(D), D.shape[1:]
    F = D.reshape(N, -1).astype(np.float32)
    ss = (F ** 2).sum(0)
    out = []
    for a in range(0, n, batch):
        s = rng.choice(np.array([-1, 1], np.float32), (min(batch, n - a), N))
        m = s @ F / N
        out.append(max_stat((m / np.sqrt((ss / N - m ** 2) / (N - 1))).reshape(-1, *sh), nb, thr))
    return np.concatenate(out)


def shuffle_null(data, nb, seed, E, n=10000, zero="event", base=False, thr=THR, batch=1250):
    """P2: task labels shuffled over the single trials of each participant and sequence, then averaged.
    Returns the null of the averages as they are, and with the unisensory part fitted and removed from
    each shuffled average. Equations 8 and 9 are linear in the response and use the same A and V for
    both tasks, so they are applied to the difference of the two shuffled averages."""
    raw, rem = [], []
    for a in range(0, n, batch):
        B = min(batch, n - a)
        S = np.zeros((2, 2, B, 102 * NT), np.float32)
        for i, (m, X) in enumerate(data):
            rng = np.random.default_rng([seed, a, i])
            d = np.empty((6, B, 102 * NT), np.float32)
            for q in range(1, 7):
                c, o = (np.flatnonzero((m.task == t) & (m.seq == q) & m.keep) for t in (0, 1))
                n1, n2 = len(c), len(o)
                x = cut(X[np.r_[c, o]], q, zero, base).reshape(n1 + n2, -1)
                r = rng.random((B, n1 + n2)).argsort(1)
                w = np.where(r < n1, 1 / n1, -1 / n2).astype(np.float32)
                np.matmul(w, x, out=d[q - 1])
                _add(S[0], d[q - 1])
            R = d.reshape(6, B, 102, NT)
            A, V = E[i, 2], E[i, 3]
            aa, av, vv = ((p * q).sum((0, 2)) for p, q in ((A, A), (A, V), (V, V)))
            ya = sum(np.einsum("bst,st->bs", R[q], A[q]) for q in range(6))
            yv = sum(np.einsum("bst,st->bs", R[q], V[q]) for q in range(6))
            det = aa * vv - av ** 2
            bA, bV = (vv * ya - av * yv) / det, (aa * yv - av * ya) / det
            for q in range(6):
                _sub(R[q], bA, A[q], bV, V[q])
                _add(S[1], d[q])
        for o, (s1, s2) in zip((raw, rem), S):
            o.append(max_stat(_t78(s1, s2).reshape(B, 102, NT), nb, thr))
    return np.concatenate(raw), np.concatenate(rem)


@njit(cache=False, parallel=True)
def _add(S, d):
    for b in prange(d.shape[0]):
        for k in range(d.shape[1]):
            S[0, b, k] += d[b, k]
            S[1, b, k] += d[b, k] * d[b, k]


@njit(cache=False, parallel=True)
def _sub(R, bA, A, bV, V):
    for b in prange(R.shape[0]):
        for s in range(R.shape[1]):
            for k in range(R.shape[2]):
                R[b, s, k] -= bA[b, s] * A[s, k] + bV[b, s] * V[s, k]


@njit(cache=False, parallel=True)
def _t78(s1, s2):
    t = np.empty_like(s1)
    for b in prange(len(s1)):
        for k in range(s1.shape[1]):
            m = s1[b, k] / 78
            t[b, k] = m / np.sqrt((s2[b, k] / 78 - m * m) / 77)
    return t


def clusters(t, nb, null, pos, thr=THR, pmax=0.05, step=4, t0=-200):
    """Clusters of a map (sensor, time) with their corrected p (two-tailed, over both signs)."""
    lab, n = label(t.astype(np.float32), nb, thr)
    out = []
    for c in range(1, n + 1):
        m = lab == c
        s = float(t[m].sum())
        p = (1 + (null >= abs(s) * (1 - 1e-6)).sum()) / (1 + len(null))
        if p < pmax:
            k = np.flatnonzero(m.any(0))
            w = m.sum(1)
            pk = np.unravel_index(np.argmax(np.abs(np.where(m, t, 0))), t.shape)
            L, R = m[pos[:, 0] < 0], m[pos[:, 0] > 0]
            lim = lambda q: (int(k2[0]), int(k2[-1])) if len(k2 := np.flatnonzero(q.any(0))) else None
            out.append(dict(sign=int(np.sign(s)), sum=s, p=p, mask=m, on=int(k[0]), off=int(k[-1]), peak=int(pk[1]),
                            nsens=int((w > 0).sum()), nleft=int((L.any(1)).sum()), nright=int((R.any(1)).sum()),
                            x=float((w * pos[:, 0]).sum() / w.sum()), y=float((w * pos[:, 1]).sum() / w.sum()), helmet=float(pos[:, 1].mean()),
                            left=lim(L), right=lim(R)))
            out[-1]["ms"] = (int(k[0] * step + t0), int(k[-1] * step + t0))
            out[-1]["pk"] = int(pk[1] * step + t0)
    return sorted(out, key=lambda c: c["p"] * 1e6 - abs(c["sum"]))


# ---- temporal response functions ------------------------------------------------------------------
LAMBDAS = 10.0 ** np.arange(-6, 5, 2)


def mcd_250(taus, zero="event", n=NT - PRE):
    """Model signals at 250 Hz from the epoch's zero, with 1000 ms before it for the lags:
    (participant, sequence, [A, V, CORR, LAG], 250 + n)."""
    from mcd import units
    out = np.zeros((len(taus), 6, 4, 250 + n))
    for i, tau in enumerate(taus):
        u = units(tau)
        for q in range(6):
            s = start(q + 1, zero) * 4
            k = s + 4 * np.arange(-250, n)
            ok = (k >= 0) & (k < u.shape[2])
            out[i, q][:, ok] = u[q][:, k[ok]]
    return out


def trf(Y, M, units=(0, 1, 2, 3), lags=(0, 500), span=(0, 1000), scale="z", lam="nested", target=None,
        hold="fold", score_span=None):
    """Cross-validated scores of the model-based temporal response functions (equation 10).

    Y: evoked response of one block type (participant, sequence, sensor, time from -200 ms).
    target: what is predicted in the left-out fold, when it is not Y (single_target, for single trials).
    M: mcd_250. Folds: one sequence of one participant left out, all the others used for the fit
    (Methods). Prediction of one unit: the other units set to zero (Results, third section,
    paragraph 5). Score: Pearson correlation in the left-out fold.
    lam: a number, 'nested' (chosen in each training set by leaving out one participant at a time, the
    mean correlation of the whole prediction over sensors being maximal), or 'grid' (all LAMBDAS).
    scale: 'z' divides each unit by its standard deviation over the data, None leaves it. The units differ by
    up to 19 orders of magnitude, too many for one matrix in double precision. So the unscaled ridge is solved in
    the scaled units, where it is the same problem with the penalty lam / sd^2 on the weights of each unit.
    hold: 'fold' (the paper's) or 'sequence', which also keeps the left-out sequence of all other participants
    out of the training set. score_span: score only this part (ms) of the span the fit was made on.
    Returns scores (fold, sensor, unit), the penalty per fold, and a dict with the directions of the design that
    are kept (`kept`), all of them (`total`) and the standard deviation of each unit (`sd`); with 'grid' the scores
    have a leading axis of LAMBDAS."""
    P, Q = Y.shape[:2]
    a, b = span[0] // 4, span[1] // 4
    lg = np.arange(lags[0] // 4, lags[1] // 4 + 1)
    M = M[:, :, list(units)].copy()
    sd = M[..., 250 + a:250 + b].std((0, 1, 3), keepdims=True)
    M /= sd
    k = 250 + np.arange(a, b)[:, None] - lg[None]
    k_ok = k < M.shape[-1]
    X = np.where(k_ok, M[..., np.minimum(k, M.shape[-1] - 1)], 0.0)     # participant, seq, unit, time, lag
    U, L, T = len(units), len(lg), b - a
    X = X.transpose(0, 1, 3, 2, 4).reshape(P * Q, T, U * L)
    y = Y[..., PRE + a:PRE + b].transpose(0, 1, 3, 2).reshape(P * Q, T, -1).astype(float)
    X = X - X.mean((0, 1))               # offset: removed over the data, not penalised
    y = y - y.mean((0, 1))
    # ridge does not change under rotation: work in the eigenvectors of X'X that hold any variance
    XX = np.einsum("fti,ftj->ij", X, X, optimize=True)
    ev, W = np.linalg.eigh(XX)
    W = W[:, ev > ev[-1] * 1e-12]
    pen = None if scale == "z" else (W.T * np.repeat(sd.ravel() ** -2.0, L)) @ W
    info = dict(kept=W.shape[1], total=U * L, sd=sd.ravel())
    Z = X @ W
    G = np.einsum("fti,ftj->fij", Z, Z, optimize=True)
    H = np.einsum("fti,fts->fis", Z, y, optimize=True)
    part = np.repeat(np.arange(P), Q)
    yc = y - y.mean(1, keepdims=True)
    yc /= np.sqrt((yc ** 2).sum(1, keepdims=True))
    if target is not None:
        yc = target.transpose(0, 1, 3, 2).reshape(P * Q, T, -1)
    w, yo = slice(None), yc
    if score_span is not None:
        w = slice(score_span[0] // 4 - a, score_span[1] // 4 - a)
        yo = y[:, w] - y[:, w].mean(1, keepdims=True)
        yo /= np.sqrt((yo ** 2).sum(1, keepdims=True))

    def solve(tr, lams):
        if pen is not None:
            A, B = G[tr].sum(0), H[tr].sum(0)
            return [np.linalg.solve(A + l * pen, B) for l in lams]
        e, V = np.linalg.eigh(G[tr].sum(0))
        r = V.T @ H[tr].sum(0)
        return [V @ (r / (np.maximum(e, 0)[:, None] + l)) for l in lams]

    def score(f, B, D):
        p = D[w] @ B
        p = p - p.mean(0)
        return (p * yo[f]).sum(0) / np.maximum(np.sqrt((p ** 2).sum(0)), 1e-30)

    lams = LAMBDAS if isinstance(lam, str) else [lam]
    out = np.empty((len(lams), P * Q, y.shape[2], U))
    pick = np.full(P * Q, np.nan)
    Zu = []
    for u in range(U):
        m = np.zeros(U * L)
        m[u * L:(u + 1) * L] = 1
        Zu.append((X * m) @ W)
    al = np.arange(P * Q)
    with threadpool_limits(1):
        for f in al:
            tr = al != f if hold == "fold" else al % Q != f % Q
            for j, B in enumerate(solve(tr, lams)):
                for u in range(U):
                    out[j, f, :, u] = score(f, B, Zu[u][f])
            if lam == "nested":
                s = np.zeros(len(lams))
                for q in range(P):
                    te = al[tr & (part == q)]
                    B = np.concatenate(solve(tr & (part != q), lams), 1)
                    p = Z[te] @ B
                    p -= p.mean(1, keepdims=True)
                    p = p.reshape(len(te), T, len(lams), -1)
                    c = np.einsum("gtls,gts->gls", p, yc[te]) / np.maximum(np.sqrt((p ** 2).sum(1)), 1e-30)
                    s += c.mean(2).sum(0)
                pick[f] = s.argmax()
    if lam == "nested":
        return out[pick.astype(int), al], LAMBDAS[pick.astype(int)], info
    return (out, LAMBDAS, info) if lam == "grid" else (out[0], np.full(P * Q, lam), info)


def trf_svd(Y, M, lam, lags=(0, 500), span=(0, 1000), rcond=None):
    """Check of `trf` with scale=None and a fixed penalty: no direction of the design is dropped beforehand. Each
    training set's penalised least squares is solved by a singular value decomposition of the design, stacked
    on the square root of the penalty, without forming X'X. rcond: smallest singular value used, relative to the
    largest (None: machine precision). Returns scores (fold, sensor, unit) and the number of values used per fold."""
    P, Q = Y.shape[:2]
    a, b = span[0] // 4, span[1] // 4
    lg = np.arange(lags[0] // 4, lags[1] // 4 + 1)
    U, L, T = M.shape[2], len(lg), b - a
    sd = M[..., 250 + a:250 + b].std((0, 1, 3))
    X = M[..., 250 + np.arange(a, b)[:, None] - lg[None]] / sd[:, None, None]
    X = X.transpose(0, 1, 3, 2, 4).reshape(P * Q, T, U * L)
    y = Y[..., PRE + a:PRE + b].transpose(0, 1, 3, 2).reshape(P * Q, T, -1).astype(float)
    X, y = X - X.mean((0, 1)), y - y.mean((0, 1))
    S = np.concatenate([X, y], 2)
    n, r = U * L, np.diag(np.repeat(np.sqrt(lam) / sd, L))
    yc = y - y.mean(1, keepdims=True)
    yc /= np.sqrt((yc ** 2).sum(1, keepdims=True))
    out, used = np.empty((P * Q, y.shape[2], U)), []
    part = np.repeat(np.arange(P), Q)
    with threadpool_limits(2):
        for p in range(P):           # triangular factor of the other participants, then this one's other sequences
            R = np.linalg.qr(S[part != p].reshape(-1, S.shape[2]), mode="r")[:n]
            for f in np.flatnonzero(part == p):
                tr = (part == p) & (np.arange(P * Q) != f)
                R2 = np.linalg.qr(np.r_[R, S[tr].reshape(-1, S.shape[2]), np.c_[r, np.zeros((n, y.shape[2]))]], mode="r")[:n]
                u, s, v = np.linalg.svd(R2[:, :n])
                k = s > s[0] * (np.finfo(float).eps * n if rcond is None else rcond)
                B = v[k].T @ ((u[:, k].T @ R2[:, n:]) / s[k][:, None])
                used.append(int(k.sum()))
                for j in range(U):
                    q = X[f][:, j * L:(j + 1) * L] @ B[j * L:(j + 1) * L]
                    q -= q.mean(0)
                    out[f, :, j] = (q * yc[f]).sum(0) / np.maximum(np.sqrt((q ** 2).sum(0)), 1e-30)
    return out, used


def score_test(R, nb, pos, seed, over="folds", n=10000):
    """Scores (fold, sensor) against 0: two-tailed t, clusters of neighbouring sensors at |t| > 2.6, sign
    flips of whole folds. over: 'folds' or 'participants' (means of each participant's folds, R6)."""
    D = R if over == "folds" else R.reshape(13, -1, R.shape[1]).mean(1)
    D = D[:, :, None]
    t = tmap(D)
    null = flip_null(D, nb, seed, n)
    return t[:, 0], clusters(t, nb, null, pos, pmax=1.01)


def describe(R, t, cl):
    """Positive cluster with the smallest p, and the mean score in it, over all sensors, and at the best sensor."""
    m = R.mean(0)
    c = next((c for c in cl if c["sign"] > 0), None)
    d = dict(all=m.mean(), best=m.max())
    if c is not None:
        k = c["mask"][:, 0]
        d.update(p=c["p"], n=int(k.sum()), left=c["nleft"], right=c["nright"], x=c["x"] * 100, y=c["y"] * 100, helmet=100 * c["helmet"], cluster=m[k].mean(),
                 sig=m[np.any([q["mask"][:, 0] for q in cl if q["sign"] > 0 and q["p"] < 0.05], axis=0)].mean() if c["p"] < 0.05 else np.nan)
    return d


def single_target(data, t, zero="event", span=(0, 1000)):
    """R4: mean over the single trials of each fold of the trial scaled to unit norm, so that a product with
    a prediction gives the mean of the single-trial correlations."""
    a, b = PRE + span[0] // 4, PRE + span[1] // 4
    out = np.zeros((len(data), 6, 102, b - a))
    for i, (m, X) in enumerate(data):
        for q in range(6):
            x = cut(X[np.flatnonzero((m.task == t) & (m.seq == q + 1) & m.keep)], q + 1, zero)[..., a:b].astype(float)
            x -= x.mean(-1, keepdims=True)
            out[i, q] = (x / np.sqrt((x ** 2).sum(-1, keepdims=True))).mean(0)
    return out


# ---- cluster activity, trial by trial ------------------------------------------------------------
def pick_cluster(cl, side, lo, hi):
    """Largest cluster of the paper's polarity on one side (positive left, negative right) that overlaps lo to hi
    ms; on and off are in samples of the map."""
    sg = 1 if side == "left" else -1
    c = [q for q in cl if q["sign"] == sg and (q["x"] < 0) == (side == "left") and q["ms"][1] >= lo and q["ms"][0] <= hi]
    return max(c, key=lambda q: abs(q["sum"])) if c else None


def activity(x, cs, measure="rms_time"):
    """Activity of epochs (..., sensor, time) in clusters cs (one per side), averaged over the sides.
    rms_time: RMS over the cluster's sensors at each time, then the mean over its times;
    rms_all: RMS over all its samples; signed: mean over its samples, sign flipped on the right."""
    out = []
    for c in cs:
        m = c["mask"]
        if measure == "rms_time":
            s, k = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0))
            out.append(np.sqrt((x[..., s, k[0]:k[-1] + 1] ** 2).mean(-2)).mean(-1))
        else:
            v = x[..., m]
            out.append(np.sqrt((v ** 2).mean(-1)) if measure == "rms_all" else v.mean(-1) * c["sign"])
    return np.mean(out, 0)


def low_evoked(data, lows):
    """Variant without the 1 Hz high-pass, in bins of 16 ms: as `evoked`, with 125 bins. Trials that pass the
    peak-to-peak limits at 1 to 40 Hz but exceed the magnetometer limit here (slow drifts) are left out too."""
    E = np.zeros((len(data), 4, 6, 102, 125), np.float32)
    for i, (m, _) in enumerate(data):
        for t in range(4):
            for q in range(1, 7):
                E[i, t, q - 1] = lows[i][np.flatnonzero((m.task == t) & (m.seq == q) & m.keep & m.keep_low)].mean(0)
    return E


def clean_trials(data, E, i, zero="event", base=False, remove=True, low=None):
    """Single AV trials of participant i as epochs, with the unisensory part of their task and sequence
    (fitted on the averages) subtracted, and the rows of meta they belong to."""
    m, X = data[i]
    j = np.flatnonzero((m.task < 2) & m.keep & (True if low is None else m.keep_low))
    b = uni_beta(E[i:i + 1])[0]
    x = np.empty((len(j), 102, E.shape[-1]), np.float32)
    for q in range(1, 7):
        for t in (0, 1):
            k = np.flatnonzero((m.seq.values[j] == q) & (m.task.values[j] == t))
            if low is None:
                x[k] = cut(X[j[k]], q, zero, base)
            else:
                x[k] = low[i][j[k]]
            if remove:
                x[k] -= (b[t, :, 0, None] * E[i, 2, q - 1] + b[t, :, 1, None] * E[i, 3, q - 1]).astype(np.float32)
    return x, j


def f_clusters(C, nb, seed, n=10000, thr=THR ** 2):
    """2 by 2 repeated-measures ANOVA effect with one degree of freedom. C: contrast per observation, a participant
    or a participant and sequence (observation, sensor, time). F is the square of its one-sample t; clusters of F > thr, sign flips."""
    F = tmap(C) ** 2
    rng = np.random.default_rng(seed)
    N = len(C)
    f = C.reshape(N, -1).astype(np.float32)
    ss = (f ** 2).mean(0)
    null = []
    for a in range(0, n, 200):
        m = rng.choice(np.array([-1, 1], np.float32), (min(200, n - a), N)) @ f / N
        null.append(max_stat((m ** 2 / ((ss - m ** 2) / (N - 1))).reshape(-1, *C.shape[1:]), nb, thr))
    null = np.concatenate(null)
    lab, k = label(F, nb, thr)
    o = []
    for c in range(1, k + 1):
        q = lab == c
        w = np.flatnonzero(q.any(0))
        o.append((float((1 + (null >= F[q].sum() * (1 - 1e-6)).sum()) / (1 + n)), int(w[0]), int(w[-1]), int(q.any(1).sum())))
    return sorted(o), float(F.max())


def link_trials(meta, beh):
    """Rows of the behavior table for the AV trials of one participant. Blocks are paired in order of
    recording, then aligned on the sequence of stimulus codes (stretches of at least 5 equal codes);
    a block whose codes do not align (ratio below 0.9) is left out. Returns an index array (-1 for none)
    and a list of (run, behavior block, trials, matched, ratio)."""
    import difflib
    out, log = -np.ones(len(meta), int), []
    for t, name in ((0, "SEQUENCE_CJ"), (1, "SEQUENCE_TOJ")):
        bl = {int(k): d for k, d in beh[beh.blocType == name].groupby("blockNumber")}
        for run in sorted(meta.run[meta.task == t].unique()):
            j = np.flatnonzero(meta.run == run)
            c = meta.code.values[j].tolist()
            best = max(((difflib.SequenceMatcher(None, c, d.stimTigger.tolist(), autojunk=False), k) for k, d in bl.items()),
                       key=lambda q: q[0].ratio())
            r = best[0].ratio()
            n = 0
            if r >= 0.9:
                ix = bl[best[1]].index.values
                for a, b, z in best[0].get_matching_blocks():
                    if z >= 5:
                        out[j[a:a + z]] = ix[b:b + z]
                        n += z
            log.append((int(run), name[9:], best[1] if r >= 0.9 else None, len(j), n, round(r, 2)))
    return out, log


def sensitivity(x, sub, task, seq, seed, Ns=range(4, 14), Nt=range(30, 151, 15), reps=100):
    """Supplementary Figure 9. x: cleaned single trials at the samples of the cluster (trial, sample), signed so
    that CJ > TOJ is positive. Draws participants and Nt / 2 trials per sequence and task (all, where there
    are fewer) and returns the t averaged over samples and repetitions, (len(Ns), len(Nt))."""
    rng = np.random.default_rng(seed)
    ix = [[[np.flatnonzero((sub == i) & (task == t) & (seq == q)) for q in range(1, 7)] for t in (0, 1)] for i in range(13)]
    out = np.zeros((len(Ns), len(Nt)))
    for b, nt in enumerate(Nt):
        for _ in range(reps):
            D = np.empty((13, 6, x.shape[1]), np.float32)
            for i in range(13):
                for q in range(6):
                    c, o = (ix[i][t][q] for t in (0, 1))
                    h = [round(nt / 2 + 0.01), nt // 2]
                    D[i, q] = x[rng.permutation(c)[:h[0]]].mean(0) - x[rng.permutation(o)[:h[1]]].mean(0)
            for a, ns in enumerate(Ns):
                out[a, b] += tmap(D[rng.permutation(13)[:ns]].reshape(-1, x.shape[1])).mean() / reps
    return out
