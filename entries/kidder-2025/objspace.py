"""Loading and analysis for Kidder, Quek & Grootswagers (2025) on OpenNeuro ds005648, snapshot 1.0.3.

Where the parameters come from
- 200 Hz, epochs of -100 to 800 ms, baseline -100 to 0 ms, no filter: paper, "EEG acquisition and
  preprocessing". Mean reference over the 64 channels: step01_preprocess.m of the paper's code
  (github.com/alexiskidder/ObjectProcessing_RSVP at 604c30b), as the claims file says to follow.
- LDA with leave-one-run-out folds: paper, "Classification analysis". The classifier repeats
  cosmo_classify_lda of CoSMoMVPA (pooled within-class covariance plus 0.01 of its mean diagonal, equal
  priors), the regularization being the toolbox default that step02_decode.m leaves in place.
- Neighborhoods of four sensors: paper, "Sensor searchlight classification analysis"; the four are the
  sensor and its three nearest in the biosemi64 layout that step01 loads (claims file). The layout is
  FieldTrip's biosemi64.lay, read at a pinned commit that is the last change to the file before the
  FieldTrip version of the paper (20231015). At 14 sensors two others tie for the last place. The claims
  file does not say which is taken: the first in channel order is an assumption, and the other one is run
  too, as are distances on the cap in three dimensions.
- Bayes factors: paper, "Statistical analysis", and step08 to step10 (rscale "medium",
  nullInterval c(-0.5, 0.5), second Bayes factor).
- The filters of the variant "filt" are those of step01, which gives FieldTrip the trials and no padding, so
  that each epoch of 0.9 s is filtered by itself. A 0.1 Hz high pass is poorly defined on so short an epoch.
  The variant repeats the code and is not a recommendation; the main analysis has no filter.
- The resampling filter is that of MATLAB's `resample` (Kaiser window, beta 5, half length 10), the
  method FieldTrip's ft_resampledata uses by default: a standard choice.
"""
import ctypes, io, re, time
import concurrent.futures as cf

import numpy as np
import pandas as pd
import requests
import scipy.io as sio
from scipy import signal
import numba as nb
from numba.extending import get_cython_function_address

DATASET, TAG = "ds005648", "1.0.3"
TIMES = np.arange(181) * 5 - 100            # ms after stimulus onset
TYPES = ("intact", "silhouette")
DIMS = ("aspect", "category", "animacy")
CHANCE = {"aspect": .5, "category": .25, "animacy": .5}
FS, PRE, NSAMP = 2048, 205, 1844            # step01: ceil(0.1*2048) before, to ceil(0.8*2048) after onset
NT = len(TIMES)

# BioSemi 64 channel order A1..A32, B1..B32 with the 10-10 names (biosemi64 layout, loaded in step01)
CH = ("Fp1 AF7 AF3 F1 F3 F5 F7 FT7 FC5 FC3 FC1 C1 C3 C5 T7 TP7 CP5 CP3 CP1 P1 P3 P5 P7 P9 PO7 PO3 O1 Iz Oz "
      "POz Pz CPz Fpz Fp2 AF8 AF4 AFz Fz F2 F4 F6 F8 FT8 FC6 FC4 FC2 FCz Cz C2 C4 C6 T8 TP8 CP6 CP4 CP2 P2 "
      "P4 P6 P8 P10 PO8 PO4 O2").split()

MANMADE = {"Anchor2", "Bicycle1", "Bottle2", "Chandelier1", "Headphone1", "Helmet1", "Microscope2",
           "Motorcycle3", "Object2", "Screw1", "Table2", "Toothpaste1", "Wrench1"}


# ---------------------------------------------------------------- files
def _get(url, tries=6, **kw):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=60, **kw)
            r.raise_for_status()
            return r.content
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def list_files():
    """Every file of the snapshot: name -> dict(size, id, url), the url being pinned to the snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (DATASET, TAG))
    for k in range(5):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=60)
        if r.ok and r.json().get("data"):
            break
        time.sleep(3)
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
            for f in r.json()["data"]["snapshot"]["files"] if f["urls"]}


def read_table(files, name):
    return pd.read_csv(io.BytesIO(_get(files[name]["url"])), sep="," if name.endswith("csv") else "\t")


def read_text(files, name):
    return _get(files[name]["url"]).decode("utf8", "replace")


def read_mat(files, name):
    return sio.loadmat(io.BytesIO(_get(files[name]["url"])), squeeze_me=True, struct_as_record=False)


def eeg_subjects(files):
    return sorted({m[1] for f in files if (m := re.match(r"(sub-\d+)/eeg/.*\.bdf$", f))})


def analysed_subjects(files):
    """The 20 with an events file and decoding derivatives."""
    return sorted({m[1] for f in files if (m := re.match(r"(sub-\d+)/eeg/.*events\.tsv$", f))})


# ---------------------------------------------------------------- stimuli
def stimulus_table(files, events):
    """The 52 stimuli in stimnumber order: category from the names, stubby or spiky from the aspect-ratio
    model matrix in derivatives/modelRDMS (which images share a class), named by which class holds Apple1
    (low P^2/4piA) and checked against the images in the notebook."""
    ev = events[events.istarget == 0]
    ev = ev[~ev.stim.str.contains("binarized")]
    nm = ev.groupby("stimnumber").stimname.first().str.replace(".jpg", "", regex=False)
    A = read_mat(files, "derivatives/modelRDMS/aspectratio.mat")["binar_model"]
    names = nm.to_list()
    med = np.array([(A[i] == .5).sum() > 26 for i in range(52)])
    stub = A[names.index("Apple1")] == 0
    asp = np.where(med, 0, np.where(stub, 1, 2))         # 0 median, 1 stubby, 2 spiky
    cat = np.array([0 if n.endswith("_body") else 1 if n.endswith("_face") else 2 if n in MANMADE else 3
                    for n in names])
    return pd.DataFrame(dict(stimnumber=nm.index, name=names, category=cat, aspect=asp,
                             animacy=(cat > 1).astype(int)))


# ---------------------------------------------------------------- EEG
def _resample_matrix():
    """200 Hz samples as a linear map of the 1844 samples of an epoch at 2048 Hz."""
    R = signal.resample_poly(np.eye(NSAMP), 25, 256, axis=0, window=("kaiser", 5.0), padtype="constant")
    # resample_poly is linear for zero padding; edges are handled by removing the mean first and extending
    pad = 256 * 4
    E = np.vstack([np.repeat(np.eye(NSAMP)[:1], pad, 0), np.eye(NSAMP), np.repeat(np.eye(NSAMP)[-1:], pad, 0)])
    R = signal.resample_poly(E, 25, 256, axis=0, window=("kaiser", 5.0))[100:100 + NT]
    return R


def _filter_matrix():
    """step01's filters as a map on one epoch: 100 Hz low pass (order 6), 0.1 Hz high pass (order 4), both
    Butterworth run forwards and backwards, and removal of 50, 100 and 150 Hz fitted to the epoch."""
    I = np.eye(NSAMP)
    lp = signal.butter(6, 100, "low", fs=FS, output="sos")
    hp = signal.butter(4, .1, "high", fs=FS, output="sos")
    X = signal.sosfiltfilt(hp, signal.sosfiltfilt(lp, I, axis=0), axis=0)
    t = np.arange(NSAMP) / FS
    B = np.column_stack([f(2 * np.pi * h * t) for h in (50, 100, 150) for f in (np.sin, np.cos)])
    return X - B @ np.linalg.lstsq(B, X, rcond=None)[0]


def _baseline(R):
    return R - R[(TIMES >= -100) & (TIMES <= 0)].mean(0, keepdims=True)


def _ranges(url, size, start, step, workers=4):
    """Consecutive byte ranges of a file, a few fetched ahead."""
    offs = list(range(start, size, step))
    with cf.ThreadPoolExecutor(workers) as ex:
        fut = {}
        for i, o in enumerate(offs):
            for j in range(i, min(i + workers, len(offs))):
                if j not in fut:
                    a = offs[j]
                    fut[j] = ex.submit(_get, url, headers={"Range": f"bytes={a}-{min(a + step, size) - 1}"})
            yield fut.pop(i).result()


def load_epochs(files, sub, variants=("main",), max_mb=None):
    """Stream one recording and return (events, {variant: float32 trials x 64 x 181 in uV}, triggers).

    variants: main (mean reference, no filter), noref (no re-reference), filt (mean reference, filters).
    Onsets are the events file's `onsetsample`; the status channel's triggers are returned to check them.
    """
    ev = read_table(files, f"{sub}/eeg/{sub}_task-targets_events.tsv")
    f = files[f"{sub}/eeg/{sub}_task-targets_eeg.bdf"]
    head = _get(f["url"], headers={"Range": "bytes=0-65535"})
    nch = int(head[252:256]); hb = int(head[184:192]); nrec = int(head[236:244])
    fld = lambda off, w: [head[256 + off * nch + w * i:256 + off * nch + w * (i + 1)].decode("latin1").strip()
                          for i in range(nch)]
    label = fld(0, 16); phys = np.array(fld(104, 8), float), np.array(fld(112, 8), float)
    dig = np.array(fld(120, 8), float), np.array(fld(128, 8), float); spr = int(fld(216, 8)[0])
    assert label[:64] == [f"{b}{i}" for b in "AB" for i in range(1, 33)] and label[-1] == "Status" and spr == FS
    gain = ((phys[1] - phys[0]) / (dig[1] - dig[0]))[:64].astype("f4")
    R = _resample_matrix()
    M = {"main": _baseline(R), "noref": _baseline(R)}
    if "filt" in variants:
        M["filt"] = _baseline(R @ _filter_matrix())
    M = {k: M[k].T.astype("f4") for k in variants}
    on = ev.onsetsample.to_numpy()
    out = {k: np.full((len(ev), 64, NT), np.nan, "f4") for k in variants}
    rec = spr * nch * 3
    size = f["size"] if max_mb is None else min(f["size"], hb + int(max_mb * 1e6 // rec) * rec)
    buf = np.zeros((64, 0), "f4"); b0 = 0; status = []; nxt = 0
    # events are in time order; checked in the notebook
    for chunk in _ranges(f["url"], size, hb, rec * 60):
        n = len(chunk) // rec
        a = np.frombuffer(chunk, np.uint8, n * rec).reshape(n, nch, spr, 3)
        d = (a[..., 0].astype(np.int32) << 8 | a[..., 1].astype(np.int32) << 16 | a[..., 2].astype(np.int32) << 24) >> 8
        st = (d[:, -1] & 0xFFFF).reshape(-1)
        status.append(st)
        x = d[:, :64].transpose(1, 0, 2).reshape(64, -1).astype("f4") * gain[:, None]
        buf = np.concatenate([buf, x], 1); del a, d, x
        while nxt < len(on) and on[nxt] - PRE + NSAMP <= b0 + buf.shape[1]:
            s = on[nxt] - PRE - b0
            if s >= 0:
                e = buf[:, s:s + NSAMP]
                e = e - e.mean(1, keepdims=True)
                r = e - e.mean(0, keepdims=True)
                for k in variants:
                    out[k][nxt] = (e if k == "noref" else r) @ M[k]
            nxt += 1
        keep = max(0, (on[nxt] - PRE - b0) if nxt < len(on) else buf.shape[1])
        keep = min(keep, buf.shape[1])
        buf = buf[:, keep:]; b0 += keep
    st = np.concatenate(status)
    ch = np.flatnonzero(np.diff(st.astype(np.int64)) != 0)
    trig = pd.DataFrame(dict(sample=ch, before=st[ch], after=st[ch + 1]))
    return ev, out, trig


def event_checks(ev, trig):
    """What ties the events file to the recording, and how long each image was on. Trigger codes: the status
    word rests at 65280; it drops to 40704 for an image onset, 36608 for an image offset, 34560 for a run."""
    pulse = {}
    trig = trig.assign(before=trig.before & 0xFF00, after=trig.after & 0xFF00)     # the low byte is constant
    for name, code in (("on", 40704), ("off", 36608)):
        a = trig.loc[(trig.before == 65280) & (trig.after == code), "sample"].to_numpy()
        z = trig.loc[(trig.before == code) & (trig.after == 65280), "sample"].to_numpy()
        pulse[name] = a, z
    on = ev.onsetsample.to_numpy(); near_ = lambda x, y: x[np.clip(np.searchsorted(x, y), 0, len(x) - 1)]
    end = np.isin(on, pulse["on"][1]) | np.isin(on - 1, pulse["on"][1]) | np.isin(on + 1, pulse["on"][1])
    st = pulse["on"][0]; start = st[np.clip(np.searchsorted(st, on) - 1, 0, None)]
    log = np.diff(ev.time_stimon.to_numpy()); eeg = np.diff(on) / FS; k = log < 1
    ms = 1000 / FS
    return dict(events=len(ev), targets=int(ev.istarget.sum()), runs=ev.sequencenumber.nunique(),
                increasing=bool((np.diff(on) > 0).all()), at_pulse_end=int(end.sum()),
                pulse_ms=float(np.median((on - start)[end]) * ms),
                on_to_off_ms=float(np.median(near_(pulse["off"][0], start[end]) - start[end]) * ms),
                logged_ms=float(1000 * ev.stimdur.median()), logged_max_ms=float(1000 * ev.stimdur.max()),
                soa_ms=float(np.median(np.diff(on)) * ms), clock_ms=float(1000 * np.percentile(abs(log - eeg)[k], 99)),
                duration_column=sorted(ev.duration.unique().tolist()), sequence=hash(tuple(ev.stimnumber)))


# ---------------------------------------------------------------- LDA
def run_index(ev):
    return np.unique(ev.yokedsequencenumber, return_inverse=True)[1]


def _weights(S, M, n):
    """CoSMoMVPA's LDA from sums over training trials: S (..., F, F) raw second moments, M (..., C, F) class
    sums, n (C,) class counts. Returns weights (..., C, F) and offsets (..., C)."""
    mu = M / n[:, None]
    W = S - np.einsum("...cf,...cg,c->...fg", mu, mu, n)
    W /= n.sum()
    F = W.shape[-1]
    lam = .01 * np.trace(W, axis1=-2, axis2=-1) / F
    W = W + lam[..., None, None] * np.eye(F)
    w = np.linalg.solve(W, np.swapaxes(mu, -1, -2)).swapaxes(-1, -2)
    return w, -.5 * (w * mu).sum(-1)


def _moments(Xt, y, run, C, nrun):
    """Xt: time x trial x feature (float64). Per run second moments and class sums."""
    T, _, F = Xt.shape
    S = np.empty((nrun, T, F, F)); M = np.zeros((nrun, T, C, F)); n = np.zeros((nrun, C))
    for r in range(nrun):
        i = run == r
        Z = Xt[:, i]
        S[r] = Z.transpose(0, 2, 1) @ Z
        for c in range(C):
            j = y[i] == c
            M[r, :, c] = Z[:, j].sum(1); n[r, c] = j.sum()
    return S, M, n


def decode(Xt, y, run, tempgen=False, neighbors=None, test=None):
    """Leave-one-run-out LDA. Xt time x trial x sensor. Returns accuracy per time; with tempgen, a
    training x testing time matrix; with neighbors (64 x 4), sensor x time as well.
    test=(Xt2, y2, run2): test the fold's classifier on these trials of the left-out run instead."""
    C = y.max() + 1; nrun = run.max() + 1; T = Xt.shape[0]
    S, M, n = _moments(Xt, y, run, C, nrun)
    Sa, Ma, na = S.sum(0), M.sum(0), n.sum(0)
    X2, y2, r2 = test if test is not None else (Xt, y, run)
    acc = np.zeros(T); tot = 0
    tg = np.zeros((T, T)) if tempgen else None
    sl = np.zeros((len(neighbors), T)) if neighbors is not None else None
    for r in range(nrun):
        i = np.flatnonzero(r2 == r); yt = y2[i]; tot += len(i)
        nn = na - n[r]
        assert np.ptp(nn) == 0, "training classes are not balanced"
        SS, MM = Sa - S[r], Ma - M[r]
        w, o = _weights(SS, MM, nn)
        Z = X2[:, i]                                        # T, trial, F
        if tempgen:
            G = (Z.reshape(-1, Z.shape[2]).astype("f4") @ w.reshape(-1, w.shape[-1]).T.astype("f4"))
            G = G.reshape(T, len(i), T, C) + o.astype("f4")  # test time, trial, training time, class
            hit = G.argmax(-1) == yt[None, :, None]
            tg += hit.sum(1).T
            acc += np.einsum("tnt->t", hit.astype(int))
        else:
            P = Z @ w.swapaxes(1, 2) + o[:, None]
            acc += (P.argmax(-1) == yt).sum(1)
        if neighbors is not None:
            k = neighbors
            Sn = SS[:, k[:, :, None], k[:, None, :]]          # T, 64, 4, 4
            Mn = MM[:, :, k].transpose(0, 2, 1, 3)            # T, 64, C, 4
            w4, o4 = _weights(Sn, Mn, nn)
            P = np.matmul(Z[:, :, k].transpose(0, 2, 1, 3), w4.swapaxes(-1, -2)) + o4[:, :, None]
            sl += (P.argmax(-1) == yt).sum(2).T
    return acc / tot, (None if tg is None else tg / tot), (None if sl is None else sl / tot)


# ---------------------------------------------------------------- pairwise decoding
_posv = ctypes.CFUNCTYPE(None, *[ctypes.c_void_p] * 8)(get_cython_function_address("scipy.linalg.cython_lapack", "sposv"))


@nb.njit(fastmath=True, error_model="numpy")
def _pairs(Sc, m, test, ntr, nte, ii, jj):
    """Sc: fold x stimulus x F x F within-class scatter of the training trials; m: fold x stimulus x F
    means; test: fold x stimulus x trial x F. Accuracy for each pair, over folds and both classes.
    Each system is solved by LAPACK's sposv (Cholesky)."""
    nf, ns, F, _ = Sc.shape
    npair = len(ii)
    hit = np.zeros(npair, np.float32)
    A = np.zeros((F, F), np.float32); z = np.zeros(F, np.float32)
    up = np.array([76], np.uint8)                       # "L"
    nF = np.array([F], np.int32); one = np.array([1], np.int32); info = np.zeros(1, np.int32)
    n = np.float32(1. / (2 * ntr))
    for f in range(nf):
        for p in range(npair):
            i, j = ii[p], jj[p]
            Si = Sc[f, i]; Sj = Sc[f, j]
            tr = np.float32(0)
            for u in range(F):
                for v in range(u, F):                   # C-order upper triangle is Fortran's lower
                    A[u, v] = (Si[u, v] + Sj[u, v]) * n
                tr += A[u, u]
                z[u] = m[f, i, u] - m[f, j, u]
            lam = np.float32(.01) * tr / F
            for u in range(F):
                A[u, u] += lam
            _posv(up.ctypes, nF.ctypes, one.ctypes, A.ctypes, nF.ctypes, z.ctypes, nF.ctypes, info.ctypes)
            if info[0] != 0:
                hit[p] = np.nan
                continue
            o = np.float32(0)
            for u in range(F):
                o += z[u] * (m[f, i, u] + m[f, j, u])
            o *= np.float32(.5)
            for q in range(nte):
                si = np.float32(0); sj = np.float32(0)
                for u in range(F):
                    si += z[u] * test[f, i, q, u]; sj += z[u] * test[f, j, q, u]
                hit[p] += (si >= o) + (sj < o)
    return hit / (nf * nte * 2)


_dposv = ctypes.CFUNCTYPE(None, *[ctypes.c_void_p] * 8)(get_cython_function_address("scipy.linalg.cython_lapack", "dposv"))


@nb.njit(fastmath=True, error_model="numpy")
def _pairs_dual(G, nrun, ii, jj):
    """The same classifier for one pattern per run and stimulus, where the 2(nrun - 1) training patterns are
    fewer than the sensors: solved in the space of the patterns, from their inner products G
    (stimulus x run, both ways), which gives identical scores from a smaller system."""
    R = nrun; n = 2 * (R - 1); npair = len(ii)
    hit = np.zeros(npair, np.float32)
    P = np.zeros((2 * R, 2 * R)); K = np.zeros((n, n)); a = np.zeros(n); q = np.zeros(n); cm = np.zeros((2 * R, 2))
    idx = np.zeros(n, np.int64)
    up = np.array([76], np.uint8); nF = np.array([n], np.int32); one = np.array([1], np.int32); info = np.zeros(1, np.int32)
    for p in range(npair):
        bi = (ii[p] * R, jj[p] * R)
        for u in range(2):
            for v in range(2):
                for r in range(R):
                    for c in range(R):
                        P[u * R + r, v * R + c] = G[bi[u] + r, bi[v] + c]
        for f in range(R):
            h = 0
            for r in range(2 * R):
                if r % R != f:
                    idx[h] = r; h += 1
            # cm[x, c]: inner product of pattern x with the training mean of class c
            for x in range(2 * R):
                for c in range(2):
                    t = 0.
                    for k in range(R):
                        t += P[x, c * R + k]
                    cm[x, c] = (t - P[x, c * R + f]) / (R - 1)
            mm = np.zeros((2, 2))
            for u in range(2):
                for c in range(2):
                    for k in range(R):
                        if k != f:
                            mm[u, c] += cm[u * R + k, c] / (R - 1)
            tr = 0.
            for u in range(n):
                xu = idx[u]; cu = xu // R
                for v in range(u, n):
                    xv = idx[v]; cv = xv // R
                    K[u, v] = (P[xu, xv] - cm[xu, cv] - cm[xv, cu] + mm[cu, cv]) / n
                tr += K[u, u]
                q[u] = (cm[xu, 0] - cm[xu, 1] - mm[cu, 0] + mm[cu, 1]) / n
                a[u] = q[u]
            lam = .01 * tr / 64
            for u in range(n):
                K[u, u] += lam
            _dposv(up.ctypes, nF.ctypes, one.ctypes, K.ctypes, nF.ctypes, a.ctypes, nF.ctypes, info.ctypes)
            for c in range(2):
                x = c * R + f
                sc = cm[x, 0] - cm[x, 1] - .5 * (mm[0, 0] - mm[1, 1])
                for u in range(n):
                    xu = idx[u]; cu = xu // R
                    sc -= a[u] * (P[x, xu] - cm[x, cu] - .5 * (cm[xu, 0] + cm[xu, 1] - mm[cu, 0] - mm[cu, 1]))
                hit[p] += (sc >= 0) if c == 0 else (sc < 0)
    return hit / (2 * R)


TRI = np.tril_indices(52, -1)


def pairwise(X, stim, run, average, times=None):
    """Pairwise LDA of the 52 stimuli, leave-one-run-out. X trial x sensor x time. Returns time x 1326
    accuracies in the order of numpy's tril_indices(52, -1). average: mean of a run's 4 trials first. Before 0 ms only
    every fifth time point is computed, as a baseline; no claim uses those times."""
    nrun = run.max() + 1
    order = np.lexsort((stim, run))
    Y = X[order].reshape(nrun, 52, 4, 64, -1)
    if average:
        Y = Y.mean(2, keepdims=True)
    k = Y.shape[2]; ntr = (nrun - 1) * k
    out = np.full((NT, len(TRI[0])), np.nan, "f4")
    for t in (np.flatnonzero((TIMES >= 0) | (TIMES % 25 == 0)) if times is None else times):
        Z = Y[..., t].astype("f8")                                   # run, stim, k, F
        if average:
            Q = Z[:, :, 0].transpose(1, 0, 2).reshape(52 * nrun, -1)
            out[t] = _pairs_dual(Q @ Q.T, nrun, *TRI)
            continue
        s = Z.sum(2)                                                 # run, stim, F
        S = np.einsum("rski,rskj->rsij", Z, Z, optimize=True)
        m = (s.sum(0) - s) / ntr                                     # fold, stim, F
        Sc = S.sum(0) - S - ntr * m[..., :, None] * m[..., None, :]
        out[t] = _pairs(Sc.astype("f4"), m.astype("f4"), Z.astype("f4"), ntr, k, *TRI)
    return out


# ---------------------------------------------------------------- Bayes factors
_BF = {}


def _bf_table(n, null):
    """log BF against t for the one-sample JZS test of ttestBF, rscale medium (0.707): the evidence for the
    effect sizes outside (-0.5, 0.5) (null=True) or all of them (null=False), over the point null."""
    if (n, null) not in _BF:
        r = np.sqrt(2) / 2; nu = n - 1
        u, w = np.polynomial.legendre.leggauss(400)
        lo = np.arctan(.5 / r) if null else 0.
        th = lo + (np.pi / 2 - lo) * (u + 1) / 2; w = w / 2 / 2    # each side has half the prior
        d = r * np.tan(th)
        t = np.linspace(0, 40, 1601)
        # noncentral t density over central, by its integral over the chi scale
        y, wy = np.polynomial.legendre.leggauss(300)
        hi = np.sqrt(n) * 3.5; y = (y + 1) / 2 * hi; wy = wy / 2 * hi
        lt = np.empty(len(t))
        for i, tt in enumerate(t):
            s = np.sqrt(nu + tt * tt)
            c = nu * np.log(y) - y * y / 2                         # after scaling y by s
            den = np.log(np.sum(wy * np.exp(c - c.max())))
            tot = 0.
            for sg in (1, -1):
                nc = sg * d * np.sqrt(n)
                e = c[None] + (nc[:, None] * tt * y[None] / s) - (nc[:, None] ** 2) / 2
                tot = tot + np.sum(w[:, None] * wy[None] * np.exp(e - c.max()))
            lt[i] = np.log(tot) - den
        _BF[n, null] = t, lt
    return _BF[n, null]


def bayes(x, mu=0., axis=0, null=True):
    """(mean minus mu, Bayes factor) over participants on `axis`."""
    x = np.asarray(x, float) - mu
    n = x.shape[axis]; m = x.mean(axis); s = x.std(axis, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        t = np.where(s > 0, np.abs(m) / (s / np.sqrt(n)), 0)
    a, b = _bf_table(n, null)
    return m, np.exp(np.interp(t, a, b))


# ---------------------------------------------------------------- one participant
LAYOUT = ("https://raw.githubusercontent.com/fieldtrip/fieldtrip/f4be72970ce6468087e0d9f7e031be6ec3381a86/"
          "template/layout/biosemi64.lay")


def layout_positions():
    """x and y of the 64 sensors in FieldTrip's biosemi64 layout (right and front positive)."""
    rows = [x.split() for x in _get(LAYOUT).decode().splitlines()]
    at = {x[5]: (float(x[1]), float(x[2])) for x in rows if len(x) == 6}
    return np.array([at[c] for c in CH])


def neighborhoods():
    """Each sensor and its three nearest, 64 x 4 for each choice: layout (biosemi64 layout, ties for the last
    place going to the first in channel order), tie (the same, ties going to the last), cap (distances on the
    BioSemi cap as a unit sphere, ties to the first)."""
    def nearest(p, last=False):
        d = np.linalg.norm(p[:, None] - p[None], axis=-1).round(6); k = np.arange(64)
        return np.stack([np.lexsort((-k if last else k, d[i])) for i in range(64)])[:, :4]
    p = layout_positions()
    return dict(layout=nearest(p), tie=nearest(p, True), cap=nearest(cap_positions()))


def cap_positions():
    """10-10 positions built from BioSemi's cap angles: inclination from Cz and azimuth, by rows."""
    rows = {  # name: (inclination, azimuth) in degrees, BioSemi's 64-channel cap coordinates
        "Fp1": (-92, -72), "AF7": (-92, -54), "AF3": (-74, -65), "F1": (-50, -68), "F3": (-60, -51),
        "F5": (-75, -41), "F7": (-92, -36), "FT7": (-92, -18), "FC5": (-72, -21), "FC3": (-50, -28),
        "FC1": (-32, -45), "C1": (-23, 0), "C3": (-46, 0), "C5": (-69, 0), "T7": (-92, 0), "TP7": (-92, 18),
        "CP5": (-72, 21), "CP3": (-50, 28), "CP1": (-32, 45), "P1": (-50, 68), "P3": (-60, 51), "P5": (-75, 41),
        "P7": (-92, 36), "P9": (-115, 36), "PO7": (-92, 54), "PO3": (-74, 65), "O1": (-92, 72), "Iz": (115, -90),
        "Oz": (92, -90), "POz": (69, -90), "Pz": (46, -90), "CPz": (23, -90), "Fpz": (92, 90), "Fp2": (92, 72),
        "AF8": (92, 54), "AF4": (74, 65), "AFz": (69, 90), "Fz": (46, 90), "F2": (50, 68), "F4": (60, 51),
        "F6": (75, 41), "F8": (92, 36), "FT8": (92, 18), "FC6": (72, 21), "FC4": (50, 28), "FC2": (32, 45),
        "FCz": (23, 90), "Cz": (0, 0), "C2": (23, 0), "C4": (46, 0), "C6": (69, 0), "T8": (92, 0), "TP8": (92, -18),
        "CP6": (72, -21), "CP4": (50, -28), "CP2": (32, -45), "P2": (50, -68), "P4": (60, -51), "P6": (75, -41),
        "P8": (92, -36), "P10": (115, -36), "PO8": (92, -54), "PO4": (74, -65), "O2": (92, -72)}
    a = np.radians(np.array([rows[c] for c in CH], float))
    return np.column_stack([np.sin(a[:, 0]) * np.cos(a[:, 1]), np.sin(a[:, 0]) * np.sin(a[:, 1]), np.cos(a[:, 0])])


def analyse(files, stim, sub, nbh):
    """Everything the claims need from one participant, as small arrays. nbh: `neighborhoods()`. The variant
    without the mean reference is run for every analysis but the searchlight, its dissimilarities for
    single trials only, every 10 ms from 50 to 250 ms and every 20 ms to 450 ms."""
    t0 = time.time(); tick = {}
    ev, ep, trig = load_epochs(files, sub, ("main", "noref", "filt"))
    tick["load"] = time.time() - t0
    use = (ev.istarget == 0).to_numpy()
    assert not any(np.isnan(v[use][:, 0]).any() for v in ep.values())
    for v in ep:
        ep[v] = ep[v][use]
    e = ev[use].reset_index(drop=True)
    sil = e.stim.str.contains("binarized").to_numpy(); si = e.stimnumber.to_numpy() - 1
    run = run_index(e)
    lab = {"aspect": stim.aspect.to_numpy()[si] - 1, "category": stim.category.to_numpy()[si],
           "animacy": stim.animacy.to_numpy()[si]}
    # each distinct set of four sensors is decoded once
    sets, back = np.unique(np.sort(np.concatenate(list(nbh.values())), 1), axis=0, return_inverse=True)
    back = dict(zip(nbh, back.reshape(len(nbh), 64)))
    out = dict(sub=sub, checks=event_checks(ev, trig), n=[int((sil == b).sum()) for b in (0, 1)],
               uv=float(np.median(ep["main"].std(-1))), acc={}, tg={}, sl={}, cross={}, rdm={},
               erp=[ep["main"][sil == b].mean(0) for b in (0, 1)])
    for v in ("noref", "filt", "main"):
        X = ep.pop(v)
        for b, ty in enumerate(TYPES):
            s = sil == b
            for d in DIMS:
                k = s & (lab[d] >= 0)
                Xt = X[k].transpose(2, 0, 1).astype("f8")
                m = v == "main"
                a, tg, sl = decode(Xt, lab[d][k], run[k], tempgen=v != "filt", neighbors=sets if m else None)
                out["acc"][v, d, ty] = a
                if v != "filt":
                    out["tg"][v, d, ty] = tg.astype("f4")
                if m:
                    for w in nbh:
                        out["sl"][w, d, ty] = sl[back[w]].astype("f4")
            if v != "filt":
                k = s & (lab["aspect"] >= 0)
                Xt = X[k].transpose(2, 0, 1).astype("f8"); rr = run[k]
                for d, o in (("aspect", "animacy"), ("animacy", "aspect")):
                    y, z = lab[d][k], lab[o][k]; aa = []
                    for tr in (0, 1):
                        p, q = z == tr, z != tr
                        aa.append(decode(Xt[:, p], y[p], rr[p], test=(Xt[:, q], y[q], rr[q]))[0])
                    out["cross"][v, d, ty] = np.mean(aa, 0)
            if v == "noref":
                t2 = np.flatnonzero((TIMES >= 50) & (TIMES <= 450) & (TIMES % np.where(TIMES <= 250, 10, 20) == (TIMES > 250) * 10))
                out["rdm"]["noref", ty] = pairwise(X[s], si[s], run[s], False, times=t2)
    tick["decode"] = time.time() - t0
    for b, ty in enumerate(TYPES):
        s = sil == b
        for avg in (False, True):
            out["rdm"]["averaged" if avg else "single", ty] = pairwise(X[s], si[s], run[s], avg)
    tick["rdm"] = time.time() - t0
    out["time"] = tick
    return out


# ---------------------------------------------------------------- reading time courses
POST = TIMES > 0
THR = {"T1": 1., "T2": 10.}


def evidence(m, bf, thr, sign=1):
    """Time points (or cells) with the mean on the stated side and a Bayes factor over the threshold;
    sign 0 takes either side."""
    ok = bf > (THR[thr] if isinstance(thr, str) else thr)
    return ok if sign == 0 else ok & (np.sign(m) == sign)


def runs(mask):
    d = np.diff(np.concatenate([[0], np.asarray(mask, int), [0]]))
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1) - 1))


def span(mask, how, peak=None, period=None):
    """(first, last) time in ms of the evidence. R1: first and last time point after 0 ms with evidence.
    R2: the unbroken run that holds the peak (an index), or that overlaps a stated period most."""
    k = np.asarray(mask) & POST
    if not k.any():
        return None, None
    if how == "R1":
        i = np.flatnonzero(k)
        return int(TIMES[i[0]]), int(TIMES[i[-1]])
    if period is not None:
        ov = [(max(0, min(TIMES[b], period[1]) - max(TIMES[a], period[0]) + 5), a, b) for a, b in runs(k)]
        o, a, b = max(ov)
        return (int(TIMES[a]), int(TIMES[b])) if o > 0 else (None, None)
    for a, b in runs(k):
        if a <= peak <= b:
            return int(TIMES[a]), int(TIMES[b])
    return None, None


def peak_index(m, lo=0, hi=800):
    k = np.flatnonzero((TIMES > lo if lo == 0 else TIMES >= lo) & (TIMES <= hi))
    return k[np.argmax(m[k])]


def near(x, value, tol):
    return x is not None and abs(x - value) <= tol + 1e-9


# ---------------------------------------------------------------- stimulus images and model matrices
OSF = "https://osf.io/download/yzs2m/?version=1"      # node c9wqt, OSF_Stimuli_230515.rar, version 1
OSF_SHA256 = "e53bc8de5bf15c8bcfb6dd96b0dfe8cfdd2177e3a54f1f6c31038c31c3173157"


def load_images(names):
    """The intact images of Yargholi & Op de Beeck (2023), 52 x 256 x 256, in the order of `names`.
    They are the experiment's stimuli, an input of the pixel model, and not figures of a paper."""
    import hashlib, os
    import imagecodecs
    from unrar.cffi import rarfile
    b = _get(OSF)
    assert hashlib.sha256(b).hexdigest() == OSF_SHA256
    fd = os.memfd_create("stimuli"); os.write(fd, b)             # an in-memory file, for the RAR reader
    r = rarfile.RarFile(f"/proc/self/fd/{fd}")
    im = np.stack([imagecodecs.png_decode(r.read(f"OSF_Stimuli_230515/{n}.png")) for n in names])
    os.close(fd)
    return im


def models(stim, images):
    """Model dissimilarities over the 1326 pairs. pixel[type, reading]: e, MATLAB pdist's Jaccard (share of
    differing values among pixels nonzero in either image; every pixel is nonzero, the background being
    light); f, Jaccard distance of the object masks. The silhouettes are the images' masks (every pixel that
    is not background), one value for the object and another for the background, as the Methods describe."""
    i, j = TRI
    a, c, n = (stim[k].to_numpy() for k in ("aspect", "category", "animacy"))
    mask = (images < 255).reshape(52, -1); px = images.reshape(52, -1)
    xor = np.array([(mask[p] ^ mask[q]).sum() for p, q in zip(i, j)]); uni = np.array([(mask[p] | mask[q]).sum() for p, q in zip(i, j)])
    nz = np.array([((px[p] > 0) | (px[q] > 0)).sum() for p, q in zip(i, j)])
    dif = np.array([(px[p] != px[q]).sum() for p, q in zip(i, j)])
    return dict(aspect=(a[i] != a[j]).astype(float), category=(c[i] != c[j]).astype(float),
                animacy=(n[i] != n[j]).astype(float), median=(a[i] == 0) | (a[j] == 0),
                pixel={("intact", "e"): dif / nz, ("silhouette", "e"): xor / px.shape[1],
                       ("intact", "f"): xor / uni, ("silhouette", "f"): xor / uni})


def fit(rdm, X, keep, z):
    """Betas of one linear model with an intercept per participant and time. rdm participant x time x pair."""
    X = np.column_stack(X)[keep]; Y = rdm[:, :, keep].astype(float)
    if z:
        X = (X - X.mean(0)) / X.std(0, ddof=1)
        Y = (Y - Y.mean(2, keepdims=True)) / Y.std(2, ddof=1, keepdims=True)
    P = np.linalg.pinv(np.column_stack([np.ones(len(X)), X]))
    return np.einsum("kp,stp->skt", P[1:], Y, optimize=True)     # participant x model x time


# ---------------------------------------------------------------- all participants
def _one(args):
    return analyse(*args)


def run_all(files, stim, subs, workers=4):
    """`analyse` for every participant, in separate processes with one linear-algebra thread each."""
    import multiprocessing as mp, os
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[k] = "1"
    keep = {k: v for k, v in files.items() if k.startswith("sub-")}
    nbh = neighborhoods()
    with mp.get_context("spawn").Pool(workers, maxtasksperchild=1) as p:
        res = []
        for r in p.imap(_one, [(keep, stim, s, nbh) for s in subs]):
            print(r["sub"], {k: round(v) for k, v in r["time"].items()}, "s", flush=True); res.append(r)
    return res


def compactness(mask):
    """P^2 / (4 pi A) of an object mask, the paper's aspect ratio (Methods, Stimuli), the perimeter being
    counted on pixel edges and scaled by pi/4, its mean excess over a smooth outline."""
    m = np.pad(mask, 1).astype(int)
    return (np.pi / 4 * (abs(np.diff(m, axis=0)).sum() + abs(np.diff(m, axis=1)).sum())) ** 2 / (4 * np.pi * mask.sum())
