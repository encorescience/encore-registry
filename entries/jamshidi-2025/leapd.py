"""Loading OpenNeuro ds007020 (snapshot 1.0.0) and the LEAPD classifier of Jamshidi et al. (2025).

Where each choice comes from ("claims file" is claims/jamshidi-2025.yaml, whose header cites the
paper's Methods, its Supplementary Data 3 and the 2020 LEAPD code):

- Filter: 6th-order Butterworth band-pass, `butter(6, band)` as second-order sections, forwards and
  backwards (claims file, LEAPD step 1). Edge padding is that of scipy.signal.sosfiltfilt, a standard
  choice. Scaling to unit energy is left out because it does not change LPC coefficients (step 1).
- LPC: Burg's method, orders 2 to 10, without the leading 1 (step 2).
- Hyperplanes, distances, index: steps 3 to 5. Principal directions come from the SVD of
  the centred vectors, as in Supplementary Data 3.
- `own_mean=True`: reading (b) of open detail O4.
- Search grid, tie rule: open details O3 and O7.
- `reflections(order=, both=)`: other readings of the filter's order and direction, run as a check only.
- Channels are taken by their place in the recording, so that the two electrode layouts of the
  dataset line up. In 86 of the 94 files the places of PO3 and PO4 are named I1 and I2, and that of
  FT9 is named Iz. The paper reports one set of 59 channels, with PO3 and PO4, for all patients. This
  is an assumption, tested in the notebook's data check.
"""
import concurrent.futures as cf
import io
import os
import platform
import re
import time
import zlib

# Compile for one fixed processor type, so that results repeat to the last bit on other machines. In
# narrow low bands the coefficients of high orders are sensitive to rounding (verifier 1, problem 4),
# and which tuples tie for the best accuracy, and so the out-of-sample results, can change with it.
# Import this module before numpy. A choice that affects rounding only.
if platform.machine().lower() in ("x86_64", "amd64"):
    os.environ.setdefault("NUMBA_CPU_NAME", "haswell")
    os.environ.setdefault("NUMBA_CPU_FEATURES", "+avx,+avx2,+fma,+bmi,+bmi2,+sse4.2,+popcnt")
    os.environ.setdefault("OPENBLAS_CORETYPE", "Haswell")
    # OpenBLAS 0.3.34 (in numpy 2.5.2 and later) can crash with the Haswell kernels on AMD Zen 4 and 5 processors, unless
    # it is given an L2 size other than 1024 KB (OpenMathLib/OpenBLAS#6021). No effect on other processors.
    os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")

import numba as nb
import numpy as np
import pandas as pd
import requests
from scipy.signal import butter, sosfilt_zi, sosfreqz, welch

DATASET, TAG = "ds007020", "1.0.0"
FS = 500.0
MAX_ORDER = 10
EXCLUDED = ["TP9", "TP10", "FT9", "FT10"]  # Methods, EEG data collection; Pz is the reference
RENAME = {"Iz": "FT9", "I1": "PO3", "I2": "PO4"}  # second layout -> name at the same place


# ---------------------------------------------------------------- loading
def _get(url, tries=5):
    for i in range(tries):
        try:
            r = requests.get(url, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if i == tries - 1:
                raise
            time.sleep(2 ** i)


def list_files():
    """The snapshot's files, as {name: {"url", "id", "size"}}."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size directory id urls } } }' % (DATASET, TAG))
    for i in range(5):
        try:
            r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
            r.raise_for_status()
            files = r.json()["data"]["snapshot"]["files"]
            break
        except (requests.RequestException, KeyError, TypeError):
            if i == 4:
                raise
            time.sleep(2 ** i)
    return {f["filename"]: dict(url=f["urls"][0], id=f["id"], size=f["size"])
            for f in files if not f["directory"]}


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(_get(files[name]["url"])), sep="\t", encoding="utf-8-sig")


def eeg_name(sub, suffix):
    return f"{sub}/ses-01/eeg/{sub}_ses-01_task-rest_{suffix}"


def parse_header(text):
    one = lambda p: (re.search(p, text) or [None, ""])[1].strip()
    ch = re.findall(r"^Ch\d+=([^,\r\n]+),([^,\r\n]*),([\d.]+),", text, re.M)
    return dict(n_channels=int(one(r"NumberOfChannels=(\d+)")),
                fs=1e6 / float(one(r"SamplingInterval=(\d+)")),
                orientation=one(r"DataOrientation=(\S+)"), format=one(r"BinaryFormat=(\S+)"),
                reference=one(r"Reference Channel Name = ([^\r\n]*)"),
                layout=one(r"Position File: [^\r\n]*\\([^\r\n]*)"),
                names=[c[0] for c in ch], resolution=[float(c[2]) for c in ch])


def load_table(files):
    """One row per participant: label, header fields and recording date."""
    t = read_tsv(files, "participants.tsv").set_index("participant_id")

    def one(sub):
        h = parse_header(_get(files[eeg_name(sub, "eeg.vhdr")]["url"]).decode("utf-8", "replace"))
        s = read_tsv(files, f"{sub}/ses-01/{sub}_ses-01_scans.tsv")
        h["date"] = pd.Timestamp(s["acq_time"].iloc[0])
        h["samples"] = files[eeg_name(sub, "eeg.eeg")]["size"] // 4 // h["n_channels"]
        return h

    with cf.ThreadPoolExecutor(8) as ex:
        t = t.join(pd.DataFrame(list(ex.map(one, t.index)), index=t.index))
    t["seconds"] = t.samples / t.fs
    t["deceased"] = t.survival_status == "deceased"
    return t


def load_eeg(files, row, sub):
    """The recording, as (samples, 63) float64 microvolts, first 63 channels (drops 'Resp')."""
    raw = np.frombuffer(_get(files[eeg_name(sub, "eeg.eeg")]["url"]), "<f4")
    x = raw.reshape(-1, row.n_channels)[:, :63].astype(float)
    return x * np.asarray(row.resolution[:63])


def recordings(files, table, subs=None):
    """Yield (position, participant, recording), reading two recordings ahead."""
    subs = list(table.index if subs is None else subs)
    with cf.ThreadPoolExecutor(2) as ex:
        ahead = []
        for i, s in enumerate(subs):
            ahead.append((i, s, ex.submit(load_eeg, files, table.loc[s], s)))
            if len(ahead) == 3:
                i0, s0, f = ahead.pop(0)
                yield i0, s0, f.result()
        for i0, s0, f in ahead:
            yield i0, s0, f.result()


# ---------------------------------------------------------------- features
def make_sos(band, order=6):
    sos = butter(order, band, btype="bandpass", fs=FS, output="sos")
    return sos, sosfilt_zi(sos)


@nb.njit(fastmath={"contract", "reassoc", "nsz"}, cache=False)
def _sosfilt(sos, zi, x, back):
    """Filter x (time, channels) in place, from its end if `back`, starting at the steady state of
    the first row it meets."""
    T, C = x.shape
    S = sos.shape[0]
    z1 = np.empty((S, C))
    z2 = np.empty((S, C))
    first = T - 1 if back else 0
    for s in range(S):
        for c in range(C):
            z1[s, c] = zi[s, 0] * x[first, c]
            z2[s, c] = zi[s, 1] * x[first, c]
    for i in range(T):
        t = T - 1 - i if back else i
        for s in range(S):
            b0, b1, b2 = sos[s, 0], sos[s, 1], sos[s, 2]
            a1, a2 = sos[s, 4], sos[s, 5]
            for c in range(C):
                v = x[t, c]
                y = b0 * v + z1[s, c]
                z1[s, c] = b1 * v - a1 * y + z2[s, c]
                z2[s, c] = b2 * v - a2 * y
                x[t, c] = y


@nb.njit(cache=False)
def _filtfilt(sos, zi, x, work):
    """scipy.signal.sosfiltfilt with its default odd padding, for x (time, channels). work: an array
    of at least len(x) + 2 pad rows, reused between calls; the result is a view of it."""
    T, C = x.shape
    pad = 3 * (2 * sos.shape[0] + 1)
    e = work[:T + 2 * pad]
    for i in range(pad):
        for c in range(C):
            e[i, c] = 2 * x[0, c] - x[pad - i, c]
            e[T + pad + i, c] = 2 * x[T - 1, c] - x[T - 2 - i, c]
    e[pad:pad + T] = x
    _sosfilt(sos, zi, e, False)
    _sosfilt(sos, zi, e, True)
    return e[pad:pad + T]


@nb.njit(fastmath={"contract", "reassoc", "nsz"}, cache=False)
def _burg_reflections(x, p, work):
    """Burg's reflection coefficients of orders 1 to p. work: (2, at least len(x)), reused."""
    n = x.size
    f = work[0, :n]
    b = work[1, :n]
    f[:] = x
    b[:] = x
    k = np.empty(p)
    for m in range(p):
        # f[m+1:] pairs with the backward error one sample earlier, kept at b[:n-m-1]
        L = n - m - 1
        num = 0.0
        den = 0.0
        ff = f[m + 1:]
        bb = b[:L]
        for i in range(L):
            num += ff[i] * bb[i]
            den += ff[i] * ff[i] + bb[i] * bb[i]
        r = -2.0 * num / den
        k[m] = r
        for i in range(L):
            u = ff[i]
            v = bb[i]
            ff[i] = u + r * v
            bb[i] = v + r * u
    return k


@nb.njit(cache=False)
def _forwards(sos, zi, x, work):
    """The filter run forwards only, from rest, for x (time, channels). Arguments as _filtfilt."""
    e = work[:x.shape[0]]
    e[:] = x
    _sosfilt(sos, zi * 0.0, e, False)
    return e


WIDTH = 16  # channels filtered together, for speed only


@nb.njit(parallel=True, cache=False)
def _reflections(x, sos, zi, cuts, p, C, width, both):
    T, B, E = x.shape[0], sos.shape[0], cuts.shape[0]
    out = np.empty((B, E, C, p))
    # working arrays, one set per thread, reused
    N = nb.get_num_threads()
    works = np.empty((N, T + 6 * (2 * sos.shape[1] + 1), width))
    Ys = np.empty((N, width, T))
    fbs = np.empty((N, 2, T))
    for j in nb.prange(B * E):
        b, e = j // E, j % E
        n = cuts[e, 1]
        i = nb.get_thread_id()
        work, Y, fb = works[i], Ys[i], fbs[i]
        for c0 in range(0, x.shape[1], width):
            part = x[:cuts[e, 0], c0:c0 + width]
            y = _filtfilt(sos[b], zi[b], part, work) if both else _forwards(sos[b], zi[b], part, work)
            for t0 in range(0, n, 64):
                for c in range(width):
                    for t in range(t0, min(n, t0 + 64)):
                        Y[c, t] = y[t, c]
            for c in range(min(width, C - c0)):
                out[b, e, c0 + c] = _burg_reflections(Y[c, :n], p, fb)
    return out


def reflections(x, bands, cuts, p=MAX_ORDER, order=6, both=True):
    """Burg reflection coefficients (bands, cuts, channels, p) of a recording x (time, channels).

    A cut (i, j) filters the first i samples and codes the first j <= i of the result, so (i, i)
    shortens the recording before filtering and (len(x), j) after it. order and both: other readings
    of "6th-order Butterworth", run as a check only, butter(order, band), forwards and backwards or
    forwards only from rest."""
    d = [make_sos(b, order) for b in bands]
    C = x.shape[1]
    width = min(C, WIDTH)
    full = np.ascontiguousarray(np.hstack([x, x[:, :1].repeat(-C % width, axis=1)]))
    return _reflections(full, np.stack([a for a, _ in d]), np.stack([z for _, z in d]),
                        np.asarray(cuts, dtype=np.int64).reshape(-1, 2), p, C, width, both)


def welch_power(x):
    """Welch spectrum (Hann, 20 s segments, 0.05 Hz bins) of x (time, channels) and its bins."""
    f, P = welch(x, FS, nperseg=10000, axis=0)
    return f, P


def spectral_weights(bands, f, order=6, both=True):
    """Power gain of the filter applied both ways, (bands, bins), or forwards only (both=False)."""
    return np.stack([np.abs(sosfreqz(make_sos(b, order)[0], worN=f, fs=FS)[1]) ** (4 if both else 2) for b in bands])


def spectral_reflections(P, W, f, p=MAX_ORDER):
    """Approximate reflection coefficients (bands, channels, p) without filtering: the
    autocorrelation of the filtered signal is taken from its Welch spectrum times the filter's gain,
    and the Levinson recursion gives the coefficients. For stationary signals and long recordings
    Burg's method gives the same. Used only for the wide search grid."""
    cos = np.cos(2 * np.pi * f[:, None] / FS * np.arange(p + 1))
    R = (W @ (P[:, :, None] * cos[:, None, :]).reshape(len(f), -1)).reshape(len(W), -1, p + 1)
    R /= R[..., :1]
    k = np.empty(R.shape[:-1] + (p,))
    a = np.zeros(R.shape[:-1] + (p + 1,))
    a[..., 0] = 1
    e = np.ones(R.shape[:-1])
    for m in range(1, p + 1):
        r = -(a[..., :m] * R[..., m:0:-1]).sum(-1) / e
        a[..., :m + 1] = a[..., :m + 1] + r[..., None] * a[..., m::-1]
        e = e * (1 - r * r)
        k[..., m - 1] = r
    return k


@nb.njit(cache=False)
def lpc(k, n, own_mean=False):
    """LPC coefficients of order n, without the leading 1, from reflection coefficients k (.., p)."""
    a = np.zeros(n)
    t = np.zeros(n)
    for m in range(n):
        for i in range(m):
            t[i] = a[i] + k[m] * a[m - 1 - i]
        for i in range(m):
            a[i] = t[i]
        a[m] = k[m]
    if own_mean:
        a -= a.mean()
    return a


# ---------------------------------------------------------------- classifier
@nb.njit(fastmath={"contract", "reassoc", "nsz"}, error_model="numpy", cache=False)
def _right_vectors(A):
    """Right singular vectors (rows, strongest first) of the matrix whose columns are the rows of A
    (overwritten), by one-sided Jacobi rotations. The same result as np.linalg.svd, faster for
    matrices this small, and accurate when the columns have very different sizes."""
    n, N = A.shape
    V = np.eye(n)
    for sweep in range(40):
        rotated = False
        for i in range(n - 1):
            for j in range(i + 1, n):
                x = y = z = 0.0
                for k in range(N):
                    x += A[i, k] * A[i, k]
                    y += A[j, k] * A[j, k]
                    z += A[i, k] * A[j, k]
                if y > x or abs(z) > 1e-15 * np.sqrt(x * y):
                    if abs(z) > 1e-15 * np.sqrt(x * y):
                        t = (y - x) / (2 * z)
                        t = (1.0 if t >= 0 else -1.0) / (abs(t) + np.sqrt(1 + t * t))
                        c = 1 / np.sqrt(1 + t * t)
                        q = c * t
                        rotated = True
                    else:
                        c, q = 1.0, 0.0
                    # keep the stronger row first
                    if x - (t * z if q != 0.0 else 0.0) < y + (t * z if q != 0.0 else 0.0):
                        for k in range(N):
                            u, v = A[i, k], A[j, k]
                            A[i, k], A[j, k] = q * u + c * v, c * u - q * v
                        for k in range(n):
                            u, v = V[i, k], V[j, k]
                            V[i, k], V[j, k] = q * u + c * v, c * u - q * v
                    else:
                        for k in range(N):
                            u, v = A[i, k], A[j, k]
                            A[i, k], A[j, k] = c * u - q * v, q * u + c * v
                        for k in range(n):
                            u, v = V[i, k], V[j, k]
                            V[i, k], V[j, k] = c * u - q * v, q * u + c * v
        if not rotated:
            break
    return V


@nb.njit(cache=False)
def _plane(X, skip):
    """Mean and principal directions (columns, strongest first) of the rows of X, one left out.

    By SVD of the centred data, as in Supplementary Data 3. The eigenvectors of the cross-product
    matrix are not accurate enough here: in narrow low bands the singular values span ten orders of
    magnitude."""
    N, n = X.shape
    rows = N if skip < 0 else N - 1
    A = np.empty((n, rows))
    mu = np.zeros(n)
    r = 0
    for i in range(N):
        if i != skip:
            for a in range(n):
                A[a, r] = X[i, a]
                mu[a] += X[i, a]
            r += 1
    mu /= rows
    for a in range(n):
        for i in range(rows):
            A[a, i] -= mu[a]
    return mu, np.ascontiguousarray(_right_vectors(A).T)


@nb.njit(cache=False)
def _dist(v, mu, V, out):
    """out[m] = distance of v to the hyperplane of dimension m, for m = 1 to n - 1."""
    n = v.size
    s = 0.0
    for m in range(n - 1, 0, -1):
        q = 0.0
        for a in range(n):
            q += (v[a] - mu[a]) * V[a, m]
        s += q * q
        out[m] = np.sqrt(s)


@nb.njit(error_model="numpy", cache=False)
def loo_index(Xd, Xl, Td, Tl):
    """Leave-one-out LEAPD indices, (deceased then living, dimension 0 to n - 1; 0 is unused).

    Planes come from Xd and Xl; the subject left out is tested with its vector in Td or Tl (the
    same arrays, except when the tested recording is shortened)."""
    nd, nl, n = Xd.shape[0], Xl.shape[0], Xd.shape[1]
    out = np.full((nd + nl, n), np.nan)
    d1 = np.empty(n)
    d2 = np.empty(n)
    mD, VD = _plane(Xd, -1)
    mL, VL = _plane(Xl, -1)
    for i in range(nd):
        m, V = _plane(Xd, i)
        _dist(Td[i], mL, VL, d1)
        _dist(Td[i], m, V, d2)
        for q in range(1, n):
            out[i, q] = d1[q] / (d1[q] + d2[q])
    for i in range(nl):
        m, V = _plane(Xl, i)
        _dist(Tl[i], m, V, d1)
        _dist(Tl[i], mD, VD, d2)
        for q in range(1, n):
            out[nd + i, q] = d1[q] / (d1[q] + d2[q])
    return out


@nb.njit(error_model="numpy", cache=False)
def test_index(Xd, Xl, T):
    """LEAPD indices of the rows of T, with planes from all of Xd and Xl."""
    n = Xd.shape[1]
    out = np.full((T.shape[0], n), np.nan)
    d1 = np.empty(n)
    d2 = np.empty(n)
    mD, VD = _plane(Xd, -1)
    mL, VL = _plane(Xl, -1)
    for i in range(T.shape[0]):
        _dist(T[i], mL, VL, d1)
        _dist(T[i], mD, VD, d2)
        for q in range(1, n):
            out[i, q] = d1[q] / (d1[q] + d2[q])
    return out


@nb.njit(cache=False)
def vectors(K, n, own_mean):
    X = np.empty((K.shape[0], n))
    for i in range(K.shape[0]):
        X[i] = lpc(K[i], n, own_mean)
    return X


@nb.njit(parallel=True, cache=False)
def all_vectors(K, own_mean):
    """LPC vectors of every order: (bands, subjects, p + 1, p) from K (bands, subjects, p)."""
    B, S, p = K.shape
    X = np.zeros((B, S, p + 1, p))
    for b in nb.prange(B):
        for i in range(S):
            # the recursion of lpc, whose step n gives the vector of order n
            for n in range(1, p + 1):
                r = K[b, i, n - 1]
                for j in range(n - 1):
                    X[b, i, n, j] = X[b, i, n - 1, j] + r * X[b, i, n - 1, n - 2 - j]
                X[b, i, n, n - 1] = r
            X[b, i, 1, 0] = 0.0
            if own_mean:
                for n in range(2, p + 1):
                    X[b, i, n, :n] -= X[b, i, n, :n].mean()
    return X


@nb.njit(error_model="numpy", cache=False)
def _all_in(Xd, Xl, top, toD, toL, bound, have_D):
    """Distances of every subject to both planes, and the correct counts, with nobody left out.
    have_D: toD is filled already."""
    nd, nl, n = Xd.shape[0], Xl.shape[0], Xd.shape[1]
    if not have_D:
        mD, VD = _plane(Xd, -1)
        for i in range(nd + nl):
            _dist(Xd[i] if i < nd else Xl[i - nd], mD, VD, toD[i])
    mL, VL = _plane(Xl, -1)
    bound[:] = 0
    for i in range(nd + nl):
        v = Xd[i] if i < nd else Xl[i - nd]
        _dist(v, mL, VL, toL[i])
        for m in range(1, top):
            bound[m] += (toL[i, m] / (toL[i, m] + toD[i, m]) >= 0.5) == (i < nd)


@nb.njit(cache=False)
def _take(X, rows, n):
    out = np.empty((rows.size, n))
    for i in range(rows.size):
        out[i] = X[rows[i], n, :n]
    return out


@nb.njit(error_model="numpy", cache=False)
def _search_one(X, dec, liv, own_mean, leave_out, D_all, out):
    B, S, P, p = X.shape
    nd, nl = dec.size, liv.size
    lo = 3 if own_mean else 2
    less = 1 if own_mean else 0  # own means take one dimension away: its distance is rounding error
    toD = np.empty((nd + nl, p))
    toL = np.empty((nd + nl, p))
    new = np.empty(p)
    allin = np.zeros((B, P, p), dtype=np.int16)
    peak = np.full(B * P, -1, dtype=np.int64)
    for b in range(B):
        for n in range(lo, P):
            if D_all.shape[0]:
                for i in range(nd):
                    toD[i] = D_all[b, n, dec[i]]
                for i in range(nl):
                    toD[nd + i] = D_all[b, n, liv[i]]
            _all_in(_take(X[b], dec, n), _take(X[b], liv, n), n - less, toD, toL, allin[b, n],
                    D_all.shape[0] > 0)
            peak[b * P + n] = allin[b, n].max()
            if not leave_out:
                out[b, n, 1:n - less] = allin[b, n, 1:n - less]
    if not leave_out:
        return
    best = 0
    for j in np.argsort(-peak):
        if peak[j] < best:
            break
        b, n = j // P, j % P
        top = n - less
        Xd, Xl = _take(X[b], dec, n), _take(X[b], liv, n)
        bound = np.zeros(p, dtype=np.int16)
        _all_in(Xd, Xl, top, toD, toL, bound, False)
        # bound[m] falls by one for each subject that is right with nobody left out, wrong left out
        alive = True
        for i in range(nd + nl):
            use = False
            for m in range(1, top):
                if bound[m] >= best:
                    use |= (toL[i, m] / (toL[i, m] + toD[i, m]) >= 0.5) == (i < nd)
            if not use:
                continue
            if i < nd:
                m1, V1 = _plane(Xd, i)
                _dist(Xd[i], m1, V1, new[:n])
            else:
                m1, V1 = _plane(Xl, i - nd)
                _dist(Xl[i - nd], m1, V1, new[:n])
            alive = False
            for m in range(1, top):
                was = (toL[i, m] / (toL[i, m] + toD[i, m]) >= 0.5) == (i < nd)
                if i < nd:
                    now = toL[i, m] / (toL[i, m] + new[m]) >= 0.5
                else:
                    now = not (new[m] / (new[m] + toD[i, m]) >= 0.5)
                if was and not now:
                    bound[m] -= 1
                alive |= bound[m] >= best
            if not alive:
                break
        if alive:
            for m in range(1, top):
                if bound[m] >= best:
                    out[b, n, m] = bound[m]
                    best = max(best, int(bound[m]))


@nb.njit(parallel=True, cache=False)
def search(X, dec, liv, own_mean=False, leave_out=True):
    """Exhaustive search of one channel for the highest leave-one-out accuracy.

    X: all_vectors; dec, liv: subject rows of each draw, (draws, group size). Returns the counts of
    correct subjects, (draws, bands, order, dimension), and -1 for tuples passed over. Leaving a
    subject out of a least-squares plane can only move the plane away from it, so a subject that is
    wrong with planes from all subjects is wrong when left out, and the count with all subjects is an
    upper bound. Tuples are taken from the highest bound down, and those that cannot reach the best
    count so far are passed over, so every tuple that reaches the final best count is evaluated. leave_out=False returns the counts with all subjects (a
    variant, not the paper's method)."""
    B, S, P, p = X.shape
    D = dec.shape[0]
    out = np.full((D, B, P, p), -1, dtype=np.int16)
    # one deceased group in every draw: the distances to its plane are computed once
    same = D > 1
    for d in range(1, D):
        same = same and (dec[d] == dec[0]).all()
    D_all = np.zeros((B if same else 0, P, S, p))
    for b in nb.prange(D_all.shape[0]):
        for n in range(2, P):
            mu, V = _plane(_take(X[b], dec[0], n), -1)
            for i in range(S):
                _dist(X[b, i, n, :n], mu, V, D_all[b, n, i])
    for d in nb.prange(D):
        _search_one(X, dec[d], liv[d], own_mean, leave_out, D_all, out[d])
    return out


def first_best(counts, bands):
    """The first tuple with the highest count, in the order low cutoff, high cutoff, order,
    dimension (O7), and the number of tuples tied with it."""
    b, n, m = np.unravel_index(np.argmax(counts), counts.shape)
    return (*bands[b], int(n), int(m)), int((counts == counts.max()).sum())


def grid_a():
    """Bands of reading (a) of O3, in the loop order of the 2020 code (low, then high cutoff)."""
    return [(lo / 10, float(hi)) for lo in range(1, 6) for hi in range(5, 101) if hi - lo / 10 > 4]


def grid_b_extra():
    """Bands reading (b) of O3 adds."""
    return [(float(lo), float(hi)) for lo in range(1, 97) for hi in range(lo + 5, 101)]


def rng(claim, k=0):
    """The claim's generator (protocol, step 3); k = 1000, 2000.. for the seed checks."""
    return np.random.default_rng(zlib.crc32(f"jamshidi-2025/{claim}".encode()) + k)


def auc(pos, neg):
    """Area under the ROC curve, higher values being the positive class."""
    pos, neg = np.asarray(pos)[:, None], np.asarray(neg)[None, :]
    return float((pos > neg).mean() + 0.5 * (pos == neg).mean())


# ---------------------------------------------------------------- claims
# Tuples the paper reports: low cutoff (Hz), high cutoff (Hz), LPC order, hyperplane dimension
TOP5 = dict(CP4=(0.1, 79, 10, 1), PO4=(0.1, 17, 3, 1), FCz=(0.1, 33, 7, 1), P2=(0.1, 84, 5, 1),
            P5=(0.2, 61, 9, 1))  # Results, Initial classification and truncation analysis
FIVE = dict(CP2=(0.1, 44, 9, 4), FC5=(0.1, 6, 3, 2), F4=(0.3, 40, 9, 1), PO4=(0.1, 17, 3, 1),
            CP4=(0.1, 79, 10, 1))  # Supplementary Table A2
CORR = dict(C1=(0.1, 11, 2, 1), AFz=(0.4, 29, 4, 3), AF7=(0.2, 10, 9, 8), AF4=(0.2, 11, 10, 6),
            P6=(0.5, 18, 6, 1), F4=(0.3, 36, 10, 5), Cz=(0.3, 25, 6, 4))  # Results, Correlation
FRACTIONS = (1.0, 0.9, 0.66, 0.5)
SEEDS = (0, 1000, 2000, 3000, 4000)


def place_names(names):
    """Names of the first 63 channels by place: Iz, I1, I2 become FT9, PO3, PO4."""
    return [RENAME.get(c, c) for c in names[:63]]


def truncation_cuts(n):
    """Cuts for n samples: the four lengths cut before filtering, then the same cut after it."""
    k = [int(round(n * f)) for f in FRACTIONS]
    return [(a, a) for a in k] + [(n, a) for a in k]


def draw_living(g, living, size, draws):
    """Random groups of living patients, without replacement within a group (O1, reading b)."""
    return np.stack([g.choice(living, size, replace=False) for _ in range(draws)])


def draw_splits(g, deceased, living, draws):
    """Random training sets of 15 deceased and 15 living (O2, reading b)."""
    return (np.stack([g.choice(deceased, 15, replace=False) for _ in range(draws)]),
            np.stack([g.choice(living, 15, replace=False) for _ in range(draws)]))


@nb.njit(parallel=True, cache=False)
def fixed_loo(Xp, Xt, dec, livs, m, mode):
    """Indices (draws, deceased then living) of one tuple's vectors at dimension m.

    Planes come from Xp and the tested vectors from Xt. mode 1: the tested subject is left out of
    the planes (T1, and T3 when Xp is shortened too). mode 2: it is not (T2)."""
    D = livs.shape[0]
    out = np.empty((D, dec.size + livs.shape[1]))
    for d in nb.prange(D):
        l = livs[d]
        if mode == 1:
            out[d] = loo_index(Xp[dec], Xp[l], Xt[dec], Xt[l])[:, m]
        else:
            out[d] = test_index(Xp[dec], Xp[l], np.concatenate((Xt[dec], Xt[l])))[:, m]
    return out


def score(index, n_dec):
    """Accuracy (%) and AUC of each row of indices, the first n_dec columns being deceased."""
    right = np.concatenate([index[:, :n_dec] >= 0.5, index[:, n_dec:] < 0.5], axis=1)
    p, q = index[:, :n_dec, None], index[:, None, n_dec:]
    return right.mean(1) * 100, ((p > q) + 0.5 * (p == q)).mean((1, 2))


def truncation(K, tup, dec, livs, own_mean=False, how="T1", after=False):
    """Accuracy and AUC, (4 lengths, draws). K: (subjects, 8 cuts of truncation_cuts, p)."""
    n, m = int(tup[2]), int(tup[3])
    X = [vectors(np.ascontiguousarray(K[:, c]), n, own_mean) for c in range(8)]
    res = []
    for i in range(4):
        t = X[i + 4 * after]
        res.append(score(fixed_loo(t if how == "T3" else X[0], t, dec, livs, m, 2 if how == "T2" else 1),
                         dec.size))
    return np.array([r[0] for r in res]), np.array([r[1] for r in res])


def comparisons(g, n=10000, living=57, size=7):
    """n random choices of 7 of the 57 living test patients (positions)."""
    return np.argsort(g.random((n, living)), axis=1)[:, :size]


def out_of_sample(vecs, dims, td, tl, dec, liv, picks, odds=False):
    """Test of the five-channel classifier trained on td (deceased) and tl (living).

    vecs: one (subjects, order) array per channel; dims: its dimension. The index is the geometric
    mean of the channels' (Methods), or, with odds, that of the 2020 code. Returns mean accuracy, its
    SD over the comparisons, sensitivity, specificity (%), AUC with all living, mean AUC over the
    comparisons, and the median index of each group."""
    test_d, test_l = np.setdiff1d(dec, td), np.setdiff1d(liv, tl)
    rows = np.r_[test_d, test_l]
    ix = np.stack([test_index(X[td], X[tl], X[rows])[:, m] for X, m in zip(vecs, dims)])
    if odds:
        g = np.exp(np.log(ix / (1 - ix)).mean(0))
        s = g / (1 + g)
    else:
        s = np.exp(np.log(ix).mean(0))
    p, q = s[:7], s[7:]
    acc = ((p >= 0.5).sum() + (q[picks] < 0.5).sum(1)) / 14 * 100
    wins = ((p[:, None] > q[None]) + 0.5 * (p[:, None] == q[None])).mean(0)
    return (acc.mean(), acc.std(), (p >= 0.5).mean() * 100, (q < 0.5).mean() * 100, wins.mean(),
            wins[picks].mean(), np.median(p), np.median(q))


def tied(counts):
    """Every (band, order, dimension) with the highest count, first in loop order first."""
    return np.argwhere(counts == counts.max())


def searched_splits(X_by_channel, tds, tls, dec, liv, picks, g, own_mean=False, others=50, without=None):
    """P2: search each channel on each training set, then test. Returns the out_of_sample rows for
    the first best tuples, the training accuracies, the number of ties, the (accuracy, AUC) when
    each channel's tuple is instead drawn at random from its ties (`others` times per split), and
    the rows of the classifier that leaves out the channel at position `without` (None: no rows)."""
    counts = [search(X, tds, tls, own_mean) for X in X_by_channel]
    rows, train, ties, spread, fewer = [], [], [], [], []
    for d in range(len(tds)):
        T = [tied(c[d]) for c in counts]
        train.append([c[d].max() / 30 * 100 for c in counts])
        ties.append([len(t) for t in T])

        def test(choice, drop=None):
            v = [np.ascontiguousarray(X[b, :, n, :n]) for i, (X, (b, n, m)) in enumerate(zip(X_by_channel, choice)) if i != drop]
            return out_of_sample(v, [c[2] for i, c in enumerate(choice) if i != drop], tds[d], tls[d], dec, liv, picks)

        rows.append(test([t[0] for t in T]))
        if without is not None:
            fewer.append(test([t[0] for t in T], without))
        again = [test([t[g.integers(len(t))] for t in T]) for _ in range(others)]
        spread.append([(r[0], r[4]) for r in again])
    return np.array(rows), np.array(train), np.array(ties), np.array(spread), np.array(fewer)


def tied_truncation(K, bands, tuples, dec, livs):
    """Accuracy and AUC, each (tuples, 4 lengths), of tied tuples on one draw (T1, cut before
    filtering, group means). K: (subjects, bands, 4 cuts, p); tuples: (band, order, dimension)."""
    acc, area = np.empty((len(tuples), 4)), np.empty((len(tuples), 4))
    for i, (b, n, m) in enumerate(tuples):
        X = [vectors(np.ascontiguousarray(K[:, b, c]), n, False) for c in range(4)]
        for c in range(4):
            a, u = score(fixed_loo(X[0], X[c], dec, livs, m, 1), dec.size)
            acc[i, c], area[i, c] = a[0], u[0]
    return acc, area


def best_by_channel(X_of, channels, dec, livs, own_mean=False, leave_out=True, keep=()):
    """Highest accuracy (%) of the search, (channels, draws); X_of(c) gives all_vectors of channel
    c. dec is one group, or one per draw. Counts of the channels in `keep` are returned too."""
    decs = np.repeat(dec[None], len(livs), 0) if dec.ndim == 1 else dec
    best, kept = [], {}
    for c in channels:
        n = search(X_of(c), decs, livs, own_mean, leave_out)
        best.append(n.max((1, 2, 3)) / (decs.shape[1] + livs.shape[1]) * 100)
        if c in keep:
            kept[c] = n
    return np.array(best), kept


def spread(a):
    """Median and central 95% range, as text."""
    lo, mid, hi = np.percentile(a, [2.5, 50, 97.5])
    return f"{mid:.2f} [{lo:.2f}, {hi:.2f}]" if hi <= 1.5 else f"{mid:.1f} [{lo:.1f}, {hi:.1f}]"
