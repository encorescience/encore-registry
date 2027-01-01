"""EEG side of the Lu & Ku (2023) attempt on OpenNeuro ds002718, snapshot 1.1.0.

Streams the EEGLAB recordings, preprocesses them, decodes pairs of conditions and runs the cluster test.
Where each parameter comes from (M, O and V numbers are those of the header of claims/lu-2023.yaml):

- band-pass 0.1 to 30 Hz, then ICA for blinks and eye movements, then epochs of -500 to 1500 ms without
  baseline correction: Methods, "Data and experimental information" (M1).
- the filter keeps what lies between 0.1 and 30 Hz and nothing else, run by run. ASSUMPTION (O2): the Methods give no
  design, only "to retain data within the 0.1 to 30 Hz range", and the authors' own epochs match this filter at every
  frequency. Variant: EEGLAB's default (pop_eegfiltnew, Hamming windowed sinc, transition 0.1 Hz here because of the
  low edge), which passes half the amplitude at 0.05 Hz; the authors' epochs do not match it below 1 Hz. The claims file calls
  the default a standard choice, so the adopted filter departs from it; the change was made after verification round 1.
- ICA is extended Infomax, EEGLAB's default algorithm, solved with Picard, which maximises the same likelihood;
  components with an ICLabel "eye" probability of 0.9 or more (EEGLAB's default flag for eye components) are
  removed. ASSUMPTION (O1): the paper gives neither the algorithm nor the rule. Variants: components picked by
  their correlation with the EOG channels, by either rule, no removal at all, and the authors' own epochs (OSF unhzm).
- channels 61 to 64 (EOG, ECG) dropped, leaving 70: the authors' eeg/decoding.py (M1).
- decoding: Methods, "Time-by-time EEG decoding" (M2, M3); order of balancing and averaging, the split drawn
  anew for each bin, no scaling: eeg/decoding.py and NeuroRA 1.1.6.4 ct_decoding_holdout.
- cluster test: Methods, "Quantification and statistical analysis", and NeuroRA 1.1.6.4 stuff.py (M4). The Methods do
  not say whether clusters are formed anew in each permutation; the code keeps them fixed. Variant: the usual test,
  standard_cluster_test, which forms them anew and keeps each participant's time course whole.
"""
import io
import json
import math
import multiprocessing
import time
import urllib.request
import zipfile
import zlib
from concurrent.futures import ProcessPoolExecutor
from types import SimpleNamespace

import numba as nb
import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import ndimage, stats
from scipy.signal import firwin, oaconvolve

DATASET = "ds002718"
VERSION = "1.1.0"
SUBJECTS = [f"sub-{i:03d}" for i in range(2, 20)]
FS = 250
CONDITIONS = ["FN", "FI", "FD", "UN", "UI", "UD", "SN", "SI", "SD"]
TRIAL_TYPE = dict(zip(CONDITIONS, [
    "famous_new", "famous_second_early", "famous_second_late",
    "unfamiliar_new", "unfamiliar_second_early", "unfamiliar_second_late",
    "scrambled_new", "scrambled_second_early", "scrambled_second_late"]))
PAIRS = [(i, j) for i in range(9) for j in range(i + 1, 9)]
EEG70 = np.r_[0:60, 64:74]
BIN_START = -500 + 20 * np.arange(100)      # ms, start of each 20 ms bin
AUTHORS_EPOCHS = "https://osf.io/download/u6xwv/?revision=1"   # EEGdata.zip of OSF unhzm, version 1


def pair(a, b):
    return PAIRS.index((CONDITIONS.index(a), CONDITIONS.index(b)))


def fetch(url, tries=5):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "python"}), timeout=300) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def snapshot(tag=VERSION):
    """Every file of a snapshot: {filename: {size, id, urls}}. urls[0] is pinned to the snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    req = urllib.request.Request("https://openneuro.org/crn/graphql", data=json.dumps({"query": q}).encode(),
                                 headers={"Content-Type": "application/json", "User-Agent": "python"})
    for k in range(5):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                files = json.load(r)["data"]["snapshot"]["files"]
            return {f["filename"]: f for f in files if not f["directory"]}
        except Exception:
            if k == 4:
                raise
            time.sleep(3 * (k + 1))


def eeg_name(sub, suffix):
    return f"{sub}/eeg/{sub}_task-FaceRecognition_{suffix}"


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(fetch(files[name]["urls"][0])), sep="\t")


def load_set(files, sub):
    """The recording (channels x samples, microvolts), its events and its channel locations."""
    raw = fetch(files[eeg_name(sub, "eeg.set")]["urls"][0])
    m = sio.loadmat(io.BytesIO(raw), struct_as_record=False, squeeze_me=True,
                    variable_names=["data", "event", "srate", "chanlocs", "nbchan", "pnts", "ref"])
    del raw
    ev = pd.DataFrame([{k: getattr(e, k) for k in ("latency", "type", "stim_file", "trial_dist", "event_order")}
                       for e in m["event"]])
    locs = np.array([[c.X, c.Y, c.Z] if np.size(c.X) else [np.nan] * 3 for c in m["chanlocs"]], float)
    labels = [str(c.labels) for c in m["chanlocs"]]
    return m["data"], ev, locs, labels, float(m["srate"])


def bandpass(x, boundaries, lo=0.1, hi=30.0):
    """EEGLAB's default, pop_eegfiltnew(EEG, lo, hi), run by run (boundary events), with edge padding. A variant (O2)."""
    df = min(max(lo * 0.25, 2), lo)
    order = int(np.ceil(3.3 / (df / FS) / 2) * 2)
    h = firwin(order + 1, [lo - df / 2, hi + df / 2], window="hamming", pass_zero=False, fs=FS, scale=False)
    h = h.astype(np.float32)[None]
    out = np.empty_like(x, dtype=np.float32)
    edges = [0, *boundaries, x.shape[1]]
    for a, b in zip(edges[:-1], edges[1:]):
        for c in range(0, x.shape[0], 10):
            seg = np.pad(x[c:c + 10, a:b], ((0, 0), (order // 2, order // 2)), mode="edge")
            out[c:c + 10, a:b] = oaconvolve(seg, h, mode="valid", axes=1)
    return out


def bandpass_sharp(x, boundaries, lo=0.1, hi=30.0):
    """The adopted filter (O2): nothing outside lo to hi is kept, run by run (Fourier coefficients set to zero, as
    EEGLAB's eegfiltfft does). The notebook compares it and the default filter with the authors' own epochs."""
    out = np.empty_like(x, dtype=np.float32)
    edges = [0, *boundaries, x.shape[1]]
    for a, b in zip(edges[:-1], edges[1:]):
        f = np.fft.rfftfreq(b - a, 1 / FS)
        for c in range(0, x.shape[0], 10):
            coef = np.fft.rfft(x[c:c + 10, a:b], axis=1)
            coef[:, (f < lo) | (f > hi)] = 0
            out[c:c + 10, a:b] = np.fft.irfft(coef, b - a, axis=1)
    return out


def fit_ica(x, step=4):
    """Extended Infomax on every fourth sample (the data hold nothing above 30 Hz). x is 70 channels, filtered.
    Returns the unmixing W and mixing A of the channel data (mean removed). Starts from the sphered data with
    identity weights, as runica does, so no random numbers are drawn."""
    from picard import picard
    y = x[:, ::step].astype(np.float64)
    y -= y.mean(1, keepdims=True)
    val, vec = np.linalg.eigh(y @ y.T / y.shape[1])
    sphere = (vec / np.sqrt(val)) @ vec.T
    _, w, _, n_iter = picard(sphere @ y, ortho=False, extended=True, whiten=False, centering=False,
                             w_init=np.eye(len(y)), max_iter=300, tol=1e-3, return_n_iter=True)
    unmix = w @ sphere
    return unmix, np.linalg.inv(unmix), n_iter


def iclabel(x, unmix, mix, xyz):
    """ICLabel class probabilities (brain, muscle, eye, heart, line, channel, other) of each component.
    Topographies are put to the average reference, as ICLabel does. xyz: EEGLAB axes (x nose, y left), cm."""
    import mne
    from mne_icalabel.iclabel import features as F
    from mne_icalabel.iclabel.network import run_iclabel
    mne.set_log_level("ERROR")
    names = [f"E{i}" for i in range(len(x))]
    info = mne.create_info(names, FS, "eeg")
    raw = mne.io.RawArray(np.zeros((len(x), x.shape[1])), info, copy=None)
    pos = np.column_stack([-xyz[:, 1], xyz[:, 0], xyz[:, 2]]) / 100
    raw.set_montage(mne.channels.make_dig_montage(dict(zip(names, pos)), coord_frame="head"))
    ica = SimpleNamespace(n_components_=len(x))
    act = unmix.astype(np.float32) @ (x - x.mean(1, keepdims=True))
    wide = mix - mix.mean(0)
    topo = F._eeg_topoplot(raw, wide, names)
    psd = F._eeg_rpsd(raw, ica, act)
    ac = F._eeg_autocorr_welch(raw, ica, act)
    return run_iclabel(topo * 0.99, psd * 0.99, ac * 0.99, backend="onnx")


def onset_samples(ev):
    """0-based sample of each event: EEGLAB latencies count from 1 and fractions are rounded down, which is
    what aligns the authors' own epochs with the recording (checked in the notebook)."""
    return np.floor(ev.latency.values.astype(float) - 1).astype(int)


def binned(x, onsets):
    """Trials x channels x 100 bins: -500 to 1500 ms, no baseline correction, every five samples averaged."""
    out = np.empty((len(onsets), x.shape[0], 100), np.float32)
    for k, s in enumerate(onsets):
        out[k] = x[:, s - 125:s + 375].reshape(x.shape[0], 100, 5).mean(2)
    return out


def clean_eyes(filt, onsets, xyz):
    """ICA on one filtered recording (74 channels). Returns the binned trials under each treatment of eye artefacts: 'ica'
    (ICLabel "eye" of 0.9 or more removed), 'eog' (|r| with an EOG channel of 0.5 or more), 'either' (both rules
    together) and 'none', with what was removed and what is left of the vertical EOG at the first four channels."""
    eog, x = filt[60:62], filt[EEG70]
    unmix, mix, n_iter = fit_ica(x)
    prob = iclabel(x, unmix, mix, xyz)
    act = unmix @ (x[:, ::3] - x[:, ::3].mean(1, keepdims=True))
    r_eog = np.abs(np.corrcoef(np.vstack([act, eog[:, ::3]]))[:-2, -2:])
    eye = {"ica": np.where(prob[:, 2] >= 0.9)[0], "eog": np.where(r_eog.max(1) >= 0.5)[0], "none": np.array([], int)}
    eye["either"] = np.union1d(eye["ica"], eye["eog"])
    full = binned(x, onsets)
    out, left = {}, {}
    v = eog[1] - eog[1].mean()
    for k, bad in eye.items():
        p = (mix[:, bad] @ unmix[bad]).astype(np.float32)
        out[k] = full - np.einsum("cd,tdb->tcb", p, full - x.mean(1)[None, :, None]) if len(bad) else full
        y = x[:4] - p[:4] @ (x - x.mean(1, keepdims=True))
        y = y - y.mean(1, keepdims=True)
        # largest |r| with the vertical EOG, and largest slope on it (microvolts at the channel per microvolt of EOG)
        left[k] = (np.abs(np.corrcoef(np.vstack([y, v]))[:-1, -1]).max(), np.abs(y @ v / (v @ v)).max())
    return out, dict(prob=prob, r_eog=r_eog, eye=eye, left=left, n_iter=n_iter)


FILTERS = {"": ("ica", "eog", "either", "none"), "default ": ("ica", "none")}


def preprocess(files, sub, keep=FILTERS):
    """One participant, from the recording to binned trials, under both filters (O2) and each treatment of eye artefacts
    (O1). Keys of `sets`: 'ica', 'eog', 'either', 'none', and 'default ica', 'default none' with the default filter.
    keep: the treatments to return for each filter."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        t0 = time.time()
        data, ev, locs, labels, srate = load_set(files, sub)
        tsv = read_tsv(files, eeg_name(sub, "events.tsv"))
        elec = read_tsv(files, eeg_name(sub, "electrodes.tsv"))
        raw_sd = data.std(1)
        is_b = ev.type.astype(str) == "boundary"
        bounds = np.round(ev.latency[is_b].astype(float) - 0.5).astype(int).tolist()
        faces = ev.type.isin(TRIAL_TYPE.values()).values
        ons = onset_samples(ev)[faces]
        code = {v: i for i, v in enumerate(CONDITIONS)}
        inv = {v: code[k] for k, v in TRIAL_TYPE.items()}
        lab = ev.type[faces].map(inv).values.astype(int)
        xyz = elec[["x", "y", "z"]].apply(pd.to_numeric, errors="coerce").values.astype(float)
        n_samples = data.shape[1]
        sets, info, examples = {}, {}, {}
        for name, kept in keep.items():
            filt = (bandpass if name else bandpass_sharp)(data, bounds)
            if kept == ("none",):               # no component is removed, so none is fitted
                out = {"none": binned(filt[EEG70], ons)}
            else:
                out, info[name] = clean_eyes(filt, ons, xyz[EEG70])
            for k in kept:
                sets[name + k] = out[k]
            examples[name] = np.stack([filt[EEG70, s - 125:s + 375] for s in ons[lab == 1]])
            del filt, out
        return dict(sub=sub, labels=lab, sets=sets, info=info, filt_examples=examples,
                    stim=ev.stim_file[faces].values, trial_dist=ev.trial_dist[faces].values,
                    onsets=ons, latency=ev.latency[faces].values.astype(float), bounds=bounds,
                    tsv=tsv, set_locs=locs, elec=xyz, chan=labels, srate=srate, n_samples=n_samples,
                    raw_sd=raw_sd, seconds=time.time() - t0)


# ---------------------------------------------------------------- the authors' own epochs (outside input)

def fetch_range(url, start, end=None, tries=6):
    """Bytes start to end (exclusive) of a file at OSF, or the last -start bytes, and the size of the file. OSF limits
    how often it is asked, so callers ask for large ranges, and a refusal (429) is followed by a long wait."""
    span = f"bytes={start}" if start < 0 else f"bytes={start}-{end - 1}"
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "python", "Range": span})
            with urllib.request.urlopen(req, timeout=300) as r:
                assert r.status == 206, "the server ignored the range"
                data, size = r.read(), int(r.headers["Content-Range"].split("/")[1])
            assert len(data) == (-start if start < 0 else end - start), "short read"
            return data, size
        except Exception as e:
            if k == tries - 1:
                raise
            limited = getattr(e, "code", None) == 429
            time.sleep(int(e.headers.get("Retry-After") or 60) if limited else 5 * (k + 1))


class _Tail(io.RawIOBase):
    """The end of a file, with the positions of the whole: enough for zipfile to read an archive's list of members."""

    def __init__(self, tail, size):
        self.tail, self.size, self.pos = tail, size, 0

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, offset, whence=0):
        self.pos = offset + (0, self.pos, self.size)[whence]
        return self.pos

    def read(self, n=-1):
        i = self.pos - (self.size - len(self.tail))
        assert i >= 0, "outside the part that was read"
        out = self.tail[i:] if n is None or n < 0 else self.tail[i:i + n]
        self.pos += len(out)
        return out


def authors_index(read=None):
    """{member: (first byte, last byte + 1)} of EEGdata.zip, from its last 256 kB. A member's bytes run to the next one."""
    tail, size = (read or fetch_range)(AUTHORS_EPOCHS, -2 ** 18)
    z = zipfile.ZipFile(_Tail(tail, size))
    info = sorted(z.infolist(), key=lambda i: i.header_offset)
    ends = [i.header_offset for i in info[1:]] + [z.start_dir]
    return {i.filename: (i, i.header_offset, e) for i, e in zip(info, ends)}


def authors_epochs(k, index, keep_full=False, read=None):
    """Participant k (0 to 17) of EEGdata.zip at OSF unhzm, as binned trials with labels. The participant's nine
    members are read in as few requests as their places in the archive allow."""
    names = [f"EEGdata/030hz/sub{k + 1}_{n}.mat" for n in ("fn", "fe", "fl", "un", "ue", "ul", "sn", "se", "sl")]
    spans = []                                                  # neighbouring members, joined
    for start, end in sorted(index[n][1:] for n in names):
        if spans and start - spans[-1][1] < 2 ** 20:
            spans[-1][1] = end
        else:
            spans.append([start, end])
    raw = {start: (read or fetch_range)(AUTHORS_EPOCHS, start, end)[0] for start, end in spans}
    out, lab, full = [], [], None
    for c, n in enumerate(names):
        info, start, _ = index[n]
        base = max(s for s in raw if s <= start)
        b = memoryview(raw[base])[start - base:]
        assert bytes(b[:4]) == b"PK\x03\x04"
        skip = 30 + int.from_bytes(b[26:28], "little") + int.from_bytes(b[28:30], "little")
        data = bytes(b[skip:skip + info.compress_size])
        if info.compress_type == zipfile.ZIP_DEFLATED:
            data = zlib.decompress(data, -15)
        assert zlib.crc32(data) == info.CRC, "damaged member"
        d = sio.loadmat(io.BytesIO(data))["data"][EEG70].astype(np.float32)
        if c == 1:
            full = np.transpose(d, (2, 0, 1)) if keep_full else None
        out.append(np.transpose(d.reshape(70, 100, 5, -1).mean(2), (2, 0, 1)))
        lab += [c] * d.shape[2]
    return np.concatenate(out), np.array(lab), full


# ---------------------------------------------------------------- decoding

@nb.njit(fastmath=True)
def _start(K, y, C, u):
    """A feasible starting point for the solver: guesses the support vectors (all at first), solves for their weights
    with every margin equal to one, drops those of the wrong sign, adds those inside the margin, a few times over.
    Only saves steps: svm_dual then runs to its own stopping rule."""
    n = len(y)
    on = np.ones(n, np.bool_)
    L, a, b, idx = np.empty((n, n)), np.empty(n), np.empty(n), np.empty(n, np.int64)
    ok = False
    for _ in range(25):
        m = 0
        for t in range(n):
            if on[t]:
                idx[m] = t
                m += 1
        if m < 2:
            break
        for i in range(m):
            Ki = K[idx[i]]
            for j in range(i + 1):
                s = Ki[idx[j]]
                for k in range(j):
                    s -= L[i, k] * L[j, k]
                if i == j:
                    if s <= 1e-9:
                        u[:] = 0
                        return
                    L[i, i] = math.sqrt(s)
                else:
                    L[i, j] = s / L[j, j]
        sa = sb = 0.0
        for i in range(m):
            p, q = y[idx[i]], 1.0
            for k in range(i):
                p -= L[i, k] * a[k]
                q -= L[i, k] * b[k]
            a[i], b[i] = p / L[i, i], q / L[i, i]
        for i in range(m - 1, -1, -1):
            for k in range(i + 1, m):
                a[i] -= L[k, i] * a[k]
                b[i] -= L[k, i] * b[k]
            a[i] /= L[i, i]
            b[i] /= L[i, i]
            sa += a[i]
            sb += b[i]
        bias = sa / sb
        drop = False
        for i in range(m):
            w = a[i] - bias * b[i]
            if w * y[idx[i]] <= 0:
                on[idx[i]] = False
                drop = True
            a[i] = w
        if drop:
            continue
        u[:] = 0
        ok = True
        for i in range(m):
            u[idx[i]] = a[i]
            if abs(a[i]) >= C:
                ok = False
        if not ok:
            break
        add = False
        for t in range(n):
            if not on[t]:
                f = bias
                for i in range(m):
                    f += K[t, idx[i]] * a[i]
                if y[t] * f < 1 - 1e-6:
                    on[t] = True
                    add = True
        if not add:
            break
    if not ok:
        u[:] = 0


@nb.njit(fastmath=False)
def svm_dual(K, y, C, eps, alpha):
    """libsvm's C-SVC solver (SMO with second-order working sets, no shrinking) for a precomputed kernel. Written with
    u = y * alpha and v = -y * gradient, so each step reads two rows of K. Fills alpha, returns rho."""
    n = len(y)
    u, v, diag = np.zeros(n), y.copy(), np.empty(n)
    _start(K, y, C, u)
    for i in range(n):
        if u[i] != 0:
            for t in range(n):
                v[t] -= K[i, t] * u[i]
    lo, hi = np.empty(n), np.empty(n)
    for t in range(n):
        diag[t] = K[t, t]
        lo[t], hi[t] = (0.0, C) if y[t] > 0 else (-C, 0.0)
    for _ in range(100000):
        gmax, gmin, i = -np.inf, np.inf, -1
        for t in range(n):
            if u[t] < hi[t] and v[t] >= gmax:
                gmax, i = v[t], t
        j, best = -1, 0.0
        Ki, dii = K[i], diag[i]
        for t in range(n):
            if u[t] > lo[t]:
                if v[t] < gmin:
                    gmin = v[t]
                d = gmax - v[t]
                if d > 0:
                    q = dii + diag[t] - 2.0 * Ki[t]
                    if q <= 0:
                        q = 1e-12
                    o = d * d / q
                    if o >= best:
                        best, j = o, t
        if gmax - gmin < eps or j == -1:
            break
        q = dii + diag[j] - 2.0 * Ki[j]
        if q <= 0:
            q = 1e-12
        # u[i] rises and u[j] falls by the same step, cut at the box
        room_i, room_j = hi[i] - u[i], u[j] - lo[j]
        step = (gmax - v[j]) / q
        if step >= room_i and room_i <= room_j:
            step = room_i
            u[i], u[j] = hi[i], u[j] - step
        elif step >= room_j:
            step = room_j
            u[i], u[j] = u[i] + step, lo[j]
        else:
            u[i] += step
            u[j] -= step
        Kj = K[j]
        for t in range(n):
            v[t] -= step * (Ki[t] - Kj[t])
    ub, lb, s, nf = np.inf, -np.inf, 0.0, 0
    for t in range(n):
        alpha[t] = u[t] * y[t]
        if u[t] <= lo[t]:
            lb = max(lb, v[t])
        elif u[t] >= hi[t]:
            ub = min(ub, v[t])
        else:
            nf += 1
            s += v[t]
    return -(s / nf) if nf else -(ub + lb) / 2


@nb.njit(fastmath=True)
def decode_pair(a, b, n_iter, first, tol, seed, navg, cross):
    """Cross-temporal accuracy (training bin x test bin) between two sets of trials (trials x bins x channels).
    Returns the mean over all iterations and the mean over the first `first` iterations."""
    np.random.seed(seed)
    nt, nch = a.shape[1], a.shape[2]
    m = min(a.shape[0], b.shape[0]) // navg
    n = 2 * m
    n_test = int(math.ceil(n / 3.0 - 1e-9))
    n_train = n - n_test
    X = np.empty((n, nt, nch), np.float32)
    acc, early = np.zeros((nt, nt)), np.zeros((nt, nt))
    K, alpha = np.empty((n_train, n_train)), np.empty(n_train)
    y, w = np.empty(n_train), np.empty(nch, np.float32)
    for it in range(n_iter):
        for side in range(2):
            src = a if side == 0 else b
            p = np.random.permutation(src.shape[0])
            for g in range(m):
                r = g + side * m
                row = X[r].reshape(-1)
                row[:] = 0
                for q in range(navg):
                    tr = src[p[g * navg + q]].reshape(-1)
                    for c in range(nt * nch):
                        row[c] += tr[c]
                row *= np.float32(1.0 / navg)
        for t in range(nt):
            p = np.random.permutation(n)
            te, tr = p[:n_test], p[n_test:]
            npos = 0
            for i in range(n_train):
                y[i] = 1.0 if tr[i] < m else -1.0
                npos += y[i] > 0
                for j in range(i + 1):
                    s = np.float32(0)
                    u, v = X[tr[i], t], X[tr[j], t]
                    for c in range(nch):
                        s += u[c] * v[c]
                    K[i, j] = K[j, i] = s
            if npos == 0 or npos == n_train:
                rho, w[:] = (-1.0 if npos else 1.0), 0
            else:
                rho = svm_dual(K, y, 1.0, tol, alpha)
                w[:] = 0
                for i in range(n_train):
                    if alpha[i] > 0:
                        ay = np.float32(alpha[i] * y[i])
                        u = X[tr[i], t]
                        for c in range(nch):
                            w[c] += ay * u[c]
            lo, hi = (0, nt) if cross else (t, t + 1)
            for tt in range(lo, hi):
                good = 0
                for i in range(n_test):
                    s = np.float32(0)
                    u = X[te[i], tt]
                    for c in range(nch):
                        s += w[c] * u[c]
                    good += (s - rho > 0) == (te[i] < m)
                acc[t, tt] += good / n_test
        if it + 1 == first:
            early[:] = acc
    return acc / n_iter, early / max(first, 1)


@nb.njit(parallel=True)
def _decode_all(data, start, stop, ia, ib, seeds, n_iter, first, tol, navg, cross):
    k = len(ia)
    out = np.empty((k, 2, 100, 100), np.float32)
    for q in nb.prange(k):
        r = decode_pair(data[start[ia[q]]:stop[ia[q]]], data[start[ib[q]]:stop[ib[q]]], n_iter, first, tol,
                        seeds[q], navg, cross)
        out[q, 0], out[q, 1] = r[0], r[1]
    return out


def decode(sets, pairs, seeds, n_iter=100, tol=1e-3, first=10, navg=5, cross=True):
    """sets: one (binned trials, labels) per participant. seeds: one integer per pair (a claim's seed), from which
    each participant's own seed is drawn. Returns (participants, pairs, 100, 100) for all iterations and for the
    first ten (V1)."""
    rngs = [np.random.default_rng(s) for s in seeds]
    acc = np.empty((len(sets), len(pairs), 100, 100), np.float32)
    ten = np.empty_like(acc)
    for s, (x, lab) in enumerate(sets):
        order = np.argsort(lab, kind="stable")
        x, lab = np.ascontiguousarray(x[order].transpose(0, 2, 1)), lab[order]
        start, stop = np.searchsorted(lab, range(9)), np.searchsorted(lab, range(9), side="right")
        ia = np.array([p[0] for p in pairs])
        ib = np.array([p[1] for p in pairs])
        sd = np.array([r.integers(2 ** 31 - 1) for r in rngs])
        r = _decode_all(x, start, stop, ia, ib, sd, n_iter, first, tol, navg, cross)
        acc[s], ten[s] = r[:, 0], r[:, 1]
    return acc, ten


def smooth2d(x, n=5):
    """NeuroRA smooth_2d: moving average over n x n bins, cut at the edges. x: (..., bins, bins)."""
    k = np.ones(n)
    for ax in (-1, -2):
        num = ndimage.convolve1d(x.astype(float), k, axis=ax, mode="constant")
        den = ndimage.convolve1d(np.ones(x.shape[ax]), k, mode="constant")
        x = num / (den if ax == -1 else den[:, None])
    return x


def smooth1d(x, n=5):
    num = ndimage.convolve1d(x.astype(float), np.ones(n), axis=-1, mode="constant")
    return num / ndimage.convolve1d(np.ones(x.shape[-1]), np.ones(n), mode="constant")


def smooth_in_place(x):
    """The five-bin smoothing of the authors' hot-map scripts (V4): in place, so later bins use smoothed values."""
    x = x.copy()
    n = x.shape[-1]
    for t in range(n):
        x[..., t] = x[..., max(t - 2, 0):min(t + 3, n)].mean(-1)
    return x


# ---------------------------------------------------------------- cluster test

@nb.njit(parallel=True)
def _null_t(vals, level, n_perm, seeds):
    """For each cell, paired t of shuffled (values, chance) halves; summed later within clusters."""
    n, m = vals.shape
    out = np.empty((m, n_perm), np.float32)
    for c in nb.prange(m):
        np.random.seed(seeds[c])
        v = np.empty(2 * n)
        for p in range(n_perm):
            for i in range(n):
                v[i] = vals[i, c]
                v[n + i] = level
            s = ss = 0.0
            for i in range(2 * n - 1, 0, -1):
                j = np.random.randint(0, i + 1)
                v[i], v[j] = v[j], v[i]
            for i in range(n):
                d = v[i] - v[n + i]
                s += d
                ss += d * d
            var = (ss - s * s / n) / (n - 1)
            out[c, p] = (s / n) / math.sqrt(var / n) if var > 0 else 0.0
    return out


def cluster_test(x, level, p, seed, n_perm=5000, cluster_p=0.05, min_size=None):
    """One-sided (greater) cluster test of NeuroRA (M4). x: participants x bins, or participants x bins x bins.
    Returns the significant mask and a list of (cells, sum of t, cluster p). Values that are not numbers are refused: a
    comparison with them would be false everywhere and read as no cluster."""
    assert np.isfinite(x).all(), "undefined values"
    shape = x.shape[1:]
    if min_size is None:
        min_size = 2 if len(shape) == 1 else 4
    flat = x.reshape(len(x), -1).astype(float)
    sd = flat.std(0, ddof=1)
    t = np.where(sd > 0, (flat.mean(0) - level) / np.where(sd > 0, sd, 1) * math.sqrt(len(x)), 0)
    above = (stats.t.sf(t, len(x) - 1) < p).reshape(shape)
    lab, k = ndimage.label(above)
    sizes = np.bincount(lab.ravel(), minlength=k + 1)
    mask, found = np.zeros(shape, bool), []
    if not k:
        return mask, found
    # NeuroRA's one-dimensional labels leave out single bins; clusters below min_size are dropped after the test
    use = [c for c in range(1, k + 1) if sizes[c] >= 2]
    if not use:
        return mask, found
    cells = np.flatnonzero(np.isin(lab.ravel(), use))
    seeds = np.random.default_rng(seed).integers(2 ** 31 - 1, size=len(cells))
    member = lab.ravel()[cells]
    null = np.full(n_perm, -np.inf)
    sums = {c: np.zeros(n_perm) for c in use}
    for b in range(0, len(cells), 500):
        r = _null_t(flat[:, cells[b:b + 500]], float(level), n_perm, seeds[b:b + 500])
        for c in np.unique(member[b:b + 500]):
            sums[c] += r[member[b:b + 500] == c].sum(0)
    for c in use:
        null = np.maximum(null, sums[c])
    for c in use:
        obs = t[lab.ravel() == c].sum()
        pc = float((null >= obs).mean())
        if pc <= cluster_p and sizes[c] >= min_size:
            mask |= lab == c
            found.append((int(sizes[c]), float(obs), pc))
    return mask, found


@nb.njit(parallel=True)
def _null_clusters(maps, crit):
    """Largest sum of values over a cluster of neighbouring cells above crit, for each map (maps x rows x columns)."""
    out = np.zeros(len(maps))
    for q in nb.prange(len(maps)):
        m = maps[q]
        nr, nc = m.shape
        todo = m > crit
        stack = np.empty((nr * nc, 2), np.int32)
        best = 0.0
        for r in range(nr):
            for c in range(nc):
                if todo[r, c]:
                    todo[r, c] = False
                    stack[0, 0], stack[0, 1] = r, c
                    k, total = 1, 0.0
                    while k:
                        k -= 1
                        i, j = stack[k, 0], stack[k, 1]
                        total += m[i, j]
                        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                            a, b = i + di, j + dj
                            if 0 <= a < nr and 0 <= b < nc and todo[a, b]:
                                todo[a, b] = False
                                stack[k, 0], stack[k, 1] = a, b
                                k += 1
                    best = max(best, total)
        out[q] = best
    return out


def standard_cluster_test(x, level, p, seed, n_perm=5000, cluster_p=0.05, min_size=None):
    """The usual cluster test, a variant of M4: a participant's whole time course (or matrix) changes sign, and clusters
    are formed anew in each permutation. One-sided, with the same thresholds and smallest sizes as cluster_test."""
    shape = x.shape[1:]
    if min_size is None:
        min_size = 2 if len(shape) == 1 else 4
    d = x.reshape(len(x), -1).astype(float) - level
    n = len(d)
    crit = stats.t.isf(p, n - 1)

    def tval(m, s2):
        return m / np.sqrt(np.maximum(s2 - m * m, 1e-30) / (n - 1))

    s2 = (d ** 2).mean(0)
    signs = np.random.default_rng(seed).choice([-1.0, 1.0], size=(n_perm, n))
    grid = (1, shape[0]) if len(shape) == 1 else shape
    null = np.concatenate([_null_clusters(tval(signs[b:b + 500] @ d / n, s2).reshape(-1, *grid), crit)
                           for b in range(0, n_perm, 500)])
    t = tval(d.mean(0), s2).reshape(shape)
    lab, k = ndimage.label(t > crit)
    mask = np.zeros(shape, bool)
    for c in range(1, k + 1):
        on = lab == c
        if on.sum() >= min_size and (null >= t[on].sum()).mean() <= cluster_p:
            mask |= on
    return mask


def intervals(mask):
    """Significant intervals from 0 ms on, as (onset, offset) in ms: start of the first bin, end of the last."""
    m = np.r_[False, np.asarray(mask) & (BIN_START >= 0), False].astype(int)
    d = np.diff(m)
    return [(int(BIN_START[a]), int(BIN_START[b - 1] + 20)) for a, b in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1))]


def rule_w(iv, on, off, overlapping_only=False):
    """Rule W of the claims file, tolerance 10% of each reported time. iv: every significant interval after 0 ms. Onset
    is the start of the first and offset the end of the last; overlapping_only keeps the intervals that overlap the
    reported window. Returns (outcome, onset, offset)."""
    over = [(a, b) for a, b in iv if a < off and b > on]
    if overlapping_only:
        iv = over
    if not iv:
        return "not_reproduced", None, None
    a, b = iv[0][0], iv[-1][1]
    if not over:
        return "not_reproduced", a, b
    ok = abs(a - on) <= 0.1 * on + 1e-9 and abs(b - off) <= 0.1 * off + 1e-9
    return ("reproduced" if ok else "partially_reproduced"), a, b


ORDER = ["not_reproduced", "partially_reproduced", "reproduced"]


def weaker(*outcomes):
    return min(outcomes, key=ORDER.index)


def n_of(count, total):
    """Reproduced when all hold, not when none does, partly otherwise."""
    return "reproduced" if count == total else "partially_reproduced" if count else "not_reproduced"


# ---------------------------------------------------------------- seeds and whole-dataset steps

# The pairs whose decoding each claim is the first to use. All later claims use the same accuracies.
FIRST_USE = {
    "fig2a-new-immediate-faces": [("FN", "FI"), ("UN", "UI")],
    "fig2a-new-immediate-scrambled": [("SN", "SI")],
    "fig2a-new-delayed-familiar": [("FN", "FD")],
    "fig2a-new-delayed-none-unfamiliar-scrambled": [("UN", "UD"), ("SN", "SD")],
    "fig2a-immediate-delayed-above-chance": [("FI", "FD"), ("UI", "UD"), ("SI", "SD")],
}
WITHIN = [p for v in FIRST_USE.values() for p in v]
FIRST_USE["fig4a-fatigue-layer16"] = [(CONDITIONS[i], CONDITIONS[j]) for i, j in PAIRS
                                      if (CONDITIONS[i], CONDITIONS[j]) not in WITHIN]


def claim_seed(claim, k=0, run=0):
    """Seed of the k-th generator of a claim. run 1 to 4 are the four further seeds (docs/protocol.md, step 3)."""
    return zlib.crc32(f"lu-2023/{claim}".encode()) + k + 1000 * run


def decoding_seed(p, run=0):
    for claim, ps in FIRST_USE.items():
        if p in ps:
            return claim_seed(claim, ps.index(p), run)


def test_seed(claim, k=0, run=0):
    """Generators of the permutation tests come after those of the claim's decoding (and, for the first Figure 4
    claim, of the untrained network and its dropout)."""
    n = len(FIRST_USE.get(claim, [])) + (2 if claim == "fig4a-fatigue-layer16" else 0)
    return claim_seed(claim, n + k, run)


def _prep(args):
    return preprocess(*args)


def preprocess_all(files, keep=FILTERS, workers=4):
    ctx = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(workers, mp_context=ctx) as ex:
        return list(ex.map(_prep, [(files, s, keep) for s in SUBJECTS]))


def authors_all(keep_full=True):
    from concurrent.futures import ThreadPoolExecutor
    index = authors_index()
    with ThreadPoolExecutor(3) as ex:
        return list(ex.map(lambda k: authors_epochs(k, index, keep_full), range(18)))
