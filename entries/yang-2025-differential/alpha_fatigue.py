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

import io
import json
import time
import urllib.request
import warnings
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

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


def list_files():
    """{filename: {size, id, url}} of the pinned snapshot, from OpenNeuro's GraphQL API."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, TAG))
    d = json.loads(_get("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode()))
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0]}
            for f in d["data"]["snapshot"]["files"]}


def name_of(sub, acq, kind, ses=1, task="EyesClosed"):
    return f"{sub}/ses-{ses}/eeg/{sub}_ses-{ses}_task-{task}_acq-{acq}_{kind}"


def read_text(files, names, threads=24):
    with ThreadPoolExecutor(threads) as ex:
        return dict(zip(names, (b.decode() for b in ex.map(lambda n: _get(files[n]["url"]), names))))


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(_get(files[name]["url"])), sep="\t")


def read_edf(url):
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
    x = x[:, :end]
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


def filtered(edf, cuts_ms=()):
    """uV at 250 Hz, band-passed and notch-filtered; each stretch between recording breaks on its own.
    Returns the data and the sample numbers (at 250 Hz) where a new stretch starts."""
    x = edf["x"].astype(np.float32) * np.float32(edf["uv_per_bit"])
    edges = [0] + [int(c) for c in sorted(cuts_ms) if 1000 < c < x.shape[1] - 1000] + [x.shape[1]]
    out, starts, at = [], [], 0
    for a, b in zip(edges[:-1], edges[1:]):
        if b - a < 1000:
            continue
        piece = x[:, a:b] - x[:, a:b].mean(1, keepdims=True)
        piece = signal.resample_poly(piece, 1, 4, axis=1, padtype="line")
        piece = _fir(_fir(piece, _BAND), _NOTCH)
        starts.append(at)
        at += piece.shape[1]
        out.append(piece)
    return np.concatenate(out, 1), starts


def gross_mask(x):
    """False for the samples of 1 s windows with gross artifacts on many channels (ASSUMED, above)."""
    y = np.abs(x - np.median(x, 0))
    n = x.shape[1] // FS
    bad = (y[:, :n * FS].reshape(len(x), n, FS).max(2) > GROSS_UV).mean(0) >= GROSS_SHARE
    keep = np.ones(x.shape[1], bool)
    keep[:n * FS] = np.repeat(~bad, FS)
    return keep


def remove_components(x, labels, keep):
    """Extended-infomax ICA (Picard's solver) and ICLabel; eye and muscle components removed. The start is
    the identity, as in EEGLAB's runica, so no random number is drawn.
    x is referenced to FCz, as recorded. Returns the cleaned data, and counts."""
    import mne
    from mne.preprocessing import ICA
    from mne_icalabel.iclabel import iclabel_label_components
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
                ica.fit(raw, decim=3)   # every third sample; the mixing is instantaneous, so the rate does not matter
                break
            except ValueError as e:
                if "w_init" not in str(e):
                    raise
        prob = iclabel_label_components(raw, ica, inplace=False)
    # ICLabel's classes: brain, muscle, eye, heart, line noise, channel noise, other
    out = np.flatnonzero((prob[:, 1] >= ICLABEL_P) | (prob[:, 2] >= ICLABEL_P))
    full = mne.io.RawArray(x * 1e-6, raw.info)
    ica.exclude = list(out)
    clean = ica.apply(full).get_data() * 1e6
    return clean.astype(np.float32), {"n_ica": int(ica.n_components_), "ica_iter": int(ica.n_iter_),
                                      "n_muscle": int((prob[:, 1] >= ICLABEL_P).sum()),
                                      "n_eye": int((prob[:, 2] >= ICLABEL_P).sum())}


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


def _fooof():
    """The FOOOF toolbox (the package of the paper's reference 38), its sum of Gaussians compiled: the same
    function, called some 20,000 times per recording."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        import fooof
        import fooof.objs.fit as fit
    if not hasattr(fit, "_plain_gaussian"):
        fit._plain_gaussian = fit.gaussian_function
        fit.gaussian_function = lambda xs, *p: _gaussians(xs, np.asarray(p, float))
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
    for j in range(len(row)):
        v = via[j] + step
        row[j] = v if v < row[j] else row[j]


@numba.njit(fastmath=True, cache=False)
def _inverse_distance(length):
    """Inverse shortest path lengths between all nodes (Floyd and Warshall), 0 where there is no path."""
    d = length.astype(np.float32)
    n = len(d)
    for k in range(n):
        via = d[k].copy()
        for i in range(n):
            if via[i] < _FAR:          # symmetric, so via[i] is also d[i, k]
                _relax(d[i], via, via[i])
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
    eglob = _inverse_distance(length).sum() / (n * (n - 1))
    la = lb = 0.0
    for u in range(n):
        v = np.flatnonzero(w[u] > 0)
        k = len(v)
        if k < 2:
            continue
        sub = np.empty((k, k))
        root = np.empty((k, k))
        for i in range(k):
            for j in range(k):
                sub[i, j] = length[v[i], v[j]]
                root[i, j] = np.cbrt(sub[i, j]) if sub[i, j] < _FAR else _FAR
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
    if welch_b:
        res["windows"] = spectral(x, welch_b)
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
            # channels that sit at the end of the amplifier's range for more than 1% of the recording
            "railed": int(((np.abs(edf["x"].astype(np.int32)) >= 32767).mean(1) > 0.01).sum()),
            "digest": zlib.crc32(edf["x"][:, 20000:40000].tobytes()),
            "flat": int((edf["x"].std(1) == 0).sum())}
    x, starts = filtered(edf, cuts)
    del edf
    keep = gross_mask(x)
    info["gross_s"] = (~keep).sum() / FS
    try:
        cleaned, counts = remove_components(x, info["labels"], keep)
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
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(process, jobs, chunksize=2))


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
            "phi": float(np.exp(r.x[k + 1])), "gradient": float(np.abs(r.jac).max())}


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
