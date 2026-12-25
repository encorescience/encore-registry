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
  The paper leaves no gap between training and testing data, so the first 0.9 s of testing intervals share ECoG
  with the last training intervals; "test 1 s after training" leaves that second out.
- orders in cross-validation: searched until the error stops falling (O3), up to the number of inputs. PCA tries
  every order; PLS adds orders until the smallest error lies in the lower half of those tried.
- scaling of the LDA outputs v before PLS or PCA: none (base) or unit variance ("v standardised").
- average of the AR spectrum: over the band itself (base), or over 40 points in it; see mc1.py.
- PCA: the components of the training data, ordered by variance; the state probability uses components chosen
  for the state label ("PCA") or those of the position ("PCA same"), the two readings of the claims file.
- which hand is which in the bilateral sessions: the names in the files of S1 to S4 are assumed to be exchanged. The
  paper and the files say nothing of it; `hand_transfer` gives the evidence. The decoders here run on the files' names,
  which the three-state model does not depend on, and the notebook exchanges the scores of the two hands afterwards.
- a ridge of 1e-8 of the mean variance keeps covariances invertible (standard numerical choice).
"""
import numpy as np
import scipy.linalg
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
    "test 1 s after training": dict(test="gap"),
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
    lo = max(a, t[-1] - b) if test == "last" else a
    return t < a, (t >= lo + (1.0 if test == "gap" else 0.0)) & (t < lo + b + 1e-6)


# ---------- PLS and PCA with cross-validated order, in covariance form ----------
class Pls:
    """PLS1 in covariance form (SIMPLS, de Jong 1993), extended component by component: R (p x l) gives the scores
    (x - mean) R, B the cumulative regression coefficients for l = 1..L."""
    def __init__(self, C, c):
        p = len(c)
        self.C, self.c, self.s, self.b, self.l, self.end = C, c, c.copy(), np.zeros(p), 0, False
        self.V, self.R, self.B = np.zeros((p, 0)), np.zeros((p, 0)), np.zeros((p, 0))

    def extend(self, L):
        p, new = len(self.c), L - self.V.shape[1]
        V, R, B = (np.hstack([a, np.zeros((p, new))]) for a in (self.V, self.R, self.B))
        s, b = self.s, self.b
        for l in range(self.l, L):
            r = s.copy()
            Cr = self.C @ r
            tt = r @ Cr
            if self.end or not tt > 1e-12 * max(np.trace(self.C) / p, 1e-300) * (r @ r):
                self.end = True
                B[:, l:] = b[:, None]                 # nothing left to explain: the fit stays as it is
                break
            r, Cr = r / np.sqrt(tt), Cr / np.sqrt(tt)
            v = Cr - V[:, :l] @ (V[:, :l].T @ Cr)
            v -= V[:, :l] @ (V[:, :l].T @ v)
            v /= np.linalg.norm(v)
            V[:, l], R[:, l] = v, r
            b = b + r * (r @ self.c)
            B[:, l] = b
            s = s - v * (v @ s)
            s = s - V[:, :l] @ (V[:, :l].T @ s)
            self.l = l + 1
        self.V, self.R, self.B, self.s, self.b = V, R, B, s, b
        return self


def pls1(C, c, L):
    m = Pls(C, c).extend(L)
    return m.R[:, :m.l], m.B[:, :m.l]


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

    def fit(self, y, method="pls"):
        """Order by 10-fold cross-validation with minimum squared error of the linear model (2.4.2; 3.5). PCA: every
        order. PLS: orders are added until the smallest error is no longer in the upper half of those tried."""
        p = self.X.shape[1]
        c = [self.X[i].T @ y[i] for i in self.idx]
        sy = [y[i].sum() for i in self.idx]
        St, mt, ct, syt = sum(self.S), sum(self.m), sum(c), y.sum()
        folds = []
        for k, i in enumerate(self.idx):
            n = self.n - len(i)
            mx, my = (mt - self.m[k]) / n, (syt - sy[k]) / n
            C, cc = St - self.S[k] - n * np.outer(mx, mx), ct - c[k] - n * mx * my
            folds.append((self.X[i] - mx, y[i, None] - my, Pls(C, cc) if method == "pls" else pcr(C, cc, p, self.eig, k)[1]))
        err = np.zeros(0)
        for L in ([m for m in (40, 80, 160, 320) if m < p] if method == "pls" else []) + [p]:
            err = np.r_[err, sum(((y_ - x_ @ (m.extend(L).B if method == "pls" else m)[:, len(err):]) ** 2).sum(0) for x_, y_, m in folds)]
            if err.argmin() + 1 <= L / 2:
                break
        l = int(err.argmin()) + 1
        mx, my = mt / self.n, syt / self.n
        C, cc = St - self.n * np.outer(mx, mx), ct - self.n * mx * my
        R, B = pls1(C, cc, l) if method == "pls" else pcr(C, cc, l, self.eig, "all")
        return dict(R=R, b=B[:, -1], mx=mx, my=my, order=R.shape[1], cv=err / self.n)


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
    f = [x @ scipy.linalg.lstsq(xtr[s == k], ytr[s == k], lapack_driver="gelsy", check_finite=False)[0] for k in np.unique(s)]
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
    mom, fits = {}, {}                                # shared by feature sets with the same input

    def fit(lda, how, name, y):
        if lda not in mom:
            mom[lda] = Moments((V if lda else U)[tr], fold)
        if (lda, how, name) not in fits:
            fits[lda, how, name] = mom[lda].fit(y, how)
        return fits[lda, how, name]
    for fs in feats:
        lda = bi and fs in ("main", "LDA+PCA")
        X = V if lda else U
        how = "pca" if fs.startswith("PCA") or fs == "LDA+PCA" else "pls"
        ms = fit(lda, how, "state", s[tr].astype(float))
        xs = (X - ms["mx"]) @ ms["R"]
        info[fs, "order_state"] = ms["order"]
        P = posterior(xs[tr], s[tr], xs[te]) if fs != "PCA same" else None
        if P is not None:
            info[fs, "state_acc"] = float((np.unique(s[tr])[P.argmax(1)] == s[te]).mean())
        joint = []
        for h, p in q["pos"].items():
            for i in range(3):
                y = p[:, i]
                m = fit(lda, how, (h, i), y[tr])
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


# ---------- which hand is which in the bilateral sessions ----------
def _axis(a, b, shrink=0.3):
    """Discriminant weights between two lists of sample arrays, one array per session; shrinkage is a standard choice."""
    S = np.mean([np.cov(x.T) for x in a + b], 0)
    S += shrink * np.trace(S) / len(S) * np.eye(len(S))
    ma, mb = (np.mean([x.mean(0) for x in g], 0) for g in (a, b))
    return np.linalg.solve(S, ma - mb), (ma + mb) / 2


def _balanced(w, x, y):
    v = x @ w
    mid = (v[y == 1].mean() + v[y == -1].mean()) / 2
    return ((v > mid)[y == 1].mean() + (v < mid)[y == -1].mean()) / 2


def _size(d, q):
    """Height above rest, speed and the peak height of the excursion, of the hand that moves, at every sample."""
    t, s, h, v, pk = q["t"], q["s"], *np.zeros((3, len(q["t"])))
    for n, p in q["pos"].items():
        w = s == (1 if n[0] == "R" or len(q["pos"]) == 1 else -1)
        h[w] = (p[:, 2] - np.median(p[:, 2]))[w]
        v[w] = np.linalg.norm(np.gradient(p, t, axis=0), axis=1)[w]
    e = np.diff(np.r_[0, (s != 0).astype(int), 0])
    for a, b in zip(np.where(e == 1)[0], np.where(e == -1)[0]):
        pk[a:b] = h[a:b].max()
    return dict(height_speed=np.c_[np.floor(h), np.floor(np.log2(v + 0.1))], peak=np.floor(pk / 0.5)[:, None])


def _matched(y, strata):
    """Samples with as many of each hand in every stratum, evenly spaced in time where there are more."""
    out = [np.zeros(0, int)]
    for u in np.unique(strata, axis=0):
        w = (strata == u).all(1)
        g = [np.where(w & (y == c))[0] for c in (1, -1)]
        n = min(map(len, g))
        out += [i[np.linspace(0, len(i) - 1, n).astype(int)] for i in g if n]
    return np.concatenate(out)


def hand_transfer(D, reading=None, keep=lambda k, d: True, match=None):
    """Is the ECoG of the hand named right alike across sessions? Features during movement minus the session's idle
    mean. Returns (bilateral sessions; balanced accuracy of telling the hands apart, trained on the row's session and
    tested on the column's; the same trained on the unilateral sessions, right hand against left; share of unilateral
    sessions told right when held out; samples per hand used in each bilateral session). Below 0.5: the names are the
    other way round from those trained on. `match`: compare the hands on movements of the same size only, in training
    and in testing, by "height_speed" (bins of 1 SD of height and a factor 2 of speed) or by the "peak" height of the
    excursion (bins of 0.5 SD). The bins are a standard choice. The unilateral sessions are then pooled per hand."""
    o, X = {**BASE, **(reading or {})}, {}
    for k, d in D.items():
        if k[0] == "Bilateral" or keep(k, d):
            q = prepare(k, d, o)
            U = q["U"].reshape(len(q["t"]), -1)
            m = q["s"] != 0
            X[k] = ((U - U[~m].mean(0))[m], q["s"][m], _size(d, q)[match][m] if match else None)
    bil = [k for k in X if k[0] == "Bilateral"]
    if match:
        for k in bil:
            i = _matched(X[k][1], X[k][2])
            X[k] = (X[k][0][i], X[k][1][i], None)

    def unilateral(R, L):
        if not match:
            return _axis([X[k][0] for k in R], [X[k][0] for k in L])
        x, g = (np.concatenate([X[k][n] for k in R + L]) for n in (0, 2))
        y = np.repeat([1, -1], [sum(len(X[k][0]) for k in ks) for ks in (R, L)])
        i = _matched(y, g)
        return _axis([x[i][y[i] == 1]], [x[i][y[i] == -1]])
    A = np.array([[_balanced(_axis([X[i][0][X[i][1] == 1]], [X[i][0][X[i][1] == -1]])[0], *X[j][:2]) if i != j else np.nan
                   for j in bil] for i in bil])
    R, L = ([k for k in X if k[0] == p] for p in ("Ipsilateral", "Contralateral"))
    w = unilateral(R, L)[0]
    held = []
    for k in R + L:
        v, c = unilateral([i for i in R if i != k], [i for i in L if i != k])
        held.append((((X[k][0] - c) @ v > 0).mean() > .5) == (k in R))
    return bil, A, np.array([_balanced(w, *X[k][:2]) for k in bil]), float(np.mean(held)), [int((X[k][1] == 1).sum()) for k in bil]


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
