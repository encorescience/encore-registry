"""MEG part of the reproduction of Sable-Meyer et al. (2025): from the raw recordings of ds006012 to epochs,
decoding scores, sensor dissimilarities and evoked responses, one participant at a time.

Preprocessing is M9 of the claims file (Methods, Preprocessing of MEG signals; MEG/POGS_MEG_config.py and the
authors' copy of mne-bids-pipeline), written with MNE-Python's functions on the raw files in memory. Two
steps are reordered to save time, and a third is computed another way:

  1. The 0.1 to 40 Hz filter (mne.filter.create_filter, the filter raw.filter would use) and the
     resampling to 250 Hz are done first, in one Fourier transform, and the Maxwell filter after. The Maxwell
     filter without its temporal extension (mf_st_duration = None in the configuration) multiplies each
     time sample by one matrix, so it commutes with a filter in time.
  2. Bad channels are sought (find_bad_channels_maxwell) on the filtered data. The function itself
     low-pass filters at 40 Hz first.
  3. The 'autoreject global' threshold minimises the same cross-validated error as
     autoreject.get_rejection_threshold, over 60 quantiles of the peak-to-peak amplitudes in place of a
     Bayesian search of about 16 points.

Everything else follows the configuration: bad channels then Maxwell filter with the site's calibration and
cross-talk files and the head position of run 4, one SSP projector per sensor type for heartbeats and one for
blinks from the first run, epochs without baseline correction.
"""
import contextlib
import csv
import io
import os
import time
import warnings

import numba as nb
import numpy as np
from scipy.fft import irfft, next_fast_len, rfft
from scipy.ndimage import uniform_filter1d
from scipy.stats import rankdata

from geomfmri import fetch, list_files
from geomstats import ORDERED, crossnobis_runs, pair_matrix

DATASET, TAG = "ds006012", "1.0.1"
SFREQ = 250.0
TMIN, TMAX = -0.15, 1.15            # O8 (a), the Methods; (b), -0.1 to 1.1 s, is cut from it
TIMES = np.arange(round(TMIN * SFREQ), round(TMAX * SFREQ) + 1) / SFREQ
# M10: train and test runs; each split is used in both directions
SPLITS = [((1, 3, 5, 7), (2, 4, 6, 8)), ((1, 2, 5, 6), (3, 4, 7, 8)), ((1, 2, 3, 4), (5, 6, 7, 8))]
DECIM = 2
SPLITS = [s for a, b in SPLITS for s in ((a, b), (b, a))]
# M10, O6: number of geometric features of each reference shape (MEG/symbolic_model_simple_ref.csv)


def read_calibration(text):
    """The fine calibration file, as mne.preprocessing.read_fine_calibration reads it."""
    names, locs, imb = [], [], []
    for line in text.splitlines():
        if not line.strip() or line[0] == "#":
            continue
        v = line.split()
        names.append(f"MEG{int(v[0]):04}" if len(v[0]) in (3, 4) and v[0].isdigit() else v[0])
        locs.append(np.array(v[1:13], float))
        imb.append(np.array(v[13:], float))
    return dict(ch_names=names, locs=np.array(locs), imb_cals=imb)


def read_crosstalk(b):
    from mne._fiff.open import fiff_open
    from mne._fiff.proc_history import _read_mf_data
    f, tree, _ = fiff_open(io.BytesIO(b), preload=True)
    with f as fid:
        d = _read_mf_data(fid, tree, kind="sss_ctc")
    d["decoupler"] = d["decoupler"].T.tocsc()     # maxwell_filter wants a dictionary's matrix as stored on disk
    return d


def filter_resample(X, sfreq, l_freq=0.1, h_freq=40.0, out=SFREQ):
    """Zero-phase band-pass with MNE's default FIR filter, and decimation, in one Fourier transform."""
    from mne.filter import create_filter
    h = create_filter(None, sfreq, l_freq, h_freq, verbose="error")
    q = int(round(sfreq / out))
    half = len(h) // 2
    pad = int(np.ceil(half / q)) * q
    n = X.shape[1] // q * q
    L = next_fast_len((n + 2 * pad) // q + 1, real=True) * q
    H = rfft(np.r_[h, np.zeros(L - len(h))]) * np.exp(2j * np.pi * np.arange(L // 2 + 1) * half / L)
    Y = np.empty((len(X), n // q))
    for i, x in enumerate(X):
        x = x[:n]
        e = np.r_[2 * x[0] - x[pad:0:-1], x, 2 * x[-1] - x[-2:-pad - 2:-1]]
        f = (rfft(e, L) * H)[: L // q // 2 + 1]
        Y[i] = irfft(f, L // q)[pad // q: pad // q + n // q] / q
    return Y


def load_run(url, want_sync=False):
    """One recording, filtered and resampled. Returns a Raw at 250 Hz with the MEG, EOG and ECG channels."""
    import mne
    raw = mne.io.read_raw_fif(io.BytesIO(fetch(url)), preload=True, allow_maxshield=True, verbose="error")
    sync = None
    if want_sync and "STI101" in raw.ch_names:
        sync = (raw.get_data("STI101")[0], {c: raw.get_data(c)[0] for c in raw.ch_names if c[:4] == "MISC"})
    keep = mne.pick_types(raw.info, meg=True, eog=True, ecg=True, exclude=[])
    bads = list(raw.info["bads"])
    sf = raw.info["sfreq"]
    info = mne.pick_info(raw.info, keep)
    data = raw._data[keep]
    del raw
    Y = filter_resample(data, sf)
    del data
    with info._unlock():
        info["sfreq"] = SFREQ
        info["highpass"], info["lowpass"] = 0.1, 40.0
    new = mne.io.RawArray(Y, info, verbose="error")
    new.info["bads"] = [b for b in bads if b in new.ch_names]
    return new, sync


def photodiode_delay(misc, smp):
    """Delay in ms from the events to the rise of the photodiode channel: the first crossing of half of the
    range of its median trace from -100 to 100 ms, and that range against the trace's noise."""
    w = np.median(np.stack([misc[k - 100: k + 100] for k in smp if k > 100 and k + 100 < len(misc)]), 0)
    lo, hi = np.median(w[:40]), w.max()
    return int(np.argmax(w > (lo + hi) / 2) - 100), float((hi - lo) / (w[:40].std() + 1e-9))


def global_threshold(X, n_cand=60, folds=10):
    """autoreject's global threshold: for a threshold on the peak-to-peak amplitude of the worst channel, the
    error between the mean of the kept training epochs and the median of the test epochs, over ten
    consecutive folds. X: epoch x channel x time."""
    n = len(X)
    ptp = np.ptp(X, axis=2).max(1)
    cand = np.unique(np.quantile(ptp, np.linspace(0, 1, n_cand), method="nearest"))
    b = np.searchsorted(cand, ptp)                                  # smallest candidate that keeps it
    fold = np.empty(n, int)
    for k, ix in enumerate(np.array_split(np.arange(n), folds)):
        fold[ix] = k
    S = np.zeros((folds, len(cand)) + X.shape[1:], np.float32)
    N = np.zeros((folds, len(cand)))
    for i in range(n):
        S[fold[i], b[i]] += X[i]
        N[fold[i], b[i]] += 1
    S, N = S.cumsum(1), N.cumsum(1)
    err = np.zeros(len(cand))
    for k in range(folds):
        med = np.median(X[fold == k], axis=0)
        num, den = S.sum(0) - S[k], N.sum(0) - N[k]
        with np.errstate(invalid="ignore", divide="ignore"):
            m = num / den[:, None, None]
        err += np.where(den > 0, np.sqrt(((m - med) ** 2).mean((1, 2))), np.inf)
    return float(cand[np.argmin(err)])


# ---------------------------------------------------------------------------------------- decoding
@nb.njit(fastmath=True)
def _fit_primal(X, y, w, C, tol, iters):
    n, d = X.shape
    for it in range(iters):
        f = X @ w
        g = w.copy()
        s = np.empty(n)
        for i in range(n):
            p = 1 / (1 + np.exp(-y[i] * f[i]))
            s[i] = np.sqrt(C * p * (1 - p))
            r = C * (p - 1) * y[i]
            for j in range(d):
                g[j] += r * X[i, j]
        Z = np.empty((n, d))
        for i in range(n):
            for j in range(d):
                Z[i, j] = X[i, j] * s[i]
        H = Z.T @ Z
        for j in range(d):
            H[j, j] += 1
        step = np.linalg.solve(H, g)
        w = w - step
        if np.abs(step).max() < tol:
            break
    return w


@nb.njit(fastmath=True)
def _fit_dual(K, y, a, C, tol, iters):
    """The same optimum for fewer trials than channels: w = X' a, Newton steps in the space of trials."""
    n = len(y)
    for it in range(iters):
        f = K @ a
        r = np.empty(n)
        W = np.empty(n)
        for i in range(n):
            p = 1 / (1 + np.exp(-y[i] * f[i]))
            r[i] = C * (1 - p) * y[i]
            W[i] = C * p * (1 - p)
        M = np.empty((n, n))
        for i in range(n):
            for j in range(n):
                M[i, j] = W[i] * K[i, j]
            M[i, i] += 1
        new = np.linalg.solve(M, W * f + r)
        m = np.abs(new - a).max()
        a = new
        if m < tol:
            break
    return a


@nb.njit(fastmath=True)
def _standard(X, tr):
    n, d = X.shape
    Z = np.empty((n, d + 1))
    for j in range(d):
        m = s = 0.0
        for i in tr:
            m += X[i, j]
        m /= len(tr)
        for i in tr:
            s += (X[i, j] - m) ** 2
        s = np.sqrt(s / len(tr))
        for i in range(n):
            Z[i, j] = (X[i, j] - m) / s
    Z[:, d] = 1.0
    return Z


def auc(score, y):
    """Area under the ROC curve; score: trial x time."""
    r = rankdata(score, axis=0)
    p = y > 0
    n1, n0 = p.sum(), (~p).sum()
    return (r[p].sum(0) - n1 * (n1 + 1) / 2) / (n1 * n0)


@nb.njit(fastmath=True)
def _decisions(X, y, tr, te, C, dual, tol=1e-4):
    """Decision values of the test trials at each time; X: time x trial x channel."""
    T = X.shape[0]
    out = np.empty((len(te), T))
    d = X.shape[2] + 1
    w = np.zeros(d)
    a = np.zeros(len(tr))
    for t in range(T):
        Z = _standard(X[t], tr)
        A, B = Z[tr], Z[te]
        if dual:
            a = _fit_dual(A @ A.T, y[tr], a, C, tol, 30)
            w = A.T @ a
        else:
            w = _fit_primal(A, y[tr], w, C, tol, 30)
        out[:, t] = B @ w
    return out


def decode(X, y, shape, run):
    """M10. X: trial x channel x time, y: +1 reference, -1 oddball. The classifier is that of scikit-learn's
    LogisticRegression(solver='liblinear') with its defaults (C = 1, and the intercept penalised as
    liblinear does), solved by Newton's method to its exact optimum. Returns AUC (shape x time) for the
    decoder trained on all shapes and for the eleven decoders trained on one shape each."""
    # decoded at every second sample (8 ms) to save time; the signals themselves are at 250 Hz
    Xt = np.ascontiguousarray(X[:, :, ::DECIM].transpose(2, 0, 1).astype(np.float64))
    allsh, sep = np.zeros((len(SPLITS), 11, len(Xt))), np.zeros((len(SPLITS), 11, len(Xt)))
    for k, (a, b) in enumerate(SPLITS):
        tr, te = np.flatnonzero(np.isin(run, a)), np.flatnonzero(np.isin(run, b))
        D = _decisions(Xt, y, tr, te, 1.0, False)
        for s in range(11):
            m = shape[te] == s
            allsh[k, s] = auc(D[m], y[te][m])
            tr1, te1 = tr[shape[tr] == s], te[m]
            sep[k, s] = auc(_decisions(Xt, y, tr1, te1, 1.0, True), y[te1])
    return allsh.mean(0), sep.mean(0)


# ---------------------------------------------------------------------------------------- pipeline
def memoize_regularization():
    """mne repeats the choice of Maxwell basis components for every 5 s chunk of the bad channel search,
    though it depends only on the sensors in use. This keeps the results for inputs already seen, bit for
    bit, which halves the time of the search and changes nothing else."""
    import mne.preprocessing.maxwell as mw
    if getattr(mw._regularize_in, "memo", None) is not None:
        return
    inner, memo = mw._regularize_in, {}

    def wrapped(int_order, ext_order, S_decomp, mag_or_fine, *a, **k):
        key = (int_order, ext_order, hash(np.ascontiguousarray(S_decomp).tobytes()), np.asarray(mag_or_fine).tobytes(), repr(a), repr(k))
        if key not in memo:
            if len(memo) > 200:
                memo.clear()
            memo[key] = inner(int_order, ext_order, S_decomp, mag_or_fine, *a, **k)
        r = memo[key]
        return tuple(x.copy() if isinstance(x, np.ndarray) else x for x in r)
    wrapped.memo = memo
    mw._regularize_in = wrapped


LOAD = None        # a semaphore set by run_all: at most two processes read a recording at once (memory)


def shrink_precision(R, dof):
    """Inverse noise covariance shrunk towards its diagonal (Schaefer and Strimmer, 2005; rsatoolbox's
    'shrinkage_diag'). R: observation x channel residuals."""
    Z = R / R.std(0)
    n = len(Z)
    r = Z.T @ Z / n
    vr = ((Z ** 2).T @ (Z ** 2) / n - r ** 2) / n
    o = ~np.eye(len(r), dtype=bool)
    lam = float(np.clip(vr[o].sum() / (r[o] ** 2).sum(), 0, 1))
    S = R.T @ R / dof
    S = (1 - lam) * S + lam * np.diag(np.diag(S))
    return np.linalg.inv(S), lam


def load_epochs(sub, files, log=None):
    """M9 for one participant: cleaned epochs and their labels."""
    import mne
    warnings.filterwarnings("ignore")
    memoize_regularization()
    t0 = time.time()
    p = f"{sub}/meg/{sub}_"
    runs = [r for r in range(1, 9) if f"{p}task-POGS_run-{r:02d}_meg.fif" in files]
    cal = read_calibration(fetch(files[p + "acq-calibration_meg.dat"]["url"]).decode())
    ctc = read_crosstalk(fetch(files[p + "acq-crosstalk_meg.fif"]["url"]))
    url = lambda r, s="meg.fif": files[f"{p}task-POGS_run-{r:02d}_{s}"]["url"]
    order = ([4] if 4 in runs else []) + [r for r in runs if r != 4]      # the reference run first
    dest, ep, meta, info_out, projs, bads_all, sync_err = None, {}, {}, None, None, {}, {}
    for r in order:
        with LOAD or contextlib.nullcontext():
            raw, sync = load_run(url(r), True)
        if dest is None:
            dest = raw.info["dev_head_t"]
        kw = dict(calibration=cal, origin="auto", coord_frame="head", verbose="error")
        noisy, flat = mne.preprocessing.find_bad_channels_maxwell(raw, cross_talk=ctc, h_freq=None, **kw)
        raw.info["bads"] = sorted(set(raw.info["bads"]) | set(noisy) | set(flat))
        bads_all[r] = list(raw.info["bads"])
        sss = mne.preprocessing.maxwell_filter(raw, cross_talk=ctc, destination=dest, **kw)
        del raw
        rows = list(csv.DictReader(io.StringIO(fetch(url(r, "events.tsv")).decode("utf-8-sig")), delimiter="\t"))
        smp = np.array([int(x["sample"]) for x in rows])
        val = np.array([int(x["value"]) for x in rows])
        if sync is not None:                      # STI101 holds the event's value, plus 128
            stim, misc = sync
            on = np.flatnonzero((stim[1:] != stim[:-1]) & (stim[1:] > 1)) + 1
            on = on[(on[:, None] - smp[None]).__abs__().min(1) < 200]
            near = on[np.abs(on[None, :] - smp[:, None]).argmin(1)]
            d = smp - near
            sync_err[r] = (int(np.median(d)), int(d.min()), int(d.max()),
                           float(np.mean((stim[near + 2].astype(int) & 127) == val)),
                           {c: photodiode_delay(x, smp) for c, x in misc.items()})
        if r == runs[0]:
            projs = []
            for kind in ("ecg", "eog"):
                mk = getattr(mne.preprocessing, f"create_{kind}_epochs")
                try:
                    e = mk(sss, verbose="error")
                except Exception as err:
                    projs.append((kind, 0, str(err)[:60]))
                    continue
                if len(e) < 5:
                    projs.append((kind, len(e), "too few"))
                    continue
                rej = {c: global_threshold(e.get_data(c, verbose="error").astype(np.float32), 30)
                       for c in ("mag", "grad")}
                pj, _ = getattr(mne.preprocessing, f"compute_proj_{kind}")(
                    sss, n_mag=1, n_grad=1, n_eeg=0, average=True, reject=rej, verbose="error")
                projs.append((kind, len(e), [q for q in pj if q["kind"] == 1]))
        c = np.round(smp / 4).astype(int)
        i0, i1 = round(TMIN * SFREQ), round(TMAX * SFREQ) + 1
        ok = (c + i0 >= 0) & (c + i1 <= sss.n_times)
        mg = mne.pick_types(sss.info, meg=True, exclude=[])
        D = sss._data[mg]
        ep[r] = np.stack([D[:, k + i0: k + i1] for k in c[ok]]).astype(np.float32)
        tt = [x["trial_type"].split("/") for x in rows]
        pos = np.arange(len(rows)) % 30
        lab = np.array([[ORDERED.index(t[1]), t[2] == "reference", int(t[3]) if len(t) > 3 else 0, r, q]
                        for t, q in zip(tt, pos)])
        # position in the miniblock counted from changes of the base shape (MEG/add_metadata.py)
        base = lab[:, 0]
        cnt, acc = 0, []
        for k in range(len(base)):
            cnt = cnt + 1 if k and base[k] == base[k - 1] else 0
            acc.append(cnt % 30)
        lab[:, 4] = acc
        meta[r] = lab[ok]
        if info_out is None:
            info_out = mne.pick_info(sss.info, mg)
        del sss, D
        if log is not None:
            log.append((r, round(time.time() - t0, 1)))
    X = np.concatenate([ep.pop(r) for r in runs])
    M = np.concatenate([meta[r] for r in runs])
    mag = np.array(mne.pick_types(info_out, meg="mag"))
    grad = np.array(mne.pick_types(info_out, meg="grad"))
    plist = [q for x in projs if isinstance(x[2], list) for q in x[2]]
    from mne._fiff.proj import make_projector
    P, rank, _ = make_projector(plist, info_out["ch_names"], bads=[])
    P = P.astype(np.float32)
    for i in range(len(X)):
        X[i] = P @ X[i]
    rej = {"mag": global_threshold(X[:, mag]), "grad": global_threshold(X[:, grad])}
    bad = (np.ptp(X[:, mag], 2).max(1) > rej["mag"]) | (np.ptp(X[:, grad], 2).max(1) > rej["grad"])
    qc = dict(sub=sub, runs=runs, n_epochs=len(X), n_bad=int(bad.sum()), reject=rej, bads=bads_all,
              ssp=[(a, b) if isinstance(c, list) else (a, b, c) for a, b, c in projs], n_proj=int(rank),
              sync=sync_err)
    if log is not None:
        log.append(("clean", round(time.time() - t0, 1)))
    return X[~bad], M[~bad], info_out, mag, grad, qc, (plist, dest)


def process(sub, files, log=False, do_decode=True):
    """Everything the sensor-space claims need from one participant."""
    from threadpoolctl import threadpool_limits
    t0 = time.time()
    tick = [] if log else None
    with threadpool_limits(1):
        X, M, info, mag, grad, qc, _ = load_epochs(sub, files, tick)
        shape, ref, run, pos = M[:, 0], M[:, 1].astype(bool), M[:, 3], M[:, 4]
        out = dict(qc=qc, counts=np.array([[((shape == s) & (ref == o)).sum() for s in range(11)]
                                           for o in (True, False)]))
        # evoked responses of each shape, reference and oddball (M9; MEG/03_erp): all epochs
        out["evoked"] = np.stack([[X[(shape == s) & (ref == o)].mean(0) for s in range(11)]
                                  for o in (True, False)]).astype(np.float32)
        out["evoked_all"] = np.stack([X[ref].mean(0), X[~ref].mean(0)]).astype(np.float32)
        runs = np.unique(run)
        A = np.stack([[X[(run == r) & (shape == s) & ref].mean(0) for s in range(11)] for r in runs])
        out["runmean"] = A.astype(np.float32)                        # run x shape x sensor x time
        B = A[:, :, mag].astype(np.float64) * 1e13
        out["rdm"] = np.stack([crossnobis_runs(B[..., t]) for t in range(B.shape[-1])])
        # O4 (b): noise covariance of single trials around the mean of their run and shape, every time point
        R = X[np.ix_(ref, mag)] * np.float32(1e13)
        for i, (r, s) in enumerate(zip(run[ref], shape[ref])):
            R[i] -= B[np.flatnonzero(runs == r)[0], s]
        R = np.ascontiguousarray(R.transpose(2, 0, 1))
        rd = []
        C = pair_matrix(11)
        for t in range(B.shape[-1]):
            iS, lam = shrink_precision(R[t], R.shape[1] - len(runs) * 11)
            d = np.einsum("pc,rck->rpk", C, B[..., t])
            s = d.sum(0)
            q = np.einsum("pk,kl,pl->p", s, iS, s) - np.einsum("rpk,kl,rpl->p", d, iS, d)
            rd.append(q / (len(runs) * (len(runs) - 1)) / len(mag))
        out["rdm_white"], out["lam"] = np.array(rd), lam
        if log:
            tick.append(("rdm", round(time.time() - t0, 1)))
        if do_decode:
            late = pos >= 6
            del R, A, B
            Y = X[np.ix_(late, mag)] * 1e13
            del X
            y = np.where(ref[late], 1.0, -1.0)
            out["auc"] = {}
            out["auc"]["none"] = decode(Y, y, shape[late], run[late])
            Y = uniform_filter1d(Y, 25, axis=2)                      # O7 (a), the code's disabled line
            out["auc"]["before"] = decode(Y, y, shape[late], run[late])
    out["seconds"] = time.time() - t0
    if log:
        out["tick"] = tick
    return out, info


def _one(args):
    """One participant in its own process."""
    with contextlib.redirect_stdout(io.StringIO()):
        return process(args, list_files(DATASET, TAG), True, True)


def _init(sem):
    global LOAD
    LOAD = sem
    warnings.filterwarnings("ignore")


def run_all(subs, n_proc=4):
    """process() for every participant; a list of (out, info) in the order of subs."""
    import multiprocessing as mp
    ctx = mp.get_context("spawn")
    with ctx.Pool(n_proc, _init, (ctx.Semaphore(2),), maxtasksperchild=1) as pool:
        return list(pool.imap(_one, subs))
