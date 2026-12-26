"""The rectified BWT STRF of Willmore et al. (2010), its alternatives, and L2Boost.

Sources ("Methods" and "Results" are the paper's; "P1" to "P6" are the open details listed in
claims/willmore-2010.yaml):
- BWT: the triadic wavelets of Willmore et al. (2008), which the paper cites (Results, Wavelet STRFs).
  Their nine 3 x 3 filters are taken from makebw.m of the first author's code
  (MATLAB File Exchange 19860, version 1.1.0). 0 degrees is vertical structure.
- Rectification into positive and negative parts, standardized means and SDs: Methods, STRF estimation.
- Ten lags, 0 to 9 frames: P2 (a). Eleven lags: P2 (b).
- L2Boost: step of 1% of the SD of the PSTH, one coefficient per iteration, largest absolute
  gradient of the mean-square error (Methods, Boosting).
- Early stopping on a first reserved 10%, a second reserved 10% for testing (Methods, Boosting). The
  frames are cut into contiguous tenths, P3 (a). The paper does not say which are reserved, so the two are
  drawn with the seed of the claim strf-prediction-accuracy, and with four more seeds. All claims share the
  fits, so they share these seeds.
"""
import multiprocessing
from concurrent.futures import ProcessPoolExecutor

import numpy as np

STEP = 0.01  # Methods, Boosting: "1% of the SD of the neuronal PSTH"
PATIENCE = 200  # iterations without a better prediction that end the search for the best one (assumption)

_C, _D = np.array([1., 1, 1]), np.array([-1., 0, 1])
_E = np.array([-1., 2, -1])
MOTHER = {  # (orientation in degrees, phase): filter indexed [y, x]
    (0, "odd"): np.outer(_C, _D), (0, "even"): np.outer(_C, _E),
    (90, "odd"): np.outer(_D, _C), (90, "even"): np.outer(_E, _C),
    (45, "odd"): np.array([[-1., 1, 0], [1, 0, -1], [0, -1, 1]]),
    (45, "even"): np.array([[-1., -1, 2], [-1, 2, -1], [2, -1, -1]]),
    (135, "odd"): np.array([[0., -1, 1], [1, 0, -1], [-1, 1, 0]]),
    (135, "even"): np.array([[2., -1, -1], [-1, 2, -1], [-1, -1, 2]]),
}


def bwt_basis():
    """The 729 x 729 orthonormal transform and, per row, its scale (1 = coarsest, 3 = finest),
    orientation, phase and whether it lies in the CRF: the central square at scale level 2
    (Figure 6 legend). The last row is the constant term (scale 0, orientation -1)."""
    rows, meta = [], []
    for level, size in ((1, 27), (2, 9), (3, 3)):
        n = 27 // size
        for (ori, ph), m in MOTHER.items():
            f = np.kron(m, np.ones((size // 3, size // 3)))
            f /= np.sqrt((f ** 2).sum())
            for iy in range(n):
                for ix in range(n):
                    w = np.zeros((27, 27))
                    w[iy * size:(iy + 1) * size, ix * size:(ix + 1) * size] = f
                    cy, cx = (iy + .5) * size, (ix + .5) * size
                    rows.append(w.ravel())
                    meta.append((level, ori, ph == "even", 9 < cy < 18 and 9 < cx < 18, iy, ix))
    rows.append(np.full(729, 1 / 27))
    meta.append((0, -1, False, True, 0, 0))
    m = np.array(meta)
    return np.array(rows, np.float32), dict(scale=m[:, 0], ori=m[:, 1], even=m[:, 2] > 0,
                                             crf=m[:, 3] > 0, iy=m[:, 4], ix=m[:, 5])


BWT, META = bwt_basis()
WAVELETS = np.r_[0:728, 729:1457]  # rectified channels of the wavelets, without the constant term


def rectify(w):
    """Positive parts, then negative parts."""
    return np.concatenate([np.maximum(w, 0), np.maximum(-w, 0)], 1)


class Cell:
    """The runs of one neuron laid end to end, with the frames a fit may use."""

    def __init__(self, runs, nlag=10):
        self.nlag = nlag
        self.y = np.concatenate([r["psth"] for r in runs]).astype(np.float32)
        ok = []
        for r in runs:
            v = r["n"] > 0
            v[:10] = False  # no history before the start of a movie (kept the same for 10 and 11 lags)
            ok.append(v)
        self.ok = np.concatenate(ok) & np.isfinite(self.y)
        self.t = np.flatnonzero(self.ok)

    def split(self, how, rng=None):
        """Training, stopping and test frames (P3). 'draw': contiguous tenths, the two reserved ones drawn
        with rng; 'last': the last two tenths; 'frames': frames drawn at random."""
        blocks = np.array_split(self.t if how != "frames" else rng.permutation(self.t), 10)
        i, j = rng.choice(10, 2, replace=False) if how == "draw" else (8, 9)
        train = np.concatenate([b for k, b in enumerate(blocks) if k not in (i, j)])
        return tuple(np.sort(x) for x in (train, blocks[i], blocks[j])), (int(i), int(j))


def standardize(X, t):
    m, s = X[t].mean(0), X[t].std(0)
    s = np.where(s > 1e-6 * max(s.max(), 1e-12), s, np.inf)
    return m, s


def _corr(a, b):
    a, b = a - a.mean(), b - b.mean()
    d = np.sqrt((a @ a) * (b @ b))
    return float(a @ b / d) if d > 0 else 0.0


class Columns:
    """X'X columns of the lagged channels over the training frames, computed when a fit first needs them.

    The training frames are cut into blocks, so that fits that leave one block out (the jackknives) share
    the work. A miss computes the most promising unseen columns together, which changes the speed only."""

    def __init__(self, S, y, blocks, nlag=10, batch=8):
        self.S, self.blocks, self.nlag, self.batch = S, blocks, nlag, batch
        self.F = S.shape[1]
        self.y, self.col = y, {}
        # frames each block touches: its own and those up to nlag - 1 before
        self.span = [(max(int(b.min()) - nlag + 1, 0), int(b.max()) + 1) for b in blocks]
        self.n = np.array([len(b) for b in blocks])
        self.sum = np.array([y[b].sum() for b in blocks])
        self.xty = self._back([[y[b]] for b in blocks])[:, 0]
        self.xt1 = self._back([[np.ones(len(b), np.float32)] for b in blocks])[:, 0]

    def _back(self, vs):
        """X' v per block for lists of vectors: blocks x vectors x (lag, channel)."""
        k, L = len(vs[0]), self.nlag
        out = np.empty((len(vs), k, L * self.F), np.float32)
        for i, (b, (lo, hi)) in enumerate(zip(self.blocks, self.span)):
            V = np.zeros((hi - lo, k * L), np.float32, order="F")
            for q, v in enumerate(vs[i]):
                w = np.zeros(hi - lo, np.float32)
                w[b - lo] = v
                for m in range(L):
                    V[: hi - lo - m, q * L + m] = w[m:]
            out[i] = (V.T @ self.S[lo:hi]).reshape(k, L * self.F)
        return out

    def get(self, j, g):
        if j not in self.col:
            top = np.argpartition(-np.abs(g), 4 * self.batch)[: 4 * self.batch]
            top = [int(q) for q in top[np.argsort(-np.abs(g[top]))] if int(q) not in self.col and q != j]
            js = [j] + top[: self.batch - 1]
            c = self._back([[self.S[b - q // self.F, q % self.F] for q in js] for b in self.blocks])
            for i, q in enumerate(js):
                self.col[q] = c[:, i].copy()
        return self.col[j]


def boost(C, stop, leave=(), allowed=None, nlag=None, max_iter=6000):
    """L2Boost on the columns C, stopped on the frames `stop`, without the blocks `leave`, on the channels
    `allowed` and the first `nlag` lags.

    Returns the weights under four stopping rules (P4), all from the same path: 'best' (highest
    correlation with the first reserved set), 'best_mse', 'fall' (last iteration before the correlation
    first falls) and 'fall_mse'."""
    F, L = C.F, C.nlag
    keep = np.ones(len(C.blocks), bool)
    keep[list(leave)] = False
    n = C.n[keep].sum()
    mu = float(C.sum[keep].sum() / n)
    yt = np.concatenate([C.y[b] for b, k in zip(C.blocks, keep) if k])
    eps = STEP * float(yt.std())
    g = C.xty[keep].sum(0) - mu * C.xt1[keep].sum(0)
    ok = None
    if allowed is not None or nlag is not None:
        ok = np.zeros((L, F), bool)
        ok[: nlag or L, slice(None) if allowed is None else allowed] = True
        ok = ok.ravel()
    ys = C.y[stop] - mu
    seen = {}  # the lagged channels at the stopping frames
    p = np.zeros(len(ys), np.float32)
    path, corr, mse, best, bestm = [], [0.0], [float(ys @ ys)], 0, 0
    ysc = ys - ys.mean()
    ny = np.sqrt(ysc @ ysc)
    while len(path) < max_iter:
        a = np.abs(g) if ok is None else np.where(ok, np.abs(g), 0)
        j = int(np.argmax(a))
        s = 1.0 if g[j] > 0 else -1.0
        col = C.get(j, g if ok is None else np.where(ok, g, 0))
        if j not in seen:
            seen[j] = C.S[stop - j // F, j % F]
        xs = seen[j]
        for i in np.flatnonzero(keep):
            g -= (s * eps) * col[i]
        p += (s * eps) * xs
        path.append(j if s > 0 else -j - 1)
        d = p - p.mean()
        q = np.sqrt(d @ d) * ny
        corr.append(float(d @ ysc / q) if q > 0 else 0.0)
        d = ys - p
        mse.append(float(d @ d))
        best = len(path) if corr[-1] > corr[best] else best
        bestm = len(path) if mse[-1] < mse[bestm] else bestm
        if len(path) - max(best, bestm) >= PATIENCE:
            break
    fall, fallm = np.flatnonzero(np.diff(corr) < 0), np.flatnonzero(np.diff(mse) > 0)
    ends = dict(best=best, best_mse=bestm, fall=int(fall[0]) if len(fall) else len(path),
                fall_mse=int(fallm[0]) if len(fallm) else len(path))
    out = {}
    for k, e in ends.items():
        q = np.array(path[:e], int)
        h = np.zeros(L * F, np.float32)
        np.add.at(h, np.where(q >= 0, q, -q - 1), np.where(q >= 0, eps, -eps))
        out[k] = h.reshape(L, F)[: nlag or L]
    return out, dict(ends, ran=len(path), n=int(n), capped=len(path) >= max_iter)


def predict(S, h, t):
    """Response predicted at frames t, without the constant."""
    p = np.zeros(len(t), np.float32)
    for m in range(h.shape[0]):
        k = np.flatnonzero(h[m])
        if len(k):
            p += S[np.ix_(t - m, k)] @ h[m, k]
    return p


def peak_lag(h):
    """The lag with the largest SD over wavelets (Methods, Cluster analysis)."""
    return int(np.argmax(h[:, WAVELETS].std(1)))


def excitation_index(h, peak=False):
    """E = (sum h+ - sum |h-|) / (sum h+ + sum |h-|); NaN for an empty STRF. peak: P6 (b), the weights at
    the peak latency only, in place of all lags."""
    h = h[peak_lag(h)] if peak else h
    a, b = h[h > 0].sum(), -h[h < 0].sum()
    return float((a - b) / (a + b)) if a + b > 0 else np.nan


def hyperchannels(S, shift, h, t):
    """Figure 9: response of the excitatory and of the suppressive hyperchannel to the images of frames t, with the
    weights summed over lags or at the peak latency. S: standardized channels; shift: their mean over SD, added
    back so that an image without structure drives neither hyperchannel. Returns, per reading, the share of images
    with a strong response (over half the largest) and with none (zero or less), and the ratio of the ranges."""
    out = {}
    for lag, w in (("all", h.sum(0)), ("peak", h[peak_lag(h)])):
        e, i = ((S[t] @ v + shift @ v) for v in (np.maximum(w, 0), np.maximum(-w, 0)))
        r = e - i
        out[lag] = (float((r > r.max() / 2).mean()), float((r <= 0).mean()), float(np.ptp(i) / np.ptp(e))) if np.ptp(e) > 0 else (np.nan,) * 3
    return out


# --- Alternative models (Methods, Alternative STRF models) ---------------------------------------------

def center_surround(scales=(1,)):
    """729 difference-of-Gaussians filters on the 27 x 27 grid, one per pixel, with zero DC.

    Methods: "a two pixel excitatory center, and eight pixel inhibitory surround, balanced to give a
    zero-DC filter". Read as the full widths at half height of the two Gaussians (assumption). For the
    BWT + center-surround model ("729 center-surround filters at three spatial scales", no sizes given)
    the widths are multiplied by 1, 3 and 9, the scales of the BWT, on alternate diagonals of the grid, so
    that each scale has 243 filters (assumption)."""
    y, x = np.mgrid[:27, :27]
    out = np.empty((729, 729), np.float32)
    for k in range(729):
        cy, cx = divmod(k, 27)
        q = scales[(cy + cx) % len(scales)]
        r2 = (y - cy) ** 2 + (x - cx) ** 2
        a, b = (np.exp(-4 * np.log(2) * r2 / (w * q) ** 2) for w in (2, 8))
        f = a / a.sum() - b / b.sum()
        out[k] = (f / np.sqrt((f ** 2).sum())).ravel()
    return out


DOG = center_surround()
CS3 = center_surround((1, 3, 9))
PIXELS = (np.eye(729) - 1 / 729).astype(np.float32)  # "single pixels ... normalized to have zero DC"


def channels(model, P, mean, sd, train):
    """Channels of a model from the 27 x 27 images P (gray subtracted, frames x 729), with each movie
    frame's pixel mean and SD. Thresholds are means over the training frames `train`."""
    if model == "dog":
        return rectify(P @ DOG.T)
    if model == "pixels":
        return rectify(P @ PIXELS.T)
    if model == "contrast_normalized":  # image minus its mean, over the SD of its pixels
        return rectify(((P - mean[:, None]) / np.maximum(sd, 1)[:, None]) @ BWT.T)
    w = P @ BWT.T
    if model == "linear":
        return w
    r = rectify(w)
    if model == "contrast_filter":  # the last channel is the contrast filter
        return np.concatenate([r, sd[:, None]], 1)
    if model == "bwt_cs":
        return np.concatenate([r, rectify(P @ CS3.T)], 1)
    if model.startswith("threshold"):
        after, subtract = model[10] == "a", model[11] == "a"
        if after:  # mean of the rectified response
            th = r[train].mean(0)
        else:  # mean of the response before rectification, for each sign
            th = np.concatenate([w[train].mean(0), -w[train].mean(0)])
        if subtract:
            full = r if after else np.concatenate([w, -w], 1)
            return np.maximum(full - th, 0)
        return np.where(r > th, r, 0)
    if model == "half_squaring_a":
        return np.maximum(w, 0) ** 2
    if model == "half_squaring_b":
        return r ** 2
    return r


def boost_logistic(S, y, train, stop, loss, nlag=10, max_iter=3000):
    """Boosting of A * sigmoid(z + b), z the weighted sum of the channels.

    loss 'log': logistic loss on the PSTH divided by its maximum A. loss 'mse': mean-square error, A
    refitted at every step from the maximum of the PSTH on. The offset b takes a Newton step at every
    iteration. The step in z is the one that changes the response by 1% of the SD of the PSTH at the
    starting point, the linear model's step (assumption: the paper does not give these)."""
    T, F = S.shape
    lo, hi = max(int(train.min()) - nlag + 1, 0), int(train.max()) + 1
    Sp = S[lo:hi]
    A = float(y[train].max())
    yt, ys = y[train], y[stop]
    q0 = float(yt.mean()) / A
    b = np.log(q0 / (1 - q0))
    eps = STEP * float(yt.std()) / (A * q0 * (1 - q0))
    z, zs = np.zeros(len(train), np.float32), np.zeros(len(stop), np.float32)
    path, corr, best = [], [0.0], 0
    while len(path) < max_iter:
        s = 1 / (1 + np.exp(-(z + b)))
        if loss == "mse":
            A = float(yt @ s / (s @ s))
            d = A * s * (1 - s)
            b += float(np.clip(d @ (yt - A * s) / (d @ d), -.5, .5))
            s = 1 / (1 + np.exp(-(z + b)))
            r = (yt - A * s) * s * (1 - s)
        else:
            b += float(np.clip((yt / A - s).sum() / (s * (1 - s)).sum(), -.5, .5))
            r = yt / A - 1 / (1 + np.exp(-(z + b)))
        w = np.zeros(hi - lo, np.float32)
        w[train - lo] = r
        V = np.zeros((hi - lo, nlag), np.float32, order="F")
        for m in range(nlag):
            V[: hi - lo - m, m] = w[m:]
        g = (V.T @ Sp).ravel()
        j = int(np.argmax(np.abs(g)))
        e = eps if g[j] > 0 else -eps
        z += e * S[train - j // F, j % F]
        zs += e * S[stop - j // F, j % F]
        path.append((j, e))
        corr.append(_corr(1 / (1 + np.exp(-(zs + b))), ys))
        best = len(path) if corr[-1] > corr[best] else best
        if len(path) - best >= PATIENCE // 2:
            break
    h = np.zeros(nlag * F, np.float32)
    for j, e in path[:best]:
        h[j] += e
    return h.reshape(nlag, F), b, dict(best=best, ran=len(path), n=len(train), capped=len(path) >= max_iter)


# --- One neuron, every model ---------------------------------------------------------------------------

LINEAR_LOSS = ["bwt_cs", "dog", "pixels", "linear", "threshold_aa", "threshold_ab", "threshold_ba",
               "threshold_bb", "half_squaring_a", "half_squaring_b", "contrast_normalized"]
LOGISTIC = [("logistic_aa", "log", "bwt"), ("logistic_ab", "log", "linear"),
            ("logistic_ba", "mse", "bwt"), ("logistic_bb", "mse", "linear")]


def _join(runs, movies, crf):
    m = [movies[r["movie"]] for r in runs]
    P = np.concatenate([q["img"][r["crf"] if crf else None].reshape(-1, 729) for q, r in zip(m, runs)])
    return P.astype(np.float32), np.concatenate([q["mean"] for q in m]), np.concatenate([q["sd"] for q in m])


def fit_cell(cell, movies, seeds, jackknives=10, parts=("bwt", "jackknife", "splits", "whole", "alt", "logistic")):
    """Every fit of one neuron, or those of `parts`. cell: dict(id, est=[runs], val=[runs]); a run holds psth, n, movie, crf.

    Returns weights (lag x channel) and predictions for the validation movie by fit name."""
    est, val = cell["est"], cell["val"]
    C0 = Cell(est)
    y = C0.y
    draws = [np.random.default_rng([seed, cell["index"]]) for seed in seeds]
    (train, stop, test), reserved = C0.split("draw", draws[0])
    out = dict(id=cell["id"], h={}, val={}, test_r={}, info={}, frames=len(C0.t), reserved=reserved, jackknife={})
    tv = np.arange(10, len(val[0]["n"])) if val else None

    def keep(name, S, h, info, Sv, link=None, te=test):
        out["h"][name] = h.astype(np.float32)
        out["info"][name] = info
        f = link or (lambda z: z)
        out["test_r"][name] = _corr(f(predict(S, h, te)), y[te])
        if Sv is not None:
            out["val"][name] = f(predict(Sv, h, tv))

    def prepare(model, crf=True, tr=train):
        P, mean, sd = _join(est, movies, crf)
        X = channels(model, P, mean, sd, tr)
        m, s = standardize(X, tr)
        Sv = None
        if val:
            Pv, mv, sv = _join(val[:1], movies, crf)
            if model.startswith("threshold"):  # thresholds from the training images
                k = len(tr)
                Xv = channels(model, np.concatenate([P[tr], Pv]), np.concatenate([mean[tr], mv]),
                              np.concatenate([sd[tr], sv]), np.arange(k))[k:]
            else:
                Xv = channels(model, Pv, mv, sv, None)
            Sv = ((Xv - m) / s).astype(np.float32)
        X -= m
        X /= s
        return X.astype(np.float32, copy=False), Sv, (m, s)

    def jackknife(name, C, stop, **kw):
        """E of the fits that leave out one block of the training frames, over all lags and at the peak."""
        jk = [boost(C, stop, leave=[k], **kw)[0]["best"] for k in range(jackknives)]
        out["jackknife"][name] = np.array([[excitation_index(h), excitation_index(h, peak=True)] for h in jk]).T
        return jk

    def tenths(name, S, Sv, with_jackknife=False):
        """The other draws of the two reserved tenths, and the last two tenths."""
        blocks = np.array_split(C0.t, 10)
        C = Columns(S, y, blocks)
        for q, rng in [(f"draw_{k + 1}", g) for k, g in enumerate(draws[1:])] + [("last_tenths", None)]:
            _, (i, j) = C0.split("draw" if rng else "last", rng)
            hs, info = boost(C, blocks[i], leave=(i, j))
            keep(f"{name}_{q}", S, hs["best"], info, Sv, te=blocks[j])
            if with_jackknife and rng:
                tr = np.concatenate([b for k, b in enumerate(blocks) if k not in (i, j)])
                jackknife(f"{name}_{q}", Columns(S, y, np.array_split(tr, jackknives)), blocks[i])

    if "bwt" in parts:
        S, Sv, (m, s) = prepare("contrast_filter")  # the rectified BWT, and the contrast filter last
        C = Columns(S, y, np.array_split(train, jackknives), 11)
        F = S.shape[1]
        bwt = np.arange(F) < 1458
        nodc = bwt & ~np.isin(np.arange(F), (728, 1457))
        hs, info = boost(C, stop, allowed=bwt, nlag=10)
        for k, h in hs.items():
            keep("bwt" if k == "best" else "bwt_" + k, S, h, info, Sv)
        out["fig9"] = hyperchannels(S[:, :1458], (m / s)[:1458], hs["best"][:, :1458], C0.t)
        hs, info = boost(C, stop, allowed=nodc, nlag=10)
        keep("bwt_no_constant", S, hs["best"], info, Sv)
        hs, info = boost(C, stop, allowed=bwt)
        keep("bwt_11_lags", S, hs["best"], info, Sv)
        hs, info = boost(C, stop, nlag=10)
        keep("contrast_filter", S, hs["best"], info, Sv)
        if "jackknife" in parts:
            jk = jackknife("bwt", C, stop, allowed=bwt, nlag=10)
            keep("bwt_jackknife_mean", S, np.mean(jk, 0), {}, Sv)
        del C
        if "splits" in parts:
            (tr, st, te), _ = C0.split("frames", np.random.default_rng([seeds[0], cell["index"]]))
            hs, info = boost(Columns(S, y, [tr]), st, allowed=bwt)
            keep("bwt_random_frames", S, hs["best"], info, Sv, te=te)
            tenths("bwt", S[:, :1458], Sv, with_jackknife=True)
        if "logistic" in parts:
            for name, loss, base in LOGISTIC:
                if base == "bwt":
                    h, b, info = boost_logistic(S[:, :1458], y, train, stop, loss)
                    keep(name, S, h, info, Sv, link=lambda z: 1 / (1 + np.exp(-(z + b))))
        del S
    if "whole" in parts:
        S, Sv, _ = prepare("bwt", crf=False)
        hs, info = boost(Columns(S, y, [train]), stop)
        keep("bwt_whole_image", S, hs["best"], info, Sv)
        jackknife("bwt_whole_image", Columns(S, y, np.array_split(train, jackknives)), stop)
        if "splits" in parts:
            tenths("bwt_whole_image", S, Sv)
        del S
    for model in LINEAR_LOSS if "alt" in parts else ():
        S, Sv, _ = prepare(model)
        hs, info = boost(Columns(S, y, [train]), stop)
        keep(model, S, hs["best"], info, Sv)
        if model == "linear" and "logistic" in parts:
            for name, loss, base in LOGISTIC:
                if base == "linear":
                    h, b, info = boost_logistic(S, y, train, stop, loss)
                    keep(name, S, h, info, Sv, link=lambda z: 1 / (1 + np.exp(-(z + b))))
        del S
    return out


def _fit_job(args):
    return fit_cell(args[0], _MOVIES, args[1], parts=args[2])


def fit_all(cells, movies, seeds, parts, workers=4):
    """fit_cell for every neuron, the longest recordings first, sharing the movies between processes."""
    global _MOVIES
    _MOVIES = movies
    order = sorted(cells, key=lambda c: -sum(len(r["n"]) for r in c["est"]))
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as ex:
        return {o["id"]: o for o in ex.map(_fit_job, [(c, seeds, parts) for c in order])}
