"""TMS-evoked EEG potentials from OpenNeuro ds001849, and the cosine similarity of Freedberg et al. (2020).

Everything is streamed from the pinned snapshot into memory; nothing is written to disk.

Where the parameters come from. M1 to M6 and O1 to O6 are the labels of the opening comment of
claims/freedberg-2020.yaml, which cites the paper's Methods.

From the claims file (the paper's Methods)
  EPOCH, CUT, 1000 Hz, kurtosis 5, FastICA (symmetric, tanh), 1-100 Hz and 58-62 Hz filters,
  baseline -100 to -10 ms, average reference (M1); 50 trials, 1000 draws (M3); BASE and RESP (M4);
  p < 0.05, 1000 permutations, 95% (M5); response above baseline (M6).
From the software the paper names (TESA for EEGLAB, reference 12), read at commit d9d088ee0c6a of
github.com/nigelrogasch/TESA, the newest one before the dataset's files were written (9 April 2019)
  the cubic fitted to 20 ms on each side of the gap (tesa_interpdata); the rules and default
  thresholds of tesa_compselect. TESA changed its muscle rule on 11 April 2019, after the files were
  written, so the earlier rule is used.
From EEGLAB (pop_rejchan, the function that removes channels by kurtosis)
  the kurtosis of a channel is expressed as a z score over channels, with the 10% most extreme
  values at each end left out of the mean and standard deviation. This is an ASSUMPTION: the paper
  says only "a full-epoch kurtosis measurement of 5". The notebook shows the count under both.
Assumptions
  electrode positions are those of the standard 10-05 template, as the dataset holds none.
Standard choices that should not change an outcome
  filter order 4; a polyphase FIR anti-aliasing filter; as many ICA components as the rank of the
  data; ICA started from the identity in the space of the principal components, so that it uses no
  random numbers; spline order 4 and regularisation 1e-5 (Perrin et al. 1989); a difference of
  exactly 0, which the claims file counts as 0, counts as a decrease here, and the notebook reports how
  many there are; the difference between samples t and t + 1 placed at t.
"""
import io
import json
import os
import time
import urllib.request

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")     # one thread per worker process
# The same arithmetic on every x86 processor with AVX2. OpenBLAS and NumPy otherwise choose their routines by processor, single
# precision rounds differently in each, and counts of combinations near a threshold then change between machines.
os.environ["OPENBLAS_CORETYPE"] = "Haswell"
os.environ["NPY_DISABLE_CPU_FEATURES"] = "X86_V4 AVX512_ICL AVX512_SPR"

import numpy as np
import scipy.io
import scipy.linalg
import scipy.signal
import scipy.special
import scipy.stats

DATASET, TAG = "ds001849", "1.0.2"
CH = ("FP1 FP2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 FZ CZ PZ IZ FC1 FC2 CP1 CP2 FC5 FC6 CP5 CP6 "
      "TP9 TP10").split()
CONDS = ["m1active", "ppcactive", "dlpfcactive", "m1sham", "ppcsham", "dlpfcsham"]
WITHIN = ["m1active", "ppcactive", "dlpfcactive"]
BETWEEN = [("m1active", "ppcactive"), ("m1active", "dlpfcactive"), ("ppcactive", "dlpfcactive"),
           ("m1active", "m1sham"), ("ppcactive", "ppcsham"), ("dlpfcactive", "dlpfcsham")]
BNAMES = ["M1-PPC", "M1-DLPFC", "PPC-DLPFC", "M1 act-sham", "PPC act-sham", "DLPFC act-sham"]
FS_RAW, FS = 5000, 1000
EPOCH = (-1500, 3000)   # ms, M1
CUT = (-1, 15)          # ms, M1
T = np.arange(EPOCH[0], EPOCH[1])           # ms of each sample of an epoch at 1000 Hz
BASE = np.arange(-1500, -500)               # ms, M4
RESP = np.arange(15, 1015)                  # ms, M4
EVT = np.arange(-200, 1000)                 # ms kept of the average waveforms
N_AVG, N_DRAWS = 50, 1000                   # M3
PULSE_MIN = 1000        # uV; pulses peak at thousands of uV, the rest of the recording at tens
KURT = 5                                    # M1
TRANSFORMS = ["hjorth4", "laplacian", "none"]   # O3 (a), O3 (b), and no transform
CHANNELS = ["interp", "left out"]               # O4 (a), O4 (b)


# ---------------------------------------------------------------- reading

def list_files():
    q = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed directory id urls}}}'
         % (DATASET, TAG))
    r = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                               {"content-type": "application/json", "User-Agent": "python-client"})
    files = json.load(urllib.request.urlopen(r, timeout=120))["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files if not f["directory"]}


def read(f, tries=5):
    """The whole of one file of the snapshot, in memory, checked against its size."""
    for k in range(tries):
        try:
            b = urllib.request.urlopen(f["urls"][0], timeout=300).read()
            if len(b) == f["size"]:
                return b
        except OSError:
            pass
        time.sleep(2 + 5 * k)
    raise OSError("could not read " + f["filename"])


def path(sub, cond, ext):
    return f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-tmseegrest_acq-{cond}_eeg.{ext}"


def header(files, sub, cond):
    m = scipy.io.loadmat(io.BytesIO(read(files[path(sub, cond, "set")])), struct_as_record=False,
                         squeeze_me=True, variable_names=["EEG"])["EEG"]
    ev = np.atleast_1d(m.event)
    kind = np.array([str(e.type) for e in ev])
    lat = np.array([float(e.latency) for e in ev]) - 1      # EEGLAB counts samples from 1
    return dict(sub=sub, cond=cond, srate=m.srate, pnts=m.pnts, labels=[c.labels for c in m.chanlocs],
                positions=sum(np.size(c.X) for c in m.chanlocs), datafile=str(m.data), ref=str(m.ref),
                pulses=lat[kind == "R128"].astype(int), breaks=lat[kind == "boundary"],
                kinds=sorted(set(kind)))


def usable_pulses(h):
    """Pulses whose whole epoch is recorded without a break in the recording."""
    a, b = EPOCH[0] * 5, EPOCH[1] * 5
    ok = (h["pulses"] + a >= 0) & (h["pulses"] + b <= h["pnts"])
    for x in h["breaks"]:
        ok &= ~((h["pulses"] + a < x) & (h["pulses"] + b > x))
    return h["pulses"][ok]


def load_epochs(files, h):
    """Trials x channels x time (uV, 1000 Hz), with the pulse cut out and interpolated (M1).

    A marker with no pulse artifact (peak under PULSE_MIN within 3 ms) is not a TMS pulse and is left
    out. Also returns the peak at every usable marker, and the share of the samples before the pulse at
    which each electrode is at the limit of the amplifier's range (16383.5 uV), the time from marker to
    pulse, and the size of the artifact's decay (5 to 12 ms) at each electrode.
    """
    d = np.frombuffer(read(files[path(h["sub"], h["cond"], "fdt")]), "<f4").reshape(-1, len(CH))
    t = np.arange(EPOCH[0] * 5, EPOCH[1] * 5) / 5
    gap = (t >= CUT[0]) & (t <= CUT[1])
    near = (t >= CUT[0] - 20) & (t <= CUT[1] + 20) & ~gap
    V = lambda x: np.vander((x - 7) / 30, 4)
    fill = V(t[gap]) @ np.linalg.pinv(V(t[near]))
    out, peak, rail, lag, decay = [], [], [], [], []
    for p in usable_pulses(h):
        e = d[p + EPOCH[0] * 5:p + EPOCH[1] * 5].astype(float)
        peak.append(np.abs(e[(t >= 0) & (t <= 3)] - e[(t >= -10) & (t < -1)].mean(0)).max())
        if peak[-1] < PULSE_MIN:
            continue
        size = np.abs(e - e[(t >= -10) & (t < -1)].mean(0))
        lag.append(t[t >= -5][np.argmax(size[t >= -5].max(1) > PULSE_MIN)])
        decay.append(size[(t >= 5) & (t <= 12)].mean(0))
        e[gap] = fill @ e[near]
        rail.append((np.abs(e[t < CUT[0]]) >= 16383).mean(0))
        m = e.mean(0)
        out.append((scipy.signal.resample_poly(e - m, 1, 5, axis=0, padtype="line") + m).T.astype("f4"))
    return np.stack(out), dict(peak=np.array(peak), rail=np.mean(rail, 0),
                               lag=np.array(lag), decay=np.median(decay, 0))


# ---------------------------------------------------------------- cleaning

def bad_channels(X):
    """Kurtosis of each channel over all its samples: raw (excess), and as EEGLAB normalises it."""
    x = X.transpose(1, 0, 2).reshape(X.shape[1], -1).astype(float)
    flat = x.std(1) < 1e-3                   # a dead electrode has no kurtosis; it is removed
    k = np.full(len(x), np.inf)
    k[~flat] = scipy.stats.kurtosis(x[~flat], axis=1)
    s = np.sort(k[~flat])
    n = max(round(len(s) * 0.1), 1)
    s = s[n:len(s) - n]
    return k, (k - s.mean()) / s.std(ddof=1)


def fastica(X, max_iter=1000, tol=1e-4, tol_rank=1e-7):
    """Symmetric FastICA with tanh. X: channels x samples, returns (mixing, unmixing, iterations, gap).

    The covariance is summed in double precision. In single precision its rounding error is about 1e-7 of
    the largest eigenvalue, the size of tol_rank, and directions already removed would pass as data. gap is
    the smallest eigenvalue kept and the largest left out, relative to the largest.
    """
    X = X - X.mean(1, keepdims=True)
    D = X.astype(float)
    C = D @ D.T / X.shape[1]
    del D
    w, E = np.linalg.eigh(C)
    keep = w > tol_rank * w.max()
    gap = float(w[keep].min() / w.max()), float(w[~keep].max() / w.max()) if (~keep).any() else 0.0
    w, E = w[keep][::-1], E[:, keep][:, ::-1]
    K, Kinv = (E / np.sqrt(w)).T, E * np.sqrt(w)
    Z = (K.astype("f4") @ X).astype("f4")
    n, m = Z.shape
    B = np.eye(n)
    step = 50000
    for it in range(max_iter):
        A, g1 = np.zeros((n, n)), np.zeros(n)
        Bf = B.astype("f4")
        for i in range(0, m, step):
            z = Z[:, i:i + step]
            y = np.tanh(Bf @ z)
            A += y @ z.T
            g1 += (1 - y * y).sum(1, dtype=float)
        new = A / m - (g1 / m)[:, None] * B
        s, u = np.linalg.eigh(new @ new.T)
        new = u @ np.diag(1 / np.sqrt(s)) @ u.T @ new
        lim = np.max(np.abs(np.abs(np.sum(new * B, axis=1)) - 1))
        B = new
        if lim < tol:
            break
    return Kinv @ B.T, B @ K, it + 1, gap


def compselect(S, W, names):
    """The default rules of tesa_compselect (commit d9d088ee0c6a). S: components x trials x time.

    Returns one label per component ('' is kept) and the values the rules test.
    """
    z = scipy.stats.zscore(W, axis=0, ddof=1)
    tc = np.abs(S.mean(1))
    muscle_win = (T >= 11) & (T <= 30)
    tms = tc[:, muscle_win].mean(1) / tc.mean(1)
    fp = [names.index(c) for c in ("FP1", "FP2") if c in names]
    blink = np.abs(z[fp].mean(0)) if fp else np.zeros(W.shape[1])
    f78 = [names.index(c) for c in ("F7", "F8") if c in names]
    move = np.zeros(W.shape[1], bool)
    if len(f78) == 2:
        a, b = z[f78]
        move = ((a >= 2) & (b <= -2)) | ((b >= 2) & (a <= -2))
    # TESA's spectrum: the first 2^nextpow2(epoch length) samples of the z-scored component
    y = S.reshape(len(S), -1).astype(float)
    nfft = 8192
    y = (y[:, :nfft] - y.mean(1, keepdims=True)) / y.std(1, ddof=1, keepdims=True)
    P = np.abs(np.fft.rfft(y, nfft)) ** 2
    f = np.fft.rfftfreq(nfft, 1 / FS)
    fr = np.arange(1, 100.25, 0.5)
    lo = np.abs(f[:, None] - (fr - 0.25)).argmin(0)
    hi = np.abs(f[:, None] - (fr + 0.25)).argmin(0)
    b = np.stack([P[:, i:j + 1].mean(1) for i, j in zip(lo, hi)], 1)
    musc = b[:, fr >= 30].mean(1) / b.mean(1)
    noise = np.abs(z).max(0)
    lab = []
    for k in range(W.shape[1]):
        lab.append("tms-muscle" if tms[k] >= 8 else "blink" if blink[k] >= 2.5 else "eye movement" if move[k]
                   else "muscle" if musc[k] >= 0.6 else "electrode" if noise[k] > 4 else "")
    return lab, dict(tms=tms, blink=blink, muscle=musc, noise=noise)


def ica_round(X, names):
    """One ICA and its rejection by rule. X: trials x channels x time."""
    n, c, t = X.shape
    x = X.transpose(1, 0, 2).reshape(c, -1)
    A, U, it, gap = fastica(x)
    S = (U.astype("f4") @ x)
    var = S.reshape(len(U), n, t).mean(1).var(1) * (A ** 2).mean(0)
    o = np.argsort(-var)                     # largest share of the average waveform first
    A, U, S = A[:, o], U[o], S[o]
    lab, val = compselect(S.reshape(len(U), n, t), A, names)
    return A, U, S, lab, val, it, gap


def bandpass(X):
    """1-100 Hz band-pass and 58-62 Hz band-stop, order 4 as tesa_filtbutter counts it, zero phase."""
    for band, kind in (((1, 100), "bandpass"), ((58, 62), "bandstop")):
        sos = scipy.signal.butter(2, band, kind, fs=FS, output="sos")
        X = scipy.signal.sosfiltfilt(sos, X, axis=-1).astype("f4")
    return X


def clean(X, raw=False, pulse=True):
    """Channels removed, two rounds of ICA, filters (M1).

    The second round is returned as components, not yet rejected, because everything after it is
    linear: each reading of O5 is a choice of the components kept. 'rules' has the default rules of
    tesa_compselect in round 1, as O5 (a) and (b) have it. 'pulse' has only its rule for TMS-evoked
    muscle there. Methods, Data preprocessing: "The first round of ICA included an automated artifact
    detection algorithm (tesa_compselect) [12] to remove large pulse-related artifacts. The second round
    was performed to eliminate small artifacts not rejected during the first round." The example
    script of TESA (example_script_from_manual.m at commit d9d088ee0c6a, steps 13 and 18) does the same:
    only 'tmsMuscle' is on in its first round, and every rule in its second. A reader left O5 as
    written (questions/freedberg-2020.yaml), so 'pulse' is shown for every claim and decides none.

    raw: channels removed on their raw kurtosis and not on its z score, with 'rules' only. This is the
    other reading of "a full-epoch kurtosis measurement of 5", and a variant that decides nothing.
    pulse: whether to run the 'pulse' way too.
    """
    k, z = bad_channels(X)
    good = np.flatnonzero(~(k > KURT if raw else np.abs(z) > KURT))
    names = [CH[i] for i in good]
    log = dict(kurt=k, kurt_z=z, bad=[CH[i] for i in range(len(CH)) if i not in good], n=len(X))
    X = X[:, good]
    X = X - X.mean(2, keepdims=True)
    n, c, t = X.shape
    A, U, S, lab, val, it, gap = ica_round(X, names)
    x = X.transpose(1, 0, 2).reshape(c, -1)
    log["stages"] = [X.mean(0)]                 # average waveforms before ICA and after round 1 and the filters
    log["round1"] = dict(labels=lab, iterations=it, components=len(lab), gap=gap)
    second = {}
    for way in ("rules", "pulse") if pulse and not raw else ("rules",):
        rej = np.flatnonzero([(l != "") if way == "rules" else (l == "tms-muscle") for l in lab])
        y = bandpass((x - A[:, rej].astype("f4") @ S[rej]).reshape(c, n, t).transpose(1, 0, 2))
        if way == "rules":
            log["stages"].append(y.mean(0))
        A2, U2, S2, lab2, val2, it2, gap2 = ica_round(y, names)
        S2 = S2.reshape(len(U2), n, t)
        m = S2.mean(1)
        second[way] = dict(A=A2, labels=lab2, values=val2, mean=m - m[:, (T >= -100) & (T <= -10)].mean(1)[:, None],
                           diff=differences(S2).transpose(1, 0, 2).copy())
        log["round2 " + way] = dict(labels=lab2, iterations=it2, components=len(lab2), gap=gap2, expected=len(lab) - len(rej))
    return good, second, log


# ---------------------------------------------------------------- O5 (b), the review by eye
#
# The author (an agent) looked at the map, average time course and spectrum of every round-2
# component of all 120 recordings, after tesa_compselect's rules and before any similarity was
# computed. Rejected in addition (+): components with a flat spectrum and a noisy average at the edge
# of the cap or over the eyes, and slow decays from the pulse under the coil. Kept against the rules
# (-): components with a smooth average of several peaks, a falling spectrum and a map that is not
# one electrode at the edge. Each entry is sign and number of the component : its largest electrode :
# the latency (ms) of its largest average value, so that a re-run can check it has the same one.
#
# Changed after verification round 1. The review was made on an ICA whose covariance was summed in
# single precision, so that round 2 held up to five components of rounding noise per recording, whose
# number differed between processors (see fastica). The review was not repeated, as the results were known. Each of
# its 185 entries was matched to the component of the corrected ICA with the highest product of the
# cosine of the maps and the correlation of the average time courses (16 to 400 ms). 135 matched at
# over 0.9 and two at 0.73 and 0.63, over twice the next best. 47 entries, all rejections, were rounding
# noise (maps under 0.03 uV) and are gone. One real component (sub-20 M1 sham, +13) has no single
# counterpart (0.39) and keeps the label of the rules. 137 entries are left.
EYE = """
01 m1active -14:CZ:128
01 dlpfcactive +7:FP1:75
01 m1sham +17:FP1:148
02 ppcactive -5:FC1:89 -6:CP6:17
02 dlpfcactive +11:F4:48
02 m1sham -17:CP1:203 -19:C3:175 +14:FP2:316
02 ppcsham +16:TP10:187 +13:F7:17
03 m1active +10:TP9:117
03 ppcactive -1:O2:206 -3:FP2:144 +9:F8:41 +6:F3:17
03 dlpfcactive -3:FP2:16
03 m1sham -10:FC1:145
03 ppcsham +12:FP1:17
04 m1active -5:O2:147
04 dlpfcactive +0:C4:65
04 m1sham +6:C3:173 +15:T7:55
04 ppcsham -10:CZ:178
04 dlpfcsham -7:O2:78 +5:FP2:56
05 m1active +4:T7:146
05 ppcactive -5:CZ:17 -12:TP9:18 +11:T7:318
05 dlpfcactive +2:IZ:59 -15:C4:74
05 ppcsham +8:F7:266
05 dlpfcsham +7:T7:175
06 m1active -11:FP2:55
06 ppcactive -2:TP9:17
06 dlpfcactive +8:T8:33
06 m1sham +11:F7:167
06 dlpfcsham +7:FP1:43
07 m1active +13:FP1:132 +16:TP9:215 +15:F4:111
07 m1sham +3:FP2:98 +5:FP1:135
07 ppcsham -2:CZ:17 +4:T7:127 +12:FC5:189
08 ppcactive -2:FZ:17 -4:PZ:17
08 m1sham +13:C3:210
08 dlpfcsham -3:TP9:132 +18:FP1:370
09 m1active -0:FC1:322 +7:CP5:132
09 ppcactive +3:TP9:231 +4:TP9:17
09 dlpfcactive +0:F4:53 +10:TP9:202
09 m1sham +3:FP2:124 +11:FC6:275
09 ppcsham +11:F4:370
10 m1active +5:T8:126
10 ppcactive -11:CP2:146 +10:T7:122
10 m1sham +1:FP1:117
10 ppcsham +11:TP9:173
11 m1active -0:FP2:95
11 ppcactive -1:F7:17 -3:F7:16 -8:TP9:17 +11:F4:84
11 m1sham +11:FC5:46 +18:FP1:79
11 ppcsham +10:T8:148 +11:F7:312 +17:F7:221
11 dlpfcsham +11:FP2:164
12 m1active -2:TP9:17
12 m1sham -1:P4:119 +7:C3:117
13 m1active +8:FP1:117 +9:F8:55
13 ppcactive -10:FC1:78 +8:TP9:128
13 dlpfcactive +2:F3:38
13 m1sham -16:CZ:251 +9:FP1:370
13 ppcsham +8:P8:78
13 dlpfcsham +1:FC5:66 +5:F7:80
14 dlpfcactive +0:FP1:94 +12:FC5:79
14 m1sham +7:FP1:201
14 ppcsham +8:FP1:155 +11:TP9:327
14 dlpfcsham +11:TP9:83
15 m1active +8:FC6:59
15 ppcactive +9:FC6:282 +11:FC6:18
15 dlpfcactive +0:FC6:74 +11:FP2:16
15 m1sham +1:F8:87 +7:F8:181
15 ppcsham +14:FP1:217 +9:T7:280
16 m1active -5:FC2:17 -8:CP1:31
16 ppcactive -0:FP2:18
16 m1sham +7:F8:132 +18:C3:186
16 ppcsham +0:FP2:42 +22:F3:168
17 dlpfcactive +8:FC6:61 +12:T8:89
17 m1sham +18:F8:353 +19:F7:204
18 m1active -1:FP1:53 -5:C3:93 +11:F3:399
18 ppcactive +12:T8:289
18 m1sham +5:FP1:26
18 ppcsham +6:FP1:108 +9:FP1:18
18 dlpfcsham +10:F4:74 +11:FP2:353 +12:F4:245
19 m1active -0:CP1:110 -4:P3:18 -17:O2:219 +19:F3:34
19 dlpfcactive +12:F3:45
19 m1sham +21:F7:367
19 ppcsham +20:FP2:196 +21:T8:55
20 dlpfcactive -14:CP1:17
20 dlpfcsham +9:F7:323 +10:F7:17
"""


def spectrum(d):
    """Power from 2 to 89 Hz of one component before the pulse, from its differences (trials x 2000)."""
    f = np.fft.rfftfreq(1000, 1 / FS)
    p = (np.abs(np.fft.rfft(d[:, :1000].astype(float), axis=1)) ** 2).mean(0)
    return (p[2:90] / (2 - 2 * np.cos(2 * np.pi * f[2:90] / FS))).astype("f4")


def fingerprint(a, m, good):
    w = (T >= 16) & (T <= 400)
    return CH[good[np.argmax(np.abs(a))]], int(T[w][np.argmax(np.abs(m[w]))])


def by_eye(sub, cond, d, good):
    """Rejected components after the review, entries whose component was not found, and {entry: component}."""
    rej = np.array([l != "" for l in d["labels"]])
    lost, found = [], {}
    for line in EYE.split("\n"):
        w = line.split()
        if w[:2] != [f"{sub:02d}", cond]:
            continue
        for e in w[2:]:
            k, ch, ms = e.split(":")
            fp = [fingerprint(d["A"][:, i], d["mean"][i], good) for i in range(len(rej))]
            hit = [i for i, f in enumerate(fp) if f[0] == ch and abs(f[1] - int(ms)) <= 5]
            if hit:
                found[e] = min(hit, key=lambda i: abs(i - int(k[1:])))
                rej[found[e]] = k[0] == "+"
            else:
                lost.append(e)
    return rej, lost, found


# ---------------------------------------------------------------- spatial operators

def positions():
    import mne
    p = mne.channels.make_standard_montage("colin27_1005").get_positions()["ch_pos"]
    p = {k.upper(): v for k, v in p.items()}
    x = np.array([p[c] for c in CH])
    o = np.linalg.lstsq(np.c_[2 * x, np.ones(len(x))], (x ** 2).sum(1), rcond=None)[0][:3]
    x = x - o                                # centre of the best-fitting sphere
    return x / np.linalg.norm(x, axis=1, keepdims=True)


def _gh(cosang, m=4, terms=50):
    n = np.arange(1, terms + 1)
    P = np.stack([scipy.special.eval_legendre(k, np.clip(cosang, -1, 1)) for k in n], -1)
    g = P @ ((2 * n + 1) / (n * (n + 1.0)) ** m) / (4 * np.pi)
    h = P @ ((2 * n + 1) / (n * (n + 1.0)) ** (m - 1)) / (4 * np.pi)
    return g, h


def _spline(pos, target, lam=1e-5):
    """Matrices from the voltages at pos to the interpolated voltage and the Laplacian at target."""
    n = len(pos)
    G, _ = _gh(pos @ pos.T)
    M = np.zeros((n + 1, n + 1))
    M[:n, :n] = G + lam * np.eye(n)
    M[:n, n] = M[n, :n] = 1
    Mi = np.linalg.inv(M)[:, :n]
    g, h = _gh(target @ pos.T)
    return np.c_[g, np.ones(len(target))] @ Mi, h @ Mi[:n]


def operator(good, transform, channels, pos):
    """Matrix from the good channels to the channels compared, and which channels those are."""
    good = np.asarray(good)
    if channels == "interp":                                    # O4 (a)
        P = np.zeros((len(CH), len(good)))
        P[good, np.arange(len(good))] = 1
        bad = np.setdiff1d(np.arange(len(CH)), good)
        if len(bad):
            P[bad] = _spline(pos[good], pos[bad])[0]
        idx = np.arange(len(CH))
    else:                                                       # O4 (b)
        P, idx = np.eye(len(good)), good
    P = P - P.mean(0, keepdims=True)                            # average reference
    if transform == "hjorth4":                                  # O3 (a)
        d = pos[idx] @ pos[idx].T
        np.fill_diagonal(d, -2)
        H = np.eye(len(idx))
        for i in range(len(idx)):
            H[i, np.argsort(-d[i])[:4]] = -0.25
        P = H @ P
    elif transform == "laplacian":                              # O3 (b)
        P = _spline(pos[idx], pos[idx])[1] @ P
    return P, idx


# ---------------------------------------------------------------- similarity (M3)

DT = np.r_[BASE, RESP]


def differences(X):
    """Point-to-point differences of the two epochs compared: trials x channels x 2000 ms."""
    i = DT - T[0]
    return X[..., i + 1] - X[..., i]


def draw(rng, n, pairs=False):
    """Weights (draws x trials) of averages of 50 random trials, and of 50 others when pairs."""
    k = min(N_AVG, n // 2 if pairs else n)
    o = np.argsort(rng.random((N_DRAWS, n)), axis=1)
    a, b = np.zeros((N_DRAWS, n), "f4"), np.zeros((N_DRAWS, n), "f4")
    np.put_along_axis(a, o[:, :k], 1 / k, 1)
    if pairs:
        np.put_along_axis(b, o[:, k:2 * k], 1 / k, 1)
    return (a, b) if pairs else a


def _avg(D, w):
    n, c, t = D.shape
    return (w @ D.reshape(n, -1)).reshape(len(w), c, t)


def _signs(a, P, count):
    d = np.matmul(P.astype("f4"), a)
    if count is not None:
        count[0] += d.size - int(np.count_nonzero(d))
        count[1] += d.size
    return d > 0


def _cos(a, b):
    """Summed over draws. With every difference +1 or -1 the cosine is 1 - 2 (share that differ)."""
    n = (a ^ b).view("u1").sum(1, dtype="u1")
    return len(a) - 2 * n.sum(0, dtype=float) / a.shape[1]


READINGS = ["rules", "eye", "pulse"]        # O5 (a), O5 (b), and the pulse rule only in round 1 (see clean)
MAIN = ("hjorth4", "interp", "rules")
VARIANTS = [MAIN] + [(t, c, r) for r in READINGS for c in CHANNELS for t in TRANSFORMS
                     if (t, c, r) != MAIN]
IN_FILE = [v for v in VARIANTS if v[2] != "pulse" and (v[0] != "none" or v[1:] == MAIN[1:])]
SCALE = 3                                   # for the check of the rounding, see participant
RAW = [v for v in VARIANTS if v[2] == "rules" and v[0] != "none"]      # run with raw kurtosis too


def similarity(comps, good, reject, sub, seed_w, seed_b, variants, pos, count, block=100):
    """One participant's curves: {variant: (3 within, 6 between) x 2000 ms}.

    comps: {condition: {way: round-2 components}}; reject: {(condition, reading): mask}. count: [differences
    of exactly 0, all differences], added to, or None. The claims file counts a difference of 0 as 0; here it counts
    as a decrease. One such difference moves the mean similarity at its time by at most 1/30000.
    """
    rng = np.random.default_rng([seed_w, sub])
    ww = {c: draw(rng, len(comps[c]["rules"]["diff"]), True) for c in WITHIN}
    rng = np.random.default_rng([seed_b, sub])
    wb = {c: draw(rng, len(comps[c]["rules"]["diff"])) for c in CONDS}
    out = {v: np.zeros((9, len(DT))) for v in variants}
    ops = {}
    for v in variants:
        for c in CONDS:
            P, idx = operator(good[c], v[0], v[1], pos)
            A = comps[c]["pulse" if v[2] == "pulse" else "rules"]["A"]
            ops[v, c] = P @ np.where(reject[c, v[2]], 0, A), idx
    for i in range(0, N_DRAWS, block):
        s = slice(i, i + block)
        for way in ("rules", "pulse"):
            vs = [v for v in variants if (v[2] == "pulse") == (way == "pulse")]
            if not vs:
                continue
            D = {c: comps[c][way]["diff"] for c in CONDS}
            wa = {c: (_avg(D[c], ww[c][0][s]), _avg(D[c], ww[c][1][s])) for c in WITHIN}
            # with exactly 50 trials every draw is the same average
            ba = {c: _avg(D[c], wb[c][s] if len(D[c]) > N_AVG else wb[c][s][:1]) for c in CONDS}
            for v in vs:
                for j, c in enumerate(WITHIN):
                    P = ops[v, c][0]
                    out[v][j] += _cos(_signs(wa[c][0], P, count), _signs(wa[c][1], P, count))
                sg = {c: _signs(ba[c], ops[v, c][0], count) for c in CONDS}
                for j, (a, b) in enumerate(BETWEEN):
                    _, ia, ib = np.intersect1d(ops[v, a][1], ops[v, b][1], return_indices=True)
                    x, y = sg[a][:, ia], sg[b][:, ib]
                    out[v][3 + j] += _cos(x, y) if len(x) == len(y) or len(x) == 1 else \
                        _cos(x, np.repeat(y, len(x), 0))
    return {v: (x / N_DRAWS).astype("f4") for v, x in out.items()}


def participant(files, sub, seeds, load=None):
    """All of one participant: read, clean, average and compare. Runs in a worker process.

    seeds: pairs (within, between); the first is run on every variant, the others on those
    the claims file's outcomes need (IN_FILE). load: gives the epochs in place of the archive, for development.
    """
    pos = positions()
    comps, good, logs, evoked, reject = {}, {}, {}, {}, {}
    rcomps, rgood, rreject = {}, {}, {}
    scomps, sgood, sreject = {}, {}, {}
    for c in CONDS:
        h = header(files, sub, c)
        X, info = load_epochs(files, h) if load is None else load(sub, c)
        good[c], comps[c], logs[c] = clean(X)
        logs[c].update(info, head=h)
        # the raw-kurtosis reading, cleaned again only where it removes other channels
        k, z = logs[c]["kurt"], logs[c]["kurt_z"]
        same = np.array_equal(k > KURT, np.abs(z) > KURT)
        rgood[c], rcomps[c], rlog = (good[c], comps[c], logs[c]) if same else clean(X, raw=True)
        rreject[c, "rules"] = np.array([l != "" for l in rcomps[c]["rules"]["labels"]])
        logs[c].update(raw_bad=rlog["bad"], raw_same=same, raw_gap=rlog["round2 rules"]["gap"])
        for r in ("rules", "pulse"):
            reject[c, r] = np.array([l != "" for l in comps[c][r]["labels"]])
        # the same data in units of a third of a microvolt: nothing changes but the rounding
        sgood[c], scomps[c], slog = clean(X * np.float32(SCALE), pulse=False)
        sreject[c, "rules"] = np.array([l != "" for l in scomps[c]["rules"]["labels"]])
        sreject[c, "eye"], lost, _ = by_eye(sub, c, scomps[c]["rules"], sgood[c])
        logs[c]["scaled"] = dict(bad=slog["bad"], labels=scomps[c]["rules"]["labels"], eye_lost=lost)
        del X
        d = comps[c]["rules"]
        reject[c, "eye"], logs[c]["eye_lost"], found = by_eye(sub, c, d, good[c])
        fill = operator(good[c], "none", "interp", pos)[0]
        logs[c]["reviewed"] = [dict(entry=e, label=d["labels"][i], map=fill @ d["A"][:, i], psd=spectrum(d["diff"][:, i]),
                                    mean=d["mean"][i][(T >= -100) & (T <= 400)]) for e, i in found.items()]
        s = [fill @ m for m in logs[c].pop("stages")]
        s = [m - m[:, (T >= -100) & (T <= -10)].mean(1, keepdims=True) for m in s]
        s.append(fill @ np.where(reject[c, "rules"], 0, d["A"]) @ d["mean"])
        logs[c]["stages"] = np.stack(s)[:, :, EVT - T[0]].astype("f4")
        logs[c]["rejected"] = {r: (int(reject[c, r].sum()), len(reject[c, r])) for r in READINGS}
        for r in READINGS:
            d = comps[c]["pulse" if r == "pulse" else "rules"]
            m = np.where(reject[c, r], 0, d["A"]) @ d["mean"][:, EVT - T[0]]
            for ch in CHANNELS:
                P, idx = operator(good[c], "none", ch, pos)
                e = np.full((len(CH), len(EVT)), np.nan)
                e[idx] = P @ m
                evoked[c, ch, r] = e
    count = [0, 0]
    curves = [similarity(comps, good, reject, sub, sw, sb, VARIANTS if k == 0 else IN_FILE, pos, count if k == 0 else None)
              for k, (sw, sb) in enumerate(seeds)]
    raw = similarity(rcomps, rgood, rreject, sub, *seeds[0], RAW, pos, None)
    scaled = similarity(scomps, sgood, sreject, sub, *seeds[0], IN_FILE, pos, None)
    return dict(sub=sub, zeros=count, curves=curves, raw=raw, scaled=scaled, logs=logs, evoked=evoked)


def _job(a):
    return participant(*a)


def run_all(files, seeds, workers=4, subs=range(1, 21)):
    """Every participant, on several processes with one linear-algebra thread each."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as p:
        return list(p.map(_job, [(files, s, seeds) for s in subs]))


# ---------------------------------------------------------------- cluster test (M4 to M6)

TESTS = ["t", "paired t", "rank-sum", "signed-rank"]            # O1 (a) to (d)
BASELINES = ["same index", "mean"]                              # O2 (a), (b)


def _p(cdf, s):
    """Two-sided p, computed only where it can be under 0.05 and set to 1 elsewhere."""
    p = np.ones_like(s)
    a = -np.abs(s)
    k = a < -1.9                                # |statistic| under 1.9 has p > 0.05 for all four tests
    p[k] = 2 * cdf(a[k])
    return p


def _ranksum(r, n):
    s = (r - n * (2 * n + 1) / 2) / np.sqrt(n * n * (2 * n + 1) / 12)
    return s, _p(scipy.special.ndtr, s)


def pointwise(A, B, test):
    """Statistic and two-sided p at each time point. A, B: (..., 20 curves, time)."""
    n = A.shape[-2]
    if test == "t":
        va, vb = A.var(-2, ddof=1), B.var(-2, ddof=1)
        s = (A.mean(-2) - B.mean(-2)) / np.sqrt((va + vb) / n)
        return s, _p(lambda x: scipy.special.stdtr(2 * n - 2, x), s)
    if test == "paired t":
        d = A - B
        s = d.mean(-2) / (d.std(-2, ddof=1) / np.sqrt(n))
        return s, _p(lambda x: scipy.special.stdtr(n - 1, x), s)
    if test == "rank-sum":
        return _ranksum(scipy.stats.rankdata(np.concatenate([A, B], -2), axis=-2)[..., :n, :].sum(-2), n)
    else:
        d = np.moveaxis(A - B, -2, -1)
        r = np.argsort(np.argsort(np.abs(d), axis=-1), axis=-1) + 1.0       # the values have no ties
        s = np.moveaxis(r * np.sign(d), -1, -2).sum(-2) / np.sqrt(n * (n + 1) * (2 * n + 1) / 6)
    return s, _p(scipy.special.ndtr, s)


def clusters(s, p, alpha=0.05):
    """Runs of p < alpha with one sign, over the last axis of (tests, time).

    Returns arrays: test, first, last, sum of p, sum of |statistic|, sign.
    """
    lab = np.where(p < alpha, np.sign(s), 0)
    edge = np.ones(lab.shape, bool)
    edge[:, 1:] = lab[:, 1:] != lab[:, :-1]
    i = np.flatnonzero(edge)
    sp, st = np.add.reduceat(p.ravel(), i), np.add.reduceat(np.abs(s).ravel(), i)
    j = np.r_[i[1:], lab.size] - 1
    ok = lab.ravel()[i] != 0
    n = lab.shape[1]
    return i[ok] // n, i[ok] % n, j[ok] % n, sp[ok], st[ok], lab.ravel()[i][ok]


def cluster_test(curve, test, baseline, rng, n_perm=1000):
    """The paper's cluster test on one comparison. curve: participants x 2000 (baseline, response).

    Every cluster of the response above baseline, with its size by both sums and whether each
    exceeds the 95th percentile of the largest cluster of 1000 random splits of the pooled epochs.
    """
    b, r = curve[:, :1000], curve[:, 1000:]
    if baseline == "mean":
        b = np.repeat(b.mean(1, keepdims=True), 1000, 1)
    s, p = pointwise(r, b, test)
    pool = np.concatenate([r, b])
    n = len(r)
    order = np.argsort(rng.random((n_perm, 2 * n)), axis=1)
    ranks = scipy.stats.rankdata(pool, axis=0)      # the pool, so its ranks, are the same in every split
    big = np.zeros((n_perm, 2))
    for i in range(0, n_perm, 100):
        o = order[i:i + 100]
        if test == "rank-sum":
            ss, pp = _ranksum(ranks[o[:, :n]].sum(1), n)
        else:
            ss, pp = pointwise(pool[o[:, :n]], pool[o[:, n:]], test)
        k, _, _, sp, st, _ = clusters(ss, pp)
        np.maximum.at(big[:, 0], i + k, sp)
        np.maximum.at(big[:, 1], i + k, st)
    q = np.percentile(big, 95, axis=0)
    _, first, last, sp, st, sign = clusters(s[None], p[None])
    cl = [dict(start=int(RESP[first[i]]), end=int(RESP[last[i]]), sum_p=float(sp[i]), sum_stat=float(st[i]),
               by_p=bool(sp[i] > q[0]), by_stat=bool(st[i] > q[1])) for i in range(len(sp)) if sign[i] > 0]
    return dict(clusters=cl, crit=q, s=s, p=p, n_neg=int((sign < 0).sum()))
