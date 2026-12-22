"""Decoders, tests and measures of Farrokhi and Erfanian (2020), on the features made by mc1.py.

Every detail is from the claims file's common method (D1 to D8), which cites the paper, except:
- ASSUMPTIONS on what the paper leaves open (O1 to O8 of the claims file). `BASE` holds the base reading of
  each and `READINGS` varies them one at a time, as the claims file asks.
- O1 thresholds. The paper gives no rule. (a) "cycle": the hand is away from rest while its height Z is more
  than 0.5 (0.25, 1.0) session SD above the session's median height; Z is flat at rest and raised throughout an
  excursion in Figures 7, 9 and 13. (b) "speed": 3-D speed of the z-scored wrist position, smoothed
  over 0.1 s, above 1.0 (0.5, 2.0) SD per s.
- testing data. "the last 5 min data for testing" (2.2) of a "15 min" session. The recordings are longer than
  15 (12) min. Base reading: minutes 10 to 15 (8 to 12), the session as the paper describes it. Other readings:
  the last 5 (4) min of the recording, and all of it after the training data (Figure 13 runs to minute 12.1).
- highest order searched in cross-validation: 40 for PLS, 100 for PCA (or the number of inputs, if fewer).
- scaling of the LDA outputs v before PLS or PCA: none (base) or unit variance ("v standardised").
- average of the AR spectrum: over the band itself (base), or over 40 points in it; see mc1.py.
- PCA: the components of the training data, ordered by variance; the state probability uses components chosen
  for the state label ("PCA") or those of the position ("PCA same"), the two readings of the claims file.
- a ridge of 1e-8 of the mean variance keeps covariances invertible (standard numerical choice).
"""
import numpy as np
from scipy.stats import friedmanchisquare, ranksums, studentized_range, rankdata

DIRS = "XYZ"
BASE = dict(label="cycle", thr=0.5, place="end", folds="blocks", const=False, test="nominal",
            kstate="pva", kjoint=False, scale_v=False, grid=None)
READINGS = {
    "base": {},
    "O1a low": dict(thr=0.25), "O1a high": dict(thr=1.0),
    "O1b speed": dict(label="speed", thr=1.0), "O1b low": dict(label="speed", thr=0.5),
    "O1b high": dict(label="speed", thr=2.0),
    "O2b centred": dict(place="centre"),
    "O3b random folds": dict(folds="random"),
    "O4b constant": dict(const=True),
    "O5b position": dict(kstate="p"), "O5b joint": dict(kjoint=True),
    "test = last min": dict(test="last"), "test = all after training": dict(test="rest"),
    "v standardised": dict(scale_v=True),
    "AR spectrum on 40 points": dict(grid=40),
}


# ---------- samples ----------
def interp_pos(d, t):
    return {h: np.stack([np.interp(t, d["tm"], p[:, i]) for i in range(3)], 1) for h, p in d["pos"].items()}


def moving(d, t, label="cycle", thr=0.5):
    """One boolean array per hand: is it moving at times t (O1)."""
    out = {}
    for h, p in d["pos"].items():
        if label == "cycle":
            m = p[:, 2] - np.median(p[:, 2]) > thr
            out[h] = np.interp(t, d["tm"], m.astype(float)) > 0.5
        else:
            g = np.arange(0, d["tm"][-1], 0.02)
            q = np.stack([np.interp(g, d["tm"], p[:, i]) for i in range(3)], 1)
            c = np.vstack([np.zeros(3), np.cumsum(q, 0)])
            s = (c[5:] - c[:-5]) / 5                       # 0.1 s running mean, centred on g[2:-2]
            v = np.linalg.norm(s[2:] - s[:-2], axis=1) / 0.04
            out[h] = np.interp(t, g[3:-3], v[: len(g) - 6]) > thr
    return out


def features(d, o):
    return d["lp40"] if o["grid"] == 40 and "lp40" in d else d["lp"]


def times(d, place="end"):
    return d["te_end"] - (0.5 if place == "centre" else 0.0)


def split(paradigm, t, test="nominal"):
    a, b = (480, 240) if paradigm == "Bilateral" else (600, 300)
    if test == "rest":
        return t < a, t >= a
    lo = a if test == "nominal" else max(a, t[-1] - b)
    return t < a, (t >= lo) & (t < lo + b + 1e-6)


# ---------- PLS and PCA with cross-validated order, in covariance form ----------
def pls1(C, c, L):
    """PLS1 weights: R (p x l), scores (x - mean) R, for l = 1..L, and cumulative coefficients B."""
    p = len(c)
    V, R, B = np.zeros((p, L)), np.zeros((p, L)), np.zeros((p, L))
    s, b, l = c.copy(), np.zeros(p), 0
    for l in range(L):                                    # SIMPLS (de Jong 1993), one target
        r = s.copy()
        Cr = C @ r
        tt = r @ Cr
        if not tt > 1e-12 * max(np.trace(C) / p, 1e-300) * (r @ r):
            return R[:, :l], B[:, :l]
        r, Cr = r / np.sqrt(tt), Cr / np.sqrt(tt)
        v = Cr - V[:, :l] @ (V[:, :l].T @ Cr)
        v -= V[:, :l] @ (V[:, :l].T @ v)
        v /= np.linalg.norm(v)
        V[:, l], R[:, l] = v, r
        b = b + r * (r @ c)
        B[:, l] = b
        s = s - v * (v @ s)
        s = s - V[:, :l] @ (V[:, :l].T @ s)
    return R, B


def pcr(C, c, L, cache=None, k=None):
    if cache is None or k not in cache:
        we = np.linalg.eigh(C)
        if cache is not None:
            cache[k] = we
    else:
        we = cache[k]
    w, E = we
    w, E = w[::-1][:L], E[:, ::-1][:, :L]
    return E, np.cumsum(E * ((E.T @ c) / np.maximum(w, 1e-10 * w[0])), 1)


def fold_ids(n, how, rng):
    f = np.minimum(np.arange(n) * 10 // n, 9)
    return f if how == "blocks" else rng.permutation(f)


class Moments:
    """Cross-products of the inputs per fold, reused for every target."""
    def __init__(self, X, folds):
        self.X, self.f, self.n = X, folds, len(X)
        self.idx = [np.where(folds == k)[0] for k in range(10)]
        self.S = [X[i].T @ X[i] for i in self.idx]
        self.m = [X[i].sum(0) for i in self.idx]
        self.eig = {}

    def fit(self, y, method="pls", Lmax=40):
        """Order by 10-fold cross-validation with minimum squared error of the linear model (2.4.2; 3.5)."""
        algo = (lambda C, c, L, k: pls1(C, c, L)) if method == "pls" else (lambda C, c, L, k: pcr(C, c, L, self.eig, k))
        L = min(Lmax, self.X.shape[1])
        c = [self.X[i].T @ y[i] for i in self.idx]
        sy = [y[i].sum() for i in self.idx]
        St, mt, ct, syt = sum(self.S), sum(self.m), sum(c), y.sum()
        err = np.zeros(L)
        for k, i in enumerate(self.idx):
            n = self.n - len(i)
            mx, my = (mt - self.m[k]) / n, (syt - sy[k]) / n
            C = St - self.S[k] - n * np.outer(mx, mx)
            _, B = algo(C, ct - c[k] - n * mx * my, L, k)
            if B.shape[1] < L:
                B = np.hstack([B, np.repeat(B[:, -1:], L - B.shape[1], 1)])
            e = y[i, None] - my - (self.X[i] - mx) @ B
            err += (e ** 2).sum(0)
        l = int(err.argmin()) + 1
        mx, my = mt / self.n, syt / self.n
        R, B = algo(St - self.n * np.outer(mx, mx), ct - self.n * mx * my, l, "all")
        return dict(R=R, b=B[:, -1], mx=mx, my=my, order=R.shape[1], cv=err / self.n, top=l == L)


# ---------- decoders ----------
def posterior(xtr, s, x):
    """P(k | xs) from one Gaussian per state (equations 6, 8, 9); states in the order of np.unique(s)."""
    lp = []
    for k in np.unique(s):
        a = xtr[s == k]
        S = np.atleast_2d(np.cov(a.T, bias=True))
        S = S + 1e-8 * np.trace(S) / len(S) * np.eye(len(S))
        Lc = np.linalg.cholesky(S)
        z = np.linalg.solve(Lc, (x - a.mean(0)).T)
        lp.append(np.log(len(a) / len(s)) - np.log(np.diag(Lc)).sum() - 0.5 * (z ** 2).sum(0))
    lp = np.array(lp).T
    lp -= lp.max(1, keepdims=True)
    p = np.exp(lp)
    return p / p.sum(1, keepdims=True)


def state_model(xtr, ytr, s, P, x, const):
    """Equations 7 and 10: sum over states of P(k|xs) times a least-squares linear model of state k."""
    if const:
        xtr, x = np.c_[xtr, np.ones(len(xtr))], np.c_[x, np.ones(len(x))]
    f = [x @ np.linalg.lstsq(xtr[s == k], ytr[s == k], rcond=None)[0] for k in np.unique(s)]
    return (P * np.array(f).T).sum(1)


def kalman(Ztr, Ytr, Z, kstate):
    """Kalman filter (3.5; Wu et al. 2006). State: position, velocity, acceleration of each column of Ytr
    ("pva") or position alone ("p"); A, W, H, Q by least squares on the training data."""
    my = Ytr.mean(0)
    Y = Ytr - my
    st = [Y]
    if kstate == "pva":
        v = np.vstack([np.zeros(Y.shape[1]), np.diff(Y, axis=0)])
        st += [v, np.vstack([np.zeros(Y.shape[1]), np.diff(v, axis=0)])]
    S = np.hstack(st)[2:]
    mz = Ztr.mean(0)
    O = (Ztr - mz)[2:]
    A = np.linalg.lstsq(S[:-1], S[1:], rcond=None)[0].T
    E = S[1:] - S[:-1] @ A.T
    W = E.T @ E / len(E)
    H = np.linalg.lstsq(S, O, rcond=None)[0].T
    E = O - S @ H.T
    Q = E.T @ E / len(E)
    Q += 1e-8 * np.trace(Q) / len(Q) * np.eye(len(Q))
    n = S.shape[1]
    P, x, out = np.cov(S.T).reshape(n, n), np.zeros(n), np.empty((len(Z), Y.shape[1]))
    K, steady = None, False
    HtQi = np.linalg.solve(Q, H).T
    HQH = HtQi @ H
    for i, z in enumerate(Z - mz):
        if not steady:
            Pm = A @ P @ A.T + W
            P = np.linalg.solve(np.eye(n) + Pm @ HQH, Pm)
            Kn = P @ HtQi
            steady = K is not None and np.abs(Kn - K).max() < 1e-12 * max(np.abs(Kn).max(), 1e-300)
            K = Kn
        x = A @ x
        x = x + K @ (z - H @ x)
        out[i] = x[: Y.shape[1]]
    return out + my


def score(yhat, y):
    """r and NRMS (equations 11 and 12)."""
    return np.corrcoef(yhat, y)[0, 1], np.sqrt(np.mean((yhat - y) ** 2)) / (y.max() - y.min())


def lda_filters(X, s, states=(1, -1, 0)):
    """One-versus-all Fisher discriminant weights, target state positive (D3): 64 x 3 (right, left, idle)."""
    W = []
    for k in states:
        a, b = X[s == k], X[s != k]
        Sw = (np.cov(a.T, bias=True) * len(a) + np.cov(b.T, bias=True) * len(b)) / len(X)
        W.append(np.linalg.solve(Sw + 1e-8 * np.trace(Sw) / len(Sw) * np.eye(len(Sw)), a.mean(0) - b.mean(0)))
    return np.array(W).T


def prepare(key, d, o, bands=range(7)):
    """Samples of a session under the reading o: z-scored features, positions, states, train and test masks."""
    t = times(d, o["place"])
    pos = interp_pos(d, t)
    tr, te = split(key[0], t, o["test"])
    U = features(d, o)[:, :, list(bands)].astype(float)
    U = (U - U[tr].mean(0)) / U[tr].std(0)
    mv = moving(d, t, o["label"], o["thr"])
    if key[0] == "Bilateral":
        r, l = mv["Right_Wrist"], mv["Left_Wrist"]
        s = np.where(r & ~l, 1, np.where(l & ~r, -1, 0))
        both = r & l                                    # both moving: the hand further from rest in height
        zr = pos["Right_Wrist"][:, 2] - np.median(pos["Right_Wrist"][:, 2])
        zl = pos["Left_Wrist"][:, 2] - np.median(pos["Left_Wrist"][:, 2])
        s[both] = np.where(zr[both] >= zl[both], 1, -1)
    else:
        s, both = next(iter(mv.values())).astype(int), np.zeros(len(t), bool)
    return dict(t=t, pos=pos, tr=tr, te=te, U=U, s=s, both=both)


def run(key, d, reading=None, bands=range(7), methods=("state", "kalman", "plsr"), feats=("main",), seed=0,
        window=None, keep=False):
    """Decode one session. Returns {(feature set, method, hand, direction): (r, NRMS)} on the testing data and
    an info dict. `window`: (start, end) in s, a stretch of the testing data on which to score as well."""
    o = {**BASE, **(reading or {})}
    q = prepare(key, d, o, bands)
    tr, te, s, t = q["tr"], q["te"], q["s"], q["t"]
    U = q["U"].reshape(len(t), -1)
    fold = fold_ids(tr.sum(), o["folds"], np.random.default_rng(seed))
    bi = key[0] == "Bilateral"
    out, info, pred = {}, dict(n_train=int(tr.sum()), n_test=int(te.sum()), both=int(q["both"].sum()),
                               state_frac={int(k): round(float((s[tr] == k).mean()), 3) for k in np.unique(s)}), {}
    V = None
    if bi and any(f in ("main", "LDA+PCA") for f in feats):
        V = np.hstack([q["U"][:, :, b] @ lda_filters(q["U"][tr][:, :, b], s[tr]) for b in range(q["U"].shape[2])])
        if o["scale_v"]:
            V = V / V[tr].std(0)
    for fs in feats:
        X = V if (bi and fs in ("main", "LDA+PCA")) else U
        how = "pca" if fs.startswith("PCA") or fs == "LDA+PCA" else "pls"
        M = Moments(X[tr], fold)
        Lm = 40 if how == "pls" else 100
        ms = M.fit(s[tr].astype(float), how, Lm)
        xs = (X - ms["mx"]) @ ms["R"]
        info[fs, "order_state"] = ms["order"]
        P = posterior(xs[tr], s[tr], xs[te]) if fs != "PCA same" else None
        if P is not None:
            info[fs, "state_acc"] = float((np.unique(s[tr])[P.argmax(1)] == s[te]).mean())
        joint = []
        for h, p in q["pos"].items():
            for i in range(3):
                y = p[:, i]
                m = M.fit(y[tr], how, Lm)
                x = (X - m["mx"]) @ m["R"]
                info[fs, "order", h, DIRS[i]] = m["order"]
                res = {}
                if "state" in methods:
                    Pi = posterior(x[tr], s[tr], x[te]) if P is None else P
                    res["state"] = state_model(x[tr], y[tr], s[tr], Pi, x[te], o["const"])
                if "plsr" in methods and fs == "main":
                    res["plsr"] = m["my"] + (X[te] - m["mx"]) @ m["b"]
                if "kalman" in methods and fs == "main":
                    if o["kjoint"]:
                        joint.append((h, i, x, y))
                    else:
                        res["kalman"] = kalman(x[tr], y[tr, None], x[te], o["kstate"])[:, 0]
                for k, e in res.items():
                    pred[fs, k, h, DIRS[i]] = (e, y[te])
        if joint:
            Z, Y = np.hstack([a[2] for a in joint]), np.stack([a[3] for a in joint], 1)
            e = kalman(Z[tr], Y[tr], Z[te], o["kstate"])
            for j, (h, i, _, y) in enumerate(joint):
                pred[fs, "kalman", h, DIRS[i]] = (e[:, j], y[te])
    tt = t[te]
    for k, (e, y) in pred.items():
        out[k] = score(e, y)
        if window is not None:
            w = (tt >= window[0]) & (tt <= window[1])
            if w.any():
                out[k + ("window",)] = score(e[w], y[w])
    if keep:
        info["pred"], info["t"] = {k: (a.astype(np.float32), b.astype(np.float32)) for k, (a, b) in pred.items()}, tt
    return out, info


# ---------- tests (D8) ----------
def tukey_friedman(M):
    """Friedman test on blocks x methods, then Tukey-Kramer on mean ranks (as MATLAB multcompare does)."""
    M = np.asarray(M, float)
    n, k = M.shape
    R = np.apply_along_axis(rankdata, 1, M)
    p = friedmanchisquare(*M.T).pvalue
    se = np.sqrt(R.var(1, ddof=1).mean() / n)
    mr = R.mean(0)
    q = np.abs(mr[:, None] - mr[None]) / se
    return p, np.where(q > 0, studentized_range.sf(q, k, 1e6), 1.0)


def rank_sum(a, b):
    return ranksums(a, b).pvalue


# ---------- mutual information (O8) ----------
def mi_hist(X, y, bins=16):
    """Histogram estimate with equal-width bins, bits, for every column of X with y."""
    def code(a):
        lo, hi = a.min(0), a.max(0)
        return np.minimum(((a - lo) / (hi - lo) * bins).astype(int), bins - 1)
    cx, cy, out = code(X), code(y), np.empty(X.shape[1])
    for j in range(X.shape[1]):
        c = np.bincount(cx[:, j] * bins + cy, minlength=bins * bins).reshape(bins, bins) / len(y)
        e = c.sum(1)[:, None] * c.sum(0)[None]
        nz = c > 0
        out[j] = (c[nz] * np.log2(c[nz] / e[nz])).sum()
    return out
