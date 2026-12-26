"""Ear-EEG sleep staging on OpenNeuro ds004348, snapshot 1.0.5 (Mikkelsen et al. 2017).

Loading, the electrode rejection rule, the 33 features of Table 1 and Appendix B on three ear
derivations, the bagged trees and the three cross validations. Where a parameter comes from:

- "claims Pn/On": the staging pipeline and open details in claims/mikkelsen-2017.yaml, which cite
  the paper's Methods and Appendix B.
- "Imtiaz 2014": reference 32 of the paper (doi:10.1007/s10439-014-1085-6), section "SEFd".
- "Figueroa 2012": reference 29 (doi:10.1186/1472-6947-12-8), Methods.
- "assumption": neither the paper nor an openly readable reference gives it. The definitions of
  reference 15 (Koley & Dey 2012, not open access) could not be read, so band limits and the
  spectral edge fraction are assumptions, and a second set of values (ALT) is run beside them.
- "standard choice": a detail that is not expected to change a result.
"""

import io
import json
import struct
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
import scipy.io as sio
from scipy import signal, stats

DATASET, VERSION = "ds004348", "1.0.5"
FS = 200
EPOCH = 30 * FS
LEFT = ["ELA", "ELB", "ELE", "ELI", "ELG", "ELK"]
RIGHT = ["ERA", "ERB", "ERE", "ERI", "ERG", "ERK"]
EAR = LEFT + RIGHT
SCALP = ["C3", "C4", "A1", "A2"]
STAGES = ["W", "REM", "N1", "N2", "N3"]  # codes 1 to 5 of the scoring files
SUBJECTS = list(range(1, 10))


# ---------------------------------------------------------------- reading the snapshot

def snapshot_files():
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             "{ filename size annexed directory id urls } } }" % (DATASET, VERSION))
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def fetch(url, start=None, stop=None):
    """The bytes of a file, or of its range [start, stop). Retries, then raises."""
    head = {} if start is None else {"Range": f"bytes={start}-{stop - 1}"}
    for k in range(4):
        try:
            r = requests.get(url, headers=head, timeout=120)
            r.raise_for_status()
            if start is not None and len(r.content) != stop - start:
                raise OSError("short read")
            return r.content
        except (requests.RequestException, OSError):
            if k == 3:
                raise


def base(sub, task="sleep"):
    return f"sub-{sub:03d}/ses-001/eeg/sub-{sub:03d}_ses-001_task-{task}_"


def table(files, name):
    return pd.read_csv(io.BytesIO(fetch(files[name]["urls"][0])), sep="\t")


def scoring(files, sub):
    return table(files, base(sub) + "acq-scoring_events.tsv")


def lights_off(files, sub):
    e = table(files, base(sub) + "events.tsv")
    return float(e.onset[e.trial_type.str.strip() == "Lights Off"].iloc[0])


def signal_layout(files, sub):
    """Where the night's samples are: (url, byte offset, channels, samples, labels).

    Seven subjects have them in the .fdt file. For subjects 2 and 3 the .fdt is a copy of the wake
    recording's, and the night is inside the .set (an uncompressed MATLAB 5 variable `data`)."""
    f = files[base(sub) + "eeg.set"]
    url, size = f["urls"][0], f["size"]
    if size < 100e6:
        m = sio.loadmat(io.BytesIO(fetch(url)), squeeze_me=True, struct_as_record=False)
        get = m.get if "nbchan" in m else (lambda k: getattr(m["EEG"], k))
        assert get("srate") == FS
        fdt = files[base(sub) + "eeg.fdt"]
        assert fdt["size"] == 4 * get("nbchan") * get("pnts")
        return fdt["urls"][0], 0, get("nbchan"), get("pnts"), [c.labels for c in get("chanlocs")]
    head = fetch(url, 0, 184)
    nbytes = struct.unpack("<I", head[132:136])[0]
    nchan, n = struct.unpack("<ii", head[160:168])
    assert head[176:180] == b"\x07\0\0\0" and struct.unpack("<I", head[180:184])[0] == 4 * nchan * n
    rest = sio.loadmat(io.BytesIO(head[:128] + fetch(url, 136 + nbytes, size)),
                       squeeze_me=True, struct_as_record=False)
    assert rest["srate"] == FS and rest["pnts"] == n
    return url, 184, nchan, n, [c.labels for c in rest["chanlocs"]]


def load(files, sub, names=None, task_layout=None, threads=8):
    """Channels `names` of a night, float32 microvolts, shape (channel, sample)."""
    names = names or EAR + SCALP
    url, off, nchan, n, labels = task_layout or signal_layout(files, sub)
    pick = [labels.index(c) for c in names]
    out = np.empty((len(names), n), "f4")
    step = 2**24 // (4 * nchan)

    def one(a):
        b = min(a + step, n)
        raw = fetch(url, off + 4 * nchan * a, off + 4 * nchan * b)
        out[:, a:b] = np.frombuffer(raw, "<f4").reshape(-1, nchan)[:, pick].T

    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(one, range(0, n, step)))
    return out


# ---------------------------------------------------------------- electrode rejection

def pair_power(x, starts, lo=10, hi=35):
    """Mean power density, 10 to 35 Hz, of every derivation i - j of the rows of x, in V^2/Hz.

    Welch, 2 s segments, 1 s overlap, Hanning window (claims, rejected-electrodes, reading a),
    averaged over the segments that begin at `starts`. The density of a difference follows from
    the cross spectra. Returns (mean, median over segments)."""
    w = signal.get_window("hann", 2 * FS)
    freq = np.fft.rfftfreq(2 * FS, 1 / FS)
    band = (freq >= lo) & (freq <= hi)
    c = len(x)
    per = []
    for k in range(0, len(starts), 2000):
        s = np.asarray(starts[k:k + 2000])
        seg = x[:, s[:, None] + np.arange(2 * FS)].astype("f4")
        seg -= seg.mean(-1, keepdims=True)
        f = np.fft.rfft(seg * w.astype("f4"), axis=-1)[..., band]
        per.append(np.stack([(np.abs(f[i] - f[j])**2).mean(-1) for i in range(c) for j in range(c)]))
    per = np.concatenate(per, 1) * 2 / (FS * (w**2).sum()) * 1e-12
    return per.mean(1).reshape(c, c), np.median(per, 1).reshape(c, c)


def electrode_m(p):
    """m_i, the median over j of p_ij (Methods, Channel rejection)."""
    q = p.copy()
    np.fill_diagonal(q, np.nan)
    return np.nanmedian(q, 1)


def derivations(x, good):
    """L-R, L and R from the 12 ear channels (claims P2); a missing one is copied from L."""
    pos = {c: k for k, c in enumerate(EAR)}
    mean = lambda names: (np.mean([x[pos[c]] for c in names if c in good], 0)
                          if any(c in good for c in names) else None)
    diff = lambda a, b: None if a is None or b is None else a - b
    lr = diff(mean(LEFT), mean(RIGHT))
    l = diff(mean(["ELA", "ELB"]), mean(["ELE", "ELI", "ELG", "ELK"]))
    r = diff(mean(["ERA", "ERB"]), mean(["ERE", "ERI", "ERG", "ERK"]))
    have = [d for d in (l, r, lr) if d is not None]
    copied = [n for n, d in zip(("L-R", "L", "R"), (lr, l, r)) if d is None]
    return np.stack([d if d is not None else have[0] for d in (lr, l, r)]).astype("f8"), copied


# ---------------------------------------------------------------- features

# Assumption: usual band limits (reference 15 not readable); delta starts at 2 Hz because the
# features use the 2 to 32 Hz signal (claims P3).
MAIN = dict(delta=(2, 4), theta=(4, 8), alpha=(8, 13), beta=(13, 30), edge=0.95, smooth=False)
# Second set, to show whether the outcome rests on them: other limits in common use, a 90% edge and
# the 9 point moving average that Imtiaz 2014 applies to F26 across epochs. The average crosses the
# borders of the folds, so in this set alone a little of F26 is shared between training and test epochs.
ALT = dict(delta=(2, 4), theta=(4, 7), alpha=(7, 12), beta=(12, 32), edge=0.90, smooth=True)

FEATURES = [f"F{k}" for k in range(1, 34)]


def _bandpass(x, lo, hi):
    """Zero-phase Butterworth, order 4 each way (claims O2, standard choice)."""
    return signal.sosfiltfilt(signal.butter(4, [lo, hi], "band", fs=FS, output="sos"), x)


def _spectra(ep):
    """Power density of the 29 segments of each epoch: 2 s, 1 s overlap, Hanning (claims P3, O1)."""
    w = signal.get_window("hann", 2 * FS)
    seg = np.lib.stride_tricks.sliding_window_view(ep, 2 * FS, axis=-1)[:, ::FS]
    seg = seg - seg.mean(-1, keepdims=True)
    return np.abs(np.fft.rfft(seg * w))**2 * 2 / (FS * (w**2).sum())


def _edge(p, f, frac):
    """The frequency below which `frac` of the power lies, along the last axis."""
    c = np.cumsum(p, -1)
    return f[np.argmax(c >= frac * c[..., -1:], -1)]


def _longest(mask):
    best = run = np.zeros(len(mask), int)
    for k in range(mask.shape[1]):
        run = np.where(mask[:, k], run + 1, 0)
        best = np.maximum(best, run)
    return best


def features(d, other, first, n, defs=MAIN):
    """The 33 features of one derivation `d` for n epochs that begin at sample `first`.

    `other` is the next derivation, for F7. `d` is in microvolts. Returns (n, 33)."""
    b, a = signal.iirnotch(50, 30, fs=FS)
    cut = lambda y: y[first:first + n * EPOCH].reshape(n, EPOCH)
    d = signal.filtfilt(b, a, d)
    eeg_full = _bandpass(d, 2, 32)
    eeg = cut(eeg_full)
    eeg2 = cut(_bandpass(signal.filtfilt(b, a, other), 2, 32))
    emg = cut(_bandpass(d, 32, 80))
    f = np.fft.rfftfreq(2 * FS, 1 / FS)
    F = {}
    # time domain, F1 to F6 (names in Table 1; Hjorth's definitions)
    F["F1"], F["F2"] = stats.skew(eeg, 1), stats.kurtosis(eeg, 1)
    F["F3"] = (np.diff(np.signbit(eeg), axis=1) != 0).mean(1)
    d1, d2 = np.diff(eeg, axis=1), np.diff(eeg, 2, axis=1)
    F["F4"] = d1.std(1) / eeg.std(1)
    F["F5"] = d2.std(1) / d1.std(1) / F["F4"]
    F["F6"] = np.percentile(eeg, 75, axis=1)
    # F7 to F12, Appendix B
    z = lambda y: (y - y.mean(1, keepdims=True)) / y.std(1, keepdims=True)
    F["F7"] = (z(eeg) * z(eeg2)).mean(1)
    pm = _spectra(emg).mean(1)
    F["F8"] = pm[:, (f >= 32) & (f <= 80)].sum(1) * (f[1] - f[0])
    F["F9"] = (emg.reshape(n, 10, -1)**2).mean(-1).min(1)
    F["F10"] = np.abs(emg).max(1) / F["F9"]
    pe = _spectra(cut(_bandpass(d, 0.5, 30))).mean(1)
    full = pe[:, (f >= 0.5) & (f <= 30)].sum(1)
    F["F11"] = pe[:, (f >= 0.5) & (f <= 2)].sum(1) / full
    F["F12"] = pe[:, (f >= 2) & (f <= 5)].sum(1) / full
    # frequency domain, F13 to F28
    s = _spectra(eeg)
    p = s.mean(1)
    keep = (f >= 2) & (f <= 32)
    fk, pk = f[keep], p[:, keep]
    tot = pk.sum(1)
    P = {k: p[:, (f >= defs[k][0]) & (f < defs[k][1])].sum(1) / tot
         for k in ("alpha", "beta", "theta", "delta")}
    A, B, T, D = (P[k] for k in ("alpha", "beta", "theta", "delta"))
    F.update(F13=A, F14=B, F15=T, F16=D, F17=A / D, F18=D / B, F19=D / T, F20=T / A, F21=T / B,
             F22=A / B, F23=(T + D) / (A + B))
    F["F24"], F["F25"] = _edge(pk, fk, defs["edge"]), _edge(pk, fk, 0.5)
    # F26, Imtiaz 2014: mean over fifteen 2 s parts of SEF95 - SEF50 within 8 to 16 Hz
    sb = (f >= 8) & (f <= 16)
    sub = s[:, ::2][:, :, sb]
    F["F26"] = (_edge(sub, f[sb], 0.95) - _edge(sub, f[sb], 0.5)).mean(1)
    if defs["smooth"]:
        F["F26"] = pd.Series(F["F26"]).rolling(9, center=True, min_periods=1).mean().to_numpy()
    F["F27"] = fk[pk.argmax(1)]
    q = pk / tot[:, None]
    F["F28"] = -(q * np.log(q)).sum(1) / np.log(q.shape[1])
    # sleep event proxies, F29 to F33, Appendix B
    band = lambda lo, hi: p[:, (f >= lo) & (f <= hi)]
    F["F29"] = band(11, 16).max(1) / (band(4, 10).mean(1) + band(20, 32).mean(1))
    zz = s[:, :, keep]
    zz = zz - zz.mean(-1, keepdims=True)
    zz = zz / np.sqrt((zz**2).sum(-1, keepdims=True))
    r = zz @ zz.transpose(0, 2, 1)
    m = r.shape[1]
    F["F30"] = (r.sum((1, 2)) - m) / (m * (m - 1))
    F["F31"] = r[:, np.arange(m - 1), np.arange(1, m)].min(1)
    # F32: complex frequency B-spline, 0.5 s support (Appendix B). Assumption (claims O3 a): order 2,
    # bandwidth 5 Hz, centre 13.5 Hz, so 11 to 16 Hz; scaled so a sine at 13.5 Hz gives its amplitude.
    t = np.arange(-FS // 4, FS // 4 + 1) / FS
    env = np.sinc(5 * t / 2)**2
    wav = 2 * env / env.sum() * np.exp(2j * np.pi * 13.5 * t)
    cwt = cut(np.abs(signal.fftconvolve(eeg_full, wav, "same")))
    F["F32"] = cwt.max(1)
    # F33: longest stretch with CWT > 15, TEO > 0.5 and STFT power > 0.3 (Appendix B).
    # Assumption: STFT with a 1 s Hanning window each 0.1 s; the ratio is mean density over mean density.
    y = _bandpass(d, 11, 16)
    teo = np.zeros_like(y)
    teo[1:-1] = y[1:-1]**2 - y[:-2] * y[2:]
    pad = d[first - FS // 2 if first >= FS // 2 else 0:first + n * EPOCH + FS]
    lead = first - max(first - FS // 2, 0)
    pad = np.pad(pad, (FS // 2 - lead, FS))
    st = np.lib.stride_tricks.sliding_window_view(pad, FS)[::20][:n * EPOCH // 20]
    sp = np.empty(len(st), bool)
    ff = np.fft.rfftfreq(FS, 1 / FS)
    num, den = (ff >= 12) & (ff <= 14), (ff >= 4) & (ff <= 32) & ~((ff >= 12) & (ff <= 14))
    hw = signal.get_window("hann", FS)
    for k in range(0, len(st), 50000):
        g = np.abs(np.fft.rfft(st[k:k + 50000] * hw))**2
        sp[k:k + 50000] = g[:, num].mean(1) > 0.3 * g[:, den].mean(1)
    ok = (cwt[:, ::20] > 15) & (cut(teo)[:, ::20] > 0.5) & sp.reshape(n, -1)
    F["F33"] = _longest(ok) * 0.1
    return np.stack([F[k] for k in FEATURES], 1)


def all_features(dv, first, n, defs=MAIN):
    """The 99 features of the three derivations. F7 pairs derivation i with i + 1 (Appendix B)."""
    return np.concatenate([features(dv[i], dv[(i + 1) % 3], first, n, defs) for i in range(3)], 1)


# ---------------------------------------------------------------- one subject, reduced

# The paper's subject number for each dataset subject, from Table 2's scored epochs (the counts are
# all different, so the match is one to one; the notebook shows it).
TABLE2_EPOCHS = [1040, 964, 932, 1150, 491, 926, 758, 293, 857]
TABLE2_USEABLE = [10, 10, 11, 12, 6, 12, 12, 11, 10]


def reduce_subject(files, sub):
    """Everything the notebook needs of one night, small: electrode powers and per-epoch spectra.

    The signals stay in memory only here; the features need the choice of electrodes, which is made
    over all subjects, so they are computed by `subject_features` in a second pass."""
    x = load(files, sub)
    sc = scoring(files, sub)
    off = lights_off(files, sub)
    first, n = round(off * FS), len(sc)
    out = dict(sub=sub, stage=sc.staging.to_numpy(), lights_off=off, samples=x.shape[1],
               nan=np.isnan(x).sum(1), sd=x.std(1), peak=np.abs(x).max(1),
               first=first, n=n)
    whole = np.arange(0, x.shape[1] - 2 * FS, FS)
    scored = np.arange(first, min(first + n * EPOCH, x.shape[1]) - 2 * FS, FS)
    for name, starts in (("whole", whole), ("scored", scored)):
        parts = [pair_power(x[s], starts) for s in (slice(0, 6), slice(6, 12))]
        out["m_" + name] = np.concatenate([electrode_m(p[0]) for p in parts])
        out["median_" + name] = np.concatenate([electrode_m(p[1]) for p in parts])
    # delta power each second in C4-A1, for the check of the scoring's clock
    k = {c: j for j, c in enumerate(EAR + SCALP)}
    c4a1, c3a2 = x[k["C4"]] - x[k["A1"]], x[k["C3"]] - x[k["A2"]]
    w = signal.get_window("hann", 2 * FS).astype("f4")
    f = np.fft.rfftfreq(2 * FS, 1 / FS)
    seg = np.lib.stride_tricks.sliding_window_view(c4a1, 2 * FS)[::FS]
    out["delta"] = np.concatenate([
        (np.abs(np.fft.rfft((q - q.mean(1, keepdims=True)) * w))**2)[:, (f >= 0.5) & (f <= 4)].sum(1)
        for q in np.array_split(seg, 20)])
    out["scalp_psd"] = np.stack([epoch_psd(y, first, n) for y in (c4a1, c3a2)])
    return out


def epoch_psd(y, first, n):
    """Per-epoch Welch spectrum, 0 to 100 Hz, after the 50 Hz notch (claims P3)."""
    b, a = signal.iirnotch(50, 30, fs=FS)
    y = signal.filtfilt(b, a, y.astype("f8"))
    pad = np.pad(y, (0, max(0, first + n * EPOCH - len(y))))
    return _spectra(pad[first:first + n * EPOCH].reshape(n, EPOCH)).mean(1)


def subject_features(files, sub, goods, first, n):
    """Feature sets of one night. `goods` maps a name to the electrodes used under it."""
    x = load(files, sub, EAR)
    x = np.pad(x, ((0, 0), (0, max(0, first + n * EPOCH - x.shape[1]))))
    out, done = {}, {}
    for name, good in goods.items():
        key = tuple(good)
        if key not in done:
            dv, copied = derivations(x, good)
            done[key] = all_features(dv, first, n), copied, dv
        out[name], out[name + "_copied"] = done[key][0], done[key][1]
    dv = done[tuple(goods["main"])][2]
    out["alt"] = all_features(dv, first, n, ALT)
    out["ear_psd"] = epoch_psd(dv[0], first, n)
    return out


# ---------------------------------------------------------------- classification

def forest(xtr, ytr, xte, seed, mtry="sqrt", trees=100):
    """Bagged trees (claims P5): 100 trees, resampling with replacement, Gini, leaves of one epoch.
    `mtry` is the number of features drawn at each split (claims O4)."""
    from sklearn.ensemble import RandomForestClassifier
    m = int(np.ceil(np.sqrt(xtr.shape[1]))) if mtry == "sqrt" else None
    rf = RandomForestClassifier(trees, criterion="gini", max_features=m, min_samples_leaf=1,
                                bootstrap=True, random_state=seed, n_jobs=1)
    return rf.fit(xtr.astype("f4"), ytr).predict(xte.astype("f4"))


def folds(scheme, subj, rng=None):
    """Test sets of a scheme (claims P6, O5). `subj` runs 0 to 8 and the epochs are in time order.

    loo; total (20 blocks of the pool); total-b (20 blocks of each night, one of each per subset);
    individual (10 blocks per subject). With `rng` the subsets are drawn at random."""
    n = len(subj)
    perm = (lambda ix: ix) if rng is None else rng.permutation
    who = [np.flatnonzero(subj == s) for s in np.unique(subj)]
    if scheme == "loo":
        return [(np.setdiff1d(np.arange(n), w), w) for w in who]
    if scheme == "total":
        return [(np.setdiff1d(np.arange(n), t), np.sort(t)) for t in np.array_split(perm(np.arange(n)), 20)]
    if scheme == "total-b":
        cut = [np.array_split(w, 20) for w in who]
        test = [np.concatenate([c[k] for c in cut]) for k in range(20)]
        return [(np.setdiff1d(np.arange(n), t), t) for t in test]
    if scheme == "individual":
        return [(np.setdiff1d(w, t), np.sort(t)) for w in who for t in np.array_split(perm(w), 10)]
    raise ValueError(scheme)


def jobs(scheme, subj, seed, scatter=False):
    """(train, test, seed) for each fold. The random subsets of the neighbour effect use `seed`."""
    rng = np.random.default_rng(seed) if scatter else None
    ss = np.random.SeedSequence(seed).generate_state(100)
    return [(tr, te, int(s)) for (tr, te), s in zip(folds(scheme, subj, rng), ss)]


def kappa(y, p):
    """Cohen's kappa."""
    k = max(y.max(), p.max()) + 1
    c = np.bincount(y * k + p, minlength=k * k).reshape(k, k) / len(y)
    e = c.sum(0) @ c.sum(1)
    return (np.trace(c) - e) / (1 - e)


def relabel(y, stages):
    """Codes 0 to 4 (W, REM, N1, N2, N3) to 3 (W, REM, NREM) or 2 (W, Sleep) stages (claims P7)."""
    return {5: y, 3: np.minimum(y, 2), 2: np.minimum(y, 1)}[stages]


def scores(y, p):
    """Pooled kappa and percentage correct for 5, 3 and 2 stages."""
    pairs = [(relabel(y, s), relabel(p, s)) for s in (5, 3, 2)]
    return [kappa(a, b) for a, b in pairs] + [100 * (a == b).mean() for a, b in pairs]


def confusion(y, p, k=5):
    return np.bincount(y * k + p, minlength=k * k).reshape(k, k)


# ---------------------------------------------------------------- running folds in parallel

_DATA = {}


def _init(data):
    _DATA.update(data)


def _fit(job):
    key, mtry, tr, te, seed = job
    x, y = _DATA[key]
    return forest(x[tr], y[tr], x[te], seed, mtry)


def crossvals(ex, y, subj, runs):
    """The held-out label of every epoch, for each of `runs`: (features, scheme, seed, mtry, scatter).
    The folds of all runs share one queue, so that no worker waits between runs."""
    js = [(k, te, (r[0], r[3], tr, te, s)) for k, r in enumerate(runs) for tr, te, s in jobs(r[1], subj, r[2], r[4])]
    out = np.full((len(runs), len(y)), -1)
    for (k, te, _), p in zip(js, ex.map(_fit, [j[2] for j in js])):
        out[k, te] = p
    assert (out >= 0).all()
    return list(out)


# ---------------------------------------------------------------- larger cohorts

def cohort_curve(ex, y, subj, seed, reps=5):
    """Leave-one-out with k = 1 to 8 training subjects, drawn at random `reps` times for each test
    subject. Returns the pooled kappa and the mean of the subjects' kappas, each of shape (8, reps).
    `reps` is an assumption (the paper gives none)."""
    rng = np.random.default_rng(seed)
    js, tag = [], []
    for k in range(1, 9):
        for r in range(reps):
            for s in range(9):
                tr = rng.choice([t for t in range(9) if t != s], k, replace=False)
                js.append(("main", "sqrt", np.flatnonzero(np.isin(subj, tr)), np.flatnonzero(subj == s),
                           int(rng.integers(2**31))))
                tag.append((k, r))
    res = {}
    for t, j, p in zip(tag, js, ex.map(_fit, js)):
        res.setdefault(t, np.full(len(y), -1))[j[3]] = p
    pooled = [[kappa(y, res[k, r]) for r in range(reps)] for k in range(1, 9)]
    mean = [[np.mean([kappa(y[subj == s], res[k, r][subj == s]) for s in range(9)]) for r in range(reps)]
            for k in range(1, 9)]
    return np.array(pooled), np.array(mean)


def fit_power_law(x, y):
    """Figueroa 2012, eq. 1: y = 1 - a - b x^c, least squares with weights j/m, c in [-1, 0]."""
    from scipy.optimize import least_squares
    x, y = np.asarray(x, float), np.asarray(y, float)
    w = np.sqrt(np.arange(1, len(x) + 1) / len(x))
    best = min((least_squares(lambda p: w * (1 - p[0] - p[1] * x**p[2] - y), [a, 0.3, c],
                              bounds=([0, 0, -1], [1, 2, 0])) for a in (0.2, 0.5) for c in (-0.9, -0.5, -0.1)),
               key=lambda r: r.cost)
    a, b, c = best.x
    return (a, b, c), lambda n: 1 - a - b * np.asarray(n, float)**c
