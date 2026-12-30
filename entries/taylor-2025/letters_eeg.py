"""Streaming and preprocessing of OPENNEURO:ds005594 (snapshot 1.0.3), after Taylor et al. (2025).

Everything is read into memory from the snapshot's pinned addresses; nothing is written to disk.
Where the parameters come from: "P", "O1", "V3" and "V6" are the definitions in the opening comment of
claims/taylor-2025.yaml, which cite the paper's Methods (Preprocessing) and its code.

Standard choices for details that neither the paper nor the claims file gives:
- electrode positions are MNE's `standard_1005` template (the dataset has no electrodes file);
- filters are run forwards and backwards with scipy's `sosfiltfilt`, channel by channel, in place of MNE's
  wrapper of the same Butterworth design;
- the extended infomax is `mne.preprocessing.infomax` compiled with numba (same updates, learning rate
  schedule and stopping rule). Its random numbers come from the same seed (97) but are drawn in a
  different order, and the data are held in 32-bit floats.
"""
import concurrent.futures as cf
import io
import math
import re
import time
import warnings
from types import SimpleNamespace

import mne
import numba as nb
import numpy as np
import pandas as pd
import requests
from scipy.signal import butter, sosfiltfilt

mne.set_log_level("ERROR")
DATASET, TAG = "ds005594", "1.0.3"
FS = 1000
LETTERS = list("abcdefghijklmnopqrstuvwxyzäöüß")           # the paper's order (Figure 2 legend)
POSTERIOR = ("TP9 TP7 CP5 CP3 CP1 CPz CP2 CP4 CP6 TP8 TP10 P7 P5 P3 P1 Pz P2 P4 P6 P8 PO7 PO3 POz PO4 PO8 "
             "PO9 O1 Oz O2 PO10").split()                    # Figure 3 legend
ONSET_DELAY = 8                                               # ms from trigger to stimulus (Recording)
TMIN, TMAX = -200, 1000                                       # ms, epoch (Preprocessing)
FLAT, NOISY = 0.5, 150.0                                      # microvolts, peak to peak (Preprocessing)
ICLABEL_P = 0.85                                              # probability above which a component is removed


# ---------------------------------------------------------------- files
def retry(fn, n=6):
    for i in range(n):
        try:
            return fn()
        except (requests.RequestException, AssertionError):
            if i == n - 1:
                raise
            time.sleep(2 ** i)


def list_files():
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
         % (DATASET, TAG))

    def go():
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=60)
        r.raise_for_status()
        return r.json()["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in retry(go)}


def read_bytes(f):
    def go():
        r = requests.get(f["urls"][0], timeout=120)
        r.raise_for_status()
        return r.content
    return retry(go)


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(read_bytes(files[name])), sep="\t", encoding="utf-8-sig")


def prefix(sub):
    return f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-alphabeticdecision_"


def read_header(files, sub):
    """Channel names, resolution, format and sampling rate from the BrainVision header."""
    t = read_bytes(files[prefix(sub) + "eeg.vhdr"]).decode("utf-8")
    ch = re.findall(r"^Ch\d+=([^,]+),[^,]*,([^,]*),(.*)$", t, re.M)
    assert "BinaryFormat=IEEE_FLOAT_32" in t and "DataOrientation=MULTIPLEXED" in t
    assert float(re.search(r"SamplingInterval=([\d.]+)", t).group(1)) == 1000.0
    return [c[0] for c in ch], np.array([float(c[1]) for c in ch], "f4")


def read_eeg(files, sub):
    """The whole recording, channels x samples, in microvolts (stored value x header resolution)."""
    names, res = read_header(files, sub)
    f, nc = files[prefix(sub) + "eeg.eeg"], len(names)
    size, frame = f["size"], 4 * nc
    X = np.empty((nc, size // frame), "f4")
    step = frame * 100_000

    def part(a):
        b = min(a + step, size)

        def go():
            r = requests.get(f["urls"][0], headers={"Range": f"bytes={a}-{b - 1}"}, timeout=120)
            assert r.status_code == 206 and len(r.content) == b - a
            return r.content
        X[:, a // frame:b // frame] = np.frombuffer(retry(go), "<f4").reshape(-1, nc).T

    with cf.ThreadPoolExecutor(4) as ex:
        list(ex.map(part, range(0, size, step)))
    X *= res[:, None]
    return names, X


# ---------------------------------------------------------------- signal processing
def bandpass(X, lo, hi):
    """First order Butterworth band-pass, forwards and backwards, twice (Preprocessing, paragraph 1)."""
    sos = butter(1, [lo, hi], "bandpass", fs=FS, output="sos")
    Y = np.empty_like(X)
    for i in range(len(X)):
        Y[i] = sosfiltfilt(sos, sosfiltfilt(sos, X[i].astype("f8")))
    return Y


def make_info(names):
    info = mne.create_info(list(names), FS, "eeg")
    info.set_montage("standard_1005")
    return info


def interpolation_matrix(names, bads):
    """Spherical spline interpolation as a matrix, by passing the identity through MNE."""
    raw = mne.io.RawArray(np.eye(len(names)), make_info(names))
    raw.info["bads"] = list(bads)
    raw.interpolate_bads(reset_bads=True)
    return raw.get_data()


@nb.njit(fastmath=True, nogil=True)
def _infomax_pass(D, perm, rp, W, bias, lr, block, signs, oldsigns, oldk, ext, signcount, blockno):
    n, p = D.shape
    K = rp.shape[1]
    y = np.empty((block, p), np.float32)
    d = np.empty((block, p), np.float32)
    dk = np.empty((K, p), np.float32)
    BI = np.eye(p) * block
    ri = 0
    for b in range(n // block):
        for i in range(block):
            k = perm[b * block + i]
            for j in range(p):
                d[i, j] = D[k, j]
        u = d @ W.astype(np.float32)
        for i in range(block):
            for j in range(p):
                u[i, j] += np.float32(bias[j])
                y[i, j] = np.tanh(u[i, j])
        uy = (u.T @ y).astype(np.float64)
        uu = (u.T @ u).astype(np.float64)
        for j in range(p):
            uy[:, j] *= signs[j]
        W += lr * (W @ (BI - uy - uu))
        for j in range(p):
            s = 0.0
            for i in range(block):
                s += y[i, j]
            bias[j] += lr * s * -2.0
        if np.abs(W).max() > 1e8:
            return W, signcount, blockno, ext, True
        blockno += 1
        if blockno % ext == 0:
            for i in range(K):
                k = rp[ri, i]
                for j in range(p):
                    dk[i, j] = D[k, j]
            ri += 1
            ku = dk @ W.astype(np.float32)
            nd = 0
            for j in range(p):
                m = 0.0
                for i in range(K):
                    m += ku[i, j]
                m /= K
                m2 = m4 = 0.0
                for i in range(K):
                    e = (ku[i, j] - m) ** 2
                    m2 += e
                    m4 += e * e
                oldk[j] = 0.5 * oldk[j] + 0.5 * ((m4 / K) / (m2 / K) ** 2 - 3)
                s = np.sign(oldk[j] + 0.02)
                nd += s != oldsigns[j]
                signs[j] = s
                oldsigns[j] = s
            signcount = signcount + 1 if nd == 0 else 0
            if signcount >= 25:
                ext *= 2
                signcount = 0
    return W, signcount, blockno, ext, False


def infomax(D, seed, max_iter=500):
    """Extended infomax on whitened data (samples x components). Returns the unmixing matrix, the passes, and for each pass
    since the last restart the relative change of the weights and the learning rate."""
    rng = np.random.RandomState(seed)
    n, p = D.shape
    lr = 0.01 / math.log(p ** 2.0)
    block = int(math.sqrt(n / 3.0))
    first = np.ones(p)
    first[0] = -1

    def start():
        return np.eye(p), np.zeros(p), first.copy(), np.zeros(p), np.zeros(p), 1, 0
    W, bias, signs, oldsigns, oldk, ext, sc = start()
    old, bn, step, small, od, oc = W.copy(), 0, 0, 0, np.zeros(p * p), 0.0
    trace = []
    while step < max_iter:
        perm = rng.permutation(n)
        rp = np.floor(rng.uniform(0, 1, (n // block // ext + 2, 6000)) * (n - 1)).astype(np.int64)
        W, sc, bn, ext, blow = _infomax_pass(D, perm, rp, W, bias, lr, block, signs, oldsigns, oldk, ext, sc, bn)
        if blow or not np.isfinite(W).all():
            W, bias, signs, oldsigns, oldk, ext, sc = start()
            old, bn, step, od, oc = W.copy(), 1, 0, np.zeros(p * p), 0.0
            trace = []
            lr *= 0.9
            if lr < 1e-10:
                raise ValueError("infomax: the weights blow up at every learning rate")
            continue
        step += 1
        d = (W - old).ravel()
        c = d @ d
        trace.append((math.sqrt(c / (old.ravel() @ old.ravel())), lr))
        ang = 0.0
        if step > 2 and c > 0 and oc > 0:
            ang = math.degrees(math.acos(max(-1.0, min(1.0, d @ od / math.sqrt(c * oc)))))
        old = W.copy()
        if ang > 60:
            lr *= 0.9
            od, oc, small = d, c, 0
        else:
            if step == 1:
                od, oc = d, c
            small += 1
            if small > 20:
                break
        if step > 2 and c < 1e-12:
            break
        if c > 1e4:
            lr *= 0.5
    return W.T, step, np.array(trace)


class Decomposition:
    """ICA of the kept samples of X (channels x samples), laid out as mne.preprocessing.ICA does it."""

    def __init__(self, X, keep, n_components=32, seed=97, own_mne=False):
        n = int(keep.sum())
        chunks = np.array_split(np.flatnonzero(keep), 40)
        s1 = sum(X[:, c].astype("f8").sum(1) for c in chunks)
        self.sum2 = sum((X[:, c].astype("f8") ** 2).sum() for c in chunks)
        self.scale = math.sqrt(self.sum2 / (n * len(X)) - (s1.sum() / (n * len(X))) ** 2)
        self.mean = s1 / n / self.scale
        C = np.zeros((len(X), len(X)))
        for c in chunks:
            z = X[:, c].astype("f8") / self.scale - self.mean[:, None]
            C += z @ z.T
        w, U = np.linalg.eigh(C / n)
        self.eig, self.U = w[::-1], U[:, ::-1]
        k = n_components
        # the last eigenvalue of average-referenced data is zero up to rounding, and can round below zero
        self.sd = np.sqrt(np.maximum(self.eig[:k], np.finfo("f8").tiny))
        wh = (self.U[:, :k] / self.sd).T
        D = np.empty((n, k), "f4")
        a = 0
        for c in chunks:
            D[a:a + len(c)] = (wh @ (X[:, c].astype("f8") / self.scale - self.mean[:, None])).T
            a += len(c)
        if own_mne:                                                 # MNE's own code, for comparison with the compiled one
            from mne.preprocessing import infomax as mne_infomax
            W, self.steps = mne_infomax(D.astype("f8"), extended=True, random_state=seed, max_iter=500, return_n_iter=True)
            self.trace = np.zeros((1, 2))
        else:
            W, self.steps, self.trace = infomax(D, seed)
        self.unmix = W @ wh                                          # sources = unmix (x / scale - mean)
        self.mix = (self.U[:, :k] * self.sd) @ np.linalg.pinv(W)
        self.k, self.W = k, W

    def explained(self, X):
        """MNE's get_explained_variance_ratio for all components together, on X."""
        P = np.eye(len(X)) - self.mix @ self.unmix
        a = b = 0.0
        for c in np.array_split(np.arange(X.shape[1]), 40):
            z = X[:, c].astype("f8")
            a += (P @ (z - self.scale * self.mean[:, None])).var(0).sum()
            b += z.var(0).sum()
        return 1 - a / b

    def labels(self, X, names):
        """ICLabel probabilities (brain, muscle, eye blink, heart, line noise, channel noise, other).

        Same as mne_icalabel.iclabel.iclabel_label_components on the whole recording, with its feature
        functions called for one component at a time, which keeps the memory small. As in that library, the
        activations are taken from the data in microvolts without MNE's pre-whitening factor; the spectrum
        feature depends on this scale."""
        import mne_icalabel.iclabel.features as f
        from mne_icalabel.iclabel.network import run_iclabel
        info = make_info(names)
        weights = self.unmix
        winv = np.linalg.pinv(weights)
        topo = f._eeg_topoplot(mne.io.RawArray(np.zeros((len(names), 10)), info), winv, list(names))
        one = mne.io.RawArray(np.zeros((1, X.shape[1])), mne.create_info(1, FS, "eeg"), copy=None)
        fake = SimpleNamespace(n_components_=1)
        psd, ac = [], []
        for w in weights.astype("f4"):
            act = (w @ X)[None].astype("f8")
            psd.append(f._eeg_rpsd(one, fake, act))
            ac.append(f._eeg_autocorr_welch(one, fake, act))
        return run_iclabel(topo * 0.99, np.concatenate(psd, 3) * 0.99, np.concatenate(ac, 3) * 0.99, backend="onnx")

    def removal(self, bad):
        """Matrix that takes the components `bad` out of the data (the constant it leaves goes with the baseline)."""
        return np.eye(len(self.mix)) - self.mix[:, bad] @ self.unmix[bad]


CLASSES = ["brain", "muscle", "eye blink", "heart", "line noise", "channel noise", "other"]


def artefacts(p):
    """Components ICLabel calls anything but brain or other, with probability above 0.85."""
    top = p.argmax(1)
    return np.flatnonzero(~np.isin(top, [0, 6]) & (p.max(1) > ICLABEL_P))


# ---------------------------------------------------------------- samples and trials
def break_mask(ev, n):
    """Samples kept for the ICA (P): gaps of 3 s or more without a trigger are cut, but for the 1.1 s after
    the last trigger and the 0.5 s before the next. The start and end of the file are treated the same way."""
    t = np.sort(ev["sample"][ev.trial_type.isin(["target", "nontarget", "keypress"])].unique())
    keep = np.ones(n, bool)
    keep[:max(t[0] - 500, 0)] = False
    keep[t[-1] + 1100:] = False
    for a, b in zip(t[:-1], t[1:]):
        if b - a >= 3000:
            keep[a + 1100:b - 500] = False
    return keep


def annotation_mask(ev, n):
    """V6: the whole recording but for the spans the file marks BAD (breaks, key presses, errors), which
    MNE leaves out of an ICA fit by default."""
    keep = np.ones(n, bool)
    for _, e in ev[ev.trial_type.str.startswith("BAD")].iterrows():
        a = int(e["sample"])
        keep[a:a + int(round(e["duration"] * FS))] = False
    return keep


def letter_trials(ev):
    """Rows of the letter (non-target) trials. 'BAD incorrect' rows repeat a trial's columns and are not trials."""
    return ev[ev.trial_type == "nontarget"].reset_index(drop=True)


def response_drop(trials, ev):
    """O1: a key press near the epoch. (a) -450 to 1250 ms, (b) -250 to 1000 ms from stimulus onset."""
    keys = ev["sample"][ev.trial_type == "keypress"].values
    d = keys[None, :] - (trials["sample"].values[:, None] + ONSET_DELAY)
    return {"a": ((d >= -450) & (d <= 1250)).any(1), "b": ((d >= -250) & (d <= 1000)).any(1)}


def epochs(A, M, trials, chunk=100):
    """Yield baseline-corrected epochs (trials x channels x 1201) of M @ A in chunks."""
    on = trials["sample"].values + ONSET_DELAY
    for i in range(0, len(on), chunk):
        idx = on[i:i + chunk, None] + np.arange(TMIN, TMAX + 1)
        e = np.einsum("cd,dts->tcs", M.astype("f4"), A[:, idx], optimize=True)
        yield e - e[:, :, :-TMIN].mean(2, keepdims=True)


def average(A, M, trials, drops):
    """ERP per letter (30 x channels x 1201) and counts for each reading of O1, and what was dropped."""
    ptp = np.concatenate([np.ptp(e, axis=2) for e in epochs(A, M, trials)])
    amp = (ptp < FLAT).any(1) | (ptp > NOISY).any(1)
    worst = ((ptp < FLAT) | (ptp > NOISY)).mean(0).max()
    dropped = [dict(trial=int(t), letter=trials["stimulus"][t], response=bool(drops["a"][t]), response_b=bool(drops["b"][t]),
                    channels=int(((ptp[t] < FLAT) | (ptp[t] > NOISY)).sum()), worst_channel=int(ptp[t].argmax()),
                    peak_to_peak=float(ptp[t].max()), flattest=float(ptp[t].min())) for t in np.flatnonzero(drops["a"] | drops["b"] | amp)]
    li = trials["stimulus"].map({c: i for i, c in enumerate(LETTERS)}).values
    out = {}
    for r, resp in {**drops, "amplitude only": np.zeros(len(li), bool)}.items():
        ok = ~resp & ~amp
        S, i = np.zeros((30, A.shape[0], TMAX - TMIN + 1)), 0
        for e in epochs(A, M, trials):
            k = ok[i:i + len(e)]
            np.add.at(S, li[i:i + len(e)][k], e[k])
            i += len(e)
        n = np.bincount(li[ok], minlength=30)
        out[r] = dict(erp=(S / n[:, None, None]).astype("f4"), n=n, response=int(resp.sum()),
                      amplitude=int((amp & ~resp).sum()), kept=int(ok.sum()))
    return out, worst, dropped


class _NoLock:
    def __enter__(self): pass
    def __exit__(self, *a): pass


def prepare(files, sub, lock):
    """Read a recording; interpolate, re-reference and filter (P up to the ICA)."""
    ev, ch = read_tsv(files, prefix(sub) + "events.tsv"), read_tsv(files, prefix(sub) + "channels.tsv")
    with lock:
        names, X = read_eeg(files, sub)
        eeg = [i for i, c in enumerate(names) if ch.set_index("name").type[c] == "EEG"]
        names = [names[i] for i in eeg]
        bads = [c for c in names if ch.set_index("name").status[c] == "bad"]
        X = X[eeg]
        I = interpolation_matrix(names, bads)
        I = (I - I.mean(0)).astype("f4")                             # interpolate, then average reference
        for c in np.array_split(np.arange(X.shape[1]), 40):
            X[:, c] = I @ X[:, c]
    return ev, names, bads, X


def process(files, sub, lock=None, variants=("P", "code")):
    """One participant. P is the Methods' preprocessing; "code" is V3 and V6 together."""
    from threadpoolctl import threadpool_limits
    lock = lock or _NoLock()
    t0 = time.time()
    with threadpool_limits(1):
        ev, names, bads, X = prepare(files, sub, lock)
        A = bandpass(X, 0.1, 40)
        trials = letter_trials(ev)
        drops = response_drop(trials, ev)
        keys = ev["sample"][ev.trial_type == "keypress"].values
        near = [min((k - s - ONSET_DELAY for k in keys), key=abs, default=np.nan) for s in trials["sample"].values]
        res = dict(sub=sub, names=names, bads=bads, samples=X.shape[1], trials=len(trials), nearest_key=near, out={})
        for v in variants:
            B = bandpass(X, 1, 100) if v == "P" else bandpass(A, 1, 100)    # V3: made from the 0.1 to 40 Hz data
            if v == "P":
                X = None                                             # "P" comes first; nothing later needs X
            keep = (break_mask if v == "P" else annotation_mask)(ev, A.shape[1])
            dec = Decomposition(B, keep)
            with lock:
                p = dec.labels(B, names)
            del B
            bad = artefacts(p)
            M = dec.removal(bad)
            out, worst, dropped = average(A, M, trials, drops)
            res["out"][v] = dict(readings=out, removed=bad.tolist(), prob=p, steps=dec.steps, dropped=dropped,
                                 kept_for_ica=float(keep.mean()), worst_channel=float(worst),
                                 explained=float(dec.explained(A)))
        res["seconds"] = time.time() - t0
    return res


# ---------------------------------------------------------------- ICA comparisons of Supplement B (one participant)
def ica_report(files, sub, n_components, hi, source="raw", mask="P", seed=97, own_mne=False):
    """One ICA fit. source "raw": the 1 to `hi` Hz copy is made from the unfiltered data (Methods); "0.1-40": from the
    filtered data (V3). mask "P": breaks cut; "V6": all but the spans marked BAD. Returns the variance explained in the
    0.1 to 40 Hz data, ICLabel's classes, and the mean ERP of all letter epochs without amplitude rejection."""
    from threadpoolctl import threadpool_limits
    t0 = time.time()
    with threadpool_limits(1):
        ev, names, bads, X = prepare(files, sub, _NoLock())
        A = bandpass(X, 0.1, 40)
        B = bandpass(X if source == "raw" else A, 1, hi)
        del X
        keep = (break_mask if mask == "P" else annotation_mask)(ev, A.shape[1])
        if n_components < len(names):
            dec = Decomposition(B, keep, n_components, seed, own_mne)
            p, expl, steps, M = dec.labels(B, names), dec.explained(A), dec.steps, None
            M = dec.removal(artefacts(p))
            extra = dict(maps=dec.mix, eig=dec.eig, singular=np.linalg.svd(dec.unmix, compute_uv=False), trace=dec.trace)
        else:
            p, expl, steps, M, extra = _mne_fit(A, B, keep, names, n_components, seed)
        tr = letter_trials(ev)
        mean = lambda m: sum(e.sum(0) for e in epochs(A, m, tr)) / len(tr)
        return dict(n=n_components, hi=hi, source=source, mask=mask, seed=seed, explained=float(expl), prob=p, steps=steps,
                    own_mne=own_mne, names=names, seconds=time.time() - t0, **extra, removed=artefacts(p).tolist(), erp=mean(M).astype("f4"),
                    erp_none=mean(np.eye(len(names))).astype("f4"))


FROZEN = 60   # passes after the last restart at which the 64-component fit is stopped; the notebook shows the weight change


def _mne_fit(A, B, keep, names, n_components, seed):
    """MNE's own ICA in double precision, with only its infomax loop replaced by the compiled one. Used for 64
    components, where the last singular value is zero up to rounding and the result depends on the arithmetic."""
    import mne.preprocessing.ica as im
    from mne.preprocessing import ICA
    info, steps = make_info(names), []

    def fast(data, random_state=None, max_iter=500, return_n_iter=False, **kw):
        W, k, trace = infomax(np.ascontiguousarray(data, "f4"), seed, FROZEN)
        steps.append((k, trace))
        return (W, k) if return_n_iter else W
    ica, old = ICA(n_components, method="infomax", fit_params=dict(extended=True), random_state=seed), im.infomax
    im.infomax = fast
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            Z = B[:, keep].astype("f8") * 1e-6
            Z -= Z.mean(0)                                          # average reference again, in double precision
            ica.fit(mne.io.RawArray(Z, info, copy=None))
            del Z
    finally:
        im.infomax = old
    d = SimpleNamespace(unmix=ica.unmixing_matrix_ @ ica.pca_components_[:n_components], scale=1.0)
    p = Decomposition.labels(d, B, names)
    # the maps MNE applies to the data: all components kept (explained variance) and artefacts removed (cleaning)
    raw = mne.io.RawArray(np.eye(len(names)) * 1e-6, info)
    off = mne.io.RawArray(np.zeros((len(names), len(names))), info)
    apply = lambda **k: (ica.apply(raw.copy(), **k).get_data() - ica.apply(off.copy(), **k).get_data()) * 1e6
    P = np.eye(len(names)) - apply(include=list(range(n_components)), n_pca_components=0)
    a = b = 0.0
    for c in np.array_split(np.arange(A.shape[1]), 40):
        z = A[:, c].astype("f8")
        a += (P @ z).var(0).sum()
        b += z.var(0).sum()
    ev = ica.pca_explained_variance_
    unmix = ica.unmixing_matrix_
    extra = dict(maps=ica.get_components(), eig=ev, singular=np.linalg.svd(unmix, compute_uv=False), trace=steps[-1][1],
                 mixing_norm=float(np.linalg.norm(ica.mixing_matrix_)), identity_error=float(np.abs(ica.mixing_matrix_ @ unmix - np.eye(len(unmix))).max()))
    return p, 1 - a / b, steps[-1][0], apply(exclude=artefacts(p).tolist()), extra


# ---------------------------------------------------------------- running many recordings
def _task(t):
    kind, files, kw = t
    return dict(process=process, ica=ica_report)[kind](files, **kw)


def run_tasks(files, tasks, workers=4):
    """Run (kind, arguments) tasks in separate processes, one recording in memory in each; results in task order.
    A worker that dies (for lack of memory, say) raises an error here."""
    import multiprocessing as mp
    with cf.ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), max_tasks_per_child=1) as pool:
        return list(pool.map(_task, [(k, files, kw) for k, kw in tasks]))
