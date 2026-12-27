"""Loading, cleaning and measures for Zenodo record 1158410 (Hjortkjaer et al. 2018).

DATA.zip holds one MATLAB file per subject: 40 trials of 70 channels at 128 Hz (64 scalp, two
mastoids, three EOG, one speech envelope), raw except for the resampling. `load_all` streams the
zip once, checks its MD5, and reduces each subject in a worker process to what the claims need:
band power in 5 s windows, and the sums of products from which any TRF is fitted and scored.

Where each parameter comes from. "M" and "O" numbers are those of claims/hjortkjr-2018.yaml.

From the paper (EEG data pre-processing, and M1 to M9 of the claims file)
- HP_HZ, ICA_HP_HZ, BANDS, the 5 s windows with 0.5 s steps, LAGS (0 to 51 samples), LAMBDA, the
  electrodes FRONTAL, the 100 to 300 ms peak window, the 40 mm neighbourhood, P < 0.01.
- One subject re-referenced to the mean of the scalp electrodes for noisy mastoids.
- The form of the fit: FindTRF.m of the toolbox the Methods link (telluride-decoding-toolbox, commit
  4d64f96b), 'Ridge': lambda times the penalty matrix is added to X'X, not divided by the samples.

Assumption on the penalty (O4a, `penalty`): the first derivative, tridiagonal 2, -1 with 1 at the
two corners. The Methods say "a quadratic penalty term (Lalor & Foxe, 2010)" and give one number for
lambda. FindTRF.m refers this penalty to Lalor et al. 2006 and uses it when K is one number. It is
not the toolbox's default, which is K = [10, 0], the identity. The identity (O4b) is run beside it.

Assumptions (O1a: automatic rules in place of cleaning by eye, set to give the paper's counts,
before any claim was tested)
- BAD_*: a channel is bad when its log SD (1-45 Hz) is more than 4 robust SD above the median
  channel, or its log SD at 30-55 Hz more than 5, or its best correlation with a neighbour is under
  0.4. Target, 2.4 +/- 1.9 channels per subject.
- MASTOID_Z: mastoids are noisy when their 30-55 Hz log SD is more than 3.5 robust SD above the
  scalp channels. Target, one subject.
- EOG_R, MUSCLE_RATIO: an ICA component is ocular when |r| with an EOG channel is over 0.25, and
  muscular when its power density at 20-60 Hz is over 2 times that at 2-20 Hz. Target, 4.2 +/- 1.7
  components, 2.4 +/- 1.3 of them ocular (Response to Reviewer 1, point 4). Cardiac components are
  not looked for, as there is no ECG.
- REJECT_UV: a trial is rejected when any cleaned scalp channel exceeds this absolute value between
  0 and 45 s of speech. Target, 7.6 +/- 4.2 trials per subject and three subjects over 50% in a
  condition. The paper's rule on detected targets cannot be applied (no button presses).

Assumption on the clock: speech starts at SPEECH_ON samples (1.508 s on the files' clock), where the
envelope starts in every trial. The files' own time 0 is the noise onset. Both are run.

Standard choices that the paper does not give
- FIR filters: Hamming windowed sinc, zero phase, odd reflection at the trial's ends. Order 422 (3.3
  s, transition 1 Hz, at least three cycles of the lowest frequency) for every band; order 844 for
  the 0.5 Hz high-pass.
- ICA: Picard with ortho=False and extended=False, which maximises the likelihood of logistic
  infomax, from an identity start (no random draw), fitted on every second sample.
- Electrode positions: MNE's biosemi64 template (sphere of 95 mm).
- Processor path: OpenBLAS and numpy choose their code by the processor, and the ICA then stops at a
  slightly different solution in some subjects. The path is fixed here (Sandybridge kernels, no
  AVX-512 in numpy) so that x86-64 machines should give the same digits. It has to be set before numpy
  is first imported, so import this module first.
"""

from __future__ import annotations

import functools
import hashlib
import io
import multiprocessing as mp
import os
import platform
import struct
import time
import urllib.request
import zipfile
import zlib
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, ThreadPoolExecutor, wait

if platform.machine().lower() in ("x86_64", "amd64"):      # before numpy loads; workers inherit it
    os.environ["OPENBLAS_CORETYPE"] = "Sandybridge"
    os.environ["NPY_DISABLE_CPU_FEATURES"] = "X86_V4 AVX512_ICL AVX512_SPR"

import fsspec
import numpy as np
from scipy import stats
from scipy.signal import fftconvolve, firwin, welch

URL = "https://zenodo.org/api/records/1158410/files/DATA.zip/content"
MD5 = "0cef9e94fb5f6deec8ee5fec8ca54187"
SIZE = 3233215648

FS = 128
SPEECH_ON = 449          # sample index of the envelope's onset, (1.508 + 2) s * 128
FILE_ZERO = 256          # sample index of the files' time 0
N45 = 45 * FS
HP_HZ, ICA_HP_HZ = 0.5, 1.0
BANDS = {"broad": (1, 13), "delta": (1, 3), "theta": (4, 7), "alpha": (8, 13)}
BN = list(BANDS)
NLAG = 52
LAMBDA = 2.0 ** 12
FRONTAL = ["FC5", "FC3", "FC1", "FC2", "FC4", "FC6", "F5", "F3", "F1", "F2", "F4", "F6"]
WIN, STEP = 5 * FS, FS // 2
STARTS = np.arange(-3.5, 40.01, 0.5)   # window starts, seconds from speech onset
BAD_Z, BAD_HF_Z, BAD_R = 4.0, 5.0, 0.4
MASTOID_Z = 3.5
EOG_R, MUSCLE_RATIO = 0.25, 2.0
REJECT_UV = 92.0
TRACE_CH, TRACE_TRIAL = ("Fp1", "AFz", "FC3", "T7", "T8", "Oz"), 0    # shown before and after ICA
CLEAN = ("a", "b")       # O1: (a) automatic cleaning, (b) M1 only
COND = {1: "1-back low", 2: "2-back low", 3: "1-back high", 4: "2-back high"}


# ---------------------------------------------------------------- electrodes
def positions(labels):
    import mne
    pos = mne.channels.make_standard_montage("biosemi64").get_positions()["ch_pos"]
    return np.array([pos[c] for c in labels]) * 1000


def distances(labels):
    p = positions(labels)
    return np.linalg.norm(p[:, None] - p[None], axis=2)


# ---------------------------------------------------------------- filters
def fir(x, lo, hi, order=422):
    """Zero-phase FIR along the last axis; hi=None is a high-pass."""
    h = firwin(order + 1, [lo, hi] if hi else lo, pass_zero=False, fs=FS)
    p = order // 2
    y = np.concatenate([2 * x[..., :1] - x[..., p:0:-1], x,
                        2 * x[..., -1:] - x[..., -2:-p - 2:-1]], -1)
    return fftconvolve(y, h.reshape((1,) * (x.ndim - 1) + (-1,)), mode="valid", axes=-1)


# ---------------------------------------------------------------- cleaning (O1a)
def _robust_z(v, ref):
    l = np.log(ref)
    m = np.median(l)
    return (np.log(v) - m) / (1.4826 * np.median(np.abs(l - m)))


def find_bad(X, D):
    """Bad channels and the mastoids' noise. X: list of trials, 66 channels, high-passed."""
    med = [x[:66] - np.median(x[:64], 0) for x in X]
    y = [fir(x, 1, 45, 128) for x in med]
    a = np.median([v.std(1) for v in y], 0)
    b = np.median([fir(x, 30, 55, 128).std(1) for x in med], 0)
    za, zb = _robust_z(a, a[:64]), _robust_z(b, b[:64])
    C = np.median([np.corrcoef(v[:64]) for v in y], 0)
    near = (D < 40) & (D > 0)
    r = np.array([C[i][near[i]].max() for i in range(64)])
    bad = np.where((za[:64] > BAD_Z) | (zb[:64] > BAD_HF_Z) | (r < BAD_R))[0]
    twins = np.argwhere(np.triu(C > 0.98, 1))
    return bad, zb[64:], twins, C, dict(sd_z=za[:64], hf_z=zb[:64], near_r=r)


def ica_clean(R, eog, n_good):
    """Remove ocular and muscle components. R: list of trials (64, t), eog: list of (3, t).

    The last value returned describes every component: its map (each column of `maps`), its
    largest |r| with an EOG channel, its power ratio, whether it was removed, and its spectrum.
    """
    from picard import picard
    X = np.concatenate([fir(r, ICA_HP_HZ, None) for r in R], 1)
    E = np.concatenate([fir(e, ICA_HP_HZ, None) for e in eog], 1)
    X -= X.mean(1, keepdims=True)
    U, S, _ = np.linalg.svd(np.cov(X))
    U, S = U[:, :n_good], S[:n_good]
    W0 = (U / np.sqrt(S)).T
    _, W, _, nit = picard(W0 @ X[:, ::2], ortho=False, extended=False, whiten=False,
                          centering=False, w_init=np.eye(n_good), max_iter=400, tol=1e-5,
                          return_n_iter=True)
    A = (U * np.sqrt(S)) @ np.linalg.inv(W)
    W = W @ W0
    src = W @ X
    r = np.abs(np.corrcoef(np.r_[src, E]))[:n_good, n_good:].max(1)
    f, p = welch(src, FS, nperseg=256)
    ratio = p[:, (f >= 20) & (f <= 60)].mean(1) / p[:, (f >= 2) & (f < 20)].mean(1)
    eogc, mus = r > EOG_R, (ratio > MUSCLE_RATIO) & (r <= EOG_R)
    rm = np.where(eogc | mus)[0]
    M = np.eye(64) - A[:, rm] @ W[rm]
    about = dict(maps=A.astype("f4"), r_eog=r, ratio=ratio, ocular=eogc, muscle=mus, f=f,
                 psd=p.astype("f4"), share=(A ** 2).sum(0) * src.var(1) / X.var(1).sum())
    return [(M @ x) for x in R], int(eogc.sum()), int(mus.sum()), int(nit), about


# ---------------------------------------------------------------- sums of products for the TRFs
def lagged(env, start, T):
    """Lag matrix (T, NLAG) of the envelope from sample `start`; lag 0 is the first column."""
    e = np.r_[np.zeros(NLAG), env]
    s = start + NLAG
    return np.stack([e[s - l:s - l + T] for l in range(NLAG)], 1)


def moments(X, Y):
    """X (T, lags), Y (T, outputs)."""
    return dict(n=len(X), sx=X.sum(0), sy=Y.sum(0), xx=X.T @ X, xy=X.T @ Y, yy=(Y ** 2).sum(0))


# ---------------------------------------------------------------- one subject
def parse(raw, crc, name):
    """The MATLAB struct in one compressed zip member, after a check of its CRC."""
    import scipy.io as sio
    n, e = struct.unpack("<HH", raw[26:30])
    blob = zlib.decompressobj(-15).decompress(raw[30 + n + e:])
    assert zlib.crc32(blob) == crc, name
    return sio.loadmat(io.BytesIO(blob), squeeze_me=True, struct_as_record=False)["data"]


@functools.lru_cache(1)
def open_subject(number):
    """One subject's struct as deposited (fields trial, trialinfo, time, label, fsample)."""
    (i, end), = [(i, e) for i, e in members() if int(i.filename[5:7]) == number]
    return parse(_fetch(i.header_offset, end), i.CRC, i.filename)


def reduce_subject(raw, crc, name):
    """All that the claims need from one subject's compressed file."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        return _reduce_subject(raw, crc, name)


def blas_kernels():
    """The OpenBLAS kernels in use in this process."""
    from threadpoolctl import threadpool_info
    return sorted({str(x["architecture"]) for x in threadpool_info() if x.get("internal_api") == "openblas"})


def _reduce_subject(raw, crc, name):
    d = parse(raw, crc, name)
    del raw
    trials = [np.asarray(x, float) for x in d.trial]
    labels = [str(c) for c in d.label]
    out = dict(subject=int(name[5:7]), labels=labels, cond=np.asarray(d.trialinfo, int),
               n=np.array([x.shape[1] for x in trials]), fs=int(d.fsample),
               fields=list(d._fieldnames), t0=np.array([t[0] for t in d.time]),
               dt=np.array([np.ptp(np.diff(t)) for t in d.time]),
               dc=np.array([np.abs(x[:64].mean(1)).max() for x in trials]),
               nan=int(sum(np.isnan(x).sum() for x in trials)),
               first_step=float(np.median([np.abs(x[:64, 1] - x[:64, 0]) / np.median(np.abs(np.diff(x[:64], axis=1)), 1)
                                           for x in trials])))
    envs = [x[69].copy() for x in trials]
    out["list"] = np.array([hashlib.md5(np.round(v, 6).tobytes()).hexdigest()[:8] for v in envs])
    out["env_on"] = np.array([np.argmax(v > 0.02) for v in envs])
    out["env"] = {k: v for k, v in zip(out["list"], envs)}

    D = distances(labels[:64])
    hp = [fir(x[:69] - x[:69].mean(1, keepdims=True), HP_HZ, None, 844) for x in trials]
    del trials, d
    bad, mz, twins, C, out["channel_scores"] = find_bad(hp, D)
    good = [i for i in range(64) if i not in bad]
    noisy_mastoid = bool(mz.max() > MASTOID_Z)
    out.update(bad=[labels[i] for i in bad], mastoid_z=mz, noisy_mastoid=noisy_mastoid,
               twins=[(labels[i], labels[j], float(C[i, j])) for i, j in twins])
    out["scalp_sd"] = np.median([x[:64].std(1) for x in hp], 0)

    def reref(x, scalp):
        return scalp - (scalp.mean(0) if noisy_mastoid else x[64:66].mean(0))

    interp = []
    for x in hp:
        s = x[:64].copy()
        for i in bad:
            g = [j for j in good if D[i, j] < 40] or sorted(good, key=lambda j: D[i, j])[:4]
            s[i] = x[g].mean(0)
        interp.append(reref(x, s))
    ya, out["n_eog"], out["n_muscle"], out["ica_iter"], out["ica"] = ica_clean(
        interp, [x[66:69] for x in hp], len(good) - noisy_mastoid)
    out["n_comp"] = len(good) - noisy_mastoid
    out["blas"] = blas_kernels()
    versions = {"a": ya, "b": [reref(x, x[:64]) for x in hp]}
    seg = slice(SPEECH_ON, SPEECH_ON + N45)
    out["psd"] = {}                       # mean spectrum per channel before and after the ICA step
    for k, ys in (("before", interp), ("after", ya)):
        out["psd"][k] = np.mean([welch(y[:, seg], FS, nperseg=256)[1] for y in ys], 0).astype("f4")
    tc = [labels.index(c) for c in TRACE_CH]
    out["trace"] = {k: ys[TRACE_TRIAL][tc, SPEECH_ON:SPEECH_ON + 10 * FS].astype("f4")
                    for k, ys in (("before", interp), ("after", ya))}
    out["peak_ch"] = [labels[int(np.abs(y[:, seg]).max(1).argmax())] for y in ya]
    del interp, hp
    out["peak_uv"] = {k: np.array([np.abs(y[:, seg]).max() for y in v]) for k, v in versions.items()}

    fr = [labels.index(c) for c in FRONTAL]
    lists = sorted(out["env"])
    out["power"], out["mom"], out["mis"] = {}, {}, {}
    idx = SPEECH_ON + np.round(STARTS * FS).astype(int)
    for k, ys in versions.items():
        pw = np.full((2, 40, 64, len(STARTS)), np.nan, "f4")
        mom = {"speech": [], "file": []}
        mis = np.zeros((40, len(lists), NLAG + 2, len(fr), len(BN)), "f4")
        for t, y in enumerate(ys):
            F = np.stack([fir(y, *BANDS[b]) for b in BN])                    # band, channel, time
            for bi, b in enumerate(("theta", "alpha")):
                c = np.concatenate([np.zeros((64, 1)), np.cumsum(F[BN.index(b)] ** 2, 1)], 1)
                ok = idx + WIN <= y.shape[1]
                pw[bi, t][:, ok] = c[:, idx[ok] + WIN] - c[:, idx[ok]]
            for clock, st in (("speech", SPEECH_ON), ("file", FILE_ZERO)):
                T = min(N45, y.shape[1] - st)
                mom[clock].append(moments(lagged(envs[t], st, T), F[:, :, st:st + T].reshape(-1, T).T))
            for j, l in enumerate(lists):                                     # nonmatching envelopes
                T = min(N45, y.shape[1] - SPEECH_ON, len(out["env"][l]) - SPEECH_ON)
                Y = F[:, fr, SPEECH_ON:SPEECH_ON + T]
                mis[t, j, :NLAG] = np.einsum("tl,bct->lcb", lagged(out["env"][l], SPEECH_ON, T), Y)
                mis[t, j, NLAG], mis[t, j, NLAG + 1] = Y.sum(2).T, (Y ** 2).sum(2).T
        out["power"][k], out["mom"][k], out["mis"][k] = pw, mom, mis
        if k == "a":     # evoked responses on the files' clock, mean of FC1, FC2, FCz, Cz
            c = [labels.index(q) for q in ("FC1", "FC2", "FCz", "Cz")]
            out["erp"] = np.stack([fir(y, 1, 13)[c].mean(0)[:5 * FS] for y in ys])
    return out


# ---------------------------------------------------------------- streaming
def _fetch(start, end, tries=8):
    for k in range(tries):
        try:
            b = fsspec.filesystem("https", skip_instance_cache=True).cat_file(URL, start=start, end=end)
            if len(b) == end - start:
                return b
        except Exception as err:   # network errors only; the MD5 below settles the content
            print(f"retry {k + 1} at byte {start}: {type(err).__name__}")
        time.sleep(5 * (k + 1))
    raise OSError(f"could not read bytes {start} to {end}")


def get_text(url, tries=5):
    """A small text file over HTTPS (the toolbox's code, Zenodo's search)."""
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=60) as f:
                return f.read().decode()
        except OSError as err:
            print(f"retry {k + 1}: {type(err).__name__}")
            time.sleep(5 * (k + 1))
    raise OSError(f"could not read {url}")


def members():
    """The zip's files in the order they are stored, each with the byte where it ends."""
    for k in range(8):
        try:
            with fsspec.open(URL, block_size=2 ** 20) as f:
                infos = sorted(zipfile.ZipFile(f).infolist(), key=lambda i: i.header_offset)
            break
        except Exception as err:        # the archive answers 504 at times
            if k == 7:
                raise
            print(f"retry {k + 1} of the file list: {type(err).__name__}")
            time.sleep(10 * (k + 1))
    return list(zip(infos, [i.header_offset for i in infos[1:]] + [SIZE]))


def load_all(subjects=None, workers=4):
    """Stream DATA.zip in order, check its MD5 when it is read whole, reduce every subject."""
    todo = [(i, a) for i, a in members() if subjects is None or int(i.filename[5:7]) in subjects]
    md5, done, running = hashlib.md5(), [], set()
    with ThreadPoolExecutor(4) as net, \
            ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as cpu:
        q = [net.submit(_fetch, i.header_offset, a) for i, a in todo[:4]]
        for k, (i, _) in enumerate(todo):
            raw = q[k].result()
            q[k] = None
            if k + 4 < len(todo):
                q.append(net.submit(_fetch, todo[k + 4][0].header_offset, todo[k + 4][1]))
            md5.update(raw)
            while len(running) >= workers + 1:
                fin, running = wait(running, return_when=FIRST_COMPLETED)
                done += [r.result() for r in fin]
            running.add(cpu.submit(reduce_subject, raw, i.CRC, i.filename))
            del raw
        done += [r.result() for r in running]
    digest = md5.hexdigest() if subjects is None else None
    if digest is not None and digest != MD5:
        raise ValueError(f"MD5 {digest} differs from the record's {MD5}")
    return sorted(done, key=lambda s: s["subject"]), digest


# ---------------------------------------------------------------- which trials are kept
def keep_mask(s, clean="a", thr=REJECT_UV):
    """Trials kept: all of them under O1(b)."""
    return s["peak_uv"]["a"] <= thr if clean == "a" else np.ones(40, bool)


def included(S, clean="a", thr=REJECT_UV):
    """Subjects with at least half of the trials left in every condition (M2)."""
    if clean == "b":
        return list(S)
    return [s for s in S if min(keep_mask(s, clean, thr)[s["cond"] == c].sum() for c in COND) >= 5]


# ---------------------------------------------------------------- statistics
def anova2x2(v):
    """Repeated measures ANOVA. v: (subjects, 4), conditions 1 to 4. With two levels F = t**2."""
    v = np.asarray(v, float)
    con = {"nback": (v[:, 1] + v[:, 3] - v[:, 0] - v[:, 2]) / 2,
           "noise": (v[:, 2] + v[:, 3] - v[:, 0] - v[:, 1]) / 2,
           "inter": (v[:, 0] - v[:, 2]) - (v[:, 1] - v[:, 3])}
    out = {}
    for k, d in con.items():
        t, p = stats.ttest_1samp(d, 0)
        out[k] = dict(diff=d.mean(), F=t ** 2, p=p, dz=d.mean() / d.std(ddof=1), n=len(d))
    return out


def clusters(t, crit, adj):
    """Clusters of electrodes over the threshold, by sign: list of (sum of t, electrodes)."""
    res = []
    for sign in (1, -1):
        left = set(np.where(sign * t > crit)[0])
        while left:
            stack = [left.pop()]
            comp = []
            while stack:
                i = stack.pop()
                comp.append(i)
                nb = [j for j in left if adj[i, j]]
                left.difference_update(nb)
                stack += nb
            res.append((t[comp].sum(), sorted(comp)))
    return res


def cluster_test(d, adj, rng, n_perm=5000, p_elec=0.01, tail=0):
    """Cluster permutation test on paired differences d (subjects, electrodes), M4.

    Exchanging the two labels within a subject changes the sign of its difference. As
    ft_freqstatistics does, positive clusters are compared with the largest positive cluster of
    each permutation and negative ones with the smallest negative one. tail=0 thresholds
    electrodes two-sided, tail=1 one-sided.
    """
    n = len(d)
    crit = stats.t.ppf(1 - p_elec / (2 if tail == 0 else 1), n - 1)
    ss = (d ** 2).sum(0)

    def tval(m):
        return m / np.sqrt((ss / n - m ** 2) / (n - 1))
    obs = clusters(tval(d.mean(0)), crit, adj)
    T = tval(rng.choice([-1.0, 1.0], (n_perm, n)) @ d / n)
    hi, lo = np.zeros(n_perm), np.zeros(n_perm)
    for k in np.where((np.abs(T) > crit).any(1))[0]:
        c = [s for s, _ in clusters(T[k], crit, adj)]
        hi[k], lo[k] = max(c + [0]), min(c + [0])
    return sorted([dict(sum_t=s, p=(1 + ((hi >= s) if s > 0 else (lo <= s)).sum()) / (n_perm + 1),
                        electrodes=e) for s, e in obs], key=lambda c: c["p"])


# ---------------------------------------------------------------- band power (M3, O2, O3)
def window_mask(o2="a", clock="speech"):
    """O2: (a) windows inside 5-45 s, (b) windows centred from 5 s on, up to the 45 s epoch's end."""
    lo, hi = {"a": (5, 40), "b": (2.5, 40)}[o2]
    if clock == "file":
        lo, hi = lo - 1.5, hi - 1.5
    return (STARTS >= lo) & (STARTS <= hi)


def norm_power(s, band, clean="a", o2="a", o3="a", span="i", clock="speech", thr=REJECT_UV):
    """Normalized power of the kept trials (trials, electrodes, windows) and their conditions."""
    k = keep_mask(s, clean, thr)
    P = s["power"][clean][("theta", "alpha").index(band)][k].astype(float)
    m = window_mask(o2, clock) if span == "i" else np.ones(len(STARTS), bool)
    div = np.nanmean(np.nanmean(P[:, :, m], 2), 0)
    return P / (div[None, :, None] if o3 == "a" else div.mean()), s["cond"][k]


def power_table(S, band, **kw):
    """(subjects, 4, electrodes) mean normalized power."""
    m = window_mask(kw.get("o2", "a"), kw.get("clock", "speech"))
    out = []
    for s in S:
        P, c = norm_power(s, band, **kw)
        tr = np.nanmean(P[:, :, m], 2)
        out.append([tr[c == q].mean(0) for q in COND])
    return np.array(out)


def trend_table(S, band, electrode, measure, **kw):
    """Change of a band's power over 5-45 s (subjects, 4): "slope" is the linear slope times 40 s,
    "quarter" the last minus the first quarter (windows centred in each)."""
    ch = S[0]["labels"].index(electrode)
    m = window_mask(kw.get("o2", "a"), kw.get("clock", "speech"))
    x = STARTS[m] + 2.5 + (SPEECH_ON - FILE_ZERO) / FS * (kw.get("clock") == "file")
    out = []
    for s in S:
        P, c = norm_power(s, band, **kw)
        row = []
        for q in COND:
            y = np.nanmean(P[c == q, ch], 0)[m]
            row.append(np.polyfit(x, y, 1)[0] * 40 if measure == "slope"
                       else y[x >= 35].mean() - y[x <= 15].mean())
        out.append(row)
    return np.array(out)


def theta_traces(S, **kw):
    """Normalized theta at AFz per window (subjects, 1-back and 2-back, windows)."""
    ch = S[0]["labels"].index("AFz")
    out = []
    for s in S:
        P, c = norm_power(s, "theta", **kw)
        out.append([np.nanmean(P[np.isin(c, q), ch], 0) for q in ((1, 3), (2, 4))])
    return np.array(out)


# ---------------------------------------------------------------- TRFs (M5 to M8, O4 to O6)
def penalty(o4="a"):
    if o4 == "b":
        return np.eye(NLAG)
    M = 2 * np.eye(NLAG) - np.eye(NLAG, k=1) - np.eye(NLAG, k=-1)
    M[0, 0] = M[-1, -1] = 1
    return M


def stack(ms):
    return {k: np.stack([m[k] for m in ms]) for k in ms[0]}


def fit(m, M, lam=LAMBDA):
    """TRFs from summed moments with leading batch axes, both signals standardized over them."""
    n = np.asarray(m["n"], float)[..., None]
    sx, sy = m["sx"], m["sy"]
    mx = sx[..., :1] / n
    vx = m["xx"][..., 0, 0][..., None] / n - mx ** 2
    my = sy / n
    vy = m["yy"] / n - my ** 2
    a = mx[..., None]
    XX = (m["xx"] - a * (sx[..., None] + sx[..., None, :]) + n[..., None] * a ** 2) / vx[..., None]
    XY = (m["xy"] - a * sy[..., None, :] - (sx - n * mx)[..., None] * my[..., None, :]) \
        / np.sqrt(vx[..., None] * vy[..., None, :])
    return np.linalg.solve(XX + lam * M, XY)


def scores(w, m):
    """Covariance and variances of prediction and recording on held-out moments (same batch axes)."""
    n = np.asarray(m["n"], float)[..., None]
    cxx = m["xx"] - m["sx"][..., None] * m["sx"][..., None, :] / n[..., None]
    cxy = m["xy"] - m["sx"][..., None] * m["sy"][..., None, :] / n[..., None]
    cov = np.einsum("...lc,...lc->...c", w, cxy)
    vp = np.einsum("...lc,...lk,...kc->...c", w, cxx, w)
    return cov, vp, m["yy"] - m["sy"] ** 2 / n


def loo_weights(m, o4="a", o5="a", lam=LAMBDA):
    M = penalty(o4)
    if o5 == "a":
        return fit({k: v.sum(0, keepdims=True) - v for k, v in m.items()}, M, lam)
    w = fit(m, M, lam)
    return (w.sum(0, keepdims=True) - w) / (len(w) - 1)


def pearson(w, m, o6="a"):
    """O6: (a) mean of the held-out trials' r, (b) one r over all held-out trials joined.

    For (b) each held-out trial is standardized on its own, as FindTRF.m does for each call.
    """
    cov, vp, vy = scores(w, m)
    if o6 == "a":
        return (cov / np.sqrt(vp * vy)).mean(0)
    n = m["n"][:, None].astype(float)
    vx = (m["xx"][:, 0, 0] / m["n"] - (m["sx"][:, 0] / m["n"]) ** 2)[:, None]
    sy = np.sqrt(vy / n)
    return (cov / sy / np.sqrt(vx)).sum(0) / np.sqrt((vp / vx).sum(0) * n.sum(0))


def entrain_table(S, clean="a", o4="a", o5="a", o6="a", clock="speech", thr=REJECT_UV, lam=LAMBDA):
    """Prediction accuracy (subjects, 4 conditions, bands, 64 electrodes)."""
    out = []
    for s in S:
        k = keep_mask(s, clean, thr)
        row = []
        for c in COND:
            m = stack([s["mom"][clean][clock][t] for t in np.where(k & (s["cond"] == c))[0]])
            row.append(pearson(loo_weights(m, o4, o5, lam), m, o6).reshape(len(BN), 64))
        out.append(row)
    return np.array(out)


def trial_r(s, clean="a"):
    """Broadband r of each kept trial (mean of the 12 electrodes), main reading; NaN if dropped."""
    fr = np.array([s["labels"].index(c) for c in FRONTAL]) + 64 * BN.index("broad")
    out, k = np.full(40, np.nan), keep_mask(s, clean)
    for c in COND:
        tr = np.where(k & (s["cond"] == c))[0]
        m = stack([s["mom"][clean]["speech"][t] for t in tr])
        cov, vp, vy = scores(loo_weights(m), m)
        out[tr] = (cov / np.sqrt(vp * vy))[:, fr].mean(1)
    return out


def trf_table(S, clean="a", o4="a", o5="a", clock="speech", thr=REJECT_UV):
    """Broadband TRFs averaged over the 12 electrodes (subjects, 4 conditions, lags)."""
    fr = [S[0]["labels"].index(c) for c in FRONTAL]
    out = []
    for s in S:
        k = keep_mask(s, clean, thr)
        row = []
        for c in COND:
            m = stack([s["mom"][clean][clock][t] for t in np.where(k & (s["cond"] == c))[0]])
            w = fit({q: v.sum(0) for q, v in m.items()}, penalty(o4)) if o5 == "a" \
                else fit(m, penalty(o4)).mean(0)
            row.append(w.reshape(NLAG, len(BN), 64)[:, BN.index("broad"), fr].mean(1))
        out.append(row)
    return np.array(out)


LAG_MS = np.arange(NLAG) / FS * 1000
PEAK = np.where((LAG_MS >= 100) & (LAG_MS <= 300))[0]


def peaks(w):
    """Amplitude and latency (ms) of the maximum between 100 and 300 ms, over the last axis."""
    i = w[..., PEAK].argmax(-1)
    return np.take_along_axis(w[..., PEAK], i[..., None], -1)[..., 0], LAG_MS[PEAK[i]]


# ---------------------------------------------------------------- noise floor (O7)
class Floor:
    """Chance r from envelopes of nonmatching lists, at the 12 electrodes, for one subject."""

    def __init__(self, s, clean="a", thr=REJECT_UV):
        self.lists = sorted(s["env"])
        self.own = np.array([self.lists.index(l) for l in s["list"]])
        self.kept = {c: np.where(keep_mask(s, clean, thr) & (s["cond"] == c))[0] for c in COND}
        self.s, self.clean = s, clean
        self.fr = [s["labels"].index(c) for c in FRONTAL]
        L = {l: len(e) - SPEECH_ON for l, e in s["env"].items()}
        self.xx = {}
        for j, l in enumerate(self.lists):
            for T in {min(N45, a, L[l]) for a in L.values()}:
                X = lagged(s["env"][l], SPEECH_ON, T)
                self.xx[j, T] = (X.sum(0), X.T @ X)
        self.T = np.array([[min(N45, s["n"][t] - SPEECH_ON, L[l]) for l in self.lists] for t in range(40)])

    def pair(self, t, j):
        """Moments of trial t's EEG with list j's envelope."""
        q = self.s["mis"][self.clean][t, j].astype(float)
        sx, xx = self.xx[j, self.T[t, j]]
        q = q.transpose(0, 2, 1).reshape(NLAG + 2, -1)          # band, electrode
        return dict(n=self.T[t, j], sx=sx, sy=q[NLAG], xx=xx, xy=q[:NLAG], yy=q[NLAG + 1])

    def heldout(self, o4="a", o5="a"):
        """r of every kept trial with each nonmatching list, TRF fitted on matching trials:
        condition -> (trials, 19 lists, bands), averaged over the 12 electrodes."""
        out = {}
        sel = (np.arange(len(BN))[:, None] * 64 + np.array(self.fr)[None]).ravel()
        for c, tr in self.kept.items():
            m = stack([self.s["mom"][self.clean]["speech"][t] for t in tr])
            w = loo_weights(m, o4, o5)[:, :, sel]
            r = []
            for a, t in enumerate(tr):
                mm = stack([self.pair(t, j) for j in range(20) if j != self.own[t]])
                cov, vp, vy = scores(np.broadcast_to(w[a], (19,) + w[a].shape), mm)
                r.append((cov / np.sqrt(vp * vy)).reshape(19, len(BN), -1).mean(2))
            out[c] = np.array(r)
        return out

    def joined(self, rng, n_perm, o4="a", o5="a"):
        """Chance r under O6b, one r over all held-out trials joined as in `pearson`, each trial
        paired with a random nonmatching list: (n_perm, 4 conditions, bands)."""
        sel = (np.arange(len(BN))[:, None] * 64 + np.array(self.fr)[None]).ravel()
        out = []
        for c, tr in self.kept.items():
            m = stack([self.s["mom"][self.clean]["speech"][t] for t in tr])
            w = loo_weights(m, o4, o5)[:, :, sel]
            num, var, ns = [], [], []
            for a, t in enumerate(tr):
                mm = stack([self.pair(t, j) for j in range(20) if j != self.own[t]])
                cov, vp, vy = scores(np.broadcast_to(w[a], (19,) + w[a].shape), mm)
                n = mm["n"][:, None].astype(float)
                vx = mm["xx"][:, :1, 0] / n - (mm["sx"][:, :1] / n) ** 2
                num.append(cov / np.sqrt(vy / n) / np.sqrt(vx))
                var.append(vp / vx)
                ns.append(n)
            pick = np.arange(len(tr)), rng.integers(19, size=(n_perm, len(tr)))
            total = [np.array(q)[pick].sum(1) for q in (num, var, ns)]          # permutation, output
            r = total[0] / np.sqrt(total[1] * total[2])
            out.append(r.reshape(n_perm, len(BN), -1).mean(2))
        return np.stack(out, 1)

    def refit(self, rng, n_perm, o4="a", o5="a"):
        """Chance r with the TRF itself fitted on nonmatching pairs: (n_perm, 4 conditions, bands)."""
        out = np.zeros((n_perm, 4, len(BN)))
        for ci, (c, tr) in enumerate(self.kept.items()):
            P = {(t, j): self.pair(t, j) for t in tr for j in range(20) if j != self.own[t]}
            for k in range(n_perm):
                while True:       # a different list for every trial, none its own
                    js = rng.permutation(20)[:len(tr)]
                    if (js != self.own[tr]).all():
                        break
                m = stack([P[t, j] for t, j in zip(tr, js)])
                out[k, ci] = pearson(loo_weights(m, o4, o5), m).reshape(len(BN), -1).mean(1)
        return out


def _refit_job(job):
    from threadpoolctl import threadpool_limits
    floor, seed, n_perm = job
    with threadpool_limits(1):
        return floor.refit(np.random.default_rng(seed), n_perm)


def refit_all(floors, seed, n_perm, workers=4):
    """`Floor.refit` for every subject, in parallel: (subjects, n_perm, 4, bands)."""
    jobs = ((f, [seed, f.s["subject"]], n_perm) for f in floors)
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as cpu:
        return np.stack(list(cpu.map(_refit_job, jobs)))
