"""Streaming and low-level features for CRCNS mc-1 (Farrokhi and Erfanian 2020).

The data set is one tar.gz in the public bucket crcnsarchive. `stream_sessions` reads it once, as a
stream, holding one session in memory at a time and writing nothing to disk. `band_power` reduces each
session to the paper's low-level features.

Where the parameters come from (paper section numbers; D and O codes are those of the claims file):
- common average reference (2.3); AR model of order 20 by the modified covariance method, 1 s interval,
  100 ms step, seven bands, mean power, log (2.4.1; D1).
- the paper does not say at which frequencies the AR spectrum is averaged. Mains interference at 50 Hz, on the
  border of gamma1 and gamma2, makes peaks far narrower than any usual spacing, so a grid misjudges them. The base
  (`lp`) is the mean of the AR spectrum over the band itself: a sum over 40 midpoints after every sharp peak is
  subtracted as a Lorentzian, plus the Lorentzians' exact integrals. The notebook checks it against 20000
  points. The mean over 40 equally spaced points per band (`lp40`) is kept as another reading.
- the lower edge of delta is the Methods' 0.3 Hz (D1).
"""
import hashlib
import io
import queue
import tarfile
import threading
import urllib.request

import numba
import numpy as np
import scipy.io
import scipy.signal

URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/mc-1/live/data.tar.gz"  # crcns:mc-1/unversioned
CHECKSUMS = "https://crcnsarchive.s3-us-west-2.amazonaws.com/mc-1/live/checksums.md5"
BANDS = ["delta", "theta-alpha", "beta", "gamma1", "gamma2", "gamma3", "hfECoG"]
EDGES = [(0.3, 5), (5, 15), (15, 30), (30, 50), (50, 100), (100, 200), (200, 400)]
ORDER, WIN, STEP, FS = 20, 1000, 100, 1000.0


def _grid(n, mid=False):
    """Frequencies in radians per sample, n per band, and the cosines and sines of their multiples."""
    f = np.concatenate([a + (b - a) * ((np.arange(n) + .5) / n if mid else np.linspace(0, 1, n)) for a, b in EDGES])
    w = 2 * np.pi * f / FS
    k = np.arange(ORDER + 1)
    return w, np.cos(w[:, None] * k), np.sin(w[:, None] * k)


@numba.njit(fastmath=False)
def _peak(a, w):
    """Newton steps from w to the nearest minimum of |A|^2. Returns its place, its value and half its curvature."""
    for it in range(12):
        re = im = r1 = i1 = r2 = i2 = 0.0
        c, s, ck, sk = np.cos(w), np.sin(w), 1.0, 0.0
        for k in range(len(a)):
            re += a[k] * ck
            im += a[k] * sk
            r1 -= k * a[k] * sk
            i1 += k * a[k] * ck
            r2 -= k * k * a[k] * ck
            i2 -= k * k * a[k] * sk
            ck, sk = ck * c - sk * s, sk * c + ck * s
        d1 = 2 * (re * r1 + im * i1)
        d2 = 2 * (r1 * r1 + i1 * i1 + re * r2 + im * i2)
        if not d2 > 0:
            return w, 0.0, -1.0
        if abs(d1 / d2) < 1e-13 or it == 11:
            break
        w -= d1 / d2
    return w, re * re + im * im, d2 / 2


@numba.njit(fastmath=False)
def _band_means(a, w, C, S, edges, nper, out):
    """Mean of 1 / |A|^2 over each band; w holds the midpoints."""
    nq, nb = len(w), len(edges)
    P = np.empty(nq)
    for q in range(nq):
        re = im = 0.0
        for k in range(len(a)):
            re += C[q, k] * a[k]
            im += S[q, k] * a[k]
        P[q] = re * re + im * im
    pw, pm, pk, n = np.empty(20), np.empty(20), np.empty(20), 0
    for q in range(1, nq - 1):
        if P[q] <= P[q - 1] and P[q] < P[q + 1] and n < 20:
            v, m, k = _peak(a, w[q])
            gap = max(w[q + 1] - w[q], w[q] - w[q - 1])
            if k > 0 and m > 0 and abs(v - w[q]) < 2 * gap and np.sqrt(m / k) < 4 * gap:      # narrower than the grid resolves
                pw[n], pm[n], pk[n] = v, m, k
                n += 1
    for b in range(nb):
        lo, hi = edges[b, 0], edges[b, 1]
        v = 0.0
        for q in range(b * nper, (b + 1) * nper):
            v += 1 / P[q]
            for i in range(n):
                v -= 1 / (pm[i] + pk[i] * (w[q] - pw[i]) ** 2)
        v /= nper
        for i in range(n):
            t = np.sqrt(pk[i] / pm[i])
            v += (np.arctan((hi - pw[i]) * t) - np.arctan((lo - pw[i]) * t)) / np.sqrt(pm[i] * pk[i]) / (hi - lo)
        out[b] = v


@numba.njit(parallel=True, cache=False, fastmath=True)
def _ar_bands(x, starts, w, Cm, Sm, C, S, edges, nper):
    """x: channels x samples. Returns windows x channels x bands, log mean AR power, over the band and on the grid C, S."""
    p, N = ORDER, WIN
    nch, nw, nb = x.shape[0], len(starts), len(edges)
    out, grid = np.full((nw, nch, nb), np.nan, np.float32), np.full((nw, nch, nb), np.nan, np.float32)
    for c in numba.prange(nch):
        xc = x[c]
        G = np.empty((p + 1, p + 1))
        L = np.zeros((p, p))
        a = np.empty(p + 1)
        z = np.empty(p)
        r = np.empty(p + 1)
        bm = np.empty(nb)
        for iw in range(nw):
            s = starts[iw]
            # covariance matrix c(i,j) = sum_{n=p}^{N-1} x[n-i] x[n-j]; first row directly, the rest by recursion
            K = np.empty((p + 1, p + 1))
            for j in range(p + 1):
                v = 0.0
                for n in range(s + p, s + N):
                    v += xc[n] * xc[n - j]
                r[j] = v
                K[0, j] = v
                K[j, 0] = v
            for i in range(p):
                for j in range(i, p):
                    v = (K[i, j] + xc[s + p - 1 - i] * xc[s + p - 1 - j]
                         - xc[s + N - 1 - i] * xc[s + N - 1 - j])
                    K[i + 1, j + 1] = v
                    K[j + 1, i + 1] = v
            for i in range(p + 1):          # forward plus backward errors
                for j in range(p + 1):
                    G[i, j] = K[i, j] + K[p - i, p - j]
            ok = True                       # Cholesky of G[1:,1:]
            for i in range(p):
                for j in range(i + 1):
                    v = G[i + 1, j + 1]
                    for k in range(j):
                        v -= L[i, k] * L[j, k]
                    if i == j:
                        if not v > 0:
                            ok = False
                            break
                        L[i, i] = np.sqrt(v)
                    else:
                        L[i, j] = v / L[j, j]
                if not ok:
                    break
            if not ok:
                continue
            for i in range(p):
                v = -G[i + 1, 0]
                for k in range(i):
                    v -= L[i, k] * z[k]
                z[i] = v / L[i, i]
            for i in range(p - 1, -1, -1):
                v = z[i]
                for k in range(i + 1, p):
                    v -= L[k, i] * a[k + 1]
                a[i + 1] = v / L[i, i]
            a[0] = 1.0
            e = 0.0
            for j in range(p + 1):
                e += G[0, j] * a[j]
            e /= 2 * (N - p)
            _band_means(a, w, Cm, Sm, edges, Cm.shape[0] // nb, bm)
            for b in range(nb):
                out[iw, c, b] = np.log(e * bm[b])
                acc = 0.0
                for q in range(b * nper, (b + 1) * nper):
                    re = 0.0
                    im = 0.0
                    for k in range(p + 1):
                        re += C[q, k] * a[k]
                        im += S[q, k] * a[k]
                    acc += 1.0 / (re * re + im * im)
                grid[iw, c, b] = np.log(e * acc / nper)
    return out, grid


def band_power(ecog, nper=40):
    """Log band power, windows x 64 x 7: the mean over the band and the mean over `nper` equally spaced points;
    and the index of the last sample of each window. ecog is samples x channels at 1 kHz; the common average is
    removed here."""
    x = ecog - ecog.mean(1, keepdims=True)
    x = np.ascontiguousarray(x.T)
    starts = np.arange(0, x.shape[1] - WIN + 1, STEP)
    w, Cm, Sm = _grid(40, mid=True)
    _, C, S = _grid(nper)
    lp, grid = _ar_bands(x, starts, w, Cm, Sm, C, S, 2 * np.pi * np.array(EDGES) / FS, nper)
    return lp, grid, starts + WIN - 1


def stream_sessions(url=URL):
    """Yield (paradigm, session, ecog dict, motion dict, md5 of ECoG.mat) one session at a time."""
    with urllib.request.urlopen(url) as r, tarfile.open(fileobj=r, mode="r|gz", bufsize=2**20) as tf:
        held = {}
        for m in tf:
            if not m.name.endswith(".mat"):
                continue
            _, paradigm, session, fname = m.name.split("/")
            raw = tf.extractfile(m).read()
            held.setdefault((paradigm, session), {})[fname] = (
                scipy.io.loadmat(io.BytesIO(raw)), hashlib.md5(raw).hexdigest())
            del raw
            h = held[(paradigm, session)]
            if len(h) == 2:
                del held[(paradigm, session)]
                yield paradigm, session, h["ECoG.mat"][0], h["Motion.mat"][0], h["ECoG.mat"][1]


def _grid_check(X):
    """Largest difference of log power per band between the band mean and 20000 points, 5 windows 10 s apart."""
    Y = np.concatenate([X[k * 10000:k * 10000 + WIN] - X[k * 10000:k * 10000 + WIN].mean(1, keepdims=True) for k in range(5)])
    w, Cm, Sm = _grid(40, mid=True)
    _, C, S = _grid(20000)
    a, b = _ar_bands(np.ascontiguousarray(Y.T), np.arange(5) * WIN, w, Cm, Sm, C, S, 2 * np.pi * np.array(EDGES) / FS, 20000)
    return np.abs(a - b).max((0, 1))


def mains(X, freqs=(50, 100, 150)):
    """Power at the mains frequency and two harmonics over the median of its neighbours (1 to 4 Hz away), median
    over channels, first two minutes, after the common average is removed."""
    f, P = scipy.signal.welch(X[:120000] - X[:120000].mean(1, keepdims=True), FS, nperseg=4000, axis=0)
    near = lambda h: (np.abs(f - h) > 1) & (np.abs(f - h) < 4)
    return [float(np.median(P[np.argmin(np.abs(f - h))] / np.median(P[near(h)], 0))) for h in freqs]


def summarise(paradigm, session, e, m, md5):
    """Features, motion and the checks' numbers for one session."""
    X, te, tm = e["ECoG"], e["ECoG_time"].ravel(), m["Motion_time"].ravel()
    lp, lp40, end = band_power(X)
    clip = np.abs(X) >= 3413.0
    car = X[::5] - X[::5].mean(1, keepdims=True)
    return dict(lp=lp, lp40=lp40, mains=mains(X), te_end=te[end], tm=tm, pos={k: m[k] for k in ("Right_Wrist", "Left_Wrist") if k in m},
                fs=float(e["Fs"].item()), fsm=float(m["Fsm"].item()), dur=float(te[-1]), n=len(X),
                nan=int(np.isnan(X).sum()) + sum(int(np.isnan(m[k]).sum()) for k in m if k.endswith("Wrist")),
                dt=(float(np.diff(te).min()), float(np.diff(te).max())),
                dm=(float(np.diff(tm).min()), float(np.median(np.diff(tm))), float(np.diff(tm).max())),
                sd=X.std(0), xmax=float(np.abs(X).max()), clip=float(clip.any(1).mean()), clip_ch=clip.mean(0), cc=np.corrcoef(car.T),
                names=sorted(k for k in (*e, *m) if k[0] != "_"), grid=_grid_check(X), md5=md5)


def load_all():
    """Every session, {(paradigm, session): summary}. Reading runs in a thread, one session ahead."""
    q, D = queue.Queue(maxsize=1), {}

    def read():
        try:
            for item in stream_sessions():
                q.put(item)
            q.put(None)
        except Exception as err:                    # pass a failed download on to the caller
            q.put(err)
    threading.Thread(target=read, daemon=True).start()
    while (item := q.get()) is not None:
        if isinstance(item, Exception):
            raise item
        D[item[0], item[1]] = summarise(*item)
        del item
    number = lambda k: int(k[1].split("(S")[1][:-1])
    return dict(sorted(D.items(), key=lambda kv: (kv[0][0], number(kv[0]))))


@numba.njit(parallel=True)
def mi_knn(X, Y, k=3):
    """Kraskov, Stoegbauer and Grassberger (2004) estimate 1, k = 3, in bits. X: samples x features,
    Y: samples x targets, both scaled to unit SD. Returns features x targets."""
    n, nx, ny = X.shape[0], X.shape[1], Y.shape[1]
    psi = np.empty(n + 2)
    psi[1] = -0.5772156649015329
    for i in range(1, n + 1):
        psi[i + 1] = psi[i] + 1.0 / i
    out = np.empty((nx, ny))
    for f in numba.prange(nx):
        order = np.argsort(X[:, f])
        x = X[order, f]
        for t in range(ny):
            y = Y[order, t]
            ys = np.sort(y)
            acc = 0.0
            for i in range(n):
                best = np.full(k, np.inf)
                l, r = i - 1, i + 1
                while True:                         # walk outwards in x until no closer point is possible
                    dl = x[i] - x[l] if l >= 0 else np.inf
                    dr = x[r] - x[i] if r < n else np.inf
                    if min(dl, dr) >= best[k - 1]:
                        break
                    if dl <= dr:
                        d = max(dl, abs(y[l] - y[i]))
                        l -= 1
                    else:
                        d = max(dr, abs(y[r] - y[i]))
                        r += 1
                    if d < best[k - 1]:
                        j = k - 1
                        while j > 0 and best[j - 1] > d:
                            best[j] = best[j - 1]
                            j -= 1
                        best[j] = d
                e = best[k - 1]
                a = np.searchsorted(x, x[i] + e, side="left") - np.searchsorted(x, x[i] - e, side="right") - 1
                b = np.searchsorted(ys, y[i] + e, side="left") - np.searchsorted(ys, y[i] - e, side="right") - 1
                acc += psi[max(a, 0) + 1] + psi[max(b, 0) + 1]
            out[f, t] = max(psi[k] + psi[n] - acc / n, 0.0) / np.log(2)
    return out


def electrodes():
    """Electrode positions of Figure 1(c), in mm, by electrode number (1 to 64): rows of 3 or 4 from posterior
    to anterior, numbered from lateral to medial, alternate rows offset by half the 5 mm spacing."""
    xy, n = {}, 1
    for row in range(17):
        cols = {0: (2, 1, 0), 1: (2, 1, 0), 4: (3, 2, 1), 16: (3, 2, 1)}.get(row, (3, 2, 1, 0))
        for c in cols:
            xy[n] = (5 * c + (2.5 if row % 2 else 0), 2.3 * row)
            n += 1
    return np.array([xy[i] for i in range(1, 65)])
