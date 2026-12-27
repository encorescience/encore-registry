"""Loading and measures for Ofner et al. (2019), doi:10.1038/s41598-019-43594-9, on Zenodo record 2222268.

Where each parameter comes from is said next to it: "Methods" and "Results" are sections of the paper,
"claims file" is claims/ofner-2019.yaml (its header gives the shared methods), "assumption" is a choice the
paper leaves open, and "standard choice" is a detail that cannot change a result.
"""
import hashlib
import io
import struct
import time
import urllib.parse
import zipfile
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import requests
from scipy.linalg.lapack import dposv
from scipy.signal import butter, sosfilt, sosfiltfilt
from scipy.stats import t as tdist

RECORD = "2222268"
API = f"https://zenodo.org/api/records/{RECORD}"
FS = 256  # Hz (Methods, Data acquisition); checked against every file header
OFFLINE = [f"P{i:02d}" for i in range(1, 11)]
OFFLINE_RUNS = [3, 4, 5, 6, 7, 10, 11, 12, 13]  # "attempted movement" runs, Table 1 of the data set description
TRAIN_MOVE, TRAIN_REST = [2, 3, 5, 6, 8], [1, 4, 7, 9]  # Table 4 of the data set description
# Event codes, Table 2 of the data set description, in the order of the paper's Table 3
CODES = {0x309: "pronation", 0x308: "supination", 0x30B: "hand open", 0x39D: "palmar grasp", 0x39E: "lateral grasp"}
CLASSES = list(CODES.values())
HAND = [2, 3, 4]  # the three hand classes of the subset analysis (Results, Classification accuracies, paragraph 2)


# ---------------------------------------------------------------- reading
def record_files():
    r = requests.get(API, timeout=60)
    r.raise_for_status()
    return {f["key"]: dict(size=f["size"], md5=f["checksum"].split(":")[1]) for f in r.json()["files"]}


def fetch(key, files, connections=3, chunk=2**24):
    """One file of the record, whole, into memory, in ranges read side by side; its MD5 is checked."""
    url = f"{API}/files/{urllib.parse.quote(key)}/content"
    size = files[key]["size"]

    def part(a):
        for attempt in range(6):
            try:
                fs = fsspec.filesystem("https", block_size=2**20, skip_instance_cache=True)
                b = fs.cat_file(url, start=a, end=min(a + chunk, size))
                if len(b) == min(chunk, size - a):
                    return b
            except Exception as e:  # a refused or dropped connection: wait and ask again
                err = e
            time.sleep(5 * 2**attempt)
        raise OSError(f"{key}: range at {a} could not be read") from err

    with ThreadPoolExecutor(connections) as ex:
        b = b"".join(ex.map(part, range(0, size, chunk)))
    md5 = hashlib.md5(b).hexdigest()
    if md5 != files[key]["md5"]:
        raise OSError(f"{key}: MD5 {md5} is not the record's {files[key]['md5']}")
    return b


def read_gdf(b):
    """A GDF 2.x file held in memory: signals by label, sampling rates, events (0-based samples)."""
    blocks, = struct.unpack("<H", b[184:186])
    nrec, = struct.unpack("<q", b[236:244])
    num, den = struct.unpack("<II", b[244:252])
    ns, = struct.unpack("<H", b[252:254])
    h = b[256:256 + 256 * ns]
    col = lambda off, w, fmt: [struct.unpack(fmt, h[off * ns + i * w:off * ns + (i + 1) * w])[0] for i in range(ns)]
    labels = [h[i * 16:i * 16 + 16].split(b"\0")[0].decode("latin1").strip() for i in range(ns)]
    pmin, pmax, dmin, dmax = (col(o, 8, "<d") for o in (104, 112, 120, 128))
    if (pmin, pmax) != (dmin, dmax):
        raise ValueError("scaling is not the identity")
    spr, typ = col(216, 4, "<I"), col(220, 4, "<I")
    if set(typ) != {17}:
        raise ValueError("samples are not float64")
    dt = np.dtype([(str(i), "<f8", (spr[i],)) for i in range(ns)])
    d = np.frombuffer(b, dt, count=nrec, offset=blocks * 256)
    sig = {lab: d[str(i)].ravel().astype("f4") for i, lab in enumerate(labels)}
    ev = b[blocks * 256 + nrec * dt.itemsize:]
    n = int.from_bytes(ev[1:4], "little")
    return dict(labels=labels, sig=sig, rate=[s * den / num for s in spr], unit_codes=set(col(102, 2, "<H")),
                filters={str(v) for f in (204, 208, 212) for v in col(f, 4, "<f")},  # low-pass, high-pass, notch
                pos=np.frombuffer(ev, "<u4", n, 8).astype(int) - 1, typ=np.frombuffer(ev, "<u2", n, 8 + 4 * n).astype(int),
                start=struct.unpack("<Q", b[168:176])[0] / 2**32)


def runs_of(zbytes, who, runs):
    z = zipfile.ZipFile(io.BytesIO(zbytes))
    for r in runs:
        yield r, read_gdf(z.read(f"{who} Run {r}.gdf"))


def eeg(g):
    """The 61 EEG and 3 EOG channels without the padding (missing values) that fills the last record."""
    x = np.stack([g["sig"][l] for l in g["labels"][:64]]).astype("f8")
    bad = np.isnan(x).any(0)
    n = int(np.argmax(bad)) if bad.any() else x.shape[1]
    if not bad[n:].all():
        raise ValueError("missing values inside the recording")
    return x[:, :n]


# ---------------------------------------------------------------- filters (Methods, Preprocessing; Online classifier)
def band(x, lo, hi, causal=False, order=4):
    """4th order Butterworth band-pass: zero phase, or forward only for the online classifier. Matlab's butter(4, ..., "bandpass")
    and this call give the same filter; order=2 (4 poles in all, the other use of "4th order") is run as a variant."""
    sos = butter(order, [lo, hi], "bandpass", fs=FS, output="sos")
    return sosfilt(sos, x, axis=-1) if causal else sosfiltfilt(sos, x, axis=-1, padlen=min(10 * FS, x.shape[-1] - 1))


PRE, POST = 3, 4  # s kept around the class cue, enough for a 1.4 s window centred from -2 s to 3 s


def offline_epochs(who, files):
    """Trials of one participant around the class cue: 0.3 to 70 Hz and 0.3 to 3 Hz, both zero phase, 64 channels."""
    zb = fetch(f"{who}.zip", files)
    wide, low, low2, y, run, info = [], [], [], [], [], []
    for r, g in runs_of(zb, who, OFFLINE_RUNS):
        x = eeg(g)
        g["sig"] = None
        w, l = band(x, 0.3, 70).astype("f4"), band(x, 0.3, 3).astype("f4")
        l2 = band(x, 0.3, 3, order=2).astype("f4")
        cue = np.isin(g["typ"], list(CODES))
        start = g["pos"][g["typ"] == 0x300]
        info.append(dict(run=r, n=x.shape[1], labels=tuple(g["labels"][:64]), rates=set(g["rate"]), units=g["unit_codes"], filters=g["filters"],
                         start=g["start"], cue_minus_start=g["pos"][cue] - start, lead=[hashlib.md5(x[c].tobytes()).hexdigest() for c in (0, 28)]))
        for p, t in zip(g["pos"][cue], g["typ"][cue]):
            a, b = p - PRE * FS, p + POST * FS
            wide.append(w[:, a:b].copy()); low.append(l[:, a:b].copy()); low2.append(l2[:, a:b].copy()); y.append(list(CODES).index(t)); run.append(r)
    del zb, x, w, l, l2, g
    return dict(who=who, wide=np.stack(wide), low=np.stack(low), low2=np.stack(low2), y=np.array(y), run=np.array(run), info=info)


# ---------------------------------------------------------------- trial rejection (Methods, Preprocessing, step 3)
def reject(x, limit=100.0, k=5.0):
    """Trials (trials x channels x samples, uV) beyond +-100 uV, or with abnormal joint probability or kurtosis,
    each at 5 standard deviations. The two measures are EEGLAB's (jointprob with 1000 bins, kurt), applied per
    channel and over all channels, both limits 5 (standard choice, claims file)."""
    x = x.astype("f8")
    n = len(x)
    z = lambda v: (v - v.mean(0)) / v.std(0, ddof=1)

    def jp(v):  # v: trials x values; minus the sum of the log probability of the values
        lo, hi = v.min(), v.max()
        b = np.minimum(((v - lo) / (hi - lo) * 999).astype(int), 999)
        p = np.bincount(b.ravel(), minlength=1000) / v.size
        return -np.log(p[b]).sum(1)

    def ku(v):
        v = v - v.mean(1, keepdims=True)
        return (v**4).mean(1) / (v**2).mean(1) ** 2 - 3

    amp = (np.abs(x) > limit).any((1, 2))
    out = [amp]
    for f in (jp, ku):
        each = np.stack([f(x[:, c]) for c in range(x.shape[1])], 1)
        out.append((np.abs(z(each)) > k).any(1) | (np.abs(z(f(x.reshape(n, -1)))) > k))
    return dict(amplitude=out[0], probability=out[1], kurtosis=out[2])


# ---------------------------------------------------------------- shrinkage LDA (Methods, Classification)
GRID = np.array([0.01, 0.03, 0.1, 0.2, 0.4, 0.7])  # reading C-b: shrinkage values tried in the training folds


def lda_scores(G, y, tr, te, gamma=None, d=1, nk=5):
    """Scores of a multiclass shrinkage LDA, from the Gram matrix G of all trials (exact, no approximation).

    Pooled within-class covariance S, regularised as (1-g) S + g v I with v = trace(S)/d. With gamma None, g is the
    analytic estimate described by Blankertz et al. 2011 (the paper's reference 87); an array gives scores for each."""
    n, yt = len(tr), y[tr]
    Z = np.eye(nk)[yt]
    cnt = Z.sum(0)
    K = np.ascontiguousarray(G[np.ix_(tr, tr)])
    M = K @ Z / cnt                                    # training trials times class means
    MM = Z.T @ M / cnt[:, None]
    C = M - MM[yt]                                     # centred training trials times class means
    K -= M[:, yt]
    K -= C[:, yt].T                                    # Gram matrix of the class-centred trials
    diag = K.ravel()[::n + 1].copy()
    tr_s, s2 = diag.sum() / n, np.dot(K.ravel(), K.ravel()) / n**2
    v = tr_s / d
    Ge = G[np.ix_(te, tr)]
    A = Ge @ Z / cnt                                   # test trials times class means
    B = Ge - A[:, yt]                                  # test trials times centred training trials
    if gamma is None:
        num = (np.dot(diag, diag) - n * s2) * n / (n - 1) ** 3
        gamma, w = np.clip([num / (s2 - tr_s**2 / d)], 1e-6, 1), None
    else:
        w, V = np.linalg.eigh(K)
    res = []
    for g in np.atleast_1d(gamma):
        a, r = g * v, g * v * n / max(1 - g, 1e-9)
        if w is None:
            K.ravel()[::n + 1] += r
            _, q, info = dposv(K.T, C, overwrite_a=1)
            if info:
                raise np.linalg.LinAlgError("the covariance is not positive definite")
        else:
            q = V @ ((V.T @ C) / (w + r)[:, None])
        res.append((A - B @ q - 0.5 * (np.diag(MM) - np.einsum("ij,ij->j", C, q))) / a + np.log(cnt / n))
    return np.array(res), np.atleast_1d(gamma)


def folds(y, rng, k=10, reps=10):
    """Trial-based k-fold splits, stratified by class (standard choice, claims file)."""
    out = []
    for _ in range(reps):
        f = np.empty(len(y), int)
        shift = 0
        for c in np.unique(y):
            i = rng.permutation(np.flatnonzero(y == c))
            f[i] = (np.arange(len(i)) + shift) % k
            shift += len(i)
        out += [(np.flatnonzero(f != j), np.flatnonzero(f == j)) for j in range(k)]
    return out


STEPS = np.arange(-2, 3 + 1e-9, 1 / 16)  # window centres around the class cue (Figure 2a; step of Methods, Classification)


def window_offsets(length):
    """Sample offsets, 200 ms apart, of a feature window centred on 0 (Methods, Classification)."""
    n = int(round(length / 0.2)) + 1
    return (np.arange(n) - (n - 1) / 2) * 0.2


def cv_confusions(x, y, length, splits, shrink="analytic", steps=STEPS, t0=-PRE, nk=5, fs=FS):
    """Cross-validated confusion counts (time x true x predicted). x: trials x channels x samples, any reference."""
    x = x - x.mean(1, keepdims=True)                   # common average of the channels kept
    out = np.zeros((len(steps), nk, nk), int)
    for it, t in enumerate(steps):
        s = np.round((t + window_offsets(length) - t0) * fs).astype(int)
        f = x[:, :, s].reshape(len(x), -1).astype("f8")
        f -= f.mean(0)
        G, d = f @ f.T, f.shape[1]
        for tr, te in splits:
            g = None
            if shrink == "cv":                         # reading C-b: 5 inner folds, best of GRID
                hit = np.zeros(len(GRID))
                for j in range(5):
                    a, b = tr[np.arange(len(tr)) % 5 != j], tr[np.arange(len(tr)) % 5 == j]
                    hit += (lda_scores(G, y, a, b, GRID, d, nk)[0].argmax(2) == y[b]).sum(1)
                g = GRID[[int(hit.argmax())]]
            p = lda_scores(G, y, tr, te, g, d, nk)[0][0].argmax(1)
            np.add.at(out[it], (y[te], p), 1)
    return out


def accuracy(conf):
    return np.trace(conf, axis1=-2, axis2=-1) / conf.sum((-2, -1)) * 100


# ---------------------------------------------------------------- noisy channels and ICA (Methods, Preprocessing, steps 1, 2, 4)
# Reading P-b of the claims file: channels with perceptible noise, chosen by inspection of the traces, as the paper's
# own list is not deposited. Each stands out from its 6 nearest neighbours (table in the notebook). AFz always goes.
# Assumption: high-frequency noise shared by neighbouring temporal channels is muscle, left to the ICA.
NOISY = {"P01": ["C1", "C2", "CPP3h", "FCC4h"], "P04": ["CPP5h", "P1"], "P08": ["CPP2h"]}
TRIAL = slice((PRE - 2) * FS, (PRE + 3) * FS)  # the 5 s trial within the epochs
# The same choice made by one rule for everyone. Assumption: a channel is noisy when its median deviation from its
# neighbours is over RULE times that of the participant's (or session's) median channel. It is a variant for the offline
# study. In the online analyses, which have no ICA to take muscle activity out (Methods, Online classifier), it decides.
RULE = 3.0


def deviation(x, labels):
    """How far each channel departs from the median of its 6 nearest neighbours: SD in each trial, then the median and
    the 95th percentile over trials. x: trials x 61 channels x samples, 0.3 to 70 Hz."""
    pos = positions(labels)
    nb = np.argsort(np.linalg.norm(pos[:, None] - pos[None], axis=2), 1)[:, 1:7]
    x = x.astype("f8")
    return np.percentile([(x[:, c] - np.median(x[:, nb[c]], 1)).std(1) for c in range(len(labels))], [50, 95], axis=1)


def rule_channels(local, labels):
    return list(np.asarray(labels)[(local[0] > RULE * np.median(local[0])) & (np.asarray(labels) != "AFz")])


def positions(labels):
    import warnings
    import mne
    warnings.filterwarnings("ignore", message="Montage name")   # a new name for the same positions
    p = mne.channels.make_standard_montage("standard_1005").get_positions()["ch_pos"]
    return np.array([p[l] for l in labels])


def iclabel(topo, psd, acf):
    """ICLabel's network on one thread, as several participants are processed side by side (the package's own call
    starts as many threads as there are CPUs in every process)."""
    from importlib.resources import files as resources
    import onnxruntime as ort
    from mne_icalabel.iclabel.network.onnx import _format_input_for_onnx
    from mne_icalabel.iclabel.network.utils import _format_input
    opt = ort.SessionOptions()
    opt.intra_op_num_threads = opt.inter_op_num_threads = 1
    net = ort.InferenceSession(resources("mne_icalabel.iclabel.network") / "assets" / "ICLabelNet.onnx", opt, providers=["CPUExecutionProvider"])
    a, b, c = _format_input_for_onnx(*_format_input(topo, psd, acf))
    return net.run(None, {"topo": a, "psds": b, "autocorr": c})[0]


def fit_ica(wide, labels, seed, max_iter=500):
    """PCA keeping 99% of the variance, then extended infomax ICA on samples below 10.4 MAD in every channel.

    wide: trials x kept channels x samples, uV, 0.3 to 70 Hz. Returns mixing A, unmixing W and ICLabel's class
    probabilities (brain, muscle, eye, heart, line noise, channel noise, other) for each component, and the weight change
    at every iteration, read from the log of MNE's infomax (its n_iter_ is max_iter also when it converged). MNE stops
    at a change of 1e-12, or when successive steps have hardly turned for 20 iterations. EEGLAB's runica, which the paper used, stops at 1e-6 (1e-7 above 32 channels), or after 512 steps."""
    import logging
    import re
    import mne
    import mne_icalabel.iclabel.features as fe
    mne.set_log_level("ERROR")
    x = wide.transpose(1, 0, 2).reshape(len(labels), -1).astype("f8")
    med = np.median(x, 1, keepdims=True)
    mad = np.median(np.abs(x - med), 1, keepdims=True)
    ok = (np.abs(x) < 10.4 * mad).all(0)
    info = mne.create_info(list(labels), FS, "eeg")
    ica = mne.preprocessing.ICA(n_components=0.99, method="infomax", fit_params=dict(extended=True, verbose=True), random_state=seed, max_iter=max_iter)
    x = x[:, ok]
    x *= 1e-6
    changes, log = [], logging.getLogger("mne")

    def note(record):                                  # infomax starts again from step 1 when its weights blow up
        m = re.match(r"step (\d+) .*wchange ([0-9.]+)", record.getMessage())
        if m:
            changes[int(m[1]) - 1:] = [float(m[2])]

    handler = logging.Handler()
    handler.emit = note
    old, log.handlers = log.handlers, [handler]
    try:
        ica.fit(mne.io.RawArray(x, info, copy=None))
    finally:
        log.handlers = old
    if not changes:
        raise RuntimeError("the log of the ICA lacks its iterations")
    del x
    A, W = fe._retrieve_eeglab_icawinv(ica)
    ep = mne.EpochsArray(wide.astype("f8") * 1e-6, info)
    ep.set_montage(mne.channels.make_standard_montage("standard_1005"))
    # As in EEGLAB, ICLabel is given the components' maps in the common average reference it was trained on
    act = fe._compute_ica_activations(ep, ica)
    var = (A**2).mean(0) * act.reshape(len(act), -1).var(1)
    f = [0.99 * fe._eeg_topoplot(ep, A - A.mean(0), ica.ch_names), 0.99 * fe._eeg_rpsd(ep, ica, act), 0.99 * fe._eeg_autocorr_fftw(ep, ica, act)]
    return dict(A=A, W=W, prob=iclabel(*f), used=ok.mean(), change=np.array(changes), var=var / var.sum())


def artefacts(prob):
    """Components whose most likely ICLabel class is muscle or eye. Assumption: the paper chose them by eye, under
    these two categories; ICLabel (Pion-Tonachini et al. 2019) is the field's standard automatic classifier."""
    return np.isin(prob.argmax(1), [1, 2])


def clean(x, A, W, bad):
    """Remove components and project the others back (trials x channels x samples)."""
    M = A[:, ~bad] @ W[~bad]
    return np.stack([M @ v for v in x]).astype("f4") if x.dtype == np.float32 else np.stack([M @ v for v in x])


# ---------------------------------------------------------------- one participant, from the archive to clean epochs
def prepare(who, files, seeds):
    """Steps 1 to 4 of the preprocessing for one participant of the offline study, with one ICA for each seed.
    The first seed is the main one. For the others, and for the variants, the cleaned 0.3 to 3 Hz signals are kept at
    64 Hz to save memory, and the averages at 256 Hz."""
    import mne  # noqa: F401  (its warnings are turned off in fit_ica)
    e = offline_epochs(who, files)
    labels = np.array(e["info"][0]["labels"][:61])
    pos, y = positions(labels), e["y"]
    wide, low = e.pop("wide")[:, :61, TRIAL], e.pop("low")[:, :61]
    local = deviation(wide[::4], labels)
    means = lambda x, ok, interp: interp @ np.stack([x[ok & (y == c)].mean(0, dtype="f8") for c in range(5)])
    out = dict(who=who, labels=labels, pos=pos, y=y, run=e["run"], info=e["info"], local=local, range=np.percentile(wide[::4], [0, 1, 50, 99, 100]))

    # Variant P-c: only AFz removed, no component removed. The trials that step 3 would reject are counted, not left out
    keep = labels != "AFz"
    out.update(keep_none=keep, x_none=low[:, keep][:, :, ::4].copy(), means_none=means(low[:, keep], np.ones(len(y), bool), interpolation(keep, pos)),
               reject_none=reject(wide[:, keep]))

    def one(noisy, seed):
        keep = ~np.isin(labels, list(noisy) + ["AFz"])
        ica = fit_ica(wide[:, keep], labels[keep], seed)
        return keep, interpolation(keep, pos), ica

    def apply(x, ica, bad):
        return clean(x, ica["A"], ica["W"], bad).astype("f4")

    def trials(ica, keep, bad):
        w = apply(wide[:, keep], ica, bad)
        r = reject(w)
        return r, ~np.any(list(r.values()), 0), (np.abs(w) > 100).any(2).sum(0)

    noisy = NOISY.get(who, [])
    for j, seed in enumerate(seeds):
        keep, interp, ica = one(noisy, seed)
        bad = artefacts(ica["prob"])
        rej, ok, over = trials(ica, keep, bad)
        x = apply(low[:, keep], ica, bad)
        if j:
            out.update({f"x{j}": x[:, :, ::4].copy(), f"ok{j}": ok, f"n_bad{j}": int(bad.sum()), f"means{j}": means(x, ok, interp), f"change{j}": ica["change"]})
            continue
        out.update(x=x, ok=ok, keep=keep, reject=rej, bad=bad, over=over, means=means(x, ok, interp), **{k: ica[k] for k in ("A", "prob", "var", "used", "change")})
        x = apply(e.pop("low2")[:, :61][:, keep], ica, bad)
        out.update(x_f2=x[:, :, ::4].copy(), means_f2=means(x, ok, interp))
        # Variant: eye components only removed, trials rejected on the signal cleaned that way
        eye = ica["prob"].argmax(1) == 2
        rej, ok, _ = trials(ica, keep, eye)
        x = apply(low[:, keep], ica, eye)
        out.update(x_eye=x[:, :, ::4].copy(), ok_eye=ok, keep_eye=keep, means_eye=means(x, ok, interp))
    # Variant: noisy channels by one rule for everyone, then the same ICA steps
    out["noisy_rule"] = rule_channels(local, labels)
    if set(out["noisy_rule"]) == set(noisy):
        out.update(x_rule=out["x"][:, :, ::4].copy(), ok_rule=out["ok"], keep_rule=out["keep"], means_rule=out["means"], n_bad_rule=int(out["bad"].sum()), n_rule=len(out["bad"]))
    else:
        keep, interp, ica = one(out["noisy_rule"], seeds[0])
        bad = artefacts(ica["prob"])
        rej, ok, _ = trials(ica, keep, bad)
        x = apply(low[:, keep], ica, bad)
        out.update(x_rule=x[:, :, ::4].copy(), ok_rule=ok, keep_rule=keep, means_rule=means(x, ok, interp), n_bad_rule=int(bad.sum()), n_rule=len(bad))
    return out


# ---------------------------------------------------------------- potentials on Cz and difference topoplots
def interpolation(keep, pos):
    """Matrix from kept to all channels: biharmonic spline (Matlab griddata 'v4', Methods, Difference topoplots) on
    positions projected to the plane from the vertex."""
    c = pos - pos.mean(0) * [0, 0, 1]
    th = np.arctan2(np.hypot(c[:, 0], c[:, 1]), c[:, 2])
    xy = np.stack([c[:, 0], c[:, 1]], 1) / np.hypot(c[:, 0], c[:, 1])[:, None].clip(1e-12) * th[:, None]
    d = np.linalg.norm(xy[:, None] - xy[None], axis=2)
    g = np.where(d > 0, d**2 * (np.log(np.where(d > 0, d, 1)) - 1), 0)
    out = g[:, keep] @ np.linalg.inv(g[np.ix_(keep, keep)])
    out[keep] = np.eye(keep.sum())
    return out


def variant(p, name):
    """One participant's signals under another preprocessing ("eye" or "rule", kept at 64 Hz), for the topoplots."""
    return dict(y=p["y"], pos=p["pos"], x=p["x_" + name], ok=p["ok_" + name], keep=p["keep_" + name], fs=FS // 4)


def class_means(p, classes=range(5), y=None):
    """Classes x 61 channels x samples: averages over the trials kept, removed channels interpolated."""
    y = p["y"] if y is None else y
    m = np.stack([p["x"][p["ok"] & (y == c)].mean(0, dtype="f8") for c in classes])
    return interpolation(p["keep"], p["pos"]) @ m


def tci(v, axis=0):
    """Mean and 95% confidence interval from a t-distribution (paper, throughout)."""
    n = v.shape[axis]
    m = v.mean(axis)
    return m, tdist.ppf(0.975, n - 1) * v.std(axis, ddof=1) / np.sqrt(n)


def peaks(v, reading):
    """Amplitude and latency (s after the cue) of the positive and negative peak of one trace that starts at the cue.
    Reading a: maximum and minimum over 0 to 3 s; b: maximum over 0 to 3 s, then the minimum between it and 3 s."""
    v = v[:3 * FS + 1]
    i = v.argmax()
    j = v.argmin() if reading == "a" else i + v[i:].argmin()
    return v[i], i / FS, v[j], j / FS


def difference_maps(p, classes, car, centred, y=None):
    """Mean absolute difference over all pairs of classes: maps (from 0 s, every 0.25 s) x 61 channels.
    centred False: 12 segments that start at the labels 0 to 2.75 s; True: 12 segments centred on the labels."""
    m = class_means(p, classes, y)
    if car:
        m = m - m[:, np.flatnonzero(p["keep"])].mean(1, keepdims=True)
    k = len(classes)
    d = np.mean([np.abs(m[a] - m[b]) for a in range(k) for b in range(a)], 0)
    q = p.get("fs", FS) // 4                           # samples in 250 ms
    s0 = PRE * 4 * q - (q // 2 if centred else 0)
    return d[:, s0:s0 + 12 * q].reshape(61, 12, q).mean(2).T


def exchange_test(real, shuf, stat):
    """One-tailed permutation test, corrected with the maximum over channels and maps. real, shuf: participants x
    maps x channels. The two maps are exchanged within participants, all 2^n ways (readings S-a "mean", S-b "t")."""
    d = (real - shuf).reshape(len(real), -1)
    n = len(d)
    signs = 1 - 2 * ((np.arange(2**n)[:, None] >> np.arange(n)) & 1)
    m = signs @ d / n
    if stat == "t":
        m = m / np.sqrt(((d**2).mean(0) - m**2).clip(1e-12) / (n - 1))
    return (m.max(1)[:, None] >= m[0] - 1e-9).mean(0).reshape(real.shape[1:])


# ---------------------------------------------------------------- online proof of concept (P09)
OPEN, GRASP, REST = 0x30B, 0x30A, 0x30C
DELAY = {1: 2.5, 2: 2.2}          # detection delay, s (Results, Proof-of-Concept, paragraph 6)
OFFSET = {1: 2.2, 2: 4.2}         # reporting offset, s (Methods, Definition of the true-positive window)
T_TRAIN = {1: 1.875, 2: 1.625}    # s after the go cue (Methods, Online classifier)


def online_train(session, files, connections=6):
    """Training paradigm: epochs from -1 to 4 s around the go cue, and the rest trials, filtered 0.3 to 3 Hz."""
    zb = fetch(f"P09 Online Session {session} Train.zip", files, connections)
    out = dict(causal=[], zero=[], wide=[], y=[], rest=[], rest_len=[], start_to_go=[], go_to_end=[], headers=[])

    for r, g in runs_of(zb, "P09", sorted(TRAIN_MOVE + TRAIN_REST)):
        out["headers"].append((g["unit_codes"], g["filters"]))
        x = eeg(g)[:61]
        ca = band(x, 0.3, 3, causal=True).astype("f4")
        st, en = g["pos"][g["typ"] == 0x300], g["pos"][g["typ"] == 0x8300]
        if r in TRAIN_REST:
            out["rest"].append(ca[:, st[0]:en[0]])
            out["rest_len"].append((en[0] - st[0]) / FS)
            continue
        ze, wi = band(x, 0.3, 3).astype("f4"), band(x, 0.3, 70).astype("f4")
        cue = np.isin(g["typ"], [OPEN, GRASP])
        go = g["pos"][g["typ"] == 0x602]
        out["start_to_go"] += list((go - st) / FS)
        out["go_to_end"] += list((en - go) / FS)
        for p, t in zip(go, g["typ"][cue]):
            for k, v in (("causal", ca), ("zero", ze), ("wide", wi)):
                out[k].append(v[:, p - FS:p + 4 * FS])
            out["y"].append(0 if t == OPEN else 1)
    for k in ("causal", "zero", "wide", "y"):
        out[k] = np.array(out[k])
    out["labels"] = np.array(g["labels"][:61])
    out["local"] = deviation(out["wide"], out["labels"])
    return out


def online_test(session, files, connections=6):
    """Test paradigm: per trial, detections and button presses (s from the trial start), and the filtered signals."""
    zb = fetch(f"P09 Online Session {session} Test.zip", files, connections)
    trials, wide, headers = [], [], []
    for r, g in runs_of(zb, "P09", range(1, 7 if session == 1 else 6)):
        headers.append((g["unit_codes"], g["filters"]))
        x = eeg(g)[:61]
        n = x.shape[1]
        ca, ze = band(x, 0.3, 3, causal=True).astype("f4"), band(x, 0.3, 3).astype("f4")
        wi = band(x, 0.3, 70).astype("f4")
        d, b = (np.nan_to_num(g["sig"][c][:n]) for c in ("detected_class", "button_press"))
        prob = np.stack([g["sig"][c][:n] for c in ("prob_778", "prob_779")])
        up = lambda v: np.flatnonzero((v[1:] != v[:-1]) & (v[1:] > 0)) + 1
        U, B = up(d), up(b)
        en = g["pos"][g["typ"] == 0x8300]
        for i, (p, t) in enumerate((p, t) for p, t in zip(g["pos"], g["typ"]) if t in (OPEN, GRASP, REST)):
            wide += [wi[:, a:a + 5 * FS] for a in range(p, en[i] - 5 * FS + 1, 5 * FS)]   # 5 s pieces, the length of an offline trial
            trials.append(dict(run=r, cls=int(t), length=(en[i] - p) / FS, det=(U - p) / FS, det_class=d[U].astype(int),
                               det_prob=np.stack([prob[:, max(u - 2 * FS, 0):u + 1].max(1) for u in U]), press=(B - p) / FS,
                               start=int(p), causal=ca, zero=ze, labels=np.array(g["labels"][:61])))
    trials[0]["headers"] = headers
    trials[0]["local"] = deviation(np.stack(wide), trials[0]["labels"])
    return trials


def score_online(trials, delay, offset, sign=-1, limit_detections=False):
    """True and false positives of the movement trials (Methods, Definition of the true-positive window).

    Classes detected: 1 is the grasp and 2 is hand open (Table 6 of the data set description, channel 90).
    A true positive is a detection that, moved back by the detection delay, lies within 1 s of a report moved by the offset
    (sign -1: back in time). Reports count in the 60 s period from 5 to 65 s, after the class cue (Results, Proof-of-Concept,
    paragraph 4), and so do false positives. Detections just before or after that period can be true positives of a report
    inside it (from the trial start to 5 s after its end), unless limit_detections is set."""
    P = tp = right = fp = 0
    hits, miss = [], []
    for i, t in enumerate(trials):
        if t["cls"] == REST:
            continue
        b = t["press"][(t["press"] >= 5) & (t["press"] < 65)]
        inside = (t["det"] >= 5) & (t["det"] < 65)
        m = inside if limit_detections else (t["det"] >= 0) & (t["det"] < 70)
        far = np.abs((t["det"] - delay)[:, None] - (b + sign * offset)[None]).min(1)
        h = m & (far <= 1 + 1e-9)
        P, tp, fp = P + len(b), tp + int(h.sum()), fp + int((inside & ~h).sum())
        right += int((h & (t["det_class"] == (1 if t["cls"] == GRASP else 2))).sum())
        hits += [(i, float(v)) for v in t["det"][h]]
        miss += far[m & ~h].tolist()
    return dict(attempts=P, tp=tp, fp_move=fp, right=right, ratio=tp / max(fp, 1), hits=hits, nearest_miss=min(miss))


def rest_ends(n_samples, reading, per_trial):
    """Last samples of the rest epochs. R-a: equal cuts without overlap; R-b: epochs of 2 s (go cue to trial end), overlapping
    where needed, evenly spaced."""
    if reading == "R-a":
        return (np.arange(1, per_trial + 1) * n_samples / per_trial).astype(int) - 1
    return np.linspace(2 * FS - 1, n_samples - 1, per_trial).astype(int)


LAGS = -np.round(window_offsets(1.4)[::-1] * FS + 0.7 * FS).astype(int)  # samples 0 to 1.4 s back from the time point


def rest_features(tr, reading, keep):
    f = []
    for x, m in zip(tr["rest"], (38, 37, 38, 37)):     # 150 epochs from four trials
        e = rest_ends(x.shape[1], reading, m).clip(-LAGS.min())
        f.append(x[keep][:, e[:, None] + LAGS].transpose(1, 0, 2))
    return np.concatenate(f)


def move_features(tr, t, keep):
    return tr["causal"][:, keep][:, :, int(round((t + 1) * FS)) + LAGS]


def car_flat(f):
    f = f - f.mean(1, keepdims=True)
    return f.reshape(len(f), -1).astype("f8")


def latency_curve(tr, reading, rng, keep, use=None):
    """10-fold accuracy of hand open, palmar grasp and rest, 1 to 2 s after the go cue in steps of 1/16 s."""
    use = np.ones(len(tr["y"]), bool) if use is None else use
    r = car_flat(rest_features(tr, reading, keep))
    y = np.r_[tr["y"][use], np.full(len(r), 2)]
    sp = folds(y, rng, reps=1)
    ts, acc = np.arange(1, 2 + 1e-9, 1 / 16), []
    for t in ts:
        f = np.r_[car_flat(move_features(tr, t, keep)[use]), r]
        f = f - f.mean(0)
        G = f @ f.T
        acc.append(np.mean(np.concatenate([lda_scores(G, y, a, b, None, f.shape[1], 3)[0][0].argmax(1) == y[b] for a, b in sp])) * 100)
    return ts, np.array(acc)


def sequence(tr, reading, t_train, rng, keep, held_out):
    """Mean output (softmax, Methods, Classification) of the five-class classifier, 0 to 3 s after the go cue.
    Classes: hand open, palmar grasp, rest, pre, post."""
    r = car_flat(rest_features(tr, reading, keep))
    y2, n = tr["y"], len(tr["y"])
    F = {s: car_flat(move_features(tr, t_train + s, keep)) for s in (-0.5, 0, 0.5)}
    ts = np.arange(0, 3 + 1e-9, 1 / 32)
    sp = folds(y2, rng, reps=1) if held_out else [(np.arange(n), np.arange(n))]
    P = np.zeros((len(ts), n, 5))
    T = [car_flat(move_features(tr, t, keep)) for t in ts]
    for a, b in sp:
        X = np.r_[F[0][a], r, F[-0.5][a], F[0.5][a]]
        y = np.r_[y2[a], np.full(len(r), 2), np.full(len(a), 3), np.full(len(a), 4)]
        mu = X.mean(0)
        A = X - mu
        for i in range(len(ts)):
            f = np.r_[A, T[i][b] - mu]
            if i == 0:
                G0 = A @ A.T
            C = f[len(A):] @ A.T
            G = np.zeros((len(f), len(f)))
            G[:len(A), :len(A)], G[len(A):, :len(A)] = G0, C
            s = lda_scores(G, np.r_[y, np.zeros(len(b), int)], np.arange(len(A)), np.arange(len(A), len(f)), None, A.shape[1], 5)[0][0]
            s = np.exp(s - s.max(1, keepdims=True))
            P[i, b] = s / s.sum(1, keepdims=True)
    return ts, np.stack([P[:, y2 == c].mean(1) for c in (0, 1)])


# ---------------------------------------------------------------- running in parallel
STORE = {}


def _confusions(a):
    who, field, classes, ok, length, seed, reps, shrink, steps = a
    p = STORE[who]
    use = np.isin(p["y"], classes) & (p[ok] if ok else True)
    y = np.searchsorted(classes, p["y"][use])
    # one stream per participant, all from the claim's seed
    rng = np.random.default_rng([seed, int(who[1:])])
    return cv_confusions(p[field][use], y, length, folds(y, rng, reps=reps), shrink, steps, nk=len(classes),
                         fs=FS if field == "x" else 64)


def confusions(ex, whos, seed, length=1.4, classes=(0, 1, 2, 3, 4), field="x", ok="ok", reps=10, shrink="analytic", steps=STEPS):
    """Participants x time x true x predicted."""
    return np.stack(list(ex.map(_confusions, [(w, field, list(classes), ok, length, seed, reps, shrink, steps) for w in whos])))
