"""Loading and measures for Yang et al. (2025) on OPENNEURO:ds005385, snapshot 1.0.3.

Where each parameter comes from is said beside it. "M1" to "M8" are the shared methods of
claims/yang-2025-differential.yaml, which cite the paper's Methods 2.2 to 2.6. "ASSUMED" marks a
choice the paper leaves open; "standard" marks a choice that cannot change a result.

Nothing is written to disk. Each EDF file is read into memory from its versioned address, reduced
to per-channel spectral measures, wPLI matrices and network efficiencies, and dropped.
"""
import os

# One linear-algebra thread per process; the recordings are processed in parallel.
for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
# The same arithmetic on every machine. OpenBLAS, numba and numpy choose code by the type of processor, and the choices
# round differently in the last digits. The ICA is iterative and amplifies that: some recordings then lose another
# number of components (see `cleaning_check`). These settings, read when the libraries load, fix the choice to AVX2 code.
# The second keeps OpenBLAS 0.3.34 from crashing on some processors under the first (docs/protocol.md, Author, step 3).
# ICLabel's network runs in onnxruntime, which has no such setting; it only labels components and is not iterative.
os.environ.update(OPENBLAS_CORETYPE="Haswell", OPENBLAS_L2_SIZE="2048", NUMBA_CPU_NAME="haswell",
                  NUMBA_CPU_FEATURES="+avx2,+fma", NPY_DISABLE_CPU_FEATURES="X86_V4,AVX512_ICL,AVX512_SPR")

import io
import json
import time
import urllib.request
import warnings
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from functools import lru_cache

import numba
import numpy as np
import pandas as pd
from scipy import optimize, signal, special, stats
from scipy.fft import next_fast_len

DATASET, TAG = "ds005385", "1.0.3"

# ---------------------------------------------------------------- files


def _get(url, data=None, tries=5):
    for k in range(tries):
        try:
            request = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"} if data else {})
            with urllib.request.urlopen(request, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def list_files(tag=TAG):
    """{filename: {size, id, url}} of a snapshot, the pinned one by default, from OpenNeuro's GraphQL API."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, tag))
    d = json.loads(_get("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode()))
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0]}
            for f in d["data"]["snapshot"]["files"]}


def name_of(sub, acq, kind, ses=1, task="EyesClosed"):
    return f"{sub}/ses-{ses}/eeg/{sub}_ses-{ses}_task-{task}_acq-{acq}_{kind}"


def read_text(files, names, threads=48):
    with ThreadPoolExecutor(threads) as ex:
        return dict(zip(names, (b.decode() for b in ex.map(lambda n: _get(files[n]["url"]), names))))


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(_get(files[name]["url"])), sep="\t")


def read_edf(url, cut_padding=True):
    """All EEG channels of an EDF file as int16 (channels, samples), with the header fields used."""
    b = _get(url)
    n_signals, n_records, header_bytes = int(b[252:256]), int(b[236:244]), int(b[184:192])
    h, o, field = b[256:256 + 256 * n_signals], 0, {}
    for key, w in (("label", 16), ("transducer", 80), ("unit", 8), ("pmin", 8), ("pmax", 8),
                   ("dmin", 8), ("dmax", 8), ("prefilter", 80), ("n", 8), ("reserved", 32)):
        field[key] = [h[o + i * w:o + (i + 1) * w].decode("latin1").strip() for i in range(n_signals)]
        o += w * n_signals
    eeg = [i for i, lab in enumerate(field["label"]) if lab != "Status"]
    n = int(field["n"][0])
    assert eeg == list(range(len(eeg))) and all(int(field["n"][i]) == n for i in eeg)
    x = np.frombuffer(b[header_bytes:], "<i2").reshape(n_records, -1)[:, :len(eeg) * n]
    x = x.reshape(n_records, len(eeg), n).transpose(1, 0, 2).reshape(len(eeg), -1)
    lsb = (float(field["pmax"][0]) - float(field["pmin"][0])) / (float(field["dmax"][0]) - float(field["dmin"][0]))
    # The last one-second record is filled up with the digital minimum on every channel; cut that padding.
    full = (x == x[0]).all(0) & (x[0] == int(float(field["dmin"][0])))
    end = x.shape[1]
    while end > 0 and full[end - 1]:
        end -= 1
    padded = x.shape[1] - end
    x = x[:, :end] if cut_padding else x
    labels = [field["label"][i] for i in eeg]
    if labels != ELECTRODES:
        x = x[[labels.index(c) for c in ELECTRODES]]
    return {"x": x, "padded": padded, "labels": list(ELECTRODES), "stored_labels": labels, "units": sorted({field["unit"][i] for i in eeg}),
            "uv_per_bit": lsb, "pmax": float(field["pmax"][0]),
            "one_scale": len({(field["pmin"][i], field["pmax"][i]) for i in eeg}) == 1,
            "fs": n / float(b[244:252]), "seconds": n_records * float(b[244:252])}


def lattice(edf, step_uv=0.5):
    """Mean resultant length of the samples on a grid of `step_uv` under the header's scale: 1 when the
    header's scale puts every sample on the amplifier's 0.5 uV grid, near 0 when the scale is wrong."""
    x = edf["x"][::8, 1000:9000].astype(float)
    return float(np.median(np.abs(np.exp(2j * np.pi * x * edf["uv_per_bit"] / step_uv).mean(1))))


# ---------------------------------------------------------------- regions (M4)
REGIONS = {
    "frontal": "Fp1 Fpz Fp2 AF7 AF3 AFz AF4 AF8 F7 F5 F3 F1 Fz F2 F4 F6 F8".split(),
    "middle": ("FT7 FC5 FC3 FC1 FCz FC2 FC4 FC6 FT8 T7 C5 C3 C1 Cz C2 C4 C6 T8 TP7 CP5 CP3 CP1 CPz CP2 CP4 "
               "CP6 TP8").split(),
    "occipital": "P9 P7 P5 P3 P1 Pz P2 P4 P6 P8 P10 PO7 PO3 POz PO4 PO8 O1 Oz O2 Iz".split(),
}
# Electrodes of the files that Figure 1a does not show, placed by their row, for a variant.
EXTRA = {"frontal": [], "middle": "FT9 FT10 TP9 TP10".split(), "occipital": "PO9 PO10".split()}
BANDS = {"low": (8, 10), "high": (10, 13)}  # Introduction; M3, M7

# The 64 recorded electrodes in the order of the files. One participant's files list Fp2 before Fp1.
ELECTRODES = ("Fp1 Fp2 F7 F3 Fz F4 F8 FC5 FC1 FC2 FC6 T7 C3 Cz C4 T8 TP9 CP5 CP1 CP2 CP6 TP10 P7 P3 Pz P4 P8 PO9 "
              "O1 Oz O2 PO10 AF7 AF3 AF4 AF8 F5 F1 F2 F6 FT9 FT7 FC3 FC4 FT8 FT10 C5 C1 C2 C6 TP7 CP3 CPz CP4 TP8 "
              "P5 P1 P2 P6 PO7 PO3 POz PO4 PO8").split()
CHANNELS = ELECTRODES + ["FCz"]      # the reference, restored (M2)


def region_index(extra=False):
    return {r: [CHANNELS.index(c) for c in cs + (EXTRA[r] if extra else []) if c in CHANNELS]
            for r, cs in REGIONS.items()}


# ---------------------------------------------------------------- preprocessing (M2)
FS = 250                 # Methods 2.2 (1)
WIN = 6 * FS             # Methods 2.3, 6 s Hamming window, 50% overlap
LIMIT = 100.0            # uV, Methods 2.2 (6)
# Methods 2.2 (2): 0.5 to 45 Hz and a 50 Hz notch. The filter type is not given; zero-phase windowed-sinc
# FIR filters with EEGLAB's default widths are used (standard). Passband edges 0.5 and 45 Hz.
_BAND = signal.firwin(1651, [0.25, 45.25], pass_zero=False, fs=FS)
_WIDE = signal.firwin(825, [0.5, 100.5], pass_zero=False, fs=FS)   # 1 to 100 Hz, for ICLabel alone (below)
_NOTCH = signal.firwin(413, [49, 51], pass_zero=True, fs=FS)
# Methods 2.3/2.4: alpha sub-bands for wPLI. Zero-phase FIR, 1 Hz transitions, -6 dB at the band edges
# (standard; M7 leaves the filter open).
_ALPHA = {b: signal.firwin(825, lim, pass_zero=False, fs=FS) for b, lim in BANDS.items()}

# ASSUMED. Automatic stand-ins for the steps done by eye (Methods 2.2 (3) and (4)):
GROSS_UV = 500.0         # a 1 s window in which a tenth of the channels pass this is left out before ICA
GROSS_SHARE = 0.10
ICLABEL_P = 0.90         # components ICLabel calls eye or muscle at 0.9 or more, EEGLAB's own default, go
MIN_CLEAN_S = 60.0       # a participant needs this much clean data in both recordings


def _fir(x, taps):
    p = len(taps) // 2
    y = np.pad(x, ((0, 0), (p, p)), mode="edge")
    return signal.oaconvolve(y, taps[None].astype(x.dtype), mode="same", axes=1)[:, p:x.shape[1] + p]


def filtered(edf, cuts_ms=(), wide=False):
    """uV at 250 Hz, band-passed and notch-filtered; each stretch between recording breaks on its own.
    Returns the data and the sample numbers (at 250 Hz) where a new stretch starts; with wide=True, also the same
    data band-passed at 1 to 100 Hz."""
    x = edf["x"].astype(np.float32) * np.float32(edf["uv_per_bit"])
    edges = [0] + [int(c) for c in sorted(cuts_ms) if 1000 < c < x.shape[1] - 1000] + [x.shape[1]]
    out, starts, at = [], [], 0
    for a, b in zip(edges[:-1], edges[1:]):
        if b - a < 1000:
            continue
        piece = x[:, a:b] - x[:, a:b].mean(1, keepdims=True)
        piece = signal.resample_poly(piece, 1, 4, axis=1, padtype="line")
        starts.append(at)
        at += piece.shape[1]
        out.append([_fir(_fir(piece, band), _NOTCH) for band in ((_BAND, _WIDE) if wide else (_BAND,))])
    data = [np.concatenate(pieces, 1) for pieces in zip(*out)]
    return (data[0], starts, data[1]) if wide else (data[0], starts)


def gross_mask(x):
    """False for the samples of 1 s windows with gross artifacts on many channels (ASSUMED, above)."""
    y = np.abs(x - np.median(x, 0))
    n = x.shape[1] // FS
    bad = (y[:, :n * FS].reshape(len(x), n, FS).max(2) > GROSS_UV).mean(0) >= GROSS_SHARE
    keep = np.ones(x.shape[1], bool)
    keep[:n * FS] = np.repeat(~bad, FS)
    return keep


# ---------------------------------------------------------------- Picard's iterations, compiled


@numba.njit(fastmath={"contract", "nnan", "ninf", "nsz"}, cache=False)
def _tanh_terms(y, psi, slope, square, like, power):
    """For one row of sources: tanh(y), its derivative, y squared and log(2 cosh y). tanh and log come from
    exp(-2|y|), by series the compiler can vectorise (to 1e-15)."""
    scale, n = power.view(np.float64), len(y)
    for i in range(n):
        t = -2.0 * min(abs(y[i]), 350.0)
        whole = t * 1.4426950408889634 + 6755399441055744.0      # the nearest integer, in the low bits
        k = whole - 6755399441055744.0
        r = (t - k * 0.693147180369123816490) - k * 1.90821492927058770002e-10
        psi[i] = ((((((((((((((1 / 6227020800) * r + 1 / 479001600) * r + 1 / 39916800) * r + 1 / 3628800) * r +
                  1 / 362880) * r + 1 / 40320) * r + 1 / 5040) * r + 1 / 720) * r + 1 / 120) * r + 1 / 24) * r +
                  1 / 6) * r + 1 / 2) * r + 1 / 1) * r + 1 / 1)
        scale[i] = whole
    for i in range(n):
        power[i] = (power[i] + 1023) << 52
    for i in range(n):
        e = psi[i] * scale[i]
        s = e / (2.0 + e)
        z = s * s
        q = ((((((((((((((((1 / 31) * z + 1 / 29) * z + 1 / 27) * z + 1 / 25) * z + 1 / 23) * z + 1 / 21) * z +
             1 / 19) * z + 1 / 17) * z + 1 / 15) * z + 1 / 13) * z + 1 / 11) * z + 1 / 9) * z + 1 / 7) * z + 1 /
             5) * z + 1 / 3) * z + 1 / 1)
        t = np.copysign((1.0 - e) / (1.0 + e), y[i])
        psi[i] = t
        slope[i] = 1.0 - t * t
        square[i] = y[i] * y[i]
        like[i] = abs(y[i]) + 2.0 * s * q


@numba.njit(fastmath=True, cache=False)
def _total(v):
    a = 0.0
    for i in range(len(v)):
        a += v[i]
    return a


@numba.njit(cache=False)
def _source_sums(W, blocks, like, slopes, squares, G, H):
    """Adds to the sums Picard needs at the unmixing W, over blocks of samples small enough for the cache."""
    _, n, t = blocks.shape
    psi, slope, square, row, power = np.empty((n, t)), np.empty((n, t)), np.empty((n, t)), np.empty(t), np.empty(t, np.int64)
    for b in range(len(blocks)):
        y = np.dot(W, blocks[b])
        for i in range(n):
            _tanh_terms(y[i], psi[i], slope[i], square[i], row, power)
            like[i] += _total(row)
            slopes[i] += _total(slope[i])
            squares[i] += _total(square[i])
        G += np.dot(psi, y.T)
        H += np.dot(slope, square.T)


def _core_picard(X, density=None, ortho=False, extended=True, m=7, max_iter=500, tol=1e-7, lambda_min=0.01, ls_tries=10,
                 verbose=False, covariance=None):
    """picard's core_picard for the case used here (tanh density, extended, not orthogonal), step for step, with
    the sums over samples done in `_source_sums`."""
    from picard._core_picard import _l_bfgs_direction, _regularize_hessian
    assert extended and not ortho and type(density).__name__ == "Tanh" and density.alpha == 1
    N, T = X.shape
    size = 512
    whole = T // size
    parts = [np.ascontiguousarray(X[:, :whole * size].reshape(N, whole, size).transpose(1, 0, 2)), np.ascontiguousarray(X[None, :, whole * size:])]
    covariance = X @ X.T / T if covariance is None else covariance

    def sums(W):
        out = [np.zeros(N), np.zeros(N), np.zeros(N), np.zeros((N, N)), np.zeros((N, N))]
        for p in parts:
            if p.size:
                _source_sums(W, p, *out)
        return [o / T for o in out]

    loss = lambda W, s: -np.linalg.slogdet(W)[1] + (signs * s[0]).sum() + 0.5 * s[2].sum()

    def search(W, step, current):
        alpha = 1.0
        for _ in range(ls_tries):
            new = (np.eye(N) + alpha * step) @ W
            s = sums(new)
            value = loss(new, s)
            if np.isfinite(value) and value < current:
                return new, s, value, alpha * step
            alpha /= 2
        return None
    W, C, memory, signs, old, reached = np.eye(N), covariance.copy(), [], np.ones(N), None, False
    at, current = sums(W), None
    for n in range(max_iter):
        like, slopes, squares, G, H = at
        signs = np.sign(slopes * np.diag(C) - np.diag(G))
        changed = old is not None and np.any(signs != old)
        old = signs
        G = G * signs[:, None] + C
        h_off = np.ones(N)
        h = _regularize_hessian(H * signs[:, None] + squares[None, :], h_off, lambda_min)
        G = G - np.eye(N)
        gradient_norm = np.abs(G).max()
        if gradient_norm < tol:
            reached = True
            break
        if n > 0:
            y = G - G_old
            s_y = (direction * y).sum()
            if np.isfinite(s_y) and s_y > np.finfo(float).tiny:
                memory = (memory + [(direction, y, 1 / s_y)])[-m:]
        G_old = G
        if changed:
            current, memory = None, []
        if current is None:
            current = loss(W, at)
        direction = _l_bfgs_direction(G, h, h_off, *([q[i] for q in memory] for i in range(3)), ortho)
        found = search(W, direction, current)
        if found is None:
            memory = []
            found = search(W, -G, current)
            if found is None:
                break
        W, at, current, direction = found
        C = W @ covariance @ W.T
    return W @ X, W, dict(converged=reached, gradient_norm=gradient_norm, n_iterations=n, signs=signs)


_TOPO = {}


def _fast_topoplot(plain):
    """ICLabel's map of a component is linear in the component's 64 weights, and the library solves the same
    interpolation again for each one. This solves it once per set of electrodes, for the same maps."""
    def topoplot(values, rd, th):
        key = (len(values), round(float(rd.sum()), 6), round(float(th.sum()), 3))
        if key not in _TOPO:
            _TOPO[key] = np.stack([plain(v, rd.copy(), th) for v in np.eye(len(values))], -1)
        return _TOPO[key] @ values
    topoplot.cached = True
    return topoplot


def _one_thread(network):
    """ICLabel's network with one thread per process, as four recordings are processed at a time."""
    import onnxruntime

    class Session(onnxruntime.InferenceSession):
        def __init__(self, path):
            options = onnxruntime.SessionOptions()
            options.intra_op_num_threads = options.inter_op_num_threads = 1
            super().__init__(path, options, providers=["CPUExecutionProvider"])
    network.ort = type("ort", (), {"InferenceSession": staticmethod(lru_cache(None)(Session))})   # loaded once


def _labels_as_developed(ica, wide, info):
    """ICLabel's probabilities for the components of `ica` from the data ICLabel was developed on: maps in the
    average reference (of all 65 electrodes, FCz being 0) and time courses of 1 to 100 Hz."""
    import mne
    from mne_icalabel.iclabel import features, iclabel_label_components
    plain = features._retrieve_eeglab_icawinv

    def centred(ica):
        maps, weights = plain(ica)
        return maps - maps.sum(0) / (len(maps) + 1), weights
    features._retrieve_eeglab_icawinv = centred
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return iclabel_label_components(mne.io.RawArray(wide * 1e-6, info, verbose="ERROR"), ica, inplace=False)
    finally:
        features._retrieve_eeglab_icawinv = plain


def remove_components(x, wide, labels, keep, decim=3, as_recorded=False, details=False):
    """Extended-infomax ICA (Picard's solver) and ICLabel; eye and muscle components removed. The start is
    the identity, as in EEGLAB's runica, so no random number is drawn.
    x is referenced to FCz, as recorded, and holds 0.5 to 45 Hz, as the paper filters before its ICA and takes the
    average reference after it (Methods 2.2). ICLabel was developed on average-referenced data of 1 to 100 Hz, so
    it gets the components' maps and time courses in that form, from `wide` (the recording at 1 to 100 Hz).
    as_recorded=True labels them from x itself, which ICLabel warns against; `cleaning_check` compares the two.
    Returns the cleaned data, and counts."""
    import mne
    from mne.preprocessing import ICA
    from mne_icalabel.iclabel import features, iclabel_label_components
    import picard.solver
    if not hasattr(features._topoplotFast, "cached"):
        features._topoplotFast = _fast_topoplot(features._topoplotFast)
        import mne_icalabel.iclabel.network.onnx as network
        _one_thread(network)
    picard.solver.core_picard = _core_picard
    mne.set_log_level("ERROR")
    raw = mne.io.RawArray(x[:, keep] * 1e-6, mne.create_info(labels, FS, "eeg"))
    raw.set_montage("standard_1005")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for n in range(len(x), 0, -1):
            # MNE drops dimensions with no variance (an electrode at the amplifier's limit makes them), and the
            # starting matrix must have the size that is left
            ica = ICA(n_components=None, method="picard", max_iter=500,
                      fit_params=dict(ortho=False, extended=True, tol=1e-3, w_init=np.eye(n)))
            try:
                ica.fit(raw, decim=decim)   # every third sample, some 15,000 for 64 channels (see cleaning_check)
                break
            except ValueError as e:
                if "w_init" not in str(e):
                    raise
        prob = iclabel_label_components(raw, ica, inplace=False) if as_recorded else _labels_as_developed(ica, wide[:, keep], raw.info)
    # ICLabel's classes: brain, muscle, eye, heart, line noise, channel noise, other
    out = np.flatnonzero((prob[:, 1] >= ICLABEL_P) | (prob[:, 2] >= ICLABEL_P))
    ica.exclude = list(out)
    clean = ica.apply(mne.io.RawArray(x * 1e-6, raw.info)).get_data() * 1e6
    counts = {"n_ica": int(ica.n_components_), "ica_iter": int(ica.n_iter_), "n_muscle": int((prob[:, 1] >= ICLABEL_P).sum()),
              "n_eye": int((prob[:, 2] >= ICLABEL_P).sum())}
    if details:
        counts |= {"maps": ica.get_components()[:, out], "prob": prob[out], "info": raw.info}
    return clean.astype(np.float32), counts


def largest_step(edf, cuts_ms=()):
    """Steps that hit most electrodes at once: the median over the 64 electrodes of the absolute change from one
    sample to the next (uV, at 1000 Hz). A restart of the amplifier makes large ones. Returns the largest in the
    1.5 s from each marked break, and the largest anywhere else with its time (s)."""
    x = edf["x"]
    step = np.concatenate([np.median(np.abs(np.diff(x[:, a:a + 20001].astype(np.int32), axis=1)), 0)
                           for a in range(0, x.shape[1] - 1, 20000)]) * edf["uv_per_bit"]
    at, away = [], np.ones(len(step), bool)
    for c in cuts_ms:
        near = slice(max(int(c) - 20, 0), int(c) + 1500)
        if len(step[near]):
            at.append(float(step[near].max()))
            away[near] = False
    t = int(np.argmax(np.where(away, step, -1)))
    return at, float(step[t]), t / 1000


def average_reference(x):
    """FCz, the recording reference, restored as a zero channel, then the average of all 65 removed."""
    y = np.vstack([x, np.zeros((1, x.shape[1]), x.dtype)])
    return y - y.mean(0)


# ---------------------------------------------------------------- spectra (M3)
FOOOF = dict(peak_width_limits=(1, 8), max_n_peaks=6, peak_threshold=2, min_peak_height=0.1,
             aperiodic_mode="fixed", verbose=False)


@numba.njit(fastmath=True, cache=False)
def _gaussians(xs, p):
    y = np.zeros(len(xs))
    for m in range(0, len(p), 3):
        for i in range(len(xs)):
            y[i] += p[m + 1] * np.exp(-(xs[i] - p[m]) ** 2 / (2 * p[m + 2] ** 2))
    return y


# ---------------------------------------------------------------- the peak fit of FOOOF, compiled
# FOOOF fits its peaks with scipy's bounded least squares (method "trf"), which took a third of the time of a
# recording. This is the same algorithm, compiled. On four whole recordings, compared while preparing, the
# offset, exponent and alpha power above the fit agree with scipy's to 1e-5, and the fitted peaks to 2e-4.


@numba.njit(cache=False)
def _to_bound(x, s, lb, ub):
    steps = np.full(len(x), np.inf)
    for i in range(len(x)):
        if s[i] != 0:
            steps[i] = max((lb[i] - x[i]) / s[i], (ub[i] - x[i]) / s[i])
    m = steps.min()
    return m, steps == m


@numba.njit(cache=False)
def _min_quadratic(a, b, lo, hi, c):
    best, value = lo, lo * (a * lo + b) + c
    y = hi * (a * hi + b) + c
    if y < value:
        best, value = hi, y
    if a != 0:
        t = -0.5 * b / a
        if lo < t < hi and t * (a * t + b) + c < value:
            best, value = t, t * (a * t + b) + c
    return best, value


@numba.njit(cache=False)
def _select_step(x, J, diag, g, p, p_h, d, delta, lb, ub, theta):
    def quad(s):
        v = J @ s
        return 0.5 * (v @ v + (s * diag) @ s) + s @ g
    if np.all((x + p >= lb) & (x + p <= ub)):
        return p, p_h, -quad(p_h)
    stride, hits = _to_bound(x, p, lb, ub)
    r_h = np.where(hits, -p_h, p_h)
    r = d * r_h
    p = p * stride
    p_h = p_h * stride
    a, b, c = r_h @ r_h, p_h @ r_h, p_h @ p_h - delta ** 2
    if a == 0 or c > 0:
        raise ValueError("outside the trust region")
    q = -(b + np.copysign(np.sqrt(b * b - a * c), b))
    to_tr = max(q / a, c / q)
    to_bound, _ = _to_bound(x + p, r, lb, ub)
    r_stride = min(to_bound, to_tr)
    low, high = 0.0, -1.0
    if r_stride > 0:
        low = (1 - theta) * stride / r_stride
        high = theta * to_bound if r_stride == to_bound else to_tr
    r_value = np.inf
    if low <= high:
        v, u = J @ r_h, J @ p_h
        a = 0.5 * (v @ v + (r_h * diag) @ r_h)
        b = g @ r_h + u @ v + (p_h * diag) @ r_h
        c = 0.5 * (u @ u) + g @ p_h + 0.5 * ((p_h * diag) @ p_h)
        r_stride, r_value = _min_quadratic(a, b, low, high, c)
        r_h = r_h * r_stride + p_h
        r = r_h * d
    p = p * theta
    p_h = p_h * theta
    p_value = quad(p_h)
    ag_h = -g
    ag = d * ag_h
    to_tr = delta / np.sqrt(ag_h @ ag_h)
    to_bound, _ = _to_bound(x, ag, lb, ub)
    s = theta * to_bound if to_bound < to_tr else to_tr
    v = J @ ag_h
    s, ag_value = _min_quadratic(0.5 * (v @ v + (ag_h * diag) @ ag_h), g @ ag_h, 0.0, s, 0.0)
    if p_value < r_value and p_value < ag_value:
        return p, p_h, -p_value
    if r_value < p_value and r_value < ag_value:
        return r, r_h, -r_value
    return ag * s, ag_h * s, -ag_value


@numba.njit(cache=False)
def _trust_step(uf, s, V, delta, alpha, m):
    suf, n = s * uf, len(s)
    full = s[-1] > 2.220446049250313e-16 * m * s[0]
    if full:
        p = -(V @ (uf / s))
        if np.sqrt(p @ p) <= delta:
            return p, 0.0
    upper, lower = np.sqrt(suf @ suf) / delta, 0.0
    if full:
        den = s ** 2
        norm = np.sqrt(np.sum((suf / den) ** 2))
        lower = (norm - delta) / (np.sum(suf ** 2 / den ** 3) / norm)
    if not full and alpha == 0:
        alpha = max(0.001 * upper, (lower * upper) ** 0.5)
    for _ in range(10):
        if alpha < lower or alpha > upper:
            alpha = max(0.001 * upper, (lower * upper) ** 0.5)
        den = s ** 2 + alpha
        norm = np.sqrt(np.sum((suf / den) ** 2))
        phi, slope = norm - delta, -np.sum(suf ** 2 / den ** 3) / norm
        if phi < 0:
            upper = alpha
        ratio = phi / slope
        lower = max(lower, alpha - ratio)
        alpha -= (phi + delta) * ratio / delta
        if abs(phi) < 0.01 * delta:
            break
    p = -(V @ (suf / (s ** 2 + alpha)))
    return p * (delta / np.sqrt(p @ p)), alpha


@numba.njit(cache=False)
def _differences(xs, x, lb, ub):
    """Two-point differences of the sum of Gaussians, with scipy's step sizes. A parameter changes one Gaussian."""
    J = np.empty((len(xs), len(x)))
    parts = [_gaussians(xs, x[m:m + 3]) for m in range(0, len(x), 3)]
    for i in range(len(x)):
        h = 1.4901161193847656e-08 * (1.0 if x[i] >= 0 else -1.0) * max(1.0, abs(x[i]))
        below, above = x[i] - lb[i], ub[i] - x[i]
        if x[i] + h < lb[i] or x[i] + h > ub[i]:
            if abs(h) <= max(below, above):
                h = -h
        if abs(h) > max(below, above):
            h = above if above >= below else -below
        m = i // 3
        z = x[3 * m:3 * m + 3].copy()
        z[i - 3 * m] = x[i] + h
        J[:, i] = (_gaussians(xs, z) - parts[m]) / (z[i - 3 * m] - x[i])
    return J


@numba.njit(cache=False)
def _fit_gaussians(xs, y, x, lb, ub, most, tol=1e-8):
    """scipy's least_squares(method='trf') with bounds, for a sum of Gaussians. Returns the parameters and
    whether it converged within `most` evaluations."""
    x = x.copy()
    for i in range(len(x)):                        # strictly inside the bounds
        below, above = x[i] - lb[i], ub[i] - x[i]
        if below <= min(above, 1e-10 * max(1.0, abs(lb[i]))):
            x[i] = lb[i] + 1e-10 * max(1.0, abs(lb[i]))
        elif above <= min(below, 1e-10 * max(1.0, abs(ub[i]))):
            x[i] = ub[i] - 1e-10 * max(1.0, abs(ub[i]))
        if x[i] < lb[i] or x[i] > ub[i]:
            x[i] = 0.5 * (lb[i] + ub[i])
    m, n = len(xs), len(x)
    f = _gaussians(xs, x) - y
    J = _differences(xs, x, lb, ub)
    cost, g, calls, alpha, delta, done = 0.5 * (f @ f), J.T @ f, 1, 0.0, -1.0, False
    while True:
        v, dv = np.ones(n), np.zeros(n)
        for i in range(n):
            if g[i] < 0 and np.isfinite(ub[i]):
                v[i], dv[i] = ub[i] - x[i], -1
            elif g[i] > 0 and np.isfinite(lb[i]):
                v[i], dv[i] = x[i] - lb[i], 1
        if delta < 0:
            delta = np.sqrt(np.sum((x / v ** 0.5) ** 2))
            delta = 1.0 if delta == 0 else delta
        size = np.abs(g * v).max()
        if size < tol:
            return x, True
        if done or calls == most:
            return x, done
        d = v ** 0.5
        diag, g_h = g * dv, d * g
        full = np.zeros((m + n, n))
        full[:m] = J * d
        for i in range(n):
            full[m + i, i] = diag[i] ** 0.5
        J_h = full[:m].copy()
        U, s, Vt = np.linalg.svd(full, False)
        uf = U[:m].T.copy() @ f
        V = Vt.T.copy()
        theta, gain = max(0.995, 1 - size), -1.0
        while gain <= 0 and calls < most:
            p_h, alpha = _trust_step(uf, s, V, delta, alpha, m)
            step, step_h, predicted = _select_step(x, J_h, diag, g_h, d * p_h, p_h, d, delta, lb, ub, theta)
            new = x + step
            for i in range(n):
                if new[i] <= lb[i]:
                    new[i] = np.nextafter(lb[i], ub[i])
                elif new[i] >= ub[i]:
                    new[i] = np.nextafter(ub[i], lb[i])
            f_new = _gaussians(xs, new) - y
            calls += 1
            length = np.sqrt(step_h @ step_h)
            if not np.all(np.isfinite(f_new)):
                delta = 0.25 * length
                continue
            cost_new = 0.5 * (f_new @ f_new)
            gain = cost - cost_new
            ratio = gain / predicted if predicted > 0 else 1.0 if predicted == gain == 0 else 0.0
            wider = delta
            if ratio < 0.25:
                wider = 0.25 * length
            elif ratio > 0.75 and length > 0.95 * delta:
                wider = 2.0 * delta
            if (gain < tol * cost and ratio > 0.25) or np.sqrt(step @ step) < tol * (tol + np.sqrt(x @ x)):
                done = True
                break
            alpha *= delta / wider
            delta = wider
        if gain > 0:
            x, f, cost = new, f_new, cost_new
            J = _differences(xs, x, lb, ub)
            g = J.T @ f


def _fooof():
    """The FOOOF toolbox (the package of the paper's reference 38), its sum of Gaussians and the least-squares
    fit of the peaks compiled: the same function and algorithm, called some 20,000 times per recording."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        import fooof
        import fooof.objs.fit as fit
    if not hasattr(fit, "_plain_gaussian"):
        fit._plain_gaussian = fit.gaussian_function
        fit.gaussian_function = lambda xs, *p: _gaussians(xs, np.asarray(p, float))
        plain = fit.curve_fit

        def curve_fit(f, xs, y, p0=None, maxfev=None, bounds=None, **other):
            if f is not fit.gaussian_function or other:
                return plain(f, xs, y, p0=p0, maxfev=maxfev, bounds=bounds, **other)
            start = np.asarray(p0, float).ravel()
            low, high = (np.broadcast_to(np.asarray(b, float), start.shape).copy() for b in bounds)
            if np.any(start < low) or np.any(start > high):
                raise ValueError("the start is outside the bounds")
            best, converged = _fit_gaussians(np.asarray(xs, float), np.asarray(y, float), start, low, high, maxfev)
            if not converged:
                raise RuntimeError("the peak fit did not converge")
            return best, None
        fit.curve_fit = curve_fit
    return fooof.FOOOF


def spectral(x, windows):
    """Per-channel measures from the mean of Hamming-window spectra starting at `windows`.
    Keys: offset, exponent, r2, and for each band the three readings of 1/f-corrected power (M3):
    ratio (a), peaks (b), log (c). Also the mean raw and corrected spectra."""
    Model = _fooof()
    w = np.hamming(WIN).astype(np.float32)
    psd = np.zeros((len(x), WIN // 2 + 1))
    for s in windows:
        seg = x[:, s:s + WIN]
        seg = (seg - seg.mean(1, keepdims=True)) * w       # constant detrend, as scipy's welch
        psd += np.abs(np.fft.rfft(seg, axis=1)) ** 2
    psd *= 2 / (len(windows) * FS * (w.astype(float) ** 2).sum())
    f = np.fft.rfftfreq(WIN, 1 / FS)
    use = (f >= 1) & (f <= 30)
    nc = len(x)
    out = {k: np.full(nc, np.nan) for k in ("offset", "exponent", "r2")}
    for b in BANDS:
        for r in ("ratio", "peaks", "log"):
            out[f"{b}_{r}"] = np.full(nc, np.nan)
    corrected = np.full((nc, use.sum()), np.nan)
    fm = Model(**FOOOF)
    for c in range(nc):
        try:
            fm.fit(f[use], psd[c, use], [1, 30])
        except Exception:
            continue
        if not fm.has_model:
            continue
        out["offset"][c], out["exponent"][c] = fm.aperiodic_params_
        out["r2"][c] = fm.r_squared_
        flat = fm.power_spectrum - fm._ap_fit
        corrected[c] = flat
        for b, (lo, hi) in BANDS.items():
            i = (fm.freqs >= lo) & (fm.freqs <= hi)
            out[f"{b}_ratio"][c] = (10 ** flat[i]).mean()
            out[f"{b}_peaks"][c] = (10 ** fm._peak_fit[i]).mean()
            out[f"{b}_log"][c] = flat[i].mean()
    return out, np.log10(psd[:, use]).astype(np.float32), corrected.astype(np.float32)


# ---------------------------------------------------------------- wPLI (M7)
STEP = 5                 # the 2 and 3 Hz wide analytic signals are averaged at 50 Hz (standard, no loss)


@numba.njit(fastmath=True, cache=False)
def _wpli_sum(re, im, starts, stops):
    """Mean over segments of |sum imag(Z)| / sum |imag(Z)| for every channel pair."""
    nc = re.shape[0]
    out = np.zeros((nc, nc))
    ns = len(starts)
    for i in range(nc):
        for j in range(i + 1, nc):
            total = 0.0
            for s in range(ns):
                num = np.float32(0.0)
                den = np.float32(0.0)
                for t in range(starts[s], stops[s], STEP):
                    z = im[i, t] * re[j, t] - re[i, t] * im[j, t]
                    num += z
                    den += abs(z)
                if den > 0:
                    total += abs(num) / den
            out[i, j] = out[j, i] = total / ns
    return out


def analytic(x, band):
    y = _fir(x, _ALPHA[band])
    n = y.shape[1]
    a = signal.hilbert(y, N=next_fast_len(n), axis=1)[:, :n]
    return a.real.astype(np.float32), a.imag.astype(np.float32)


# ---------------------------------------------------------------- network efficiency (M8)
THRESHOLDS = np.round(np.arange(0.20, 0.4501, 0.01), 2)   # Methods 2.5


_FAR = np.float32(1e12)   # stands for "no edge"; path lengths here are below 1e4


@numba.njit(fastmath=True, cache=False)
def _relax(row, via, step):
    top = np.float32(0)
    for j in range(len(row)):
        v = via[j] + step
        row[j] = v if v < row[j] else row[j]
        top = row[j] if row[j] > top else top
    return top


@numba.njit(fastmath=True, cache=False)
def _inverse_distance(length):
    """Inverse shortest path lengths between all nodes (Floyd and Warshall), 0 where there is no path."""
    d = length.astype(np.float32)
    n = len(d)
    top = np.full(n, np.float32(np.inf))       # the longest path of each row, to skip rows that cannot get shorter
    for k in range(n):
        via = d[k].copy()
        via[k] = _FAR                           # a path from i to k by way of k is no gain
        near = via.min()
        for i in range(n):
            if i != k and via[i] < _FAR and via[i] + near < top[i]:      # symmetric, so via[i] is also d[i, k]
                top[i] = _relax(d[i], via, via[i])
    e = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j and d[i, j] < _FAR:
                e[i, j] = 1.0 / d[i, j]
    return e


@numba.njit(cache=False)
def _efficiencies(w):
    """Of one thresholded symmetric weighted matrix: global efficiency (Equation 7, lengths 1/weight);
    local efficiency (a) as Equation 8, the plain mean of the neighbourhood's inverse distances, and (b)
    the toolbox's own weighted version, efficiency_wei(W, 2), which weights them by the cube roots of the
    node's own weights. Checked against bctpy while preparing."""
    n = len(w)
    length = np.full((n, n), _FAR)
    for i in range(n):
        for j in range(n):
            if w[i, j] > 0 and i != j:
                length[i, j] = 1.0 / w[i, j]
    roots = np.where(length < _FAR, np.cbrt(length), _FAR)
    eglob = _inverse_distance(length).sum() / (n * (n - 1))
    la = lb = 0.0
    for u in range(n):
        v = np.flatnonzero(w[u] > 0)
        k = len(v)
        if k < 2:
            continue
        sub = np.empty((k, k), np.float32)
        root = np.empty((k, k), np.float32)
        for i in range(k):
            for j in range(k):
                sub[i, j] = length[v[i], v[j]]
                root[i, j] = roots[v[i], v[j]]
        e = _inverse_distance(sub)
        r = _inverse_distance(root)
        cw = np.cbrt(w[u][v])
        denom = k * (k - 1)
        la += e.sum() / denom
        s = 0.0
        for i in range(k):
            for j in range(k):
                if i != j:
                    s += cw[i] * cw[j] * r[i, j]
        lb += s / denom
    return eglob, la / n, lb / n


def network(w, kind):
    """Eglob and the local efficiencies, averaged over the 26 thresholds. kind 'proportional' keeps that
    share of the strongest edges (M8 (a)); 'absolute' keeps edges of at least that wPLI (M8 (b))."""
    iu = np.triu_indices(len(w), 1)
    ranked = np.sort(w[iu])[::-1]
    res = []
    for t in THRESHOLDS:
        cut = ranked[int(round(t * len(ranked))) - 1] if kind == "proportional" else t
        g = np.where(w >= cut, w, 0.0)
        np.fill_diagonal(g, 0.0)
        res.append(_efficiencies(g))
    return np.mean(res, 0)


# ---------------------------------------------------------------- one recording


def _runs(good):
    d = np.diff(np.r_[0, good.astype(np.int8), 0])
    return np.flatnonzero(d == 1), np.flatnonzero(d == -1)


def measures(x, starts, keep, spectra=False, only_windows=False):
    """All measures of a cleaned, average-referenced recording under the readings of M2 and M7.
    discard 'samples': samples with any channel beyond +/-100 uV are cut out and the rest joined;
    discard 'windows': 6 s windows holding such a sample are left out.
    segments 'pieces': each uninterrupted stretch left (at least 1 s long); '6s': 6 s segments."""
    n = x.shape[1]
    good = keep & (np.abs(x).max(0) <= LIMIT)
    brk = np.zeros(n, bool)
    brk[[s for s in starts if s > 0]] = True
    cs, cb = np.r_[0, np.cumsum(~good)], np.r_[0, np.cumsum(brk)]
    clean = lambda a, b: cs[b] == cs[a] and cb[b] == cb[min(a + 1, n)]
    out = {"good_s": good.sum() / FS}
    welch_b = [a for a in range(0, n - WIN + 1, WIN // 2) if clean(a, a + WIN)]
    seg_b = [a for a in range(0, n - WIN + 1, WIN) if clean(a, a + WIN)]
    out["window_s"] = len(seg_b) * 6.0
    joined = np.flatnonzero(good)
    res = {}
    if len(joined) >= WIN and not only_windows:
        res["samples"] = spectral(x[:, joined], range(0, len(joined) - WIN + 1, WIN // 2))
    whole = bool(good.all()) and not brk.any()       # nothing discarded: both readings are of the same windows
    if welch_b:
        res["windows"] = res["samples"] if whole and "samples" in res else spectral(x, welch_b)
    for d, (m, raw, cor) in res.items():
        for k, v in m.items():
            out[f"{d}|{k}"] = v
        if spectra and d == "windows":
            out["psd"], out["corrected"] = raw, cor
    # segment lists for wPLI, (discard, segments); the samples/6s reading cuts the joined data
    a, b = _runs(good)
    a, b = np.r_[a, [s for s in np.flatnonzero(brk) if good[s] and good[s - 1]]], np.r_[b, [s for s in np.flatnonzero(brk) if good[s] and good[s - 1]]]
    a, b = np.sort(a), np.sort(b)
    long = (b - a) >= FS
    wrun_a, wrun_b = [], []
    for s in seg_b:
        if wrun_b and wrun_b[-1] == s and not brk[s]:
            wrun_b[-1] = s + WIN
        else:
            wrun_a.append(s)
            wrun_b.append(s + WIN)
    js = np.arange(0, len(joined) - WIN + 1, WIN)
    plans = {("samples", "pieces"): (None, a[long], b[long]), ("samples", "6s"): (joined, js, js + WIN),
             ("windows", "pieces"): (None, np.array(wrun_a), np.array(wrun_b)),
             ("windows", "6s"): (None, np.array(seg_b), np.array(seg_b) + WIN)}
    if only_windows:
        plans = {k: v for k, v in plans.items() if k == ("windows", "6s")}
    out["n_pieces"] = int(long.sum())
    for band in BANDS:
        re, im = analytic(x, band)
        for (d, s), (idx, p, q) in plans.items():
            if len(p) == 0:
                continue
            if whole and (d, s) == ("windows", "6s") and not only_windows:
                out |= {k.replace("samples|", "windows|"): v for k, v in out.items() if k.startswith(f"samples|6s|{band}|")}
                continue
            r_, i_ = (re, im) if idx is None else (re[:, idx], im[:, idx])
            w = _wpli_sum(np.ascontiguousarray(r_), np.ascontiguousarray(i_), np.asarray(p, np.int64), np.asarray(q, np.int64))
            out[f"{d}|{s}|{band}|wpli"] = w[np.triu_indices(len(w), 1)].astype(np.float32)
            for kind in ("proportional",) if only_windows else ("proportional", "absolute"):
                out[f"{d}|{s}|{band}|{kind}"] = network(w[:64, :64], kind)   # the 64 recorded electrodes
    return out


def process(job):
    """Everything kept from one recording. `job` is (participant, acq, url, breaks in ms, spectra)."""
    sub, acq, url, cuts, spectra = job
    t0 = time.time()
    edf = read_edf(url)
    t1 = time.time()
    info = {"participant": sub, "acq": acq, "seconds": edf["seconds"], "fs": edf["fs"], "units": edf["units"],
            "uv_per_bit": edf["uv_per_bit"], "one_scale": edf["one_scale"], "lattice": lattice(edf),
            "labels": edf["labels"], "stored_labels": edf["stored_labels"], "padded_ms": edf["padded"],
            "step": largest_step(edf, cuts),
            # channels that sit at the end of the amplifier's range for more than 1% of the recording
            "railed": int(((np.abs(edf["x"].astype(np.int32)) >= 32767).mean(1) > 0.01).sum()),
            "digest": zlib.crc32(edf["x"][:, 20000:40000].tobytes()),
            "flat": int((edf["x"].std(1) == 0).sum())}
    x, starts, wide = filtered(edf, cuts, wide=True)
    del edf
    keep = gross_mask(x)
    info["gross_s"] = (~keep).sum() / FS
    try:
        cleaned, counts = remove_components(x, wide, info["labels"], keep)
    except Exception as e:  # recorded, and the participant is dropped
        return {**info, "failed": repr(e)}
    info.update(counts)
    t2 = time.time()
    res = {"ica": measures(average_reference(cleaned), starts, keep, spectra)}
    ref = average_reference(x)
    info["sd_raw"] = ref.std(1)
    res["noica"] = measures(ref, starts, keep, only_windows=True)
    info["times"] = (t1 - t0, t2 - t1, time.time() - t2)
    return {**info, **res}


def cleaning_check(job):
    """One recording cleaned in three other ways: with the ICA fitted on every sample; with ICLabel given the data as
    recorded (FCz reference, 0.5 to 45 Hz); and as adopted, but with the data multiplied by 1.000001, which changes
    nothing but the rounding. Spectral measures and wPLI under the adopted readings, and counts."""
    sub, acq, url, cuts = job
    edf = read_edf(url)
    x, starts, wide = filtered(edf, cuts, wide=True)
    keep, res = gross_mask(x), {"participant": sub, "acq": acq}
    for name, how, scale in (("every sample", {"decim": 1}, 1), ("labelled as recorded", {"as_recorded": True}, 1),
                             ("rounding alone", {}, np.float32(1.000001))):
        clean, counts = remove_components(x * scale, wide * scale, list(ELECTRODES), keep, **how)
        res[name] = counts | measures(average_reference(clean), starts, keep, only_windows=True)
    return res


def example(job):
    """One recording before and after the component removal, with the maps of the components removed."""
    url, cuts = job
    edf = read_edf(url)
    x, _, wide = filtered(edf, cuts, wide=True)
    clean, counts = remove_components(x, wide, list(ELECTRODES), gross_mask(x), details=True)
    return average_reference(x), average_reference(clean), counts


def network65(w):
    """Efficiencies (proportional threshold) of a full 65 by 65 matrix given as its upper triangle, FCz included."""
    m = np.zeros((65, 65))
    m[np.triu_indices(65, 1)] = w
    return network(m + m.T, "proportional")


def in_parallel(f, jobs, workers=4):
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(f, jobs, chunksize=2))


def groups(files):
    """participants.tsv with the paper's age groups (Methods 2.2): younger 20 to 34, older 51 to 70 years."""
    p = read_tsv(files, "participants.tsv")
    p["group"] = np.where(p.age <= 34, "younger", np.where(p.age >= 51, "older", "middle-aged"))
    return p


def breaks(events):
    """Onsets (ms; the files say so, and their values need it) of the recording breaks in an events table."""
    e = pd.read_csv(io.StringIO(events), sep="\t")
    return tuple(float(v) for v in e.onset[e.type == "boundary"] if v > 1)


def offsets(url):
    """Mean of each electrode over the first 3 s of a recording, in uV, from a partial read of the file."""
    for k in range(5):
        try:
            request = urllib.request.Request(url, headers={"Range": "bytes=0-413695"})
            with urllib.request.urlopen(request, timeout=60) as r:
                b = r.read(413696)
            break
        except Exception:
            if k == 4:
                raise
            time.sleep(1 + k)
    ns, hb = int(b[252:256]), int(b[184:192])
    at = 256 + ns * (16 + 80 + 8 + 8)                     # the physical maximum of the first signal
    x = np.frombuffer(b[hb:hb + 2 * 3 * ns * 1000], "<i2").reshape(3, ns, 1000)[:, :64]
    return x.mean((0, 2)) * float(b[at:at + 8]) / 32767.5


def alpha_power(url):
    """Mean 8 to 13 Hz power (uV^2/Hz) over the occipital electrodes, average reference, no cleaning."""
    x, _ = filtered(read_edf(url))
    y = average_reference(x)[region_index()["occipital"]]
    f, p = signal.welch(y, FS, "hamming", WIN)
    return float(np.median(p[:, (f >= 8) & (f <= 13)].mean(1)))


def process_all(jobs, workers=4):
    return in_parallel(process, jobs, workers)


# ---------------------------------------------------------------- statistics (M5, M6)
SCALINGS = ("a", "b")   # M5: (a) min-max then (y(n-1)+0.5)/n; (b) min-max with the end values moved inside


def to_unit(y, how="a", eps=1e-3):
    """Rescale a metric into (0, 1) for the beta family. M5: the paper describes no rescaling."""
    y = np.asarray(y, float)
    u = (y - y.min()) / (y.max() - y.min())
    return (u * (len(u) - 1) + 0.5) / len(u) if how == "a" else np.clip(u, eps, 1 - eps)


def _beta_terms(eta, phi, y1, y2):
    """Log density of a beta variable with mean logit^-1(eta) and precision phi, with its first two
    derivatives in eta. y1 = log y, y2 = log(1 - y)."""
    mu = np.clip(special.expit(eta), 1e-10, 1 - 1e-10)
    a, b = mu * phi, (1 - mu) * phi
    ll = special.gammaln(phi) - special.gammaln(a) - special.gammaln(b) + (a - 1) * y1 + (b - 1) * y2
    g = phi * (y1 - y2 - special.digamma(a) + special.digamma(b))
    h = -phi ** 2 * (special.polygamma(1, a) + special.polygamma(1, b))
    m1 = mu * (1 - mu)
    return ll, g * m1, h * m1 ** 2 + g * m1 * (1 - 2 * mu)


def beta_glmm(y, x, points=1):
    """Beta regression with a logit link and a normal random intercept per participant, by maximum
    likelihood with the Laplace approximation, as glmmTMB fits it (Methods 2.6). y is (participants, 2),
    x is (participants, 2, p). With points > 1, adaptive Gauss-Hermite quadrature in place of Laplace.
    Returns estimates, Wald z and p of the p fixed effects, and the spread and precision parameters."""
    y1, y2 = np.log(y), np.log1p(-y)
    n, _, k = x.shape
    nodes, weights = np.polynomial.hermite.hermgauss(points)
    last = {"b": np.zeros(n)}
    grow = 5.0                                        # longest Newton step, in standard deviations

    def nll(par):
        # the spread and precision are kept within e^-8 to e^4 and e^-3 to e^12, which no fit here reaches
        beta, sd, phi = par[:k], np.exp(np.clip(par[k], -8, 4)), np.exp(np.clip(par[k + 1], -3, 12))
        fixed, b = x @ beta, last["b"].copy()
        def joint(b):
            ll, g, h = _beta_terms(fixed + (sd * b)[:, None], phi, y1, y2)
            return ll.sum(1) - b ** 2 / 2, sd * g.sum(1) - b, sd ** 2 * h.sum(1) - 1
        f, g, h = joint(b)
        for _ in range(100):                          # Newton steps to each participant's mode, halved if needed
            step = np.clip(-g / np.minimum(h, -1e-3), -grow, grow)
            scale = np.ones(n)
            for _ in range(20):
                f2, g2, h2 = joint(b + scale * step)
                worse = f2 < f - 1e-12
                if not worse.any():
                    break
                scale[worse] /= 2
            b, f, g, h = b + scale * step, f2, g2, h2
            if np.abs(g).max() < 1e-9:
                break
        last["b"] = b
        h = np.minimum(h, -1e-3)
        if points == 1:
            return -(f - 0.5 * np.log(-h)).sum()
        s = 1 / np.sqrt(-h)
        terms = np.stack([joint(b + np.sqrt(2) * s * t)[0] + t ** 2 + np.log(w) for t, w in zip(nodes, weights)])
        return -(special.logsumexp(terms, 0) + np.log(s * np.sqrt(2)) - 0.5 * np.log(2 * np.pi)).sum()

    start = np.r_[np.linalg.lstsq(x.reshape(-1, k), (y1 - y2).ravel(), rcond=None)[0], np.log(0.5), np.log(20.0)]
    r = optimize.minimize(nll, start, method="BFGS", options={"gtol": 1e-4, "maxiter": 500})
    # covariance from the Hessian of the marginal likelihood over all parameters, by central differences
    q, e = len(r.x), 1e-3
    hess = np.zeros((q, q))
    for i in range(q):
        for j in range(i, q):
            di, dj = np.eye(q)[i] * e, np.eye(q)[j] * e
            hess[i, j] = hess[j, i] = (nll(r.x + di + dj) - nll(r.x + di - dj) - nll(r.x - di + dj)
                                       + nll(r.x - di - dj)) / (4 * e * e)
    se = np.sqrt(np.diag(np.linalg.pinv(hess)))[:k]
    z = r.x[:k] / se
    return {"est": r.x[:k], "se": se, "z": z, "p": 2 * stats.norm.sf(np.abs(z)), "sd": float(np.exp(r.x[k])),
            "phi": float(np.exp(r.x[k + 1])), "gradient": float(np.abs(r.jac).max()),
            "curvature": float(np.linalg.eigvalsh(hess).min())}    # above 0 at a maximum of the likelihood


TERMS = ("task", "age", "interaction")


def design(older, coding="treatment"):
    """Intercept, task, age and interaction columns. Treatment coding (R's default, M5 coding (a)): task is
    post minus pre in the younger, age is older minus younger at pre. 'sum' gives the main effects (b), on
    the same post-minus-pre and older-minus-younger scale."""
    a = np.repeat(np.asarray(older, float)[:, None], 2, 1)
    t = np.tile([0.0, 1.0], (len(a), 1))
    if coding == "sum":
        a, t = a - 0.5, t - 0.5
    return np.stack([np.ones_like(a), t, a, a * t], 2)


def glmm(pre, post, older, scaling=None, coding="treatment"):
    """The paper's model for one metric: {term: (estimate, z, p)}. scaling None uses the values as they are."""
    y = np.column_stack([pre, post])
    y = np.clip(y, 1e-3, 1 - 1e-3) if not scaling else y   # an efficiency of exactly 0 has no beta density
    if scaling:
        y = to_unit(y.ravel(), scaling).reshape(y.shape)
    f = beta_glmm(y, design(older, coding))
    return {t: (f["est"][i + 1], f["z"][i + 1], f["p"][i + 1]) for i, t in enumerate(TERMS)} | {"fit": f}


def glmm_job(job):
    return glmm(*job)


def post_hoc(pre, post, older):
    """The four comparisons of a panel (M6). p is Wilcoxon's rank-sum test, two-sided, uncorrected (R's
    wilcox.test uses the same normal approximation with continuity correction at these sizes); 'paired_p' the
    signed-rank test for pre against post. 'diff' is a difference of means, second minus first."""
    o = np.asarray(older, bool)
    rs = lambda a, b: stats.mannwhitneyu(a, b, alternative="two-sided", method="asymptotic").pvalue
    rows = {}
    for name, a, b, paired in (("older-younger pre", pre[~o], pre[o], False),
                               ("older-younger post", post[~o], post[o], False),
                               ("post-pre younger", pre[~o], post[~o], True),
                               ("post-pre older", pre[o], post[o], True)):
        rows[name] = {"diff": b.mean() - a.mean(), "median_diff": np.median(b) - np.median(a), "p": rs(a, b),
                      "paired_p": stats.wilcoxon(b, a).pvalue if paired else np.nan}
    return rows


def edge_tests(a, b, paired=False):
    """Two-sided p and the sign of b minus a for every electrode pair (columns). Rank-sum, or signed-rank."""
    if paired:
        p = stats.wilcoxon(b, a, axis=0, method="asymptotic").pvalue
        sign = np.sign(np.median(b - a, 0))
    else:
        r = stats.mannwhitneyu(b, a, axis=0, alternative="two-sided", method="asymptotic")
        p, sign = r.pvalue, np.sign(r.statistic - len(a) * len(b) / 2)
    return np.asarray(p), np.asarray(sign)
