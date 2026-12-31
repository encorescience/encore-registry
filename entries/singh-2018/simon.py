"""Loading, cleaning and measures for the Simon conflict EEG of OPENNEURO:ds003509.

Singh, Richardson, Narayanan & Cavanagh (2018), Neuropsychologia,
doi:10.1016/j.neuropsychologia.2018.05.020. Resting EEG and demographics of the same participants are
in OPENNEURO:ds003490 (same laboratory, same original participant numbers).

Recordings are streamed at their pinned snapshot into memory and reduced to condition averages.
Nothing is written to disk.

Where the parameters come from. "Criterion" is the claims file (claims/singh-2018.yaml), chiefly
fig3j-cue-conflict-theta, which cites the paper's Methods ("EEG Recording and Preprocessing") and the
authors' scripts. Those scripts are also in the dataset, under code/Scripts used in manuscript/.

- Channels, epochs (-2 to 2 s around training cues), CPz re-created, FASTER and pop_rejchan for bad
  channels, FASTER for bad epochs, blink components after ICA, average reference: criterion. The data
  are taken on to 5 s after the cue once cleaned, as fig4f-response-theta-alpha-attenuated says.
- pop_rejchan is called with the electrodes only (APPLE_PDDys_CC.m, "pop_rejchan( EEG, 'elec', eeg_chans)"),
  so its defaults apply.
- FASTER measures (Nolan et al. 2010, which the Methods cite), written from the published algorithm:
  channels by variance corrected for the distance to the reference (FCz) with a quadratic, and by the
  Hurst exponent (dispersional analysis); epochs by deviation from the channel means, variance and
  amplitude range; |z| > 3. pop_rejchan has the defaults of EEGLAB: kurtosis above 400,
  not normalised (functions/popfunc/pop_rejchan.m).
- The epoch deviation is measured before each epoch's mean is removed. The script removes the mean
  first, which leaves rounding error in that measure. A choice made here.
- ICA: the maximum likelihood (infomax) solution that EEGLAB's runica also seeks, found with Picard
  from a fixed start (no random draw), on at most 150,000 evenly spaced samples. Standard choice. The average reference
  is applied before the epoch measures and the ICA, as the script does; ICA components do not depend
  on the reference, so applying it afterwards, as in the Methods, gives the same data.
- Blink components: the two rules of APPLE_PDDys_CC.m, both run (`veog`, `template`).
- Wavelets: 50 frequencies logspace(.01, 1.7), 3 to 8 cycles (Methods) or 3 to 10 (scripts, variant).
  Response-locked power is the same convolved signal read relative to the response.
- ERP filter: least-squares FIR low-pass at 20 Hz applied forwards and backwards, the design of
  EEGLAB's eegfilt, which the scripts call (one tap fewer, as scipy needs an odd number).
- OpenBLAS picks its routines by the type of CPU, and the ICA turns the rounding differences between them
  into differences in region theta of 0.0005 dB in the median and up to 0.05 dB in a condition of one
  recording (shown in the notebook), which can move a p-value that lies at 0.05. The routines are therefore fixed to one set (Haswell), so that machines of different types give
  the same numbers. A standard choice.
"""
from __future__ import annotations

import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ.setdefault("OPENBLAS_CORETYPE", "Haswell")     # read when numpy loads, here and in the workers

import io
import time
import warnings
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy import fft as sfft
from scipy import ndimage, signal, stats
from scipy.special import eval_legendre

DATASET, TAG = "ds003509", "1.1.0"
REST_DATASET, REST_TAG = "ds003490", "1.1.0"
API = "https://openneuro.org/crn/graphql"
FS = 500
DROP = ("FT9", "FT10", "TP9", "TP10")
CONGRUENT = [111, 112, 113, 114, 211, 212, 213, 214]
INCONGRUENT = [121, 122, 123, 124, 221, 222, 223, 224]
TEST_STIM = [12, 13, 14, 21, 23, 24, 31, 32, 34, 41, 42, 43]
CORRECT, ERROR, NO_RESPONSE = (101, 102), (103, 104), 105
FREX = np.logspace(.01, 1.7, 50)
THETA = np.arange(17, 27)            # wavelets of 3.95 to 8.07 Hz (18 to 27 counted from 1)
PRE, POST = 1000, 2500               # samples kept before and after the cue (-2 to 5 s)
NFFT = 4096
T = np.arange(-250, 501)             # samples from -500 to 1000 ms
TMS = T * 2
CPZ = (-32.9279, 0.0, 78.363)        # Step1_CC_PreProcess_TASK.m


# ---------------------------------------------------------------- reading
def list_files(dataset=DATASET, tag=TAG):
    """{path: {size, id, url}} of a snapshot; every url is pinned to it."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (dataset, tag))
    for k in range(5):
        r = requests.post(API, json={"query": q}, timeout=120)
        if r.ok and r.json().get("data"):
            return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
                    for f in r.json()["data"]["snapshot"]["files"]}
        time.sleep(5 * (k + 1))
    r.raise_for_status()


def fetch(url, start=None, stop=None):
    """Bytes of a file, or of a range of it, with retries."""
    h = {} if start is None else {"Range": f"bytes={start}-{stop - 1}"}
    for k in range(6):
        try:
            r = requests.get(url, headers=h, timeout=120)
            r.raise_for_status()
            if start is None or len(r.content) == stop - start:
                return r.content
        except requests.RequestException:
            if k == 5:
                raise
        time.sleep(3 * (k + 1))
    raise IOError(url)


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(fetch(files[name]["url"])), sep="\t", dtype={"value": str})


def read_events(files, stem):
    """Events with the trigger number as `code` (-1 when there is none) and `sample` from 0."""
    e = read_tsv(files, stem + "_events.tsv")
    c = e["value"].astype(str).str.replace("S", "", regex=False).str.strip()
    return pd.DataFrame(dict(code=[int(x) if x.isdigit() else -1 for x in c],
                             sample=np.rint(e["onset"].values * FS).astype(int)))


def training_trials(ev):
    """One row per training cue: congruency, the response that follows it, RT in ms."""
    c, s = ev["code"].values, ev["sample"].values
    rows = []
    for i in np.flatnonzero(np.isin(c, CONGRUENT + INCONGRUENT)):
        nx = c[i + 1] if i + 1 < len(c) else -1
        hit = nx in CORRECT + ERROR
        rows.append((s[i], c[i], 2 if c[i] in INCONGRUENT else 1,
                     1 if nx in CORRECT else 2 if nx in ERROR else 0,
                     (s[i + 1] - s[i]) * 1000 / FS if hit else np.nan))
    d = pd.DataFrame(rows, columns=["sample", "code", "con", "resp", "rt"])
    # a block ends where the test phase (its stimuli and answers) comes between two training cues
    test = s[np.isin(c, TEST_STIM)]
    d["block"] = np.searchsorted(np.unique(np.searchsorted(d["sample"].values, test)),
                                 np.arange(len(d)), side="right")
    d["trial"] = d.groupby("block").cumcount()
    return d


def electrodes(files, stem):
    e = read_tsv(files, stem + "_electrodes.tsv")
    e = e[pd.to_numeric(e["x"], errors="coerce").notna()]
    xyz = {n: tuple(map(float, v)) for n, v in zip(e["name"], e[["x", "y", "z"]].values)}
    xyz["CPz"] = CPZ
    return xyz


def read_samples(files, stem, nchan, first, last):
    """Samples first to last (exclusive) of a recording, channels x time, microvolts."""
    f = files[stem + "_eeg.fdt"]
    first, last = max(0, first), min(last, f["size"] // (4 * nchan))
    raw = fetch(f["url"], first * 4 * nchan, last * 4 * nchan)
    return np.frombuffer(raw, "<f4").reshape(-1, nchan).T, first


# ---------------------------------------------------------------- cleaning
class Unusable(Exception):
    """A recording the cleaning rules cannot handle."""


def zscore(x):
    s = x.std(ddof=1)
    return (x - x.mean()) / s if s > 0 else np.zeros_like(x)


def hurst(x):
    """Dispersional analysis, channels x time."""
    lx, ly, d, b = [], [], np.asarray(x, float), 1
    while d.shape[1] > 4:
        lx.append(np.log(b)); ly.append(np.log(b * d.std(1, ddof=1) + 1e-300))
        n = d.shape[1] // 2
        d = .5 * (d[:, 0:2 * n:2] + d[:, 1:2 * n:2]); b *= 2
    return np.polyfit(lx, np.array(ly), 1)[0]


def spline_matrix(pos, bad):
    """Operator that replaces bad channels by spherical splines (Perrin et al. 1989, m = 4)."""
    n = len(pos); good = np.setdiff1d(np.arange(n), bad)
    u = pos / np.linalg.norm(pos, axis=1, keepdims=True)
    def g(a, b):
        c = np.clip(a @ b.T, -1, 1)
        return sum((2 * k + 1) / (k * (k + 1)) ** 4 * eval_legendre(k, c)
                   for k in range(1, 51)) / (4 * np.pi)
    m = len(good)
    G = np.block([[g(u[good], u[good]) + 1e-8 * np.eye(m), np.ones((m, 1))],
                  [np.ones((1, m)), np.zeros((1, 1))]])
    W = np.hstack([g(u[bad], u[good]), np.ones((len(bad), 1))]) @ np.linalg.inv(G)[:, :m]
    M = np.eye(n); M[bad] = 0; M[np.ix_(bad, good)] = W
    return M


def clean(ep, veog, pos, ref, frontal):
    """Cleaning operators for epochs (channels x epochs x samples, CPz-referenced, CPz included).

    Returns {rule: operator}, the mask of kept epochs and a dict describing what was done."""
    from picard import picard
    nch, nep, nt = ep.shape
    ang = np.arccos(np.clip(pos @ pos[ref] / np.linalg.norm(pos, axis=1)
                            / np.linalg.norm(pos[ref]), -1, 1))
    dm = ep - ep.mean(2, keepdims=True); dm -= dm[ref].copy(); dm = dm.reshape(nch, -1)
    var = dm.var(1, dtype=float)
    var = var - np.polyval(np.polyfit(ang, var, 2), ang)
    h = hurst(dm); h[ref] = np.nan; h[ref] = np.nanmean(h)
    m2 = dm.var(1, dtype=float)
    kurt = np.array([np.mean(np.square(np.square(r, dtype=float))) for r in dm]) / np.where(m2 > 0, m2, 1) ** 2 - 3
    b_f = np.flatnonzero((abs(zscore(var)) > 3) | (abs(zscore(h)) > 3))
    b_k = np.flatnonzero(kurt > 400)
    bad = np.union1d(b_f, b_k)
    del dm
    if len(bad) > nch / 2:
        raise Unusable(f"{len(bad)} of {nch} channels are flagged as bad ({len(b_f)} by FASTER, "
                       f"{len(b_k)} by kurtosis), so none can be interpolated")
    I = spline_matrix(pos, bad) if len(bad) else np.eye(nch)
    fc = np.eye(nch); fc[:, ref] -= 1                       # to FCz, then interpolate, then average
    A = (np.eye(nch) - 1 / nch) @ I @ fc
    x = np.einsum("ij,jkl->ikl", A.astype("f4"), ep, optimize=True)
    m = x.mean(2)
    p1 = abs(m - m.mean(1, keepdims=True)).mean(0)
    x -= m[..., None]
    p2 = x.var(2, ddof=1).mean(0)
    p3 = (x.max(0) - x.min(0)).mean(1)
    keep = ~((abs(zscore(p1)) > 3) | (abs(zscore(p2)) > 3) | (abs(zscore(p3)) > 3))
    step = max(5, int(np.ceil(keep.sum() * nt / 150_000)))
    y = x[:, keep][:, :, ::step].reshape(nch, -1).astype(float)
    y -= y.mean(1, keepdims=True)
    ev, V = np.linalg.eigh(y @ y.T / y.shape[1])
    ok = np.argsort(ev)[::-1][:nch - 1 - len(bad)]
    ok = ok[ev[ok] > ev.max() * 1e-9]
    K = V[:, ok].T / np.sqrt(ev[ok])[:, None]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        _, W, _ = picard(K @ y, whiten=False, centering=False, ortho=False, extended=False,
                         w_init=np.eye(len(ok)), max_iter=300, tol=1e-4)
    U = W @ K; S = np.linalg.pinv(U)                          # unmixing, maps
    # correlation of each component with the VEOG, from sums over epochs (component means are zero)
    v0 = veog[keep].mean(dtype=float); sv = np.zeros(len(ok)); ss = np.zeros(len(ok)); vv = 0.
    for k in np.flatnonzero(keep):
        q = U @ x[:, k].astype(float); v = veog[k].astype(float) - v0
        sv += q @ v; ss += (q ** 2).sum(1); vv += (v ** 2).sum()
    r = abs(sv / np.sqrt(ss * vv))
    pick = np.flatnonzero(abs(zscore(r)) > 3)
    pick = pick if len(pick) else np.array([np.argmax(r)])
    d2 = ((pos[:, None] - pos[frontal][None]) ** 2).sum(-1)
    tpl = np.exp(-d2 / (2 * 30 ** 2)).mean(1)
    rt = np.array([np.corrcoef(S[:, k], tpl)[0, 1] for k in range(len(ok))])
    pickt = np.flatnonzero(abs(zscore(rt)) > 3)
    pickt = pickt if len(pickt) else np.array([np.argmax(abs(rt))])
    ops = {k: (np.eye(nch) - S[:, q] @ U[q]) @ A for k, q in (("veog", pick), ("template", pickt))}
    # what each rule removes: where its largest component is strongest, how it correlates with the frontopolar
    # template, and the share of the variance removed at the frontopolar electrodes and at Cz (the most superior)
    C = y @ y.T / y.shape[1]; cz = int(np.argmax(pos[:, 2] * (np.arange(nch) < nch - 1))); blink = {}
    for k, q in (("veog", pick), ("template", pickt)):
        left = np.eye(nch) - S[:, q] @ U[q]; share = 1 - np.diag(left @ C @ left.T) / np.diag(C)
        b = q[np.argmax((S[:, q] ** 2).sum(0) * ((U[q] @ y) ** 2).mean(1))]
        blink[k] = dict(top=int(np.argmax(abs(S[:, b]))), r_map=float(abs(rt[b])), r_veog=float(r[b]),
                        frontal=float(share[frontal].mean()), cz=float(share[cz]))
    info = dict(bad_faster=b_f, bad_kurtosis=b_k, n_epochs=nep, n_kept=int(keep.sum()),
                ic_veog=pick, ic_template=pickt, r_veog=float(r.max()),
                r_veog_of_template=float(r[pickt].max()), same=set(pick) == set(pickt), blink=blink,
                veog_sd=float(np.median(veog[keep].std(1))))
    return ops, keep, info


# ---------------------------------------------------------------- time-frequency and ERP
def wavelet_spectra(cycles, freqs=FREX):
    n = np.logspace(np.log10(3), np.log10(cycles), 50)[np.searchsorted(FREX, freqs)]
    s = n / (2 * np.pi * freqs)
    w = np.fft.fftfreq(NFFT, 1 / FS)
    return np.exp(-2 * (np.pi * s[:, None] * (w[None] - freqs[:, None])) ** 2)


def lowpass20(x):
    """eegfilt's 20 Hz low-pass along the last axis."""
    b = signal.firls(75, [0, 20, 23, FS / 2], [1, 1, 0, 0], fs=FS)
    return signal.filtfilt(b, 1, x, axis=-1)


def spectrogram(x):
    """Squared magnitude, 128-sample Hamming windows, half overlap, 256-point FFT, 0 to 50 Hz.
    Returns power (..., frequency, window), frequencies, window centres in samples."""
    st = np.arange(0, x.shape[-1] - 127, 64)
    seg = np.stack([x[..., s:s + 128] for s in st], -2) * signal.windows.hamming(128)
    P = np.abs(np.fft.rfft(seg, 256)) ** 2
    f = np.fft.rfftfreq(256, 1 / FS)
    return np.moveaxis(P[..., f < 51], -1, -2), f[f < 51], st + 64


def previous_response(tr, keep):
    """Response of the trial before (0 none, 1 correct, 2 error) under the two readings:
    a, the last response among kept epochs; b, the trial shown just before."""
    a, b, last = np.zeros(len(tr), int), np.zeros(len(tr), int), 0
    r = tr["resp"].values
    for i in range(len(tr)):
        b[i] = r[i - 1] if i else 0
        if keep[i]:
            a[i] = last
            if r[i]:
                last = r[i]
    return a, b


def conditions(tr, keep):
    """{name: (lock, trial mask)}; lock is 'cue' or 'resp'."""
    con, r = tr["con"].values, tr["resp"].values
    a, b = previous_response(tr, keep)
    c = dict(cue_con=("cue", con == 1), cue_inc=("cue", con == 2),
             rc_con=("resp", (r == 1) & (con == 1)), rc_inc=("resp", (r == 1) & (con == 2)),
             correct=("resp", r == 1), error=("resp", r == 2),
             pc_a=("resp", (r == 1) & (a == 1)), pe_a=("resp", (r == 1) & (a == 2)),
             pc_b=("resp", (r == 1) & (b == 1)), pe_b=("resp", (r == 1) & (b == 2)))
    return {k: (l, m & keep) for k, (l, m) in c.items()}


def measures(x, tr, keep, cz, lateral):
    """Condition averages of cleaned epochs x (channels x trials x samples, -2 to 5 s)."""
    conds = conditions(tr, keep)
    rts = np.nan_to_num(np.rint(tr["rt"].values * FS / 1000)).astype(int)
    out = dict(n={k: int(m.sum()) for k, (_, m) in conds.items()})
    good_cue = keep; ok_correct = keep & (tr["resp"].values == 1)
    # Cz, all frequencies
    F = sfft.fft(x[cz], NFFT, axis=-1)
    for cyc in (8, 10):
        W = wavelet_spectra(cyc).astype("f4")
        pw = {k: np.full((50, 751), np.nan, "f4") for k in conds}
        ph = {k: np.full((50, 751), np.nan, "f4") for k in conds} if cyc == 8 else None
        base = np.zeros((2, 50))
        for fi in range(50):
            z = sfft.ifft(F * W[fi], axis=-1)
            p = (z.real ** 2 + z.imag ** 2)
            base[0, fi] = p[good_cue][:, PRE - 150:PRE - 100 + 1].mean()
            base[1, fi] = p[ok_correct][:, PRE - 250:PRE - 100 + 1].mean()
            for k, (lock, m) in conds.items():
                i = np.flatnonzero(m)
                if len(i) == 0:
                    continue
                t = PRE + T[None] + (rts[i, None] if lock == "resp" else 0)
                pw[k][fi] = p[i[:, None], t].mean(0)
                if ph is not None:
                    q = z[i[:, None], t]
                    ph[k][fi] = abs((q / np.abs(q)).mean(0))
        out[f"power{cyc}"], out[f"base{cyc}"] = pw, base
        if ph is not None:
            out["itpc"] = ph
    # every channel, theta wavelets, 8 ms steps
    nb = NFFT // 4; h = nb // 2
    G = sfft.fft(x, NFFT, axis=-1, workers=1)
    G = np.concatenate([G[..., :h], G[..., -h:]], -1).astype("c8")
    W = wavelet_spectra(8)[THETA]
    W = np.concatenate([W[:, :h], W[:, -h:]], -1).astype("f4")
    topo = {k: np.zeros(x.shape[0]) for k in conds}
    for wi in W:
        p = np.abs(sfft.ifft(G * wi, axis=-1)) ** 2
        b = p[:, good_cue][:, :, np.arange((PRE - 150) // 4 + 1, (PRE - 100) // 4 + 1)].mean((1, 2))
        for k, (lock, m) in conds.items():
            i = np.flatnonzero(m)
            if len(i) == 0:
                topo[k][:] = np.nan; continue
            rel = np.arange(200, 251, 4) if lock == "cue" else np.arange(-100, 26, 4)
            t = np.rint((PRE + rel[None] + (rts[i, None] if lock == "resp" else 0)) / 4).astype(int)
            topo[k] += (10 * np.log10(p[:, i[:, None], t].mean(1) / b[:, None])).mean(1) / len(W)
    out["topo"] = topo
    # clock check: C3 minus C4 around the press, left against right correct responses (a press is
    # preceded by a negativity over the opposite hemisphere), and the same with the labels of the next trial
    i = np.flatnonzero(keep & (tr["resp"].values == 1)); c3, c4 = lateral
    t = PRE + rts[i, None]
    d = x[c3][i[:, None], t + np.arange(-50, 26)[None]].mean(1) - x[c4][i[:, None], t + np.arange(-50, 26)[None]].mean(1)
    d -= x[c3][i[:, None], t + np.arange(-300, -200)[None]].mean(1) - x[c4][i[:, None], t + np.arange(-300, -200)[None]].mean(1)
    left = tr["code"].values[i] < 200
    out["lateral_t"] = tuple(float(stats.ttest_ind(d[l], d[~l]).statistic) for l in (left, np.roll(left, 1)))
    # ERPs at Cz, -900 to 1100 ms so that the filter's edges fall outside -500 to 1000
    e, tt = {}, np.arange(-450, 551)
    for k, (lock, m) in conds.items():
        i = np.flatnonzero(m)
        if len(i):
            t = PRE + tt[None] + (rts[i, None] if lock == "resp" else 0)
            e[k] = lowpass20(x[cz][i[:, None], t].mean(0))[200:951].astype("f4")
        else:
            e[k] = np.full(751, np.nan, "f4")
    out["erp"] = e
    # spectra before the cue, epochs of -2 to 2 s: of the average, and averaged over epochs
    y = x[cz][keep][:, :2 * PRE]
    for nm, s in (("spec_avg", y.mean(0)), ("spec_trials", y)):
        P, f, c = spectrogram(s)
        w = (c - PRE >= -250) & (c - PRE <= 0)
        P = P[..., w].mean(-1)
        out[nm] = P if P.ndim == 1 else P.mean(0)
    # the script's windows, centred from -604 to 36 ms
    P, f, c = spectrogram(y.mean(0))
    w = (c - PRE >= -310) & (c - PRE <= 20)
    out["spec_avg_wide"] = P[:, w].mean(-1)
    return out


def channel_setup(files, stem):
    names = list(read_tsv(files, stem + "_channels.tsv")["name"])
    xyz = electrodes(files, stem)
    eeg = [n for n in names if n in xyz and n not in DROP and n not in ("VEOG", "X", "Y", "Z")]
    labels = eeg + ["CPz"]
    pos = np.array([xyz[n] for n in labels])
    return names, eeg, labels, pos


def take_epochs(X, first, idx, samples, pre, post, scale=True):
    """channels x events x time; samples beyond the recording are filled with the edge value."""
    t = np.clip(np.asarray(samples)[:, None] - first + np.arange(-pre, post)[None], 0, X.shape[1] - 1)
    return X[np.asarray(idx)[:, None, None], t[None]]


def process_task(args):
    """One Simon recording to condition averages.
    args = (stem, files of that recording, all_epochs, first trial used). A recording the cleaning
    cannot handle comes back with its trials and the reason under `unusable`."""
    stem, files, all_epochs, skip = args
    t0 = time.time()
    names, eeg, labels, pos = channel_setup(files, stem)
    ev = read_events(files, stem); tr = training_trials(ev).iloc[skip:].reset_index(drop=True)
    if skip:
        ev = ev[ev["sample"] >= tr["sample"].min()]
    X, first = read_samples(files, stem, len(names), tr["sample"].min() - 1500, ev["sample"].max() + 3000)
    idx = [names.index(n) for n in eeg]; vi = [names.index("VEOG")]
    t1 = time.time()
    if all_epochs:      # variant: the script's epochs, -1.5 to 5 s, with feedback and test stimuli
        s = ev["sample"].values[np.isin(ev["code"], CONGRUENT + INCONGRUENT + TEST_STIM + [8, 9])]
        pre, post = 750, 2500
    else:
        s = tr["sample"].values; pre, post = PRE, PRE
    ep = take_epochs(X, first, idx, s, pre, post)
    ep = np.concatenate([ep, np.zeros((1,) + ep.shape[1:], "f4")])
    veog = take_epochs(X, first, vi, s, pre, post)[0]
    fr = np.flatnonzero(np.isclose(pos[:, 0], pos[:, 0].max()))
    try:
        ops, keep, info = clean(ep, veog, pos, labels.index("FCz"), fr)
    except Unusable as e:
        return dict(stem=stem, trials=tr, labels=labels, unusable=str(e))
    wide = {}
    if all_epochs:      # spectra before the cue of the average over all cleaned epochs (Step2_CC_PostProcess_SFFT.m)
        ep = ep[:, keep] - ep[:, keep].mean(2, keepdims=True)
        for k, M in ops.items():
            P, _, c = spectrogram(np.einsum("j,jkl->l", M[labels.index("Cz")], ep) / ep.shape[1])
            wide[k] = {nm: P[:, (c - pre >= lo) & (c - pre <= hi)].mean(-1)
                       for nm, lo, hi in (("spec_all", -250, 0), ("spec_all_wide", -310, 20))}
    del ep, veog
    if all_epochs:
        keep = keep[np.isin(s, tr["sample"].values)]
    t2 = time.time()
    x = take_epochs(X, first, idx, tr["sample"].values, PRE, POST)
    del X
    x = np.concatenate([x, np.zeros((1,) + x.shape[1:], "f4")])
    x = x - x.mean(2, keepdims=True)
    out = dict(stem=stem, info=info, trials=tr.assign(keep=keep), labels=labels)
    for k, M in ops.items():
        if k == "template" and info["same"]:
            out[k] = out["veog"]; continue
        out[k] = measures(np.einsum("ij,jkl->ikl", M.astype("f4"), x, optimize=True), tr, keep,
                          labels.index("Cz"), (labels.index("C3"), labels.index("C4")))
        out[k].update(wide.get(k, {}))
    out["seconds"] = (t1 - t0, t2 - t1, time.time() - t2)
    return out


def process_rest(args):
    """One resting recording: spectra at Cz of the epochs around the eyes open and closed markers."""
    stem, files = args
    names, eeg, labels, pos = channel_setup(files, stem)
    ev = read_events(files, stem)
    s = ev["sample"].values[np.isin(ev["code"], [1, 3])]
    X, first = read_samples(files, stem, len(names), s.min() - 1500, s.max() + 1500)
    ep = take_epochs(X, first, [names.index(n) for n in eeg], s, PRE, PRE)
    ep = np.concatenate([ep, np.zeros((1,) + ep.shape[1:], "f4")])
    veog = take_epochs(X, first, [names.index("VEOG")], s, PRE, PRE)[0]
    fr = np.flatnonzero(np.isclose(pos[:, 0], pos[:, 0].max()))
    ops, keep, info = clean(ep, veog, pos, labels.index("FCz"), fr)
    ep = ep - ep.mean(2, keepdims=True)
    out = dict(stem=stem, info=info, n_open=int((ev["code"] == 1).sum()),
               n_closed=int((ev["code"] == 3).sum()), span=(s.max() - s.min()) / FS)
    for k, M in ops.items():
        y = np.einsum("j,jkl->kl", M[labels.index("Cz")].astype("f4"), ep, optimize=True)[keep]
        out[k] = dict(spec_avg=spectrogram(y.mean(0))[0].mean(-1),
                      spec_trials=spectrogram(y)[0].mean((0, -1)))
    return out


def run_all(func, jobs, workers=4):
    import multiprocessing as mp
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), max_tasks_per_child=8) as ex:
        return list(ex.map(func, jobs))
