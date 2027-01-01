"""Loading and EEG/behaviour measures for Gherman & Philiastides (2018) on OpenNeuro ds002739, snapshot 1.0.0.

Every file is read from the archive at the address pinned to that snapshot, into memory.
Where a parameter comes from is said beside it: "claims" is the opening comment of
claims/gherman-2018.yaml (M1 to M9, O1 to O14, which cite the paper), "Methods" is the paper.
"""
import hashlib
import io
import struct
import time
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
import scipy.io as sio
from scipy import fft, signal, stats
from scipy.signal.windows import dpss

DATASET, SNAPSHOT = "ds002739", "1.0.0"       # OPENNEURO:ds002739, doi:10.18112/openneuro.ds002739.v1.0.0
SUBJECTS = range(1, 25)
RUNS = (1, 2)
DRYAD = "https://zenodo.org/api/records/4976944/files/data_and_code.zip/content"   # doi:10.5061/dryad.3dn0045
DRYAD_MD5 = "4148018b45952762b712cdd67981e0f1"

# electrode order of additional_files/electrode_info.elp (read by `electrodes`)
CENTRES = np.arange(-100, 1001, 10)           # window centres, ms (claims M4)
HALF = 30                                     # half of the 60 ms window (claims M4)
PRE, POST = 600, 1100                         # samples kept before and after an event, at 1000 Hz


def _get(url, headers=None, tries=6):
    for k in range(tries):
        try:
            r = requests.get(url, headers=headers, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(3 * 2 ** k)


def snapshot_files():
    """Table of the snapshot's files: size, id (checksum) and the address pinned to the snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
         % (DATASET, SNAPSHOT))
    for k in range(6):
        try:
            r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
            r.raise_for_status()
            f = pd.DataFrame(r.json()["data"]["snapshot"]["files"])
            break
        except (requests.RequestException, KeyError, TypeError):
            if k == 5:
                raise
            time.sleep(3 * 2 ** k)
    f["url"] = f.urls.str[0]
    return f.set_index("filename")


def path(kind, s, r):
    sub, run = f"sub-{s:02d}", f"run-{r:02d}"
    return {"eeg": f"{sub}/EEG/EEG_data_{sub}_{run}.mat", "eegev": f"{sub}/EEG/EEG_events_{sub}_{run}.mat",
            "bold": f"{sub}/func/{sub}_task-main_{run}_bold.nii.gz",
            "ev": f"{sub}/func/{sub}_task-main_{run}_events.tsv"}[kind]


def electrodes(files):
    """Electrode names in channel order. The file separates its lines with carriage returns."""
    txt = _get(files.url["additional_files/electrode_info.elp"]).decode()
    return [ln.split()[0] for ln in txt.replace("\r", "\n").split("\n") if ln.strip()]


def load_events(files):
    """{(subject, run): (EEG events dict, fMRI events table)} for all 48 runs."""
    def one(a):
        e = sio.loadmat(io.BytesIO(_get(files.url[path("eegev", *a)])), squeeze_me=True)
        e = {k: np.atleast_1d(v) for k, v in e.items() if k[0] != "_"}
        return a, (e, pd.read_csv(io.BytesIO(_get(files.url[path("ev", *a)])), sep="\t"))
    with ThreadPoolExecutor(12) as p:
        return dict(p.map(one, [(s, r) for s in SUBJECTS for r in RUNS]))


def trials(events):
    """One row per valid trial of every subject, with the position (1 to 160) in the run and the two clocks."""
    rows = []
    for (s, r), (e, t) in events.items():
        g = t.groupby("trial_type")
        dot, rat = (g.get_group(k).onset.values for k in ("dot_stim_validtrials", "rating_stim_validtrials"))
        pos = np.setdiff1d(np.arange(1, 161), e["excludedtrials"])
        rows.append(pd.DataFrame(dict(
            subject=s, run=r, trial=pos, direction=np.where(e["dotdirection"] == 180, 1, 2), choice=e["choice"].astype(int),
            accuracy=e["accuracy"].astype(int), RT=e["RT"].astype(float), rating=e["confidence"].astype(int),
            tstim=e["tstim"].astype(int), tconf_file=e["tconf"].astype(int), dot_onset=dot, rating_onset=rat,
            # rating prompt on the EEG clock: stimulus plus the interval in the fMRI events (tconf is broken in most files)
            tprompt=e["tstim"].astype(int) + np.round(1000 * (rat - dot)).astype(int))))
    return pd.concat(rows, ignore_index=True)


# --------------------------------------------------------------------------------------------------------------- EEG

def _array_header(b):
    """Class, dims, name and header length of a MAT-5 matrix element whose tag starts at b[0]."""
    cls = struct.unpack("<I", b[16:20])[0] & 255
    dims = struct.unpack("<ii", b[32:40])
    a, c = struct.unpack("<HH", b[40:44])
    if c:                                    # small element: the name sits in the tag
        return cls, dims, b[44:44 + c].decode(), 48
    n = struct.unpack("<I", b[44:48])[0]
    return cls, dims, b[48:48 + n].decode(), 48 + (n + 7) // 8 * 8


def _stream(url, size, part=16 << 20, ahead=10):
    with ThreadPoolExecutor(ahead) as p:
        todo = [(a, min(a + part, size)) for a in range(0, size, part)]
        for k in range(0, len(todo), ahead):
            yield from p.map(lambda ab: _get(url, {"Range": f"bytes={ab[0]}-{ab[1] - 1}"}), todo[k:k + ahead])


def read_eeg(files, s, r, onsets, pre=PRE, post=POST, slow=None):
    """Epochs (events x channels x samples, float32) around each list of sample numbers in `onsets`.

    The file holds a struct whose field Y is channels x samples in float64. It is decompressed as it arrives
    and only the epochs are kept. tstim counts samples from 1 (Matlab). Returns epochs, samples in the recording and
    the numbers (from 1) of the excluded channels. A list given as `slow` receives the recording averaged in
    blocks of 20 samples (50 Hz).
    """
    f = path("eeg", s, r)
    size = int(files["size"][f])
    raw, dec, head, out = b"", zlib.decompressobj(), b"", None
    left, epochs, done, nleft = None, None, 0, None
    starts = [np.asarray(o) - 1 - pre for o in onsets]
    tail = b""
    for part in _stream(files.url[f], size):
        if left is None:
            raw, left = part[136:], struct.unpack("<I", part[132:136])[0]
        else:
            raw = part
        cut, rest = raw[:left], raw[left:]
        left -= len(cut)
        tail += rest
        chunk = dec.decompress(cut) if cut else b""
        if epochs is None:
            head += chunk
            _, _, name, q = _array_header(head)
            assert name == "EEGdata"
            flen, nb = struct.unpack("<I", head[q + 4:q + 8])[0], struct.unpack("<I", head[q + 12:q + 16])[0]
            fields = [head[q + 16 + i:q + 16 + i + flen].split(b"\0")[0] for i in range(0, nb, flen)]
            q += 16 + (nb + 7) // 8 * 8
            for _ in range(fields.index(b"Y")):                             # step over the small fields before Y
                q += 8 + struct.unpack("<I", head[q + 4:q + 8])[0]
            _, (nch, ns), _, h = _array_header(head[q:])
            ty, nb = struct.unpack("<II", head[q + h:q + h + 8])
            assert ty == 9 and nb == nch * ns * 8
            epochs = [np.full((len(a), pre + post, nch), np.nan, "f4") for a in starts]
            nleft, chunk, head = nb, head[q + h + 8:], b""
        take = (head + chunk)[:nleft - done * nch * 8]
        k = len(take) // (nch * 8)
        k = k if done + k == ns else k // 20 * 20
        block = np.frombuffer(take[:k * nch * 8], "<f8").reshape(k, nch)
        for a, x in zip(starts, epochs):
            for i in np.flatnonzero((a < done + k) & (a + pre + post > done)):
                lo, hi = max(a[i], done), min(a[i] + pre + post, done + k)
                x[i, lo - a[i]:hi - a[i]] = block[lo - done:hi - done]
        if slow is not None and k >= 20:
            slow.append(block[:k // 20 * 20].reshape(-1, 20, nch).mean(1).astype("f4"))
        done += k
        head = take[k * nch * 8:]
    assert done == ns
    excl = sio.loadmat(io.BytesIO(b"MATLAB 5.0 MAT-file".ljust(124) + b"\0\1IM" + tail))["excludedchannels"].ravel()
    return [x.transpose(0, 2, 1) for x in epochs], ns, excl.astype(int)


def subject_epochs(files, tr, s, eeg_from=None, slow=None):
    """Stimulus and prompt locked epochs of a subject's valid trials, both runs, on the channels both runs keep.
    `eeg_from`: the subject label under which this subject's EEG is filed, when it is not its own.
    `slow`: a dict that receives {(label, run): recording at 50 Hz, time x channels}."""
    parts, chans, info, src = [], [], [], eeg_from or s
    for r in RUNS:
        t = tr[(tr.subject == s) & (tr.run == r)]
        keep = None if slow is None else []
        ep, ns, excl = read_eeg(files, src, r, [t.tstim.values, t.tprompt.values], slow=keep)
        if slow is not None:
            slow[src, r] = np.concatenate(keep)
        ch = np.setdiff1d(np.arange(1, 65), excl)
        assert len(ch) == ep[0].shape[1], (s, r, ch.size, ep[0].shape)
        parts.append(ep)
        chans.append(ch)
        info.append(dict(subject=s, filed_as=src, run=r, samples=ns, excluded=[int(c) for c in excl]))
    both = np.intersect1d(*chans)
    stim, prompt = (np.concatenate([p[k][:, np.isin(c, both)] for p, c in zip(parts, chans)]) for k in (0, 1))
    return stim, prompt, both, info


def match_events(rec, events):
    """How strongly a recording (50 Hz, time x channels) answers to each run's stimulus onsets.

    1 to 10 Hz, 20 leading components, whitened and clipped at 4 SD. For each lag from -60 to 60 s the squared mean
    response in the 0.8 s that follow is compared with all lags. Returns {(subject, run): (z at lag 0, highest z, its lag)}.
    A check of the registry, not a method of the paper; the settings are ordinary ones."""
    x = signal.sosfiltfilt(signal.butter(3, [1, 10], "band", fs=50, output="sos"), rec.T, axis=1)
    v = np.linalg.eigh(x @ x.T)[1][:, ::-1][:, :20]
    x = v.T @ x
    x = np.clip(x / x.std(1, keepdims=True), -4, 4)
    n = x.shape[1]
    N = fft.next_fast_len(2 * n, real=True)
    F, out = fft.rfft(x, N, axis=1), {}
    for key, (e, _) in events.items():
        i = np.round(e["tstim"].astype(float) / 20).astype(int)
        i = i[i < n]
        h = np.zeros(N)
        h[i] = 1
        c = fft.irfft(F * np.conj(fft.rfft(h)), N, axis=1)
        g = (np.concatenate([c[:, -3000:], c[:, :3040]], 1) ** 2).mean(0) / len(i)
        g = np.convolve(g, np.ones(40) / 40, "valid")[:6000]
        z = (g - g.mean()) / g.std()
        out[key] = float(z[3000]), float(z.max()), (int(z.argmax()) - 3000) / 50
    return out


def baseline(x, ref=None):
    """Subtract the mean of the 100 ms before the event (Methods, EEG data processing), of `ref` when given."""
    b = (x if ref is None else ref)[:, :, PRE - 100:PRE].mean(2, keepdims=True)
    return x - b


# ----------------------------------------------------------------------------------------------------------- decoder

def signal_space(*epochs):
    """Orthonormal basis (channels x rank) of the directions in which the EEG varies. The authors' cleaning projected
    components out of the data, so the deposited channels are linearly dependent: some directions hold nothing but the
    rounding error of single precision, eight orders below the largest. A decoder without penalty gives these weights of
    about 1e5, and its output then carries the rounding error. Taking them out leaves the regression as it is defined.
    Directions below 1e-5 of the largest singular value go; the smallest kept one is above 1e-3 (the notebook prints both)."""
    C = 0
    for x in epochs:
        for a in range(0, len(x), 50):
            v = x[a:a + 50].transpose(1, 0, 2).reshape(x.shape[1], -1).astype(float)
            C = C + v @ v.T
    e, V = np.linalg.eigh(C)
    sv = np.sqrt(np.maximum(e, 0) / e[-1])
    keep = sv > 1e-5
    return V[:, keep], int(keep.sum()), float(sv[~keep].max(initial=0)), float(sv[keep].min())


def project(x, V):
    return np.stack([(V.T @ e).astype("f4") for e in x])


def confidence_groups(rating, reading="a", floor=50):
    """1 Low, 2 Medium, 3 High (claims M3). Reading a: ratings 1 to 3 and 7 to 9; b: the three lowest and three
    highest the subject used. Neighbouring ratings are added until a group has 50 trials."""
    used = np.unique(rating)
    lo, hi = (3, 7) if reading == "a" else (used[2], used[-3])
    while (rating <= lo).sum() < floor:
        lo += 1
    while (rating >= hi).sum() < floor:
        hi -= 1
    assert lo < hi
    return np.where(rating <= lo, 1, np.where(rating >= hi, 3, 2))


def auc(y, lab):
    """Area under the ROC curve; y (trials, ...) and boolean labels."""
    r = stats.rankdata(y, axis=0)
    n1 = lab.sum()
    return (r[lab].sum(0) - n1 * (n1 + 1) / 2) / (n1 * (len(lab) - n1))


SEPARABLE = 1e-3                              # mean loss at which trials count as separated


def _irls(X, y, lam=0.0, w=None, iters=60, tol=1e-6):
    """Logistic regression by iteratively reweighted least squares; X has a last column of ones.
    `lam` is a ridge penalty on the weights (not the constant). A step that lowers the likelihood is halved.
    Not converged: the weights still grow after `iters` steps, the Hessian is singular, or the trials are separable. In
    separable trials no finite solution exists: the likelihood climbs for ever while the weights grow. The fit is then
    stopped when the mean loss per example is below 1e-3 (a standard choice), so that every such fit has a like scale.
    Returns weights, Hessian, probabilities, converged."""
    w = np.zeros(X.shape[1]) if w is None else w.copy()
    pen = np.full(X.shape[1], lam)
    pen[-1] = 0
    sgn = 2 * y - 1
    sig = lambda z: 1 / (1 + np.exp(-np.clip(z, -500, 500)))
    cost = lambda z, w: np.logaddexp(0, -sgn * z).sum() + 0.5 * (pen * w * w).sum()
    z = X @ w
    c, ok = cost(z, w), False
    for _ in range(iters):
        p = sig(z)
        H = (X * (p * (1 - p))[:, None]).T @ X + np.diag(pen)
        try:
            step = np.linalg.solve(H, X.T @ (y - p) - pen * w)
        except np.linalg.LinAlgError:
            break
        for _ in range(30):
            z1 = X @ (w + step)
            c1 = cost(z1, w + step)
            if c1 <= c + 1e-9:
                break
            step = step / 2
        w, z, c = w + step, z1, c1
        if c <= SEPARABLE * len(y):
            break
        if np.abs(step).max() < tol * max(1, np.abs(w).max()):
            ok = True
            break
    p = sig(z)
    return w, (X * (p * (1 - p))[:, None]).T @ X + np.diag(pen), p, ok


def fit_window(x, lab, average=False, ridge=False, steps=3, settled=0.02):
    """Decoder of one window. x: trials x channels x samples (High and Low only), lab True for High.

    average False (claims O4a): every sample is a training example, a trial's y is the mean over the window.
    average True (O4b): the window is averaged first. ridge (O3b): the smallest penalty of 0, 1e-8, 1e-7, ...
    (times the mean channel variance times the number of examples) with which the fit and every fold converge.
    Leave-one-trial-out weights. average True: every fold is refitted until it converges (`loo_refit`), since with about
    as many weights as trials the folds can lie far from the full fit. average False, with 60 times as many examples:
    Newton steps from the full fit with the trial's samples taken out, `steps` of them; the first uses the exact gradient
    and Hessian without that trial. A fold whose y still moves by `settled` or more in the last step is refitted with
    damped steps until it converges. The notebook compares these with refitting (`loo_exact`).
    Returns weights (channels, constant), LOO weights (trials x same), converged (the fit and, if refitted, every fold).
    """
    n, c, t = x.shape
    if average:
        x, t = x.mean(2, keepdims=True), 1
    S = np.concatenate([x, np.ones((n, 1, t), x.dtype)], 1).transpose(0, 2, 1).astype(float)      # trials, samples, ch+1
    X, y = S.reshape(n * t, c + 1), np.repeat(lab.astype(float), t)
    if average:
        base = X[:, :-1].var(0).mean() * len(X)
        for lam in [0.0] + [base * 10.0 ** k for k in range(-8, 3)] * ridge:
            w, _, _, ok = _irls(X, y, lam)
            W, good = loo_refit(X, y, lam, w if ok else None)
            ok = ok and bool(good.all())
            if ok:
                break
        return w, W, ok
    lam = 0.0
    w, H, p, ok = _irls(X, y)
    pen = np.full(c + 1, lam)
    pen[-1] = 0
    Y = lab.astype(float)[:, None]
    W, d = np.repeat(w[None], n, 0), np.zeros((n, c + 1))
    P = p.reshape(n, t)
    V = P * (1 - P)
    Hi = H[None] - np.matmul((S * V[..., None]).transpose(0, 2, 1), S)
    g = X.T @ (y - p) - pen * w - np.einsum("its,it->is", S, Y - P)
    try:
        W = W + np.linalg.solve(Hi, g[..., None])[..., 0]
        Xf, yf = X.astype("f4"), y.astype("f4")
        for _ in range(steps - 1):          # a chord step: the gradient at the new weights (in single precision), Hessian kept
            R = yf - 1 / (1 + np.exp(-np.clip(W.astype("f4") @ Xf.T, -80, 80)))               # folds x samples
            own = np.einsum("iit->it", R.reshape(n, n, t))
            G = R @ Xf - np.einsum("its,it->is", S, own) - pen * W
            d = np.linalg.solve(Hi, G[..., None])[..., 0]
            W = W + d
    except np.linalg.LinAlgError:
        d = np.full_like(W, np.inf)
    moved = np.abs(np.einsum("ij,ij->i", S.mean(1), d))
    for i in np.flatnonzero(~(moved < settled)):                            # a fold without an outlying trial can diverge
        k = np.ones(len(X), bool)
        k[i * t:(i + 1) * t] = False
        W[i] = _irls(X[k], y[k], w=w)[0]
    return w, W, ok


def loo_refit(X, y, lam=0.0, start=None, iters=60, tol=1e-6):
    """Leave-one-out weights by refitting every fold until it converges: `_irls`, with the same damping and stopping rules,
    done for all folds at once. X: trials x (channels + 1). start: weights to begin from, when the full fit converged (the
    optimum is the same, reached sooner). Returns weights (folds x channels + 1) and, per fold, whether
    it converged (False: its training trials are separable)."""
    n, c = X.shape
    a, b = np.triu_indices(c)
    XX = X[:, a] * X[:, b]
    sgn, pen = 2 * y - 1, np.full(c, lam)
    pen[-1] = 0
    keep = 1.0 - np.eye(n)                                                  # fold f leaves trial f out
    W, ok, go, C = np.zeros((n, c)), np.zeros(n, bool), np.arange(n), np.full(n, (n - 1) * np.log(2))
    cost = lambda W, f: (np.logaddexp(0, -sgn * (W @ X.T)) * keep[f]).sum(1) + 0.5 * (pen * W * W).sum(1)
    if start is not None:
        W[:] = start
        C = cost(W, go)
    for _ in range(iters):
        P = 1 / (1 + np.exp(-np.clip(W[go] @ X.T, -500, 500)))
        h = (P * (1 - P) * keep[go]) @ XX
        H = np.empty((len(go), c, c))
        H[:, a, b] = h
        H[:, b, a] = h
        H[:, np.arange(c), np.arange(c)] += pen + 1e-12
        step = np.linalg.solve(H, (((y - P) * keep[go]) @ X - pen * W[go])[..., None])[..., 0]
        todo = np.arange(len(go))
        c1 = np.empty(len(go))
        for _ in range(30):                                                  # halve the steps that raise the loss
            c1[todo] = cost(W[go[todo]] + step[todo], go[todo])
            todo = todo[c1[todo] > C[go[todo]] + 1e-9]
            if len(todo) == 0:
                break
            step[todo] /= 2
        W[go], C[go] = W[go] + step, c1
        apart = c1 <= SEPARABLE * (n - 1)
        done = ~apart & (np.abs(step).max(1) < tol * np.maximum(1, np.abs(W[go]).max(1)))
        ok[go[done]] = True
        go = go[~(apart | done)]
        if len(go) == 0:
            break
    return W, ok


def loo_exact(x, lab):
    """The check of fit_window: leave-one-trial-out y of the sample-wise decoder, each fold refitted with all its samples
    until it converges, from the weights of the full fit (the optimum does not depend on the start)."""
    n = len(x)
    S = np.concatenate([x, np.ones((n, 1, x.shape[2]))], 1).transpose(0, 2, 1).astype(float)
    X, y = S.reshape(-1, S.shape[2]), np.repeat(lab.astype(float), S.shape[1])
    w0, out = _irls(X, y)[0], np.empty(n)
    for i in range(n):
        k = np.ones(len(X), bool)
        k[i * S.shape[1]:(i + 1) * S.shape[1]] = False
        out[i] = S[i].mean(0) @ _irls(X[k], y[k], w=w0)[0]
    return out


DECODERS = {"samples": dict(average=False), "mean": dict(average=True), "mean, ridge": dict(average=True, ridge=True)}
# samples = O4a (O3a and O3b agree when it converges); mean = O4b with O3a; mean, ridge = O4b with O3b


def _out(L, m):
    return (L[:, :-1] * m).sum(1) + L[:, -1]


def az_curve(x, rating_groups, known=None, **how):
    """Leave-one-trial-out Az in every window, and in which windows the fit or a fold did not converge.
    x: baselined epochs in the signal space. known: the same two of the decoder without penalty, which a ridge penalty
    changes only where that one did not converge."""
    hl = rating_groups != 2
    lab, z, bad = rating_groups[hl] == 3, np.full(len(CENTRES), np.nan), np.zeros(len(CENTRES), bool)
    xh = x[hl]
    for k, c in enumerate(CENTRES):
        if known is not None and not known[1][k]:
            z[k] = known[0][k]
            continue
        w = xh[:, :, PRE + c - HALF:PRE + c + HALF]
        _, L, ok = fit_window(w, lab, **how)
        z[k], bad[k] = auc(_out(L, w.mean(2)), lab), not ok
    return z, bad


def loo_check(x, groups, centres):
    """Az and largest difference in y between fit_window and refitting every fold, at some windows."""
    hl = groups != 2
    lab, o = groups[hl] == 3, []
    for c in centres:
        w = x[hl][:, :, PRE + c - HALF:PRE + c + HALF]
        a, b = _out(fit_window(w, lab)[1], w.mean(2)), loo_exact(w, lab)
        o.append((int(c), float(auc(a, lab)), float(auc(b, lab)), float(np.abs(a - b).max()), float(b.std())))
    return o


def at_window(x, groups, centre, sensors, **how):
    """Decoder at one window. x: epochs in the signal space; sensors: the same at the channels. Returns y of every trial, out-of-sample y (O8 a and b), forward model, Az, converged."""
    hl = groups != 2
    lab = groups[hl] == 3
    w = x[:, :, PRE + centre - HALF:PRE + centre + HALF].astype(float)
    m = w.mean(2)
    W, L, ok = fit_window(w[hl], lab, steps=6, settled=0.001, **how)
    y = m @ W[:-1] + W[-1]
    ya, yb = y.copy(), (m @ L[:, :-1].T + L[:, -1]).mean(1)
    ya[hl] = yb[hl] = _out(L, m[hl])
    # forward model a = Xy/(y'y) (Methods, equation 2), over the trials and samples of the window
    yt = np.einsum("nct,c->nt", w[hl] if not how.get("average") else m[hl][:, :, None], W[:-1]) + W[-1]
    X = sensors[:, :, PRE + centre - HALF:PRE + centre + HALF][hl].astype(float)
    X = X.mean(2, keepdims=True) if how.get("average") else X
    a = np.einsum("nct,nt->c", X, yt) / (yt ** 2).sum()
    return dict(y=y, oos_a=ya, oos_b=yb, forward=a, az=float(auc(ya[hl], lab)), ok=ok, centre=int(centre))


GROUP_RT = 994                                 # mean over the 24 subjects of the mean RT, ms (claim behaviour-rt-accuracy)


def peak(z, mean_rt, reading="a"):
    """Centre of the highest-Az window. Claims O5: a, the window ends 100 ms or more before the subject's mean RT; b, its
    centre does. Two more, because the Figure 2 legend says "ending, on average, at least 100 ms" before the mean RTs,
    which can be a condition on the group: c, one limit for all subjects, the window ends 100 ms or more before the mean
    over subjects of the mean RT; d, no limit within the 1000 ms analysed (the average is then looked at, not imposed).
    Windows centred before the stimulus are left out."""
    limit = {"a": mean_rt - 100 - HALF, "b": mean_rt - 100, "c": GROUP_RT - 100 - HALF, "d": np.inf}[reading]
    ok = (CENTRES >= 0) & (CENTRES <= limit)
    return int(CENTRES[ok][np.nanargmax(z[ok])])


def alpha_power(x, chans, names, sites=("O", "PO")):
    """Prestimulus alpha per trial in dB (claims M8): 8 to 12 Hz, -500 to -100 ms, two Slepian tapers for +/- 4 Hz,
    at the occipitoparietal sensor with the highest mean power. The epoch is demeaned (FieldTrip's default) and
    padded to 1 s, a standard choice. dB relative to the mean over trials (O13)."""
    e = x[:, :, PRE - 500:PRE - 100].astype(float)
    e = e - e.mean(2, keepdims=True)
    tap = dpss(400, 0.4 * 4, 2)
    p = np.mean([np.abs(np.fft.rfft(e * t, 1000, axis=2)[:, :, 8:13]) ** 2 for t in tap], axis=(0, 3))
    pick = [k for k, c in enumerate(chans) if names[c - 1].rstrip("0123456789z") in sites]
    best = pick[int(np.argmax(p[:, pick].mean(0)))]
    return 10 * np.log10(p[:, best] / p[:, best].mean()), names[chans[best] - 1]


def shuffle_threshold(x, groups, centre, rng, n=500):
    """99th percentile of the leave-one-out Az with shuffled labels at one window (Methods, Single-trial EEG analysis)."""
    hl = groups != 2
    lab = groups[hl] == 3
    w = x[hl][:, :, PRE + centre - HALF:PRE + centre + HALF]
    m, z = w.mean(2), []
    for _ in range(n):
        q = rng.permutation(lab)
        z.append(auc(_out(fit_window(w, q, steps=1)[1], m), q))
    return float(np.quantile(z, 0.99))


EEG_FILED_AS = {2: 1}      # finding eeg-files-misassigned: subject 2's EEG is in the files named sub-01
NO_EEG = (1,)              # and subject 1's EEG is nowhere: the files named sub-02 repeat sub-03's
READINGS = [(g, d, w) for g in "ab" for d in DECODERS for w in "abcd"]    # O2, O3 with O4, O5
MAIN = ("a", "samples", "a")


def subject_eeg(files, tr, s, names, events=None, full=True, seed=None, centre=None):
    """All EEG results of one subject, small enough to keep. full: every reading, the prompt-locked curves and the
    shuffled threshold; otherwise MAIN and the other peak rules only. centre: a further window to evaluate (a variant)."""
    slow = {} if events is not None else None
    x, q, ch, info = subject_epochs(files, tr, s, EEG_FILED_AS.get(s), slow)
    u = tr[tr.subject == s]
    out = dict(subject=s, chans=ch, info=info, peak_abs=np.abs(x).max((1, 2)))
    if slow is not None:
        out["match"] = {k: match_events(v, events) for k, v in slow.items()}
    out["alpha"], out["alpha_site"] = alpha_power(x, ch, names)
    out["alpha_b"], out["alpha_b_site"] = alpha_power(x, ch, names, ("O", "PO", "P"))
    qa, qb = baseline(q, x), baseline(q)
    x = baseline(x)
    out["erp"] = x.mean(0)[:, PRE - 100:].astype("f4")
    V, *out["rank"] = signal_space(x, qa, qb)
    sensors, x, qa, qb = x, project(x, V), project(qa, V), project(qb, V)
    groups = {g: confidence_groups(u.rating.values, g) for g in "ab"}
    out["groups"], out["az"], out["bad"], out["fit"], out["az_prompt"] = groups, {}, {}, {}, {}
    same, prompt = np.array_equal(groups["a"], groups["b"]), {}
    for g, d, w in (READINGS if full else [MAIN] + [("a", "samples", w) for w in "bcd"]):
        how = DECODERS[d]
        if (g, d) not in out["az"]:
            if g == "b" and same:
                for k in ("az", "bad"):
                    out[k][g, d] = out[k]["a", d]
            else:
                known = (out["az"][g, "mean"], out["bad"][g, "mean"]) if d == "mean, ridge" else None
                out["az"][g, d], out["bad"][g, d] = az_curve(x, groups[g], known, **how)
            if full:
                for b, e in (("a", qa), ("b", qb)):
                    if g == "b" and same:
                        out["az_prompt"][g, d, b] = out["az_prompt"]["a", d, b]
                        continue
                    known = prompt[g, "mean", b] if d == "mean, ridge" else None
                    prompt[g, d, b] = az_curve(e, groups[g], known, **how)
                    out["az_prompt"][g, d, b] = prompt[g, d, b][0]
        out["fit"][g, d, w] = at_window(x, groups[g], peak(out["az"][g, d], u.RT.mean(), w), sensors, **how)
    if centre is not None:
        out["other"] = at_window(x, groups["a"], centre, sensors, **DECODERS["samples"])
    if full:
        out["loo"] = loo_check(x, groups["a"], [out["fit"][MAIN]["centre"], 100, 500, 900])
        out["threshold"] = shuffle_threshold(x, groups["a"], out["fit"][MAIN]["centre"], np.random.default_rng(seed + s))
    return out


# ------------------------------------------------------------------------------------------------ deposited values, tests

def deposit():
    """The authors' Dryad deposit (doi:10.5061/dryad.3dn0045, open copy at Zenodo 4976944), checked by md5, in memory."""
    b = _get(DRYAD)
    assert hashlib.md5(b).hexdigest() == DRYAD_MD5
    return zipfile.ZipFile(io.BytesIO(b))


def deposited_subjects(z):
    d = sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")), squeeze_me=True, struct_as_record=False)["DATA"]
    return dict(zip(SUBJECTS, d))


def corr(x, y, kind="pearson"):
    return float((stats.pearsonr if kind == "pearson" else stats.spearmanr)(x, y)[0])


def lag_r2(v, tr, reading="a", lags=5):
    """R2 of the regression of each value on the five before it (claims O9), and the adjusted R2."""
    X, y = [], []
    v, run, pos = np.asarray(v, float), tr.run.values, tr.trial.values
    for i in range(lags, len(v)):
        if reading == "a" and not (run[i - lags] == run[i] and pos[i] - pos[i - lags] == lags):
            continue
        if reading == "b" and run[i - lags] != run[i]:
            continue
        X.append(v[i - lags:i])
        y.append(v[i])
    X, y = np.c_[np.ones(len(X)), np.array(X)], np.array(y)
    e = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    r2 = 1 - (e ** 2).sum() / ((y - y.mean()) ** 2).sum()
    return float(r2), float(1 - (1 - r2) * (len(y) - 1) / (len(y) - lags - 1)), len(y)


def identical_blocks(v, tr, kind="pearson"):
    """Correlation between trial k of run 1 and trial k of run 2, both valid."""
    a, b = (pd.Series(np.asarray(v, float)[(tr.run == r).values], tr.trial[tr.run == r]) for r in RUNS)
    a, b = a.align(b, join="inner")
    return corr(a, b, kind)


def p_repeat(y, tr, which, rng, bins="a", pair="i", equal="1", draws=500):
    """Probability that the next choice is the same, after low, medium and high y (claims fig2g-repeat-same-direction).

    which: next stimulus in the same direction, opposite, or all. bins a: thirds of all valid trials; b: thirds of the
    trials that enter. pair i: adjacent presented trials; ii: consecutive valid ones. equal 1: correct and error trials
    made equal among those that enter; 2: among all trials of the bin, before the direction is taken into account."""
    y, run, pos = np.asarray(y), tr.run.values, tr.trial.values
    ch, di, ac = tr.choice.values, tr.direction.values, tr.accuracy.values == 1
    nxt = np.r_[run[1:] == run[:-1], False]
    if pair == "i":
        nxt &= np.r_[pos[1:] - pos[:-1] == 1, False]
    rep, same = np.r_[ch[1:] == ch[:-1], False], np.r_[di[1:] == di[:-1], False]
    enter = nxt & {"same": same, "opposite": ~same, "all": np.ones(len(y), bool)}[which]
    pool = np.flatnonzero(enter) if bins == "b" else np.arange(len(y))
    out = []
    for part in np.array_split(pool[np.argsort(y[pool], kind="stable")], 3):
        base = part[enter[part]] if equal == "1" else part
        c, e = base[ac[base]], base[~ac[base]]
        k = min(len(c), len(e))
        if k == 0:
            out.append(np.nan)
            continue
        few, many = (c, e) if len(c) == k else (e, c)
        p = []
        for _ in range(draws):
            s = np.r_[few, rng.permutation(many)[:k]]
            s = s[enter[s]]
            p.append(rep[s].mean() if len(s) else np.nan)
        out.append(np.nanmean(p))
    return out


def rm_anova(m):
    """One-way repeated measures ANOVA of subjects x levels: F, p, degrees of freedom."""
    m = np.asarray(m, float)
    m = m[np.isfinite(m).all(1)]
    n, k = m.shape
    ssc = n * ((m.mean(0) - m.mean()) ** 2).sum()
    e = ((m - m.mean(0) - m.mean(1, keepdims=True) + m.mean()) ** 2).sum()
    f = (ssc / (k - 1)) / (e / ((n - 1) * (k - 1)))
    return float(f), float(stats.f.sf(f, k - 1, (n - 1) * (k - 1))), (k - 1, (n - 1) * (k - 1))


def logit_slope(y, acc, z=False):
    y = np.asarray(y, float)
    if z:
        y = (y - y.mean()) / y.std(ddof=1)
    return float(_irls(np.c_[y, np.ones(len(y))], np.asarray(acc, float))[0][0])
