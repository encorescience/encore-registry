"""Loading and preprocessing of one recording, source estimation and dynamic connectivity.

Where each parameter comes from is said beside it: [Methods, <section>] is the paper, [O1] to [O9] are the open details
listed at the head of claims/aubonnet-2026.yaml, [default] is the default of the software the paper names (EEGLAB's
clean_rawdata, ICLabel, Brainstorm), and [standard] a standard choice for a detail that should not change a result.
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
# One set of processor instructions on every machine. The ICA amplifies differences in rounding, and without this the network had 75 edges on
# one machine and 92 on another. OpenBLAS's AVX2 kernels with a fixed cache size, numba's code for the same processor, no AVX-512 in numpy.
os.environ.update(OPENBLAS_CORETYPE="Haswell", OPENBLAS_L2_SIZE="2048", NUMBA_CPU_NAME="haswell", NUMBA_CPU_FEATURES="",
                  NPY_DISABLE_CPU_FEATURES="AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR")
import contextlib, io, json, time, urllib.request, warnings, zlib
import numpy as np
import numba
import scipy.signal as ss

FS = 250                       # Hz, [standard] every recording is resampled to this before ICA; the band studied is 7-13 Hz
BAND = (7.0, 13.0)             # Hz [Methods, Connectivity Computation]
WIN, STEP = 0.6, 0.3           # s, 600 ms windows with 50% overlap [Methods, Connectivity Computation]
NWIN = 979                     # windows per person [Methods, Connectivity Computation]; the first 979 are kept [O2]
NROI = 68
TRIL = np.tril_indices(NROI, -1)   # 2278 values per window [Methods, Brain Network States Clustering]
NAMES = {"FP1": "Fp1", "FP2": "Fp2", "FPz": "Fpz", "OZ": "Oz"}


# ---------------------------------------------------------------- archive
def snapshot(ds, tag="1.0.1"):
    """{filename: file record} of an OpenNeuro snapshot."""
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }' % (ds, tag)
    r = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                               {"Content-Type": "application/json"})
    return {f["filename"]: f for f in json.load(urllib.request.urlopen(r, timeout=120))["data"]["snapshot"]["files"]}


def fetch(url, tries=4):
    for i in range(tries):
        try:
            return urllib.request.urlopen(url, timeout=180).read()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(3 * (i + 1))


def load_eeg(url, names, sfreq):
    """The 60 EEG channels (microvolts) of a BrainVision file (64 channels, float32, one channel after another), at 250 Hz.
    M2, VEOG, ECG and Misc are left out: they are not in the supplement's lists of the 60 channels."""
    x = np.frombuffer(fetch(url), "<f4").reshape(64, -1)[:60]
    z = (x == 0).all(0); t = np.flatnonzero(z) / sfreq            # times at which every channel is exactly 0
    zero = dict(seconds=float(z.sum() / sfreq), windows=np.array([((t >= k * STEP) & (t < k * STEP + WIN)).mean() > 0 if len(t) else False for k in range(NWIN)]))
    sd = x.std(1)
    x = x - x.mean(1, keepdims=True)
    down = int(round(sfreq / FS))
    x = ss.resample_poly(x, 1, down, axis=1).astype(float)      # anti-aliased decimation
    return x, [NAMES.get(n, n) for n in names[:60]], zero, sd


# ---------------------------------------------------------------- preprocessing
def _interp_matrix(pos_from, pos_to):
    from mne.channels.interpolation import _make_interpolation_matrix
    return _make_interpolation_matrix(pos_from, pos_to)          # spherical splines


def bad_channels(x, pos, rng, corr=0.6, line=5.0, flat=5.0):
    """Flat for more than 5 s, line noise above 5 SD, or correlation below 0.6 with the value predicted from other channels
    [Methods, Preprocessing]. The last follows clean_rawdata's clean_channels [default]: RANSAC prediction from 50 random
    quarters of the channels, 5 s windows, bad in more than 40% of them."""
    n, T = x.shape
    bad = np.zeros(n, bool)
    for c in range(n):                                            # flat line
        run = np.diff(np.flatnonzero(np.r_[True, np.abs(np.diff(x[c])) > 1e-8, True]))
        bad[c] = run.max() > flat * FS
    if bad.all():                                                 # clean_flatlines removes none when all are flat [default]
        bad[:] = False
    flatline = bad.copy()
    b, a = ss.butter(4, 45 / (FS / 2))                           # line noise: what is above 45 Hz over what is below
    lo = ss.filtfilt(b, a, x, axis=1)
    hi = x - lo
    mad = lambda v: np.median(np.abs(v - np.median(v, -1, keepdims=True)), -1)
    ok = ~bad
    r = np.zeros(n); r[ok] = mad(hi[ok]) / mad(lo[ok])
    z = (r - np.median(r[ok])) / (1.4826 * mad(r[ok]) + 1e-12)
    noisy = ok & (z > line)
    ok &= ~noisy
    idx = np.flatnonzero(ok); W = 5 * FS; nw = T // W
    sub = max(3, int(round(0.25 * len(idx))))
    P = np.zeros((50, len(idx), len(idx)))
    for k in range(50):
        s = rng.choice(len(idx), sub, replace=False)
        P[k][:, s] = _interp_matrix(pos[idx[s]], pos[idx])
    c = np.zeros((nw, len(idx)))
    for w in range(nw):
        d = lo[idx, w * W:(w + 1) * W]
        y = np.sort(P @ d, axis=0)[25]
        c[w] = (d * y).sum(1) / np.sqrt((d ** 2).sum(1) * (y ** 2).sum(1) + 1e-12)
    low = np.zeros(n, bool); low[idx] = (c < corr).mean(0) > 0.4
    return flatline, noisy, low


@numba.njit(cache=False)
def _fit_grid(newX, grid, zb, zd, resc, shapes):
    best = np.inf; lo = 0.0; hi = 0.0; kb = 0
    nc = newX.shape[1]
    for m in grid:
        nb = int(np.round(3 * np.log2(1 + m / 2)))
        LQ = np.zeros((nc, nb))
        for c in range(nc):
            sc = nb / newX[m - 1, c]; H = np.zeros(nb)
            for i in range(m):
                h = newX[i, c] * sc
                if h < nb: H[int(h)] += 1
                elif h == nb: H[nb - 1] += 1
            LQ[c] = np.log(H + 0.01)
        for k in range(len(shapes)):
            p = np.empty(nb)
            for j in range(nb):
                p[j] = np.exp(-np.abs(zb[k] + (j + 0.5) / nb * zd[k]) ** shapes[k]) * resc[k]
            p /= p.sum(); lp = np.log(p)
            for c in range(nc):
                kl = (p * (lp - LQ[c])).sum() + np.log(m)
                if kl < best:
                    best = kl; kb = k; lo = c; hi = newX[m - 1, c]
    return kb, int(lo), hi


def _fit_eeg_distribution(X, min_clean_fraction=0.25, max_dropout_fraction=0.1, fit_quantiles=(0.022, 0.6),
                          step_sizes=(0.01, 0.01), shape_range=np.arange(1.7, 3.5, 0.15)):
    """asrpy.asr_utils.fit_eeg_distribution with its grid search compiled (speed only; same result)."""
    from scipy.special import gamma, gammaincinv
    X = np.sort(X); n = len(X); q = np.array(fit_quantiles); b = np.asarray(shape_range)
    z = np.array([np.sign(q - .5) * gammaincinv(1 / k, np.sign(q - .5) * (2 * q - 1)) ** (1 / k) for k in b])
    width = float(q[1] - q[0])
    cols = np.round(n * np.arange(q.min(), q.min() + max_dropout_fraction + step_sizes[0] * 1e-9, step_sizes[0])).astype(int)
    newX = X[np.arange(int(np.round(n * width)))[:, None] + cols]; X1 = newX[0].copy(); newX = newX - X1
    grid = np.round(n * np.arange(width, min_clean_fraction * width, -step_sizes[1])).astype(int)
    k, c, h = _fit_grid(newX, grid, z[:, 0], z[:, 1] - z[:, 0], b / (2 * gamma(1 / b)), b)
    alpha = h / (z[k, 1] - z[k, 0]); mu = X1[c] - z[k, 0] * alpha
    return mu, np.sqrt(alpha ** 2 * gamma(3 / b[k]) / gamma(1 / b[k])), alpha, b[k]


_TOPO = {}
def _gdatav4(x, y, v, xq, yq):
    """mne_icalabel's _gdatav4 (biharmonic spline scalp maps) with the linear map from electrodes to pixels kept (speed only)."""
    key = (x.tobytes(), y.tobytes(), xq.tobytes(), yq.tobytes())
    if key not in _TOPO:
        def green(d):
            with np.errstate(all="ignore"):
                g = d ** 2 * (np.log(d) - 1)
            g[np.isclose(d, 0)] = 0
            return g
        e = np.ravel(x) + 1j * np.ravel(y)
        _TOPO.clear() if len(_TOPO) > 20 else None
        _TOPO[key] = np.linalg.solve(green(np.abs(e[:, None] - e[None])).T,
                                     green(np.abs((xq + 1j * yq).ravel()[:, None] - e[None])).T).T
    return xq, yq, (_TOPO[key] @ np.ravel(v)).reshape(xq.shape)


@numba.njit(cache=False)
def _ma_loop(Y, N):
    X = np.empty((Y.shape[0], Y.shape[1] - N)); a, b = -1.0 / N, 1.0 / N
    for c in range(Y.shape[0]):
        s = 0.0
        for i in range(X.shape[1]):
            s += Y[c, i] * a; s += Y[c, i + N] * b; X[c, i] = s
    return X


def _ma_filter(N, X, Zi):
    """asrpy.asr_utils.ma_filter compiled, with the same additions in the same order (speed only; same result)."""
    Y = np.concatenate([np.zeros([len(X), N]) if Zi is None else Zi, X], axis=1)
    X = _ma_loop(Y, N)
    return X, np.concatenate([-(X[:, -1] * N - Y[:, -N])[:, np.newaxis], Y[:, -N + 1:]], axis=-1)


def use_fast_versions():
    import asrpy.asr
    import mne_icalabel.iclabel.features as F
    asrpy.asr.fit_eeg_distribution = _fit_eeg_distribution
    asrpy.asr.ma_filter = _ma_filter
    import onnxruntime as ort
    if not hasattr(ort, "_one_thread"):                           # one thread per process: four processes share the processor
        ort._one_thread = ort.InferenceSession
        def session(*args, **kw):
            o = ort.SessionOptions(); o.intra_op_num_threads = o.inter_op_num_threads = 1
            return ort._one_thread(*args, sess_options=o, **kw)
        ort.InferenceSession = session
    F._gdatav4 = _gdatav4


def asr(x):
    """Artifact subspace reconstruction, burst criterion 20 [O2, default]. Also returns the share of samples it was calibrated on."""
    from asrpy.asr import asr_calibrate, asr_process, clean_windows
    from asrpy.asr_utils import yulewalk
    f = np.array([0, 2, 3, 13, 16, 40, min(80.0, FS / 2 - 1), FS / 2]) * 2 / FS
    B, A = yulewalk(8, f, np.array([3, .75, .33, .33, 1, 1, 3, 3]))
    with contextlib.redirect_stdout(io.StringIO()):               # asrpy prints "Try calibrating ASR with cleaner data" when it removes nothing; the notebook counts these cases
        clean, kept = clean_windows(x, sfreq=FS, win_len=0.5, win_overlap=0.66, max_bad_chans=0.1)
    clean = clean[:, :clean.shape[1] // 100 * 100]                # asrpy fails when its 100-sample blocks do not fit
    M, T = asr_calibrate(clean, sfreq=FS, cutoff=20, ab=(A, B))
    la = int(FS * 0.25)
    y = asr_process(np.concatenate([x, np.zeros((len(x), la))], 1), FS, M, T, 0.5, 0.25, 32, 0.66, (A, B), None, None, None,
                    None, False, "euclid", 15)
    return y[:, la:], float(np.mean(kept))


def clean_window_mask(x):
    """clean_rawdata's final step [O2, reading (b), default]: drop 1 s windows where more than 25% of channels exceed 7 SD."""
    from asrpy.asr import clean_windows
    with contextlib.redirect_stdout(io.StringIO()):
        _, m = clean_windows(x, sfreq=FS, win_len=1.0, win_overlap=0.66, max_bad_chans=0.25, zthresholds=(-np.inf, 7))
    return np.asarray(m).ravel().astype(bool)


def picard32(z, max_iter=300, tol=1e-4, m=7, block=2048, W=None):
    """Unmixing matrix of whitened signals z by PICARD in its standard mode (not orthogonal, not extended, tanh score), the
    PICARD plug-in's mode. Same iteration as picard._core_picard.core_picard, whose Hessian and L-BFGS steps it calls, but
    single precision and in blocks of samples that fit the processor's cache. It starts from the whitened axes, or from W: no random draw."""
    import picard._core_picard as cp
    X = np.asfortranarray(z.astype(np.float32)); N, T = X.shape

    def evaluate(W, derivatives=True):
        W32 = W.astype(np.float32); G = np.zeros((N, N)); H = np.zeros((N, N)); loss = 0.0
        for i in range(0, T, block):
            Y = W32 @ X[:, i:i + block]
            a = np.abs(Y); e = np.exp(-2 * a)
            loss += float((a + np.log(1 + e)).sum(dtype=float))    # log cosh, up to a constant
            if not derivatives:
                continue
            s = np.copysign((1 - e) / (1 + e), Y)                  # tanh
            G += s @ Y.T; H += (1 - s * s) @ (Y * Y).T
        return loss / T - np.linalg.slogdet(W)[1], G / T - np.eye(N), H / T

    W = np.eye(N) if W is None else W; off = np.ones(N); S, Yl, Rl = [], [], []
    loss, G, H = evaluate(W); n = 0
    for n in range(max_iter):
        if np.abs(G).max() < tol:
            break
        h = cp._regularize_hessian(H, off, 0.01)
        for d in (cp._l_bfgs_direction(G, h, off, S, Yl, Rl, False), -G):
            alpha, found = 1.0, False
            for trial in range(10):                                # a shortened step is tried on the loss alone, to save time
                W2 = W + alpha * d @ W
                l2, G2, H2 = evaluate(W2, trial == 0)
                if np.isfinite(l2) and l2 < loss:
                    found = True
                    if trial:
                        l2, G2, H2 = evaluate(W2)
                    break
                alpha /= 2
            if found:
                break
            S, Yl, Rl = [], [], []
        if not found:
            break
        d = alpha * d; y = G2 - G; sy = float((d * y).sum())
        if sy > 0:
            S, Yl, Rl = (S + [d])[-m:], (Yl + [y])[-m:], (Rl + [1 / sy])[-m:]
        W, loss, G, H = W2, l2, G2, H2
    return W, dict(n_iterations=n, gradient=float(np.abs(G).max()))


def ica_reject(x, info, rules, start=None):
    """PICARD ICA, ICLabel, and removal of non-brain components [Methods, Preprocessing]; {rule: (cleaned data, kept, n)}, the unmixing
    matrix in channels, and (iterations, final gradient). start: an unmixing matrix in channels to begin from, when the rank is the same.
    rule 'argmax' [O1 a]: the most probable class is not Brain. rule 'flag' [O1 b]: muscle or eye at 0.9 or more."""
    from mne_icalabel.iclabel import iclabel_label_components
    import mne
    c = x - x.mean(1, keepdims=True)
    ev, V = np.linalg.eigh(c @ c.T / c.shape[1])
    keep = ev > ev.max() * 1e-7                                   # the data lose rank at each rejection
    ev, V = ev[keep], V[:, keep]
    K = (V / np.sqrt(ev)).T; Kinv = V * np.sqrt(ev)
    W, fit = picard32(K @ c, W=start @ Kinv if start is not None and len(start) == len(ev) else None)      # no random draw
    raw = mne.io.RawArray(c * 1e-6, info, verbose=False)
    n = len(ev)
    ica = mne.preprocessing.ICA(n, method="picard", fit_params=dict(ortho=False))
    # hand the decomposition to MNE's container so that ICLabel's features come from it
    ica.info = info; ica.ch_names = info["ch_names"]; ica.pre_whitener_ = np.ones((len(c), 1)) * 1e-6
    ica.n_components_ = n; ica.pca_mean_ = None
    ica.pca_components_ = V.T; ica.pca_explained_variance_ = ev; ica.n_samples_ = c.shape[1]
    ica.unmixing_matrix_ = W / np.sqrt(ev); ica.mixing_matrix_ = np.linalg.inv(ica.unmixing_matrix_)
    ica.current_fit = "raw"; ica._ica_names = [f"ICA{i:03d}" for i in range(n)]; ica.exclude = []
    ica.reject_ = None; ica.labels_ = {}; ica.n_iter_ = 1
    p = iclabel_label_components(raw, ica, inplace=False, backend="onnx")
    U = W @ K; Ainv = Kinv @ np.linalg.inv(W)
    out = {}
    for rule in rules:
        good = p.argmax(1) == 0 if rule == "argmax" else ~((p[:, 1] >= 0.9) | (p[:, 2] >= 0.9))
        if good.sum() < 2:
            good[np.argsort(-p[:, 0])[:2]] = True
        out[rule] = (Ainv[:, good] @ (U[good] @ c), int(good.sum()), n)
    return out, U, (fit["n_iterations"], fit["gradient"])


def preprocess(x, names, montage_pos, seed, rules=("argmax", "flag")):
    """{rule: 60-channel cleaned data}, {rule: the same with bad windows deleted before the ICA} and a log. Order as in the Methods:
    high-pass, channels, line noise, ASR (and deletion, [O2 b]), ICA, ICLabel, interpolation, average reference, second ICA and ICLabel."""
    import mne
    mne.set_log_level("ERROR"); warnings.filterwarnings("ignore")
    use_fast_versions()
    rng = np.random.default_rng(seed)
    log = {"ica": {}}
    pos = np.array([montage_pos[n] for n in names]); upos = pos / np.linalg.norm(pos, axis=1, keepdims=True)
    taps = ss.firwin(825, 1.0, pass_zero=False, fs=FS)     # 1 Hz high-pass, zero phase
    x = ss.fftconvolve(np.pad(x, ((0, 0), (412, 412)), mode="reflect"), taps[None], mode="valid", axes=1)
    flat, noisy, low = bad_channels(x, upos, rng)
    for f0 in (60, 120):                                          # line noise and its harmonic below 125 Hz
        b, a = ss.iirnotch(f0, 30, FS); x = ss.filtfilt(b, a, x, axis=1)
    bad = flat | noisy | low
    log.update(flat=[names[i] for i in np.flatnonzero(flat)], noisy=[names[i] for i in np.flatnonzero(noisy)],
               lowcorr=[names[i] for i in np.flatnonzero(low)])
    g = np.flatnonzero(~bad)
    y, log["asr_calibration"] = asr(x[g])
    log["asr_changed"] = float((np.abs(y - x[g]).max(0) > 1e-3).mean())
    mask = clean_window_mask(y); log["windows_kept"] = float(mask.mean())
    mk = lambda nm: _info(nm, montage_pos)

    def clean(y, tag, start=None):
        first, U, log["ica"][tag + "first"] = ica_reject(y, mk([names[i] for i in g]), rules, start)
        out = {}
        for rule in rules:
            z, k1, n1 = first[rule]
            full = np.zeros((60, z.shape[1])); full[g] = z
            if bad.any():
                full[bad] = _interp_matrix(upos[g], upos[bad]) @ z
            full -= full.mean(0)
            o, _, log["ica"][tag + rule] = ica_reject(full, mk(names), (rule,)); z2, k2, n2 = o[rule]
            out[rule] = z2 - z2.mean(0)
            log[tag + rule] = (k1, n1, k2, n2)
        return out, U
    kept, U = clean(y, "")
    # Windows are deleted before the ICA, as clean_rawdata does. To save time this starts from the ICA of the whole recording, and
    # where less than 10% is deleted the windows are cut from the cleaned recording in place of a new ICA [deviation].
    log["new_ica"] = bool(mask.mean() < 0.9)
    deleted = clean(y[:, mask], "deleted ", U)[0] if log["new_ica"] else {r: z[:, mask] for r, z in kept.items()}
    return kept, deleted, log


def _info(names, montage_pos):
    import mne
    info = mne.create_info(list(names), FS, "eeg")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        info.set_montage(mne.channels.make_dig_montage({n: montage_pos[n] for n in names}, coord_frame="head"))
    return info


# ---------------------------------------------------------------- connectivity
@numba.njit(fastmath=True, cache=False)
def _wpli(re, im, half, nwin, ii, jj):
    """wPLI of every pair in windows of two half-blocks: |sum Im(S)| / sum |Im(S)| over the window's samples."""
    P = len(ii); out = np.zeros((nwin, P), np.float32)
    nb = nwin + 1
    num = np.zeros(nb); den = np.zeros(nb)
    for p in range(P):
        a, b = ii[p], jj[p]
        for k in range(nb):
            s = 0.0; d = 0.0
            for t in range(k * half, (k + 1) * half):
                v = im[a, t] * re[b, t] - re[a, t] * im[b, t]
                s += v; d += abs(v)
            num[k] = s; den[k] = d
        for w in range(nwin):
            dd = den[w] + den[w + 1]
            out[w, p] = abs(num[w] + num[w + 1]) / dd if dd > 0 else 0.0
    return out


def wpli_hilbert(roi):
    """[O4 a] band-pass 7-13 Hz (zero-phase FIR, [standard]) and Hilbert transform of the whole recording, then windows."""
    taps = ss.firwin(413, BAND, pass_zero=False, fs=FS)
    f = ss.fftconvolve(np.pad(roi, ((0, 0), (206, 206)), mode="reflect"), taps[None], mode="valid", axes=1)
    h = ss.hilbert(f, axis=1)
    half = int(STEP * FS); nwin = min(NWIN, roi.shape[1] // half - 1)
    return _wpli(h.real.copy(), h.imag.copy(), half, nwin, *TRIL)


def wpli_fourier(roi):
    """[O4 b] cross-spectrum within each window: Hann-tapered Fourier coefficients of the 600 ms window at the bins inside
    7-13 Hz (8.3, 10, 11.7 Hz), wPLI over those bins."""
    half = int(STEP * FS); L = 2 * half; nwin = min(NWIN, roi.shape[1] // half - 1)
    fr = np.fft.rfftfreq(L, 1 / FS); k = np.flatnonzero((fr >= BAND[0]) & (fr <= BAND[1]))
    E = np.hanning(L)[None] * np.exp(-2j * np.pi * fr[k][:, None] * np.arange(L)[None] / FS)
    w = np.lib.stride_tricks.sliding_window_view(roi, L, axis=1)[:, ::half][:, :nwin]
    F = w @ E.T                                                   # roi x window x bin
    S = (F[TRIL[0]] * F[TRIL[1]].conj()).imag                     # pair x window x bin
    return (np.abs(S.sum(-1)) / np.maximum(np.abs(S).sum(-1), 1e-30)).T.astype(np.float32)


# ---------------------------------------------------------------- graph metrics
@numba.njit(fastmath=True, cache=False)
def graph_metrics(V, ii, jj, n):
    """Mean node strength, mean weighted clustering coefficient (geometric mean of triangles) and characteristic path length
    of each matrix given as its lower triangle [Supplement, Appendix 2], as the Brain Connectivity Toolbox's strengths_und,
    clustering_coef_wu and charpath do; lengths are the inverse weights [O5]; no threshold [O5]."""
    out = np.zeros((V.shape[0], 3))
    for m in range(V.shape[0]):
        W = np.zeros((n, n)); D = np.full((n, n), np.inf)
        for p in range(len(ii)):
            w = V[m, p]; a, b = ii[p], jj[p]
            W[a, b] = W[b, a] = w
            if w > 0:
                D[a, b] = D[b, a] = 1.0 / w
        out[m, 0] = W.sum() / n
        C = np.cbrt(W); C2 = C @ C; c = 0.0
        for i in range(n):
            k = 0
            for j in range(n):
                if W[i, j] > 0: k += 1
            if k > 1:
                t = 0.0
                for j in range(n): t += C2[i, j] * C[j, i]
                c += t / (k * (k - 1))
        out[m, 1] = c / n
        for i in range(n): D[i, i] = 0.0
        for k in range(n):
            for i in range(n):
                dik = D[i, k]
                for j in range(n):
                    v = dik + D[k, j]
                    if v < D[i, j]: D[i, j] = v
        out[m, 2] = D.sum() / (n * (n - 1))
    return out


# ---------------------------------------------------------------- one recording, every reading
READINGS = {                       # one open detail changed at a time from the main reading, then two together
    "main": "non-brain = most probable class, windows kept, sign-aligned mean, band-pass and Hilbert",
    "iclabel_flags": "O1 (b): components removed only when muscle or eye has probability of 0.9 or more",
    "windows_deleted": "O2 (b): bad windows deleted by clean_rawdata's default rule, before the ICA",
    "plain_mean": "O3 (b): plain mean of the sources of a region",
    "window_spectrum": "O4 (b): cross-spectrum within each window",
    "flags_and_deletion": "O1 (b) with O2 (b): EEGLAB's defaults for both choices",
}
# every combination of O1 to O3, for the static matrices: (rule, windows, mean, phase)
COMBOS = [(r, w, m, "hilbert") for r in ("argmax", "flag") for w in ("kept", "deleted") for m in ("flip", "mean")]
AS_COMBO = {"main": COMBOS[0], "plain_mean": COMBOS[1], "windows_deleted": COMBOS[2], "iclabel_flags": COMBOS[4], "flags_and_deletion": COMBOS[6],
            "window_spectrum": ("argmax", "kept", "flip", "window")}


def process(job):
    """Everything the notebook needs from one recording. job: dict(id, url, names, sfreq, W, pos, seed)."""
    t0 = time.time()
    try:
        x, names, zero, sd = load_eeg(job["url"], job["names"], job["sfreq"])
        t1 = time.time()
        fr, raw_psd = ss.welch(x - x.mean(0), FS, nperseg=2 * FS)
        res = dict(id=job["id"], zero_s=zero["seconds"], zero_windows=zero["windows"], tp9_sd=float(sd[names.index("TP9")]) if "TP9" in names else np.nan, seconds=x.shape[1] / FS, sd_uV=float(np.median(x.std(1))), load_s=t1 - t0,
                   raw_psd=raw_psd.astype(np.float32), cz=x[names.index("Cz")].astype(np.float32))
        kept, deleted, log = preprocess(x, names, job["pos"], job["seed"])
        res["log"] = log; res["clean_psd"] = ss.welch(kept["argmax"], FS, nperseg=2 * FS)[1].astype(np.float32)
        t2 = time.time(); W = job["W"]; name = {c: k for k, c in AS_COMBO.items()}
        res["V"], res["G"], res["alpha"], res["static"], res["Gstatic"] = {}, {}, {}, {}, {}
        for c in COMBOS + [AS_COMBO["window_spectrum"]]:
            rule, win, mean, phase = c; k = name.get(c, c)
            roi = W[mean] @ (kept if win == "kept" else deleted)[rule]
            V = (wpli_fourier if phase == "window" else wpli_hilbert)(roi)
            res["static"][k] = V.mean(0, dtype=float)
            res["Gstatic"][k] = graph_metrics(res["static"][k][None], *TRIL, NROI)[0]
            if k not in READINGS:
                continue
            res["G"][k] = graph_metrics(V.astype(float), *TRIL, NROI).astype(np.float32)
            res["V"][k] = V.astype(np.float16)
            f, p = ss.welch(roi, FS, nperseg=2 * FS)              # absolute PSD, 2 s segments with 50% overlap (claims file)
            res["alpha"][k] = p[:, (f >= BAND[0]) & (f <= BAND[1])].mean(1)
        res["times"] = (round(t1 - t0, 1), round(t2 - t1, 1), round(time.time() - t2, 1))
        return res
    except Exception as e:
        import traceback
        return dict(id=job["id"], error=f"{e!r}\n{traceback.format_exc()}")


def run_all(jobs, workers=4):
    """process() over all recordings in `workers` processes (about 1.5 GB each), in the order given."""
    import multiprocessing as mp
    with mp.get_context("spawn").Pool(workers, maxtasksperchild=40) as pool:
        for r in pool.imap(process, jobs, chunksize=1):
            yield r
