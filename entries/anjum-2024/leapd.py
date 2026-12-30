"""Loading OpenNeuro ds004584 (snapshot 1.0.0) and the measures of Anjum et al. (2024).

Where each choice comes from. The letters are those of the header of claims/anjum-2024.yaml. "The
2020 code" is the MATLAB code of the group's 2020 LEAPD paper (bit.ly/2QD3N7j, folder "sharable
code"), used where this paper is silent, as the claims file says.

- 60 electrodes, energy normalization, FFT line-noise removal: E. The replacement of the bins of 57 to
  63, 177 to 183 and 197 to 203 Hz by their neighbours follows lpf_smooth_x4.m.
- Welch spectrum (600-sample Hamming window, 300 overlap, 600-point FFT, no detrending, as MATLAB's
  pwelch) and trapezoidal band power: S.
- Butterworth bandpass, butter(6, band) as second-order sections run forward and backward, and Burg's LPC: L.
  create_filter.m has "Order=6; ... [z,p,k] = butter(Order,Ws); [sos,g] = zp2sos(z,p,k);" and
  FilterDataNewGeneralized.m "M1=filtfilt(sos,g,double(M1));", so the code uses sections, not the transfer
  function, and a filter of 12 poles applied twice. The paper says "6th order"; butter(3, band), which has
  6 poles, is run in filter_checks.ipynb. The Yule-Walker estimator is run in lpc_estimator.ipynb.
- Class subspaces, distances and index: L, equations 2 to 6 of the paper, read as the text has them.
- Folds are stratified by class: V. How participants are dealt to folds is a standard choice.
- Spearman partial correlation given age, two-sided p from t with N - 3 degrees of freedom: R.

Rounding. LPC of order 7 to 10 in a narrow band is close to rounding precision, so for some combinations of
the search the last digit matters. The compiled code is therefore made for one instruction set (AVX2 with
FMA) on every x86-64 processor, which gives the same numbers on each, and the coefficients are centred before
the fold means are taken. lpc_estimator.ipynb shows what a change in the last digit does under each seed.
"""
import concurrent.futures as cf
import io
import json
import os
import platform

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
if platform.machine() in ("x86_64", "AMD64"):                 # the same machine code on every x86-64 processor
    os.environ["NUMBA_CPU_NAME"] = "haswell"                  # (AVX2 and FMA), see "Rounding" above
    os.environ["NUMBA_CPU_FEATURES"] = ""
import numba as nb
import numpy as np
import pandas as pd
import requests
import scipy.fft as sfft
import scipy.io as sio
from scipy import signal, stats

nb.set_num_threads(min(4, os.cpu_count() or 1))
DATASET, TAG, FS = "ds004584", "1.0.0", 500.0
KMAX = 10
KS = np.arange(2, KMAX + 1)                                   # LPC orders searched (H)
BANDS = [(lo, hi) for lo in range(2, 35) for hi in range(lo + 1, 35) if hi - lo > 4]   # H
CANON = {"delta": (1, 4), "theta": (4, 8), "alpha": (8, 13), "beta": (13, 30), "gamma": (31, 100)}
NOTCH = ((57, 63), (177, 183), (197, 203))
FM = {"contract", "reassoc", "nsz", "arcp"}
PAD = 36                                                      # filtfilt's 3 x filter order


# ---------------------------------------------------------------- loading
def list_files():
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (DATASET, TAG))
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def fetch(files, name):
    for k in range(5):
        try:
            r = requests.get(files[name]["urls"][0], timeout=120)
            r.raise_for_status()
            assert len(r.content) == files[name]["size"]
            return r.content
        except Exception:
            if k == 4:
                raise


def participants(files):
    d = pd.read_csv(io.BytesIO(fetch(files, "participants.tsv")), sep="\t")
    d["pd"] = d.GROUP == "PD"
    d["impaired"] = d.MOCA < 26
    return d


def read_recording(files, sub):
    """header facts and the float32 samples [channel, time] of one participant, in memory"""
    p = f"{sub}/eeg/{sub}_task-Rest_"
    E = sio.loadmat(io.BytesIO(fetch(files, p + "eeg.set")), squeeze_me=True, struct_as_record=False)
    labels = [c.labels for c in E["chanlocs"]]
    side = json.loads(fetch(files, p + "eeg.json"))
    chan = pd.read_csv(io.BytesIO(fetch(files, p + "channels.tsv")), sep="\t").name.tolist()
    x = np.frombuffer(fetch(files, p + "eeg.fdt"), "<f4").reshape(-1, len(labels)).T
    ev = np.atleast_1d(E["event"])
    info = dict(sub=sub, original=str(E["comments"]), srate=float(E["srate"]), json_srate=side["SamplingFrequency"],
                pnts=int(E["pnts"]), T=x.shape[1], json_duration=side["RecordingDuration"], labels=labels,
                channels_tsv_agrees=chan == labels, events=[str(e.type) for e in ev],
                reference=side["EEGReference"])
    return info, x


NOT_USED = {"Iz", "I1", "I2", "Resp", "X", "Y", "Z", "FT9", "PO3", "PO4"}   # not in every recording, or left out (E)


def load_all(files, subs, workers=6):
    """infos and the 60 electrodes that every participant has (float32), without Iz, I1 and I2"""
    def one(s):
        info, x = read_recording(files, s)
        keep = [c for c in info["labels"] if c not in NOT_USED]
        return info, sorted(keep), x[[info["labels"].index(c) for c in sorted(keep)]].copy()
    with cf.ThreadPoolExecutor(workers) as ex:
        got = list(ex.map(one, subs))
    assert all(g[1] == got[0][1] for g in got)
    return [g[0] for g in got], got[0][1], [g[2] for g in got]


# ---------------------------------------------------------------- E, preprocessing
def prep(x, demean=False):
    """x [channel, time]; divided by the root of its total energy, then line noise replaced"""
    x = np.asarray(x, float)
    if demean:                                                # variant only
        x = x - x.mean(1, keepdims=True)
    x = x / np.sqrt((x ** 2).sum(1, keepdims=True))
    if x.shape[1] % 2 == 0:                                   # lpf_smooth_x4.m drops the first sample
        x = x[:, 1:]
    n = x.shape[1]
    F = sfft.rfft(x, axis=1, workers=4)
    f = np.arange(F.shape[1]) * FS / n
    for lo, hi in NOTCH:
        b = np.flatnonzero((f >= lo) & (f <= hi))
        h = len(b) // 2
        F[:, b[:h]] = F[:, b[:h] - h]
        F[:, b[-h:]] = F[:, b[-h:] + h]
        if len(b) % 2:
            F[:, b[h]] = (F[:, b[h] - 1] + F[:, b[h] + 1]) / 2
    return sfft.irfft(F, n, axis=1, workers=4)


# ---------------------------------------------------------------- S, spectra
def welch(x):
    return signal.welch(x, FS, window=signal.get_window("hamming", 600, fftbins=False), nperseg=600,
                        noverlap=300, nfft=600, detrend=False, axis=-1)


def band_power(f, P, relative=False):
    """[..., 5] power in the canonical bands; relative divides by the total area first (S-b)"""
    if relative:
        P = P / np.trapezoid(P, axis=-1)[..., None]
    out = []
    for lo, hi in CANON.values():
        k = (f >= lo) & (f <= hi)
        out.append(np.trapezoid(P[..., k], f[k], axis=-1))
    return np.stack(out, -1)


# ---------------------------------------------------------------- L, filter and LPC
def design(bands, order=6):
    """butter(order, band) as sections g (1 - z^-2) / (1 + a1 z^-1 + a2 z^-2): rows g, a1, a2. As in
    create_filter.m of the 2020 code ("[z,p,k] = butter(Order,Ws); [sos,g] = zp2sos(z,p,k);", Order = 6), the
    sections come from the poles and not from the transfer function; the band-pass has 2 x order poles."""
    S = np.zeros((len(bands), order, 3))
    for i, b in enumerate(bands):
        _, p, k = signal.butter(order, b, "bandpass", fs=FS, output="zpk")
        c = p[p.imag > 1e-12]
        c = c[np.argsort(np.abs(c))]
        real = np.sort(p[np.abs(p.imag) <= 1e-12].real)       # a wide band of odd order has two real poles
        a1 = np.concatenate([-(real[::2] + real[1::2]), -2 * c.real])
        a2 = np.concatenate([real[::2] * real[1::2], np.abs(c) ** 2])
        S[i] = np.column_stack([np.full(order, k ** (1 / order)), a1, a2])
    return S


@nb.njit(fastmath=FM, error_model="numpy", cache=False)
def _filtfilt(x, s, buf, z1, z2):
    """x [time, lane]; the zero-phase result is buf[PAD:PAD + time] (odd reflection at both ends)"""
    T, L = x.shape
    N = T + 2 * PAD
    J = s.shape[0]
    for i in range(PAD):
        for l in range(L):
            buf[i, l] = 2 * x[0, l] - x[PAD - i, l]
            buf[PAD + T + i, l] = 2 * x[T - 1, l] - x[T - 2 - i, l]
    for t in range(T):
        for l in range(L):
            buf[PAD + t, l] = x[t, l]
    for d in range(2):
        a = 0 if d == 0 else N - 1
        st = 1 - 2 * d
        for q in range(J):                                    # steady state for the first value
            for l in range(L):
                u = -s[q, 0] * buf[a, l] if q == 0 else 0.0
                z1[q, l] = u
                z2[q, l] = u
        for t in range(N):
            r = buf[a + st * t]
            for q in range(J):
                g = s[q, 0]; a1 = s[q, 1]; a2 = s[q, 2]
                p1 = z1[q]; p2 = z2[q]
                for l in range(L):
                    u = g * r[l]
                    y = u + p1[l]
                    p1[l] = p2[l] - a1 * y
                    p2[l] = -u - a2 * y
                    r[l] = y


@nb.njit(fastmath=FM, error_model="numpy")
def _update(f, b, k):
    for j in range(f.shape[0]):
        u = f[j]; w = b[j]
        f[j] = u + k * w
        b[j] = w + k * u


@nb.njit(fastmath=FM, error_model="numpy")
def _sums(f, b):
    p = 0.0; q = 0.0; r = 0.0
    for j in range(f.shape[0]):
        p += f[j] * b[j]; q += f[j] * f[j]; r += b[j] * b[j]
    return p, q + r


@nb.njit(error_model="numpy")
def _burg(y, f, b, refl):
    """Burg's reflection coefficients of orders 1 to KMAX, in blocks that stay in the cache"""
    T = y.shape[0]
    f[:] = y; b[:] = y
    num, den = _sums(f[1:], b[:T - 1])
    for m in range(1, KMAX + 1):
        k = -2 * num / den
        refl[m - 1] = k
        if m == KMAX:
            break
        n = T - m
        num = 0.0; den = 0.0
        for i in range(0, n, 1024):
            e = min(i + 1024, n)
            _update(f[m + i:m + e], b[i:e], k)
            j = max(i, 1)
            p, q = _sums(f[m + j:m + e], b[j - 1:e - 1])
            num += p; den += q


@nb.njit(fastmath=FM, error_model="numpy")
def _dot(a, b):
    s = 0.0
    for i in range(a.shape[0]):
        s += a[i] * b[i]
    return s


@nb.njit(error_model="numpy")
def _autocorr(y, out):
    T = y.shape[0]
    out[:] = 0
    for i in range(0, T, 1024):
        for m in range(KMAX + 1):
            e = min(i + 1024, T - m)
            if e > i:
                out[m] += _dot(y[i:e], y[i + m:e + m])


@nb.njit(parallel=True, error_model="numpy")
def _extract(X, S, refl, ac, L, nt, want_ac):
    C, T = X.shape
    B = S.shape[0]
    G = (C + L - 1) // L
    xi = np.empty((G, T, L))
    for g in nb.prange(G):
        for t in range(T):
            for l in range(L):
                xi[g, t, l] = X[min(g * L + l, C - 1), t]
    W = np.empty((nt, T + 2 * PAD, L))
    Y = np.empty((nt, 3, T))
    for h in nb.prange(nt):
        z1 = np.empty((S.shape[1], L)); z2 = np.empty((S.shape[1], L))
        buf = W[h]; y = Y[h, 0]
        for w in range(h, G * B, nt):
            g = w // B
            b = w - g * B
            _filtfilt(xi[g], S[b], buf, z1, z2)
            for l in range(min(L, C - g * L)):
                c = g * L + l
                for t in range(T):
                    y[t] = buf[PAD + t, l]
                if want_ac:
                    _autocorr(y, ac[c, b])
                _burg(y, Y[h, 1], Y[h, 2], refl[c, b])


def encode(X, bands, order=6, autocorr=False):
    """Burg reflection coefficients [channel, band, 10] and, if asked for, autocorrelations [channel, band, 11]"""
    refl = np.empty((len(X), len(bands), KMAX))
    ac = np.empty((len(X), len(bands), KMAX + 1)) if autocorr else np.empty((1, 1, 1))
    _extract(np.ascontiguousarray(X), design(bands, order), refl, ac, min(20, len(X)), 4, autocorr)
    return (refl, ac) if autocorr else refl


def yule_walker(ac):
    """reflection coefficients of the autocorrelation method (Levinson), a variant"""
    ac = np.asarray(ac)
    k = np.empty(ac.shape[:-1] + (KMAX,))
    a = np.ones(ac.shape[:-1] + (1,))
    e = ac[..., 0].copy()
    for m in range(1, KMAX + 1):
        r = -(a * ac[..., m:0:-1]).sum(-1) / e
        k[..., m - 1] = r
        z = np.zeros(ac.shape[:-1] + (1,))
        a = np.concatenate([a, z], -1) + r[..., None] * np.concatenate([a, z], -1)[..., ::-1]
        e = e * (1 - r ** 2)
    return k


@nb.njit
def _lpc(k, K, a):
    """a_1 to a_K from the reflection coefficients"""
    t = np.empty(K)
    for m in range(K):
        for i in range(m):
            t[i] = a[i] + k[m] * a[m - 1 - i]
        a[:m] = t[:m]
        a[m] = k[m]


@nb.njit
def lpc_matrix(R, K):
    A = np.empty((R.shape[0], K))
    for i in range(R.shape[0]):
        _lpc(R[i], K, A[i])
    return A


# ---------------------------------------------------------------- L, index and cross-validation
@nb.njit(error_model="numpy")
def components(V):
    """principal directions (rows, largest variance first) of centred data V [K, participant]:
    Householder QR, then one-sided Jacobi on the triangular factor; V is overwritten"""
    K, n = V.shape
    R = np.zeros((K, K))
    for q in range(K):
        v = V[q, q:]
        s = np.sqrt(_dot(v, v))
        if v[0] > 0:
            s = -s
        R[q, q] = s
        v[0] -= s
        h = _dot(v, v)
        for d in range(q + 1, K):
            u = V[d, q:]
            if h > 0:
                g = 2 * _dot(v, u) / h
                for i in range(n - q):
                    u[i] -= g * v[i]
            R[q, d] = u[0]
    for sweep in range(30):
        off = 0.0
        for i in range(K - 1):
            for j in range(i + 1, K):
                x = R[i]; y = R[j]
                aa = _dot(x, x); bb = _dot(y, y); ab = _dot(x, y)
                if ab == 0.0:
                    continue
                o = abs(ab) / np.sqrt(aa * bb)
                off = max(off, o)
                if o < 1e-15:
                    continue
                z = (bb - aa) / (2 * ab)
                t = 1 / (abs(z) + np.sqrt(1 + z * z))
                if z < 0:
                    t = -t
                c = 1 / np.sqrt(1 + t * t); w = c * t
                for d in range(K):
                    p = x[d]; q = y[d]
                    x[d] = c * p - w * q
                    y[d] = w * p + c * q
        if off < 1e-8:                                        # convergence is quadratic
            break
    sv = np.empty(K)
    for i in range(K):
        sv[i] = np.sqrt(_dot(R[i], R[i]))
    P = np.empty((K, K))
    o = np.argsort(-sv)
    for i in range(K):
        P[i] = R[o[i]] / sv[o[i]]
    return P


@nb.njit(error_model="numpy")
def _dist2(A, train, test, out):
    """squared distance of the test rows to the affine subspaces of 1 to K-1 components of the train rows"""
    N, K = A.shape
    n = 0
    for i in range(N):
        n += train[i]
    V = np.empty((K, n)); m = np.empty(K)
    for d in range(K):
        j = 0; s = 0.0
        for i in range(N):
            if train[i]:
                V[d, j] = A[i, d]; s += A[i, d]; j += 1
        m[d] = s / n
        for i in range(n):
            V[d, i] -= m[d]
    P = components(V)
    for i in range(N):
        if test[i]:
            s = 0.0
            for q in range(K - 1, 0, -1):                     # what the first q components leave
                c = 0.0
                for d in range(K):
                    c += P[q, d] * (A[i, d] - m[d])
                s += c * c
                out[i, q - 1] = s


@nb.njit(error_model="numpy")
def centred(A):
    """A less its mean over participants. Distances do not change, and the fold means then lose no digits
    against the spread along the smallest components, which for high orders is close to rounding"""
    B = np.empty_like(A)
    for k in range(A.shape[1]):
        s = 0.0
        for i in range(A.shape[0]):
            s += A[i, k]
        s /= A.shape[0]
        for i in range(A.shape[0]):
            B[i, k] = A[i, k] - s
    return B


@nb.njit(error_model="numpy")
def cv_index(A, low, fold):
    """held-out index [participant, n - 1] for n = 1 to K-1; low marks the impaired class"""
    N, K = A.shape
    A = centred(A)
    d = np.empty((2, N, K - 1))
    for v in range(fold.max() + 1):
        test = fold == v
        for c in range(2):
            _dist2(A, (~test) & (low == (c == 0)), test, d[c])
    a = np.sqrt(d[0]); b = np.sqrt(d[1])
    return a / (a + b)


@nb.njit(error_model="numpy")
def loo_index(A, low, n):
    """the same for leave-one-out and one n: a class is refitted only when it loses its member"""
    N, K = A.shape
    A = centred(A)
    d = np.empty((2, N, K - 1))
    for c in range(2):
        mine = low == (c == 0)
        _dist2(A, mine, ~mine, d[c])
        for i in range(N):
            if mine[i]:
                test = np.zeros(N, nb.boolean); test[i] = True
                _dist2(A, mine & ~test, test, d[c])
    a = np.sqrt(d[0, :, n - 1]); b = np.sqrt(d[1, :, n - 1])
    return a / (a + b)


def stratified_folds(low, k, rng):
    """fold number of each participant, classes dealt evenly"""
    fold = np.empty(len(low), int)
    start = 0
    for c in (True, False):
        i = rng.permutation(np.flatnonzero(low == c))
        fold[i] = (np.arange(len(i)) + start) % k
        start += len(i)
    return fold


def ranks(x, axis=0):
    return stats.rankdata(x, axis=axis)


@nb.njit(parallel=True, error_model="numpy")
def _search(R, low, fold, zs, za, zsa, outA, outB):
    """zs, za: standardized ranks of score and age; zsa: their correlation"""
    N, C, B, _ = R.shape
    for w in nb.prange(C * B):
        c = w // B; b = w - c * B
        r = np.empty(N)
        for K in range(2, KMAX + 1):
            I = cv_index(lpc_matrix(R[:, c, b], K), low, fold)
            for n in range(K - 1):
                o = np.argsort(I[:, n])
                for i in range(N):
                    r[o[i]] = i
                r -= r.mean()
                r /= np.sqrt((r * r).sum())
                x = (r * zs).sum(); y = (r * za).sum()
                outB[c, b, K - 2, n] = x
                outA[c, b, K - 2, n] = (x - y * zsa) / np.sqrt((1 - y * y) * (1 - zsa * zsa))


def search(R, score, age, low, fold):
    """H: rho of the held-out index with the score for every electrode, band, K and n;
    returns the age-adjusted (H-a) and the plain (H-b) correlations [electrode, band, K - 2, n - 1]"""
    z = []
    for v in (score, age):
        r = ranks(v); r = r - r.mean(); z.append(r / np.sqrt((r ** 2).sum()))
    A = np.full(R.shape[1:3] + (KMAX - 1, KMAX - 1), -np.inf); B = A.copy()
    _search(R, np.asarray(low), fold, z[0], z[1], float(z[0] @ z[1]), A, B)
    return A, B


def best(rho, bands=None):
    """per electrode: rho, band index, K, n; bands restricts electrode c to band index bands[c]"""
    out = []
    for c in range(len(rho)):
        r = rho[c]
        if bands is not None:
            r = np.full_like(r, -np.inf); r[bands[c]] = rho[c, bands[c]]
        b, k, n = np.unravel_index(np.argmax(r), r.shape)
        out.append((r[b, k, n], b, k + 2, n + 1))
    return pd.DataFrame(out, columns=["rho", "band", "K", "n"])


def geo_mean(I, axis=0):
    return np.exp(np.log(I).mean(axis))


def geo_mean_odds(I, axis=0):
    o = np.exp(np.log(I / (1 - I)).mean(axis))
    return o / (1 + o)


@nb.njit(parallel=True)
def _loo_many(As, Ks, ns, lows):
    E = As.shape[0]; S = lows.shape[0]; N = lows.shape[1]
    out = np.empty((E, S, N))
    for w in nb.prange(E * S):
        e = w // S; s = w - e * S
        out[e, s] = loo_index(As[e, :, :Ks[e]].copy(), lows[s], ns[e])
    return out


def coefficients(R, params):
    """LPC vectors [electrode, participant, 10] of the chosen electrodes; params has chan, band, K"""
    As = np.zeros((len(params), R.shape[0], KMAX))
    for j, p in enumerate(params.itertuples()):
        As[j, :, :p.K] = lpc_matrix(R[:, p.chan, p.band].copy(), int(p.K))
    return As


def loocv(As, params, lows):
    """leave-one-out single-electrode indices [electrode, labelling, participant]"""
    return _loo_many(As, params.K.to_numpy(np.int64), params.n.to_numpy(np.int64), np.atleast_2d(lows))


def kfold_rounds(As, params, low, k, rounds, rng):
    """combined held-out index [round, participant] of repeated stratified k-fold cross-validation"""
    folds = np.stack([stratified_folds(low, k, rng) for _ in range(rounds)])
    I = _kfold_many(As, params.K.to_numpy(np.int64), params.n.to_numpy(np.int64), np.asarray(low), folds)
    return I


@nb.njit(parallel=True)
def _kfold_many(As, Ks, ns, low, folds):
    E = As.shape[0]; S = folds.shape[0]; N = folds.shape[1]
    out = np.empty((E, S, N))
    for w in nb.prange(E * S):
        e = w // S; s = w - e * S
        out[e, s] = cv_index(As[e, :, :Ks[e]].copy(), low, folds[s])[:, ns[e] - 1]
    return out


# ---------------------------------------------------------------- statistics
def partial_spearman(x, y, covs):
    """Spearman partial correlation of x and y given the covariates, two-sided p"""
    Z = np.column_stack([np.ones(len(x))] + [ranks(np.asarray(c, float)) for c in covs])
    rx, ry = (r - Z @ np.linalg.lstsq(Z, r, rcond=None)[0] for r in (ranks(np.asarray(x)), ranks(np.asarray(y))))
    r = float(rx @ ry / np.sqrt((rx @ rx) * (ry @ ry)))
    df = len(x) - 2 - len(covs)
    return r, float(2 * stats.t.sf(abs(r) * np.sqrt(df / (1 - r * r)), df))


def auc(index, low):
    """area under the ROC curve for detecting the impaired class from a low index"""
    r = ranks(index); n1 = low.sum(); n0 = len(low) - n1
    return float((r[~low].sum() - n0 * (n0 + 1) / 2) / (n1 * n0))


def detection(index, low):
    call = index < 0.5
    return dict(auc=auc(index, low), acc=100 * np.mean(call == low), sens=100 * np.mean(call[low]),
                spec=100 * np.mean(~call[~low]))


def regression(index, score, degree):
    """Q: the index on the score; R2, F, p, log-likelihood, residual degrees of freedom"""
    X = np.vander(np.asarray(score, float) - np.mean(score), degree + 1)
    y = np.asarray(index, float); n = len(y)
    res = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    rss = res @ res; tss = ((y - y.mean()) ** 2).sum(); df = n - degree - 1
    F = (tss - rss) / degree / (rss / df)
    ll = -n / 2 * (np.log(2 * np.pi * rss / n) + 1)
    return dict(R2=1 - rss / tss, F=F, p=float(stats.f.sf(F, degree, df)), ll=ll, aic=-2 * ll + 2 * (degree + 2),
                rmse=np.sqrt(rss / df))


# ---------------------------------------------------------------- the claims that rest on the search
NAMED = ("P8", "PO7", "CP1", "CP2", "P6", "O2", "P4", "F4")   # the paper's eight electrodes
BROAD, LOWF = ("P6", "CP1", "CP2", "P8"), ("PO7", "O2", "P4", "F4")


def _in(x, target):
    return bool(abs(x - target) <= .1 * target + 1e-12)       # every tolerance used here is 10%


def _grade(full, part):
    return "reproduced" if full else "partially_reproduced" if part else "not_reproduced"


def chosen(rho, names, bands=BANDS):
    """best() with electrode names and band edges, strongest electrode first"""
    t = best(rho)
    t["chan"] = range(len(names)); t["name"] = list(names)
    t["lo"] = [bands[b][0] for b in t.band]; t["hi"] = [bands[b][1] for b in t.band]
    return t.sort_values("rho", ascending=False, kind="stable").reset_index(drop=True)


def evaluate(R, P, names, fold, rng, rounds=100):
    """The whole search for one split, then the numbers and outcomes of nine claims that rest on it, by the
    criteria of the claims file (reading V-a), as the main notebook applies them one by one. Used for variants
    and for the rounding test. rng() returns the generator of the k-fold rounds. One row for H-a, one for H-b."""
    score, age, low, pdg = P.MOCA.to_numpy(float), P.AGE.to_numpy(float), P.impaired.to_numpy(), P.pd.to_numpy()
    rows, tables = [], []
    for h, rho in zip(("H-a", "H-b"), search(R, score, age, low, fold)):
        t = chosen(rho, names); q = t.set_index("name"); top = t.head(8); As = coefficients(R, top); g = rng()
        idx = [geo_mean(loocv(As, top, low)), geo_mean(kfold_rounds(As, top, low, 5, rounds, g)),
               geo_mean(kfold_rounds(As, top, low, 10, rounds, g))]

        def stat(m):
            out = []
            for i in idx:
                v = i[:, m]; r = len(v); v = v.ravel(); s, a, w = np.tile(score[m], r), np.tile(age[m], r), np.tile(low[m], r)
                c, p = partial_spearman(v, s, [a]); l1, l2 = regression(v, s, 1), regression(v, s, 2)
                out.append(dict(rho=c, p=p, **detection(v, w), R2lin=l1["R2"], plin=l1["p"], R2quad=l2["R2"], pquad=l2["p"], LR=2 * (l2["ll"] - l1["ll"])))
            return pd.Series(out[0]), pd.DataFrame(out).mean()          # leave-one-out, and the mean of the three schemes

        (al, am), (pl, pm), (cl, cm) = stat(np.ones(len(P), bool)), stat(pdg), stat(~pdg)
        named = int((q.rho[list(NAMED)] > .369).sum()); shared = len(set(top.name) & set(NAMED))
        side = int(sum(q.hi[c] > 20 for c in BROAD) + sum(q.hi[c] <= 20 for c in LOWF))
        I = loocv(coefficients(R, t), t, low)[:, 0]; cum = np.exp(np.cumsum(np.log(I), 0) / np.arange(1, len(t) + 1)[:, None])
        c = pd.DataFrame([dict(rho=partial_spearman(x, score, [age])[0], auc=auc(x, low), acc=detection(x, low)["acc"]) for x in cum])
        gain = c.iloc[10:].max() / c.iloc[9] - 1
        ranksum = stats.mannwhitneyu(idx[0][0][low], idx[0][0][~low]).pvalue
        lower = np.median(idx[0][0][low]) < np.median(idx[0][0][~low])
        d = [_in(am.auc, .9), _in(am.acc, 80.44), _in(am.sens, 79.52), _in(am.spec, 81.14)]
        e = [_in(m[k], x) for m, w in ((pm, (.9, 78.9, 82.62, 74.7)), (cm, (.85, 83.59, 64.55, 89.11))) for k, x in zip(("auc", "acc", "sens", "spec"), w)]
        pattern = cm.acc > am.acc and cm.spec > am.spec and cm.auc < am.auc and cm.sens < am.sens
        sig = max(al.plin, al.pquad) < .001; pq = stats.chi2.sf(al.LR, 1)
        rows.append({
            "H": h, "named_above_0369": named, "in_top8": shared, "median_rho": t.rho.median(), "eighth_rho": t.rho[7], "on_their_side": side,
            "loocv_rho": al.rho, "mean_rho": am.rho, "PD_rho": pm.rho, "control_rho": cm.rho, "R2lin": am.R2lin, "R2quad": am.R2quad, "p_quad": pq,
            "auc": am.auc, "acc": am.acc, "sens": am.sens, "spec": am.spec, "rho_gain%": 100 * gain.rho, "top8": " ".join(top.name),
            "fig2c-single-electrode-leapd": _grade(named == 8 and shared >= 4, named >= 4),
            "fig2d-frequency-ranges": _grade(side == 8, side >= 6),
            "table2-leapd-moca": _grade(_in(am.rho, .68) and _in(al.rho, .7) and al.p < .001, al.rho > .37 and al.p < .001),
            "table2-moca-pd-and-controls": _grade(_in(pm.rho, .66) and _in(cm.rho, .46) and max(pl.p, cl.p) < .001 and cm.rho < pm.rho,
                                                  min(pm.rho, cm.rho, pl.rho, cl.rho) > 0 and max(pl.p, cl.p) < .05 and cm.rho < pm.rho),
            "table2-regression-fit": _grade(_in(am.R2lin, .39) and _in(am.R2quad, .46) and sig and pl.R2lin > cl.R2lin and pl.R2quad > cl.R2quad, sig),
            "results-quadratic-better": _grade(pq < .001, pq < .05),
            "table2-detection-all": _grade(all(d) and ranksum < .001 and lower, all(d[:2]) and ranksum < .001),
            "table2-detection-pd-and-controls": _grade(all(e), pattern),
            "fig3e-number-of-electrodes": _grade((gain <= .1).all() and (c.iloc[9] > c.iloc[0]).all(), False)})
        tables.append(t)
    return rows, tables


# ---------------------------------------------------------------- whole-dataset passes
def encode_all(raw, bands, report=25):
    """for every participant: Burg reflection coefficients and Welch spectra (after E), and the Welch
    spectra after E with the mean removed first (a variant)"""
    R, P, D = [], [], []
    for i, x in enumerate(raw):
        X = prep(x)
        f, p = welch(X)
        R.append(encode(X, bands)); P.append(p); D.append(welch(prep(x, True))[1])
        if report and (i + 1) % report == 0:
            print(i + 1, "recordings encoded", flush=True)
    return np.stack(R), f, np.stack(P), np.stack(D)


@nb.njit(parallel=True, error_model="numpy")
def _extract_pairs(X, chan, S, refl):
    T = X.shape[1]
    for w in nb.prange(len(chan)):
        x = X[chan[w]].copy().reshape(T, 1)
        buf = np.empty((T + 2 * PAD, 1))
        _filtfilt(x, S[w], buf, np.empty((6, 1)), np.empty((6, 1)))
        y = buf[PAD:PAD + T, 0].copy()
        _burg(y, np.empty(T), np.empty(T), refl[w])


def encode_truncated(raw, pairs, fracs):
    """reflection coefficients [fraction, participant, pair, 10] of recordings cut from their end;
    pairs lists (electrode, band)"""
    chans = sorted({c for c, _ in pairs})
    where = np.array([chans.index(c) for c, _ in pairs])
    S = design([b for _, b in pairs])
    out = np.empty((len(fracs), len(raw), len(pairs), KMAX))
    for i, x in enumerate(raw):
        for j, q in enumerate(fracs):
            X = prep(x[chans, :int(round(q * x.shape[1]))])
            _extract_pairs(np.ascontiguousarray(X), where, S, out[j, i])
    return out


# ---------------------------------------------------------------- further statistics
def lpc_spectrum(k, f, var=1.0):
    """power spectrum of an LPC model from its reflection coefficients"""
    a = np.concatenate([[1.0], lpc_matrix(np.atleast_2d(k), len(k))[0]])
    z = np.exp(-2j * np.pi * np.outer(f, np.arange(len(a))) / FS)
    return var / np.abs(z @ a) ** 2


def lpc_poles(k):
    """frequency (Hz) and residue magnitude of the complex poles (upper half plane) of 1/A(z)"""
    a = np.concatenate([[1.0], lpc_matrix(np.atleast_2d(k), len(k))[0]])
    p = np.roots(a)
    res = np.array([p[i] ** (len(p) - 1) / np.prod(p[i] - np.delete(p, i)) for i in range(len(p))])
    u = p.imag > 1e-9
    return np.angle(p[u]) * FS / (2 * np.pi), np.abs(res[u]), np.abs(p[u])


def steiger(r12, r13, r23, n):
    """Steiger's (1980) z for two correlations that share variable 1, with the pooled correlation"""
    m = (r12 + r13) / 2
    psi = r23 * (1 - 2 * m ** 2) - m ** 2 * (1 - 2 * m ** 2 - r23 ** 2) / 2
    s = psi / (1 - m ** 2) ** 2
    z = (np.arctanh(r12) - np.arctanh(r13)) * np.sqrt((n - 3) / (2 - 2 * s))
    return z, 2 * stats.norm.sf(abs(z))


def fisher(r1, r2, n):
    z = (np.arctanh(r1) - np.arctanh(r2)) * np.sqrt((n - 3) / 2)
    return z, 2 * stats.norm.sf(abs(z))


def random_intercept(index, score, group, degree):
    """maximum-likelihood fit with and without a random intercept for group: variance of the intercept,
    likelihood ratio and p from chi-squared with one degree of freedom"""
    from scipy.optimize import minimize_scalar
    X = np.vander(np.asarray(score, float) - np.mean(score), degree + 1)
    y = np.asarray(index, float); n = len(y)
    G = np.column_stack([group == g for g in np.unique(group)]).astype(float)

    def fit(lam):                                             # lam: intercept over residual variance
        V = np.eye(n) + lam * G @ G.T
        Lc = np.linalg.cholesky(V)
        Xs = np.linalg.solve(Lc, X); ys = np.linalg.solve(Lc, y)
        e = ys - Xs @ np.linalg.lstsq(Xs, ys, rcond=None)[0]
        s2 = e @ e / n
        return -(n * (np.log(2 * np.pi * s2) + 1)) / 2 - np.log(np.diag(Lc)).sum(), s2

    grid = np.concatenate([[0], np.logspace(-6, 2, 33)])
    ll = [fit(l)[0] for l in grid]
    j = int(np.argmax(ll)); lam = 0.0; top = ll[0]
    if j > 0:
        o = minimize_scalar(lambda u: -fit(np.exp(u))[0], method="bounded",
                            bounds=(np.log(grid[max(j - 1, 1)] / 10), np.log(grid[min(j + 1, len(grid) - 1)])))
        if -o.fun > top:
            top, lam = -o.fun, float(np.exp(o.x))
    LR = max(0.0, 2 * (top - ll[0]))
    return dict(var=lam * fit(lam)[1], LR=LR, p=float(stats.chi2.sf(LR, 1)))
