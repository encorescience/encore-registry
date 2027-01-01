"""Loading OPENNEURO:ds003522 and the resting EEG measures of Nwakamma et al. (2024).

Where the parameters come from:
- "claims A" to "claims F": the parts of the header of claims/nwakamma-2024.yaml, which cite the
  paper (doi:10.1089/neur.2024.0004) and the code of the packages it names.
- HAPPE: github.com/PINE-Lab/HAPPE at commit 80a389a31a81a5446067df59542a7dddf3d17388 (version 3.3),
  including the EEGLAB 2022.0 functions it bundles. HAPPE is MATLAB; the steps the paper lists are
  written again here in Python from that code. Each function names the file it follows.
- FOOOF 1.0.0, the version the paper names, is used itself.

What could not be read from code, as MATLAB's own `wdenoise` is closed: its Bayes method is taken as
the empirical Bayes thresholding of Johnstone and Silverman (2004) that its documentation cites, with
the Cauchy prior and the noise of each level from the median absolute deviation; the signal extension
at the edges is symmetric, MATLAB's default. These are standard choices. This step has not been compared
with MATLAB's or HAPPE's output. Two runs, "universal" (a higher, fixed threshold in its place) and
"no_wavelet" (the step left out), show how far the results depend on it; neither is a reading of the paper.
"""
import io
import json
import os
import time
import warnings
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
import pandas as pd
import pywt
import requests
from scipy import signal, stats
from scipy.optimize import brentq
from scipy.special import eval_legendre

DATASET, TAG = "ds003522", "1.1.0"
FS = 500
ROI = {"FP": ["Fz", "F3", "F4", "Pz", "P3", "P4"],   # Methods, spectral parameterization
       "frontal": ["Fz", "F3", "F4"], "parietal": ["Pz", "P3", "P4"]}  # claim suppfig3-frontal-electrodes-drive
CPZ = np.array([-32.9279, 0.0, 78.363])  # position of CPz in the dataset's code/STEP1_REST_JFC.m
MATLAB_SEED = 5489  # rng('default'), which clean_channels.m sets; numpy's RandomState gives the same stream

_session = requests.Session()


# ---------------------------------------------------------------- reading the snapshot
def _request(url, headers=None, tries=6):
    for k in range(tries):
        try:
            r = _session.get(url, headers=headers, timeout=120)
            if r.status_code in (200, 206):
                return r.content
        except requests.RequestException:
            pass
        time.sleep(2 ** k)
    raise IOError(f"could not read {url}")


def list_files(tag=TAG):
    """The files of a snapshot, by name, with the size, id and pinned URL of each."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    for k in range(6):
        try:
            r = _session.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
            files = r.json()["data"]["snapshot"]["files"]
            return {f["filename"]: f for f in files if not f["directory"]}
        except (requests.RequestException, KeyError, TypeError, ValueError):
            time.sleep(2 ** k)
    raise IOError("could not list the snapshot")


def read(files, name):
    return _request(files[name]["urls"][0])


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(read(files, name)), sep="\t")


def eeg_name(sub, suffix, ses=1):
    return f"{sub}/ses-0{ses}/eeg/{sub}_ses-0{ses}_task-ThreeStimAuditoryOddball_{suffix}"


SCORES = {"composite": "Exec_Composite", "fluency": "Fluency_Fac", "control": "CogCtl_Fac", "memory": "WM_Fac"}


def load_people(files):
    """participants.tsv, and the scores and demographics of code/BigAgg_4BIDS.xlsx as one row a person."""
    part = read_tsv(files, "participants.tsv")
    book = pd.read_excel(io.BytesIO(read(files, "code/BigAgg_4BIDS.xlsx")), sheet_name=None)
    s1 = book["S1"]
    num = lambda x: pd.to_numeric(x, errors="coerce").to_numpy(float)
    people = pd.DataFrame({"id": s1.SubID, "ursi": s1.URSI, "control": s1.ControlEquals1, "female": s1.FemaleEquals1,
                           "age": s1.Age, "education": s1.YearsEducation, "days": num(s1.DaysSinceInjuryVisit1)})
    for k, sheet in enumerate(("S1", "S2", "S3"), 1):
        assert (book[sheet].SubID.values == s1.SubID.values).all()
        for name, col in SCORES.items():
            people[f"{name}{k}"] = num(book[sheet][col])
    people["days2"], people["days3"] = num(book["S2"].DaysSinceS1), num(book["S3"].DaysSinceS2)
    return part, people, book["Notes"]


def rest_blocks(events, codes=("S  3", "S  4")):
    """[(start, end)] in seconds of each run of rest triggers. S3 and S4 (eyes closed) come once a second
    (events.tsv, and stimuli/Rest_3AOB_mTBIEEG.m); a block ends 1 s after its last trigger."""
    t = np.sort(events.onset[events.value.isin(codes)].to_numpy(float))
    if not len(t):
        return []
    parts = np.split(t, np.flatnonzero(np.diff(t) > 2.5) + 1)
    return [(p[0], p[-1] + 1.0) for p in parts]


def read_block(files, sub, start, end, n_channels=65):
    """One stretch of a recording, channels by samples, in the file's units (microvolts)."""
    f = files[eeg_name(sub, "eeg.fdt")]
    size = 4 * n_channels
    a, b = int(round(start * FS)), min(int(round(end * FS)), f["size"] // size)
    raw = _request(f["urls"][0], {"Range": f"bytes={a * size}-{b * size - 1}"})
    return np.frombuffer(raw, "<f4").reshape(-1, n_channels).T.astype(float)


def positions(files, sub):
    e = read_tsv(files, eeg_name(sub, "electrodes.tsv"))
    xyz = e[["x", "y", "z"]].apply(pd.to_numeric, errors="coerce").to_numpy(float)
    return list(e.name), xyz


# ---------------------------------------------------------------- HAPPE's steps
def bandpass(x, lo=1.0, hi=100.0):
    """pop_eegfiltnew.m: Hamming windowed sinc, order 3.3 / (1 Hz / srate) = 1650, cut-offs half a transition
    band outside the pass band, ends padded with the end values. Applied to each block apart, as EEGLAB
    does at a boundary. As in firws.m, each low-pass has unit gain at 0 Hz, so the band-pass has none there:
    the recordings sit on offsets of up to tens of millivolts, which a small gain at 0 Hz would let through."""
    b = signal.firwin(1651, hi + 0.5, window="hamming", fs=FS) - signal.firwin(1651, lo - 0.5, window="hamming", fs=FS)
    pad = 825
    y = np.concatenate([np.repeat(x[:, :1], pad, 1), x, np.repeat(x[:, -1:], pad, 1)], 1)
    return signal.oaconvolve(y, b[None], mode="valid", axes=1)


def clean_line(x, lines=(60.0, 120.0), p=0.01, scan=2.0, win=4 * FS, max_iter=10):
    """cleanLineNoise.m with happe_reduceLN.m's settings: in each 4 s window, a sine at the frequency of highest
    Thomson F within 1 Hz of each line is fitted with 7 tapers and taken out, up to 10 times."""
    tapers = signal.windows.dpss(win, 4, 7) * np.sqrt(FS)             # K x N
    nfft = 2 ** (int(np.ceil(np.log2(win))) + 2)
    f_all = np.arange(nfft) * FS / nfft
    idx = [np.arange(np.argmin(abs(f_all - (l - scan / 2))), np.argmin(abs(f_all - (l + scan / 2))) + 1) for l in lines]
    centre = [int(np.argmin(abs(f_all[i] - l))) for i, l in zip(idx, lines)]
    t = np.arange(win)
    F = [np.exp(-2j * np.pi * np.outer(f_all[i], t) / FS) / FS for i in idx]
    TF = [(f[:, None, :] * tapers[None]).reshape(-1, win) for f in F]  # (nf * K) x N
    H0 = tapers[0::2].sum(1)
    H0sq = (H0 ** 2).sum()
    sig = stats.f.ppf(1 - p, 2, 12)
    out = x.copy()
    n_win = x.shape[1] // win
    used = n_win * win

    def project(y, j):
        w = y[:, :used].reshape(-1, win)
        return (TF[j] @ w.T).reshape(len(idx[j]), 7, y.shape[0], n_win)

    active = np.ones((x.shape[0], len(lines)), bool)
    level = np.stack([10 * np.log10((abs(project(out, j)[centre[j]]) ** 2).mean((0, 2))) for j in range(len(lines))], 1)
    for _ in range(max_iter):
        rows = np.flatnonzero(active.any(1))
        if not len(rows):
            break
        fit = np.zeros((len(rows), n_win, win))
        found = np.zeros((len(rows), len(lines)), bool)
        for j in range(len(lines)):
            J = project(out[rows], j)
            A = np.tensordot(H0, J[:, 0::2], (0, 1)) / H0sq
            den = (abs(J[:, 0::2] - A[:, None] * H0[None, :, None, None]) ** 2).sum(1) + (abs(J[:, 1::2]) ** 2).sum(1)
            Fv = 6 * abs(A) ** 2 * H0sq / den
            k = Fv.argmax(0)
            c, w = np.indices(k.shape)
            ok = (Fv[k, c, w] >= sig) & active[rows, j][:, None]
            amp = np.where(ok, A[k, c, w] * FS, 0)
            fit += 2 * np.real(np.exp(2j * np.pi * f_all[idx[j]][k][..., None] * t / FS) * amp[..., None])
            found[:, j] = ok.any(1)
        out[rows, :used] -= fit.reshape(len(rows), used)
        new = np.stack([10 * np.log10((abs(project(out[rows], j)[centre[j]]) ** 2).mean((0, 2)))
                        for j in range(len(lines))], 1)
        active[rows] &= found & (level[rows] - new >= 0)
        level[rows] = new
    return out


def _design_fir(n, f, a):
    """design_fir.m of clean_rawdata: frequency sampling with a Hamming window."""
    from scipy.interpolate import PchipInterpolator
    nfft = 512
    h = PchipInterpolator(np.round(np.array(f) * nfft), a)(np.arange(nfft + 1))
    h = h * np.exp(-0.5j * n * np.pi * np.arange(nfft + 1) / nfft)
    return np.real(np.fft.ifft(np.concatenate([h, np.conj(h[-2:0:-1])])))[:n + 1] * np.hamming(n + 1)


def _spline_weights(src, dst):
    """sphericalSplineInterpolate.m (clean_rawdata), order 4, lambda 1e-5."""
    src, dst = (v / np.linalg.norm(v, axis=1, keepdims=True) for v in (src, dst))
    n = np.arange(1, 60)

    def g(c):
        return ((2 * n + 1) / (n * n + n) ** 4.0 * eval_legendre(n, np.clip(c, -1, 1)[..., None])).sum(-1) / (4 * np.pi)
    k = len(src)
    C = np.ones((k + 1, k + 1))
    C[:k, :k] = g(src @ src.T) + 1e-5 * np.eye(k)
    C[k, k] = 0
    return np.hstack([g(dst @ src.T), np.ones((len(dst), 1))]) @ np.linalg.pinv(C)[:, :-1]


_projectors = {}


def _random_projector(xyz, seed):
    """The electrodes have the same positions in every file, so the projectors are kept from one participant to the next."""
    key = (seed, xyz.tobytes())
    if key not in _projectors:
        if len(_projectors) > 60:
            _projectors.clear()
        _projectors[key] = _make_projector(xyz, seed)
    return _projectors[key]


def _make_projector(xyz, seed, n_samples=50):
    """calc_projector and randsample in clean_channels.m, with MATLAB's random stream."""
    k = len(xyz)
    size = int(np.floor(0.25 * k + 0.5))
    rng = np.random.RandomState(seed)
    P = np.zeros((k, k, n_samples), np.float32)     # source x channel x sample
    for s in range(n_samples - 1, -1, -1):
        left, pick = list(range(k)), []
        while len(pick) < size:
            pick.append(left.pop(int(np.floor(1 + (len(left) - 1) * rng.random_sample() + 0.5)) - 1))
        P[pick, :, s] = _spline_weights(xyz[pick], xyz).T
    return P.reshape(k, -1)


def _mad(x, axis=-1):
    return np.median(abs(x - np.median(x, axis, keepdims=True)), axis)


def _bad_by_neighbours(x, low, xyz, corr, noise, seed, max_bad=0.5, win=5 * FS):
    """clean_channels.m: high frequency noise, and correlation with the median of 50 spline reconstructions
    from random quarters of the channels, in 5 s windows, below `corr` for more than half of the time."""
    r = _mad(x - low) / _mad(low)
    z = (r - np.median(r)) / (_mad(r) * 1.4826)
    P = _random_projector(xyz, seed)
    starts = np.arange(0, x.shape[1] - win, win)
    k = len(x)
    c = np.zeros((k, len(starts)))
    for i, s in enumerate(starts):
        X = low[:, s:s + win].T.astype(np.float32)
        Y = np.partition((X @ P).reshape(win * k, 50), 24, axis=1)[:, 24].reshape(win, k)
        c[:, i] = (X * Y).sum(0) / np.sqrt((X ** 2).sum(0) * (Y ** 2).sum(0))
    return ((c < corr).sum(1) * win > max_bad * x.shape[1]) | (z > noise)


def bad_channels(x, xyz, seed=MATLAB_SEED):
    """happe_detectBadChans.m, the branch for data that are not low density. A mask of bad channels."""
    keep = np.arange(len(x))
    flat = np.zeros(len(x), bool)
    for c in range(len(x)):
        same = np.concatenate([[0], abs(np.diff(x[c])) < 20 * np.finfo(float).eps, [0]]).astype(int)
        d = np.diff(same)
        run = np.flatnonzero(d == -1) - np.flatnonzero(d == 1)
        flat[c] = len(run) > 0 and run.max() > 3 * FS
    keep = keep[~flat]
    b = _design_fir(100, [0, 90 / FS, 100 / FS, 1], [1, 1, 0, 0])
    low = signal.filtfilt(b, [1.0], x, axis=1)
    keep = keep[~_bad_by_neighbours(x[keep], low[keep], xyz[keep], 0.1, 20, seed)]
    # pop_rejchan.m on the spectrum of spectopo.m: 1 s Hamming windows, no overlap, 0.5 Hz bins, 1 to 100 Hz
    f, s = signal.welch(x[keep], FS, np.hamming(FS), FS, 0, 2 * FS, detrend=False)
    s = 10 * np.log10(s[:, (f >= 1) & (f <= 100)])
    low_db = np.flatnonzero(s.mean(0) < -20)
    if len(low_db) and low_db[0] + 1 > 11:
        s = s[:, :low_db[0] + 1 - 10]
    z = (s - s.mean(0)) / s.std(0, ddof=1)
    keep = keep[~((z.min(1) < -5) | (z.max(1) > 3.5))]
    keep = keep[~_bad_by_neighbours(x[keep], low[keep], xyz[keep], 0.8, 6, seed)]
    bad = np.ones(len(x), bool)
    bad[keep] = False
    return bad


def _bayes_threshold(z):
    """Empirical Bayes threshold of Johnstone and Silverman (2004), Cauchy prior, for coefficients of unit noise."""
    phi = lambda t: np.exp(-t * t / 2) / np.sqrt(2 * np.pi)
    odds = lambda t: 2 * (stats.norm.cdf(t) - t * phi(t) - 0.5) / (t * t * np.exp(-t * t / 2))  # 1/w - 1
    x2 = np.minimum(z * z, 1400.0)
    beta = np.where(x2 < 1e-10, -0.5, np.expm1(x2 / 2) / np.maximum(x2, 1e-10) - 1)
    lo, hi = 1 / (1 + odds(np.sqrt(2 * np.log(len(z))))), 1.0
    score = lambda w: (beta / (1 + w * beta)).sum()
    if score(hi) >= 0:
        return 0.0
    if score(lo) > 0:
        for _ in range(30):
            mid = np.sqrt(lo * hi)
            lo, hi = (mid, hi) if score(mid) > 0 else (lo, mid)
        w = np.sqrt(lo * hi)
    else:
        w = lo
    return brentq(lambda t: odds(t) - (1 / w - 1), 1e-2, 10) if odds(1e-2) < 1 / w - 1 else 0.0


def wavelet_clean(x, rule="bayes"):
    """happe_wavThresh.m: wdenoise with bior4.4, level 9, Bayes, Hard, LevelDependent gives the artifact, which is
    subtracted. The approximation (below about 0.5 Hz) is part of the artifact. rule "universal" puts the threshold
    sqrt(2 log n) of Donoho and Johnstone in place of the Bayes one, as a test of how much the threshold matters."""
    out = np.empty_like(x)
    for c in range(len(x)):
        coef = pywt.wavedec(x[c], "bior4.4", mode="symmetric", level=9)
        for j in range(1, 10):
            d = coef[j]
            sd = np.median(abs(d)) / 0.6745
            if sd > 0:
                limit = _bayes_threshold(d / sd) if rule == "bayes" else np.sqrt(2 * np.log(x.shape[1]))
                coef[j] = np.where(abs(d) > limit * sd, d, 0)
        out[c] = x[c] - pywt.waverec(coef, "bior4.4", mode="symmetric")[:x.shape[1]]
    return out


def _surprise(v, bins=1000):
    """jointprob.m and realproba.m: minus the summed log probability of each segment (last two axes: segment, sample)."""
    lo, hi = v.min(), v.max()
    k = np.floor((v - lo) / (hi - lo) * (bins - 1)).astype(int)
    p = np.bincount(k.ravel(), minlength=bins) / k.size
    return -np.log(p[k]).sum(-1)


def keep_segments(seg, limit=3.0):
    """happe_segRej.m with pop_jointprob.m: segments within 3 SD in every channel and over all channels.
    seg is channels x segments x samples."""
    z = lambda v: (v - v.mean(-1, keepdims=True)) / v.std(-1, ddof=1, keepdims=True)
    local = z(np.stack([_surprise(c) for c in seg]))
    whole = z(np.array([_surprise(seg[:, s].reshape(1, -1))[0] for s in range(seg.shape[1])]))
    return ~((abs(local) > limit).any(0) | (abs(whole) > limit))


def interpolate(x, xyz, bad):
    """eeg_interp.m, spherical: Legendre terms 1 to 7, order 4."""
    if not bad.any():
        return x
    u = xyz / np.linalg.norm(xyz, axis=1, keepdims=True)

    def g(a, b):
        e = 1 - np.linalg.norm(a[:, None] - b[None], axis=2)
        return sum((2 * n + 1) / (n ** 4 * (n + 1) ** 4) * eval_legendre(n, e) for n in range(1, 8)) / (4 * np.pi)
    good = ~bad
    C = np.linalg.pinv(np.vstack([g(u[good], u[good]), np.ones(good.sum())]))[:, :-1]
    mean = x[good].mean(0)
    out = x.copy()
    out[bad] = (g(u[bad], u[good]) @ C) @ (x[good] - mean) + mean
    return out


# ---------------------------------------------------------------- spectra (claims B)
WIN = np.hamming(2 * FS)
FREQS = np.arange(1, 50.25, 0.5)      # 0.5 Hz grid of a 2 s window; the 1 Hz grid is every second bin


def spectra(seg):
    """Power (microvolts^2 / Hz) per channel, 2 s Hamming windows. 'joined': Welch with 50% overlap over the kept
    segments joined end to end; 'within': one window in each segment, averaged (claims B2)."""
    c, n, m = seg.shape
    sel = slice(2, 101)
    _, joined = signal.welch(seg.reshape(c, n * m), FS, WIN, 2 * FS, FS, detrend=False)
    _, within = signal.welch(seg.reshape(c, n * m), FS, WIN, 2 * FS, 0, detrend=False)
    return {"joined": joined[:, sel], "within": within[:, sel]}


def _finish(clean, xyz, bad, lengths, cpz=False):
    """Segments, rejection, interpolation and average reference (happe_segment, happe_segRej, eeg_interp, pop_reref)."""
    n = 2 * FS
    starts = np.concatenate([[0], np.cumsum(lengths)[:-1]])
    seg = np.concatenate([clean[:, s:s + (k // n) * n].reshape(len(clean), -1, n) for s, k in zip(starts, lengths)], 1)
    kept = keep_segments(seg[~bad])
    seg = seg[:, kept]
    flat = seg.reshape(len(seg), -1)
    if cpz:        # the online reference comes back as a channel of zeros (HAPPE_v3.m, "flatline" channel)
        flat = np.vstack([flat, np.zeros(flat.shape[1])])
        xyz, bad = np.vstack([xyz, CPZ]), np.append(bad, False)
    flat = interpolate(flat, xyz, bad)
    flat = flat - flat.mean(0)
    return {"spectra": spectra(flat.reshape(len(flat), -1, n)), "segments": len(kept), "kept": int(kept.sum())}


def process(files, sub, seeds=(), variants=True):
    """All preprocessing runs of one participant: spectra per channel, and the quality measures."""
    ev = read_tsv(files, eeg_name(sub, "events.tsv"))
    names, xyz = positions(files, sub)
    blocks = rest_blocks(ev)
    raw = [read_block(files, sub, a, b) for a, b in blocks]
    opens = [read_block(files, sub, a, b) for a, b in rest_blocks(ev, ("S  1", "S  2"))]
    back = [names.index(c) for c in ("O1", "Oz", "O2", "PO7", "PO3", "POz", "PO4", "PO8")]

    def alpha(bl):       # median over posterior channels of 8 to 12 Hz power, for the check of the trigger codes
        p = [signal.welch(signal.detrend(b[back]), FS, nperseg=2 * FS)[1][:, 16:25].mean(1) for b in bl]
        return float(np.median(np.mean(p, 0)))
    veog = names.index("VEOG")
    assert veog == 63 and names[64] == "EKG"
    out = {"sub": sub, "blocks": blocks, "names": names[:64], "alpha_closed_open": alpha(raw) / alpha(opens),
           "raw_sd": np.median(np.concatenate([signal.detrend(b[:63]) for b in raw], 1).std(1)),
           "seconds": sum(b.shape[1] for b in raw) / FS, "runs": {}}
    done, found = {}, {}

    def run(name, blocks_x, channels, seed=MATLAB_SEED, line_first=False, cpz=False, key="both", wavelet="bayes"):
        """The filter, CleanLine and the wavelet step treat each channel alone, so runs share them."""
        if key not in done:
            b = [v[:64] for v in blocks_x]
            lengths = [v.shape[1] for v in b]
            if line_first:
                y = clean_line(np.concatenate([v - v.mean(1, keepdims=True) for v in b], 1))
                y = np.concatenate([bandpass(v) for v in np.split(y, np.cumsum(lengths)[:-1], 1)], 1)
            else:
                y = clean_line(np.concatenate([bandpass(v) for v in b], 1))
            done[key] = (y, wavelet_clean(y), lengths)
        y, clean, lengths = done[key]
        if wavelet != "bayes":
            clean = y if wavelet == "none" else wavelet_clean(y, wavelet)
        y, clean = y[:channels], clean[:channels]
        if (key, channels, seed) not in found:         # the same data and random subsets give the same channels
            found[key, channels, seed] = bad_channels(y, xyz[:channels], seed)
        bad = found[key, channels, seed]
        r = _finish(clean, xyz[:channels], bad, lengths, cpz)
        r.update(seconds=y.shape[1] / FS, bad=[names[i] for i in np.flatnonzero(bad)], channels=channels)
        out["runs"][name] = r

    run("main", raw, 64)
    run("universal", raw, 64, wavelet="universal")
    run("no_wavelet", raw, 64, wavelet="none")
    for k, s in enumerate(seeds, 1):
        run(f"seed{k}", raw, 64, seed=s)
    if variants:
        run("line_first", raw, 64, line_first=True, key="line_first")
        run("scalp63", raw, 63)
        run("cpz", raw, 63, cpz=True)
        run("first", raw[:1], 64, key="first")
        run("last", raw[-1:], 64, key="last")
    return out


def process_all(files, subs, seeds=(), workers=4):
    slim = {k: v for k, v in files.items() if any(k.startswith(s + "/ses-01") for s in subs)}
    with ProcessPoolExecutor(workers) as ex:
        jobs = [ex.submit(process, slim, s, seeds) for s in subs]
        return {j.result()["sub"]: j.result() for j in jobs}


# ---------------------------------------------------------------- FOOOF (claims C) and canonical measures (claims E)
ALPHA, BETA = (5, 15), (16, 31)   # Methods, spectral parameterization, paragraph 2
BANDS = {"delta": (1, 4), "theta": (5, 8), "alpha": (9, 12), "beta1": (13, 21), "beta2": (22, 30), "gamma": (31, 50)}


def peaks(freqs, power):
    """Every peak of the same fit, as (centre frequency, height above the aperiodic fit)."""
    from fooof import FOOOF
    fm = FOOOF((2, 12), 8, 0, 2, "fixed", verbose=False)
    fm.fit(freqs, power, [1, 50])
    return [(round(float(c), 2), round(float(h), 2)) for c, h, _ in fm.peak_params_]


def fooof_fit(freqs, power):
    """One FOOOF 1.0.0 fit with the paper's settings. Row of parameters; a missing peak gives NaN.
    cf, pw, sd: centre, height above the aperiodic fit and Gaussian SD of the highest peak in the range (FOOOF's
    own bandwidth is twice the SD). gpw is the Gaussian height."""
    from fooof import FOOOF
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        fm = FOOOF(peak_width_limits=(2, 12), max_n_peaks=8, min_peak_height=0, peak_threshold=2,
                   aperiodic_mode="fixed", verbose=False)
        fm.fit(freqs, power, [1, 50])
    r = {"offset": fm.aperiodic_params_[0], "exponent": fm.aperiodic_params_[1], "r2": fm.r_squared_, "peaks": fm.n_peaks_}
    p, g = fm.peak_params_, fm.gaussian_params_
    for band, (lo, hi) in (("alpha", ALPHA), ("beta", BETA)):
        k = np.flatnonzero((p[:, 0] >= lo) & (p[:, 0] <= hi)) if len(p) else []
        i = k[np.argmax(p[k, 1])] if len(k) else None
        r.update({f"{band}_cf": np.nan, f"{band}_pw": np.nan, f"{band}_sd": np.nan, f"{band}_gpw": np.nan} if i is None else
                 {f"{band}_cf": p[i, 0], f"{band}_pw": p[i, 1], f"{band}_sd": g[i, 2], f"{band}_gpw": g[i, 1]})
    return r


def region_power(person, run="main", region="FP", welch="joined"):
    r = person["runs"][run]
    p = r["spectra"][welch]
    if region == "whole64":                   # VEOG counted as an EEG channel
        return p[:64]
    if region == "whole":
        rows = [i for i in range(len(p)) if i != 63 or run == "cpz"]
    else:
        rows = [person["names"].index(c) for c in ROI[region]]
    return p[rows]


def parameterize(person, run="main", region="FP", welch="joined", grid=1.0, how="mean"):
    """FOOOF measures of one participant and region. how: 'mean' of linear power, 'log' mean of log power, or
    'channels', one fit for each channel with the parameters averaged (claims B3)."""
    p = region_power(person, run, region, welch)
    k = slice(None, None, 2) if grid == 1.0 else slice(None)
    f = FREQS[k]
    if how == "channels":
        return pd.DataFrame([fooof_fit(f, q[k]) for q in p]).mean().to_dict()
    y = 10 ** np.log10(p).mean(0) if how == "log" else p.mean(0)
    return fooof_fit(f, y[k])


def _table_job(a):
    return parameterize(a[0], **a[1])


def table(data, subs, workers=4, **kw):
    """`parameterize` for every participant, as a table indexed by participant."""
    run = kw.get("run", "main")
    slim = [{"names": data[s]["names"], "runs": {run: data[s]["runs"][run]}} for s in subs]
    with ProcessPoolExecutor(workers) as ex:
        rows = list(ex.map(_table_job, [(p, kw) for p in slim]))
    return pd.DataFrame(rows, index=subs)


def canonical(person, run="main", region="FP", welch="joined", grid=1.0, form="sum", by_channel=False,
              how="mean"):
    """Relative power in the supplement's bands, and the alpha peak frequency over 8 to 12 Hz (iaf8) and
    9 to 12 Hz (iaf9) (claims E). form: 'sum' or 'trapz'. how: 'mean' of linear power over the channels or 'log', the
    mean of log power (claims B3)."""
    p = region_power(person, run, region, welch)
    if how == "log":
        p = 10 ** np.log10(p).mean(0, keepdims=True)
    k = slice(None, None, 2) if grid == 1.0 else slice(None)
    f, p = FREQS[k], p[:, k]
    p = p if by_channel else p.mean(0, keepdims=True)
    total = (lambda y, x: y.sum(1)) if form == "sum" else (lambda y, x: np.trapezoid(y, x, axis=1))
    r = {}
    for band, (lo, hi) in BANDS.items():
        i = (f >= lo) & (f <= hi)
        r[band] = float((total(p[:, i], f[i]) / total(p, f)).mean())
    for name, lo in (("iaf8", 8), ("iaf9", 9)):
        i = np.flatnonzero((f >= lo) & (f <= 12))
        r[name] = float(f[i[p[:, i].argmax(1)]].mean())
    return r


# ---------------------------------------------------------------- models (claims D and F)
def _irls(X, y, offset=0.0, n_iter=60):
    b = np.zeros(X.shape[1])
    for _ in range(n_iter):
        mu = 1 / (1 + np.exp(-np.clip(X @ b + offset, -35, 35)))
        w = np.maximum(mu * (1 - mu), 1e-12)
        step = np.linalg.lstsq(X.T @ (X * w[:, None]), X.T @ (y - mu), rcond=None)[0]
        b = b + step
        if abs(step).max() < 1e-10:
            break
    eta = X @ b + offset
    return b, float((y * eta - np.logaddexp(0, eta)).sum())


def logistic(d, measure, drop_influential=False):
    """Logistic regression of group (control = 1) on one measure with education, age and sex (claims D). Wald p,
    profile likelihood interval, and the participants with Cook's distance above 0.5."""
    d = d[["control", measure, "education", "age", "female"]].dropna().astype(float)
    y = d.control.to_numpy()
    Z = d[[measure, "education", "age", "female"]].to_numpy()
    sd = Z.std(0, ddof=1)
    X = np.column_stack([np.ones(len(y)), (Z - Z.mean(0)) / sd])
    b, ll = _irls(X, y)
    mu = 1 / (1 + np.exp(-X @ b))
    w = mu * (1 - mu)
    cov = np.linalg.inv(X.T @ (X * w[:, None]))
    h = w * np.einsum("ij,jk,ik->i", X, cov, X)
    cook = ((y - mu) ** 2 / w) * h / (1 - h) ** 2 / X.shape[1]
    if drop_influential and (cook > 0.5).any():
        return logistic(d[cook <= 0.5], measure)
    se = np.sqrt(cov[1, 1])
    rest = np.delete(X, 1, 1)
    gap = lambda v: 2 * (ll - _irls(rest, y, X[:, 1] * v)[1]) - stats.chi2.ppf(0.95, 1)
    lims = []
    for sign in (-1, 1):
        far = 2.5
        while gap(b[1] + sign * far * se) < 0 and far < 40:
            far *= 1.5
        lims.append(brentq(gap, *sorted((b[1], b[1] + sign * far * se)), xtol=1e-6) if far < 40 else sign * np.inf)
    m, c = Z[y == 0, 0], Z[y == 1, 0]
    return {"n_mtbi": len(m), "n_control": len(c), "mtbi": m.mean(), "mtbi_sd": m.std(ddof=1), "control": c.mean(),
            "control_sd": c.std(ddof=1), "logodds": b[1] / sd[0], "low": lims[0] / sd[0], "high": lims[1] / sd[0],
            "p": 2 * stats.norm.sf(abs(b[1] / se)), "max_cook": cook.max(), "influential": list(d.index[cook > 0.5])}


def mixed(y, X, group, slope=None):
    """Linear mixed model by REML with a random intercept and, with `slope`, a correlated random slope for each group.
    Returns estimates, standard errors, Satterthwaite degrees of freedom, and Nakagawa's conditional R2.
    The degrees of freedom follow lmerTest: 2 v^2 / (g' A g), g the gradient of the coefficient's variance and A
    twice the inverse Hessian of the REML deviance, both in the covariance parameters."""
    from scipy.optimize import minimize
    y, X = np.asarray(y, float), np.asarray(X, float)
    group = np.asarray(group)
    Z = np.ones((len(y), 1)) if slope is None else np.column_stack([np.ones(len(y)), np.asarray(slope, float)])
    idx = [np.flatnonzero(group == g) for g in pd.unique(group)]
    q = Z.shape[1]

    def G_of(t):
        if q == 1:
            return np.array([[t[0] ** 2]])
        L = np.array([[t[0], 0], [t[1], t[2]]])
        return L @ L.T

    def parts(t):
        G, s2 = G_of(t), t[-1] ** 2
        A, B, C, logdet = 0, 0, 0, 0.0
        for i in idx:
            V = Z[i] @ G @ Z[i].T + s2 * np.eye(len(i))
            sign, ld = np.linalg.slogdet(V)
            VX = np.linalg.solve(V, X[i])
            A, B, C, logdet = A + X[i].T @ VX, B + VX.T @ y[i], C + y[i] @ np.linalg.solve(V, y[i]), logdet + ld
        beta = np.linalg.solve(A, B)
        return beta, A, logdet + np.linalg.slogdet(A)[1] + C - B @ beta

    dev = lambda t: parts(t)[2] if abs(t[-1]) > 1e-4 else 1e10
    s = y.std()
    starts = [[.7 * s, .5 * s]] if q == 1 else [[.7 * s, 0, .2 * s, .5 * s], [.7 * s, -.1 * s, .05 * s, .5 * s], [.7 * s, .1 * s, .01 * s, .4 * s]]
    fits = [minimize(dev, t0, method="Nelder-Mead", options=dict(maxiter=8000, maxfev=8000, xatol=1e-8, fatol=1e-10)) for t0 in starts]
    t = min(fits, key=lambda r: r.fun).x
    beta, A, d = parts(t)
    C = np.linalg.inv(A)
    n, e = len(t), 1e-4 * np.maximum(abs(t), 1e-2)
    E = np.diag(e)
    H = np.array([[(dev(t + E[i] + E[j]) - dev(t + E[i] - E[j]) - dev(t - E[i] + E[j]) + dev(t - E[i] - E[j])) / (4 * e[i] * e[j])
                   for j in range(n)] for i in range(n)])
    val, vec = np.linalg.eigh((H + H.T) / 2)
    ok = val > 1e-6 * val.max()
    Ainv = 2 * (vec[:, ok] / val[ok]) @ vec[:, ok].T
    grad = np.array([(np.linalg.inv(parts(t + E[i])[1]) - np.linalg.inv(parts(t - E[i])[1])) / (2 * e[i]) for i in range(n)])
    G, s2 = G_of(t), t[-1] ** 2
    fixed = (X @ beta).var()
    rand = np.einsum("ij,jk,ik->i", Z, G, Z).mean()

    def test(c):
        c = np.asarray(c, float)
        v = c @ C @ c
        g = np.array([c @ gi @ c for gi in grad])
        df = 2 * v * v / max(g @ Ainv @ g, 1e-300)
        est, se = c @ beta, np.sqrt(v)
        tq = stats.t.ppf(0.975, df)
        return {"b": est, "se": se, "df": df, "p": 2 * stats.t.sf(abs(est / se), df), "low": est - tq * se, "high": est + tq * se,
                "p_normal": 2 * stats.norm.sf(abs(est / se))}
    corr = np.nan if q == 1 else G[0, 1] / np.sqrt(max(G[0, 0] * G[1, 1], 1e-300))
    return {"beta": beta, "test": test, "G": G, "s2": s2, "corr": corr, "deviance": d, "r2c": (fixed + rand) / (fixed + rand + s2),
            "r2m": fixed / (fixed + rand + s2), "singular": bool(np.linalg.eigvalsh(G).min() < 1e-4 * s2),
            "n": len(y), "groups": len(idx), "V": lambda i: Z[i] @ G @ Z[i].T + s2 * np.eye(len(i)), "idx": idx, "C": C}


def cooks_mixed(y, X, group, slope=None):
    """Cook's distance of each participant and each row in the mixed model, with the covariance held at the fit."""
    m = mixed(y, X, group, slope)
    y, X = np.asarray(y, float), np.asarray(X, float)
    Vi = np.zeros((len(y), len(y)))
    for i in m["idx"]:
        Vi[np.ix_(i, i)] = np.linalg.inv(m["V"](i))
    out = {"person": {}, "row": {}}
    for kind, sets in (("person", m["idx"]), ("row", [np.array([i]) for i in range(len(y))])):
        for i in sets:
            k = np.setdiff1d(np.arange(len(y)), i)
            W = np.linalg.inv(np.linalg.inv(Vi)[np.ix_(k, k)])
            b = np.linalg.lstsq(X[k].T @ W @ X[k], X[k].T @ W @ y[k], rcond=None)[0]
            u = m["beta"] - b
            out[kind][i[0]] = float(u @ np.linalg.solve(m["C"], u) / X.shape[1])
    return m, out
