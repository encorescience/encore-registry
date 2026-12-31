"""Loading and measures for OPENNEURO:ds002734 (Pisauro et al. 2017), snapshot 1.0.2.

Everything is streamed from the pinned snapshot into memory; no data file is written to disk (ANTs
keeps its transforms in a temporary folder). "Methods", "Results"
and "Supplementary ..." below are those of doi:10.1038/ncomms15808. "Claims file" is
claims/pisauro-2017.yaml, whose opening comment names the readings M1, M2, P1, P2, L1, L2, W1, W2,
G1, G2, V1 and V2 used here.
"""
import gzip
import hashlib
import io
import json
import time
import urllib.request
import zlib

import numba as nb
import nibabel as nib
import numpy as np
import pandas as pd
import scipy.io
from scipy import fft as sfft
from scipy import ndimage, stats

DATASET, TAG = "ds002734", "1.0.2"
QUERY = ('query{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size id urls}}}'
         % (DATASET, TAG))
TR = 2.5          # s, task-main_bold.json and the image headers
MOTOR = 0.1       # s, motor preparation fixed to 100 ms (Methods, fMRI analyses, paragraph 2)
RT_LIMIT = 1.25   # s, response limit; slower trials are lost trials (Methods, Stimuli and behavioural task)


# ---------------------------------------------------------------- files
def _open(req, tries=4):
    for i in range(tries):
        try:
            return urllib.request.urlopen(req, timeout=120).read()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(5 * (i + 1))


def list_files():
    """{filename: {size, id, urls}} of the pinned snapshot, from OpenNeuro's GraphQL API."""
    req = urllib.request.Request("https://openneuro.org/crn/graphql",
                                 json.dumps({"query": QUERY}).encode(),
                                 {"Content-Type": "application/json"})
    return {f["filename"]: f for f in json.loads(_open(req))["data"]["snapshot"]["files"]}


def read_bytes(files, name):
    """A file's bytes, from the address the snapshot gives (urls[0], pinned)."""
    return _open(files[name]["urls"][0])


def subjects(files):
    return sorted({n[4:6] for n in files if n.startswith("sub-")})


def load_events(files, sub):
    """Trial table of one subject from EEG_events_subXX.mat, times in ms on the EEG clock.
    Returns (trials, excluded): `excluded` counts the stimulus onsets listed in tstimexcl."""
    m = scipy.io.loadmat(io.BytesIO(read_bytes(files, f"sub-{sub}/EEG/EEG_events_sub{sub}.mat")),
                         squeeze_me=True, struct_as_record=False)
    out, exc = [], []
    for r, c in enumerate(m["events"], 1):
        d = pd.DataFrame({k: np.asarray(getattr(c, k), float) for k in
                          ["tstim", "respt", "rt", "diffV", "ratL", "ratR", "chooseL", "chooseR", "corr"]})
        d.insert(0, "sub", sub)
        d.insert(1, "run", r)
        d["t0"] = float(c.t0)
        out.append(d)
        exc.append(np.size(c.tstimexcl))
    return pd.concat(out, ignore_index=True), exc


def load_bids_events(files, sub, run):
    return pd.read_csv(io.BytesIO(read_bytes(
        files, f"sub-{sub}/func/sub-{sub}_task-main_run-0{run}_events.tsv")), sep="\t")


# ---------------------------------------------------------------- sequential sampling model
# Grids: Methods, Sequential sampling modelling. THETA is the range of the Supplementary Methods
# (0.5 to 1.5); its step is not given, 0.1 is used and 0.05 is the variant (claims file).
LAM = np.arange(2.5, 7.51, 0.5)
K = np.arange(1, 21) * 0.02
SIG = np.arange(1, 9) * 0.003
NDT = np.arange(2, 13) * 0.05
THETA = np.arange(10, 31) * 0.05
DT = 0.001
TMAX = 6000       # steps after which a simulated trial is stopped. It then counts with the sign of EA.
#                   No observed RT is over 1.7 s, so this cannot change a KS distance.


def _zig_tables():
    """Tables of the 128-layer ziggurat of Marsaglia and Tsang (2000) for standard normal numbers."""
    m1, dn, tn, vn = 2147483648.0, 3.442619855899, 3.442619855899, 9.91256303526217e-3
    kn, wn, fn = np.zeros(128, np.int64), np.zeros(128), np.zeros(128)
    q = vn / np.exp(-0.5 * dn * dn)
    kn[0], kn[1] = int(dn / q * m1), 0
    wn[0], wn[127] = q / m1, dn / m1
    fn[0], fn[127] = 1.0, np.exp(-0.5 * dn * dn)
    for i in range(126, 0, -1):
        dn = np.sqrt(-2.0 * np.log(vn / dn + np.exp(-0.5 * dn * dn)))
        kn[i + 1] = int(dn / tn * m1)
        tn = dn
        fn[i], wn[i] = np.exp(-0.5 * dn * dn), dn / m1
    return kn, wn, fn


_KN, _WN, _FN = _zig_tables()


@nb.njit(inline="always")
def _next(st):
    """xorshift64* step: 64 random bits."""
    x = st[0]
    x ^= x >> np.uint64(12)
    x ^= x << np.uint64(25)
    x ^= x >> np.uint64(27)
    st[0] = x
    return x * np.uint64(2685821657736338717)


@nb.njit
def _tail(st, hz, iz):
    """The rare draws that leave the ziggurat's rectangles."""
    r = 3.442619855899
    while True:
        x = hz * _WN[iz]
        if iz == 0:
            while True:
                a = -np.log((_next(st) >> np.uint64(11)) * 2.0**-53 + 1e-300) / r
                b = -np.log((_next(st) >> np.uint64(11)) * 2.0**-53 + 1e-300)
                if b + b >= a * a:
                    return r + a if hz > 0 else -r - a
        u = (_next(st) >> np.uint64(11)) * 2.0**-53
        if _FN[iz] + u * (_FN[iz - 1] - _FN[iz]) < np.exp(-0.5 * x * x):
            return x
        v = _next(st)
        hz = np.int64(v >> np.uint64(32)) - 2147483648
        iz = np.int64(v & np.uint64(127))
        if abs(hz) < _KN[iz]:
            return hz * _WN[iz]


@nb.njit(inline="always")
def _normal(st):
    """A standard normal number (numba's own generator is five times slower; tested in the notebook)."""
    v = _next(st)
    hz = np.int64(v >> np.uint64(32)) - 2147483648
    iz = np.int64(v & np.uint64(127))
    return hz * _WN[iz] if abs(hz) < _KN[iz] else _tail(st, hz, iz)


@nb.njit
def normals(seed, n):
    st = np.array([seed], np.uint64)
    out = np.empty(n)
    for i in range(n):
        out[i] = _normal(st)
    return out


@nb.njit(cache=False)
def _ks_logp(x, cc, ce, ndt, limit):
    """log P of the two-sample KS test (MATLAB kstest2's asymptotic formula) between the signed RTs
    x (sorted, errors negative) and the model's: cc[t], ce[t] count the correct and the error trials decided
    within t steps of DT. `limit`: model trials slower than this are dropped (M2); inf keeps all (M1).
    Returns (log P, model accuracy)."""
    last = len(cc) - 1
    nc, ne = cc[last], ce[last]
    if limit < np.inf:
        t = min(int(np.floor((limit - ndt + 1e-9) / DT)), last)
        nc, ne = (cc[t], ce[t]) if t >= 0 else (0, 0)
    m = nc + ne
    if m == 0:
        return -np.inf, 0.0
    n = len(x)
    D = 0.0
    for i in range(n):
        v = abs(x[i]) - ndt
        up = min(int(np.floor((v + 1e-9) / DT)), last)        # decisions at or before this RT
        dn = min(int(np.floor((v - 1e-9) / DT)), last)        # decisions before it
        if x[i] < 0:
            hi = max(ne - (ce[dn] if dn >= 0 else 0), 0)
            lo = max(ne - (ce[up] if up >= 0 else 0), 0)
        else:
            hi = ne + min(cc[up] if up >= 0 else 0, nc)
            lo = ne + min(cc[dn] if dn >= 0 else 0, nc)
        D = max(D, abs(hi / m - (i + 1) / n), abs(lo / m - i / n))
    ne_ = n * m / (n + m)
    lam = max((np.sqrt(ne_) + 0.12 + 0.11 / np.sqrt(ne_)) * D, 0.0)
    p = 0.0
    for j in range(1, 102):
        term = np.exp(-2 * lam * lam * j * j)
        p += 2 * (-1) ** (j - 1) * term
        if term < 1e-18 * abs(p):                              # too small to change the sum
            break
    p = min(max(p, 0.0), 1.0)
    return (np.log(p) if p > 0 else -np.inf), nc / m


@nb.njit(parallel=True, cache=False)
def _fit_grid(pars, seeds, theta, ndt, X, start, acc, nsim, tmax, limits):
    """LL (equation 2) for every parameter set, threshold, non-decision time and participant."""
    P, Q, R = len(pars), len(theta), len(ndt)
    S = acc.shape[0]
    out = np.zeros((P, Q, R, S, len(limits)), np.float32)
    for p in nb.prange(P):
        st = np.array([seeds[p]], np.uint64)
        lam, k, sig = pars[p]
        for v in range(4):
            cc, ce = np.zeros((Q, tmax + 1), np.int64), np.zeros((Q, tmax + 1), np.int64)
            dr = k * (v + 1) * DT
            for i in range(nsim):
                e, q, t = 0.0, 0, 0
                while t < tmax and q < Q:
                    e += lam * e * DT + dr + sig * _normal(st)
                    t += 1
                    while q < Q and abs(e) > theta[q]:
                        (cc if e > 0 else ce)[q, t] += 1
                        q += 1
                while q < Q:
                    (cc if e > 0 else ce)[q, tmax] += 1
                    q += 1
            for q in range(Q):
                for t in range(1, tmax + 1):
                    cc[q, t] += cc[q, t - 1]
                    ce[q, t] += ce[q, t - 1]
                for r in range(R):
                    for s in range(S):
                        x = X[start[s, v]:start[s, v + 1]]
                        for li in range(len(limits)):
                            lp, am = _ks_logp(x, cc[q], ce[q], ndt[r], limits[li])
                            out[p, q, r, s, li] += lp - ((acc[s, v] - am) / 0.1) ** 2
    return out


def pack_behaviour(D, subs):
    """Signed RTs (s, errors negative) sorted by participant and VD, for _fit_grid."""
    X, start, acc = [], np.zeros((len(subs), 5), np.int64), np.zeros((len(subs), 4))
    n = 0
    for i, s in enumerate(subs):
        for v in range(4):
            d = D[(D["sub"] == s) & (D.diffV == v + 1)]
            x = np.sort(np.where(d["corr"] == 1, d.rt, -d.rt) / 1000)
            start[i, v] = n
            n += len(x)
            start[i, v + 1] = n
            acc[i, v] = d["corr"].mean()
            X.append(x)
    return np.concatenate(X), start, acc


def fit_models(D, subs, seed, theta=THETA, lam=LAM, nsim=5000):
    """Log likelihood over the grid. Returns (parameter sets, LL[set, theta, nDT, participant, M])."""
    pars = np.array([(a, b, c) for a in lam for b in K for c in SIG])
    seeds = np.random.default_rng(seed).integers(1, 2**63 - 1, len(pars))
    X, start, acc = pack_behaviour(D, subs)
    return pars, _fit_grid(pars, seeds, np.asarray(theta, float), NDT, X, start, acc, nsim, TMAX,
                           np.array([np.inf, RT_LIMIT]))


def best_sets(pars, LL, qs, m):
    """Best parameters per participant over the thresholds of index qs, for reading m (0 M1, 1 M2)."""
    A = LL[..., m][:, qs]
    rows = []
    for s in range(A.shape[3]):
        p, q, r = np.unravel_index(np.nanargmax(A[..., s]), A.shape[:3])
        rows.append((*pars[p], THETA[qs][q] if len(THETA) == LL.shape[1] else 1.0, NDT[r], A[p, q, r, s]))
    return pd.DataFrame(rows, columns=["lam", "k", "sigma", "theta", "ndt", "LL"])


PRE = 1250   # ms of model profile before the decision (Methods: "starting -1.25 s")


@nb.njit(cache=False)
def _profiles(lam, k, sig, seed, nsim, tmax, pre):
    st = np.array([seed], np.uint64)
    tr = np.empty(tmax + 1)
    flip, corr = np.zeros(pre + 1), np.zeros(pre + 1)
    nf, nc = np.zeros(pre + 1), np.zeros(pre + 1)
    T, C = np.empty((4, nsim)), np.empty((4, nsim), np.bool_)
    for v in range(4):
        for i in range(nsim):
            e, t = 0.0, 0
            tr[0] = 0.0
            while t < tmax and abs(e) <= 1:
                e += (lam * e + k * (v + 1)) * DT + sig * _normal(st)
                t += 1
                tr[t] = e
            T[v, i], C[v, i] = t * DT, e > 0
            sg = 1.0 if e > 0 else -1.0
            for j in range(min(t, pre) + 1):
                flip[pre - j] += sg * tr[t - j]
                nf[pre - j] += 1
                if e > 0:
                    corr[pre - j] += tr[t - j]
                    nc[pre - j] += 1
    return T, C, flip / np.maximum(nf, 1), corr / np.maximum(nc, 1)


def simulate_best(B, seed, m, nsim=5000):
    """Mean RT (s) and accuracy per participant and VD for the best sets, and the decision-locked EA
    profiles, -1250 to 0 ms: [participant, P1 or P2, ms]. P1 flips the sign of error trials, P2 uses
    correct trials only (claims file). Reading m = 1 drops trials slower than 1.25 s from RT and accuracy."""
    sd = np.random.default_rng(seed).integers(1, 2**63 - 1, len(B))
    rt, ac, prof = [], [], []
    for (_, b), s in zip(B.iterrows(), sd):
        T, C, a, c = _profiles(b.lam, b.k, b.sigma, s, nsim, TMAX, PRE)
        R = T + b.ndt
        w = R <= RT_LIMIT if m else np.ones_like(R, bool)
        rt.append([R[v][w[v]].mean() for v in range(4)])
        ac.append([C[v][w[v]].mean() for v in range(4)])
        prof.append([a, c])
    return np.array(rt), np.array(ac), np.array(prof)


# ---------------------------------------------------------------- EEG
# The files give no electrode names (a finding), and no published channel order was found that fits. LAYOUT
# is an assumption, in part read from the data. Channels 1 to 20 are taken to be the 10-20 sites in the order with which
# BrainCap orders start. The order commonly given for the 64 channel BrainCap MR (FC1, FC2, CP1,
# CP2, FC5 ... from channel 21; no source cited) was tried first and fits the correlations less well. Channels 21 to 63 were then named from
# those correlations (infer_layout), keeping to left and right pairs, so their agreement with infer_layout is not
# independent support. Pairs that fall between named sites have the nearest 10-5 name. 61 and 64 have none.
CHANNELS = ("Fp1 Fp2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 Fz Cz Pz Oz AF1 AF2 FC1 FC2 CP1 CP2 PO1 PO2 "
            "FC5 FC6 CP5 CP6 F1 F2 C1 C2 P1 P2 AF3 AF4 FC3 FC4 CP3 CP4 PO3 PO4 F5 F6 C5 C6 P5 P6 AF7 AF8 "
            "FT7 FT8 TP7 TP8 PO7 PO8 X61 FCz CPz X64").split()
LAYOUT = CHANNELS
# Electrode sites: (angle from the vertex, azimuth from the right ear, anticlockwise), degrees, rounded,
# from the 10-05 template positions distributed with MNE-Python.
POS = {
    "Fp1": (89, 107), "Fpz": (86, 90), "Fp2": (90, 74), "AF7": (92, 123), "AF3": (74, 110), "AF1": (67,
    101), "AFz": (65, 90), "AF2": (67, 78), "AF4": (73, 69), "AF8": (92, 57), "F9": (115, 139), "F7": (94,
    140), "F5": (76, 136), "F3": (60, 127), "F1": (48, 112), "Fz": (44, 90), "F2": (49, 67), "F4": (61, 53),
    "F6": (77, 44), "F8": (94, 40), "F10": (116, 41), "FT9": (117, 158), "FT7": (95, 159), "FC5": (72, 157),
    "FC3": (50, 150), "FC1": (31, 133), "FCz": (22, 90), "FC2": (32, 47), "FC4": (51, 30), "FC6": (72, 23),
    "FT8": (96, 22), "FT10": (118, 22), "T7": (95, 179), "C5": (69, 179), "C3": (45, 180), "C1": (22, 180),
    "Cz": (0, -90), "C2": (23, 0), "C4": (46, 1), "C6": (70, 1), "T8": (96, 1), "TP9": (117, -163), "TP7":
    (95, -161), "CP5": (71, -158), "CP3": (49, -151), "CP1": (30, -134), "CPz": (21, -90), "CP2": (31, -45),
    "CP4": (50, -28), "CP6": (72, -21), "TP8": (96, -19), "TP10": (118, -18), "P9": (116, -144), "P7": (93,
    -142), "P5": (75, -138), "P3": (58, -129), "P1": (46, -113), "Pz": (42, -90), "P2": (46, -66), "P4":
    (59, -50), "P6": (75, -43), "P8": (94, -38), "P10": (116, -37), "PO9": (113, -126), "PO7": (91, -125),
    "PO3": (71, -113), "PO1": (66, -103), "POz": (63, -90), "PO2": (66, -78), "PO4": (72, -68), "PO8": (92,
    -56), "PO10": (113, -56), "O1": (88, -108), "Oz": (85, -91), "O2": (89, -73), "Iz": (106, -91)}
EPOCH = np.arange(-1700, 201, 4)   # ms around the response; every 4th sample, as the data are low-passed at 40 Hz
ALPHA = np.arange(8, 12.01, 0.5)   # Hz


def load_eeg(files, sub, run):
    """(64, samples) at 1000 Hz (fields fd, fs in the file), as deposited, and the file's flags."""
    m = scipy.io.loadmat(io.BytesIO(read_bytes(files, f"sub-{sub}/EEG/EEG_data_sub{sub}_run_0{run}.mat")),
                         squeeze_me=True)
    return m["Y"], {k: m[k] for k in ("fd", "fs", "crr_channels", "chnan") if k in m}


def eeg_epochs(Y, d):
    """Response-locked epochs (trial, electrode, EPOCH) of one run, float32; NaN outside the recording."""
    i = np.round(d.respt.values)[:, None].astype(int) + EPOCH[None] - 1   # MATLAB's sample 1 is 1 ms
    ok = (i >= 0) & (i < Y.shape[1])
    E = Y[:, np.clip(i, 0, Y.shape[1] - 1)].transpose(1, 0, 2).astype(np.float32)
    E[~np.broadcast_to(ok[:, None], E.shape)] = np.nan
    return E


def alpha_power(Y, d, cycles):
    """Power in the 500 ms before stimulus onset (trial, electrode, ALPHA): complex Morlet wavelet,
    mean of the squared absolute values (Supplementary Figure 3b legend)."""
    on = np.round(d.tstim.values).astype(int) - 1
    n0, n1 = 1500, 1000
    out = np.empty((len(d), Y.shape[0], len(ALPHA)), np.float32)
    nf = sfft.next_fast_len((n0 + n1) // 5)
    f = np.fft.fftfreq(nf, 0.005)
    W = np.stack([2 * np.exp(-0.5 * ((f - a) * 2 * np.pi * cycles / (2 * np.pi * a)) ** 2) * (f > 0) for a in ALPHA])
    for j, o in enumerate(on):
        s = Y[:, max(o - n0, 0):o + n1:5]
        z = sfft.fft(s - s.mean(1, keepdims=True), nf, axis=1)
        c = sfft.ifft(z[:, None] * W[None], axis=2)
        b = (o - max(o - n0, 0)) // 5
        out[j] = (np.abs(c[:, :, b - 100:b]) ** 2).mean(2)
    return out


# ---------------------------------------------------------------- EEG measures
def infer_layout(C, w=0.4, iters=6, fixed=None):
    """Place channels 21 to 64 on 10-10 positions from the between-channel correlations C (64 x 64),
    taking channels 1 to 20 to be the 10-20 sites that every BrainCap order starts with (or `fixed`). Each channel
    goes where its correlations best follow a Gaussian fall-off (width w rad) from the others' places
    (Hungarian assignment, iterated). Returns [(position, correlation of the fit)]."""
    from scipy.optimize import linear_sum_assignment
    if fixed is None:
        fixed = CHANNELS[:20]
    names = [n for n in POS if n not in fixed]
    lab, S = list(fixed), None
    pc = np.array([POS[n] for n in names], float)
    for it in range(iters):
        pr = np.array([POS[n] for n in lab], float)
        G = np.exp(-np.arccos(np.clip(_unit(pc) @ _unit(pr).T, -1, 1)) ** 2 / 2 / w**2)
        S = np.array([[np.corrcoef(np.delete(C[i, : len(lab)], i) if i < len(lab) else C[i, : len(lab)],
                                   np.delete(G[c], i) if i < len(lab) else G[c])[0, 1]
                       for c in range(len(names))] for i in range(20, 64)])
        r, c = linear_sum_assignment(-S)
        lab = list(fixed) + [names[k] for k in c]
    return list(zip(lab[20:], S[r, c]))


def site_fit(C, i, refs, sites, w=0.4):
    """Correlation between channel i's correlations with the channels `refs` ({channel: site}) and the
    Gaussian fall-off (as in infer_layout) from each of `sites`. Sites may be taken by another channel."""
    k = list(refs)
    G = np.exp(-np.arccos(np.clip(_unit(np.array([POS[n] for n in sites], float))
                                  @ _unit(np.array([POS[refs[j]] for j in k], float)).T, -1, 1)) ** 2 / 2 / w**2)
    return np.array([np.corrcoef(C[i, k], g)[0, 1] for g in G])


def _unit(x):
    """Unit vectors of (angle from vertex, azimuth) in degrees."""
    a, b = np.radians(x[:, 0]), np.radians(x[:, 1])
    return np.stack([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)], 1)


def noisy_trials(E):
    """Methods, EEG data analysis: trials in which more than ten electrodes have an average amplitude
    (-700 to 200 ms around the response) above 2 s.d. from the grand mean across electrodes. The mean and
    s.d. are taken over all trials and electrodes of the participant (a reading of the sentence)."""
    a = np.nanmean(E[:, :, (EPOCH >= -700) & (EPOCH <= 200)], 2)
    return (np.abs(a - a.mean()) > 2 * a.std()).sum(1) > 10


WIN = (EPOCH >= -600) & (EPOCH <= -100)     # Methods, EEG data analysis: 600 to 100 ms before the response


def model_window(prof, L):
    """Model profile (ms -1250 to 0 from its decision) at the EEG samples of WIN. L1: the model's decision
    is placed 100 ms before the response; L2: at the response (claims file)."""
    return prof[..., PRE + EPOCH[WIN] + (100 if L == 1 else 0)]


def fit_electrodes(avg, prof, L):
    """Regression coefficient on, and correlation with, the model profile per participant and electrode."""
    x = model_window(prof, L)
    x = x - x.mean(1, keepdims=True)
    y = avg[:, :, WIN] - avg[:, :, WIN].mean(2, keepdims=True)
    xy = np.einsum("sct,st->sc", y, x)
    xx = (x**2).sum(1)[:, None]
    return xy / xx, xy / np.sqrt(xx * (y**2).sum(2))


def electrode_clusters(b, alpha=0.05, minsize=3, maxdeg=33.0, layout=LAYOUT):
    """One-sample two-sided t-test of the coefficients over participants, Bonferroni corrected for the 64
    electrodes, then groups of at least three significant neighbours of one sign (Methods). Neighbours are
    within maxdeg on the scalp sphere (adjacent 10-10 sites; standard choice)."""
    T = stats.ttest_1samp(b, 0)
    sig = T.pvalue < alpha / b.shape[1]
    known = [i for i, n in enumerate(layout) if n in POS]
    U = np.full((64, 3), np.nan)
    U[known] = _unit(np.array([POS[layout[i]] for i in known], float))
    out = {}
    for sg in (1, -1):
        left = {i for i in known if sig[i] and np.sign(T.statistic[i]) == sg}
        out[sg] = []
        while left:
            stack, grp = [left.pop()], []
            while stack:
                i = stack.pop()
                grp.append(i)
                nn = {j for j in left if np.degrees(np.arccos(np.clip(U[i] @ U[j], -1, 1))) <= maxdeg}
                left -= nn
                stack += list(nn)
            if len(grp) >= minsize:
                out[sg].append(sorted(grp))
    return out, T, sig


def slope(y, lo, hi):
    """Linear slope (uV/s) of traces y (..., EPOCH) between lo and hi ms, inclusive."""
    w = (EPOCH >= lo - 1e-6) & (EPOCH <= hi + 1e-6)
    x = EPOCH[w] / 1000
    x = x - x.mean()
    return (y[..., w] * x).sum(-1) / (x**2).sum()


def trial_slopes(E, rt, ndt, minlen=50):
    """Single-trial slopes in the decision window (nDT - 100 ms after onset to 100 ms before the
    response). NaN where the window is shorter than minlen ms."""
    out = np.full(len(rt), np.nan)
    for i, r in enumerate(rt):
        lo = -(r - (ndt * 1000 - 100))
        if -100 - lo >= minlen:
            out[i] = slope(E[i], lo, -100)
    return out


def pbcor(x, y, beta=0.2):
    """Wilcox's percentage bend correlation (Figure 2c legend)."""
    def part(v):
        med = np.median(v)
        w = np.sort(np.abs(v - med))[int(np.floor((1 - beta) * len(v) + 0.5)) - 1]
        p = (v - med) / w
        lo, hi = (p < -1).sum(), (p > 1).sum()
        phi = (w * (hi - lo) + v[(p >= -1) & (p <= 1)].sum()) / (len(v) - lo - hi)
        return np.clip((v - phi) / w, -1, 1)
    a, b = part(np.asarray(x, float)), part(np.asarray(y, float))
    return (a * b).sum() / np.sqrt((a**2).sum() * (b**2).sum())


def autoregression_r2(sl, trial, run, p):
    """R2 of a trial's slope on those of the p trials before it. Sequences do not cross runs or gaps."""
    X, y = [], []
    for i in range(p, len(sl)):
        k = np.arange(i - p, i + 1)
        if run[i] == run[i - p] and np.isfinite(sl[k]).all():
            X.append(sl[i - p: i]); y.append(sl[i])
    X, y = np.c_[np.ones(len(y)), np.array(X)], np.array(y)
    e = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    return 1 - (e**2).sum() / ((y - y.mean()) ** 2).sum(), len(y)


# ---------------------------------------------------------------- fMRI
# The deposited runs are already motion and slice-time corrected, smoothed and scaled, in each run's
# own space (README; checked in the notebook). They are also high-pass filtered already, so the filter is
# applied to the design only, as FEAT does. What is left is the GLM and the registration to MNI.
DROPPED = 10      # volumes discarded from each run before deposit (Methods, fMRI pre-processing)
FINE = 0.05       # s, grid on which regressors are built before convolution (standard choice)


def load_bold(files, sub, run):
    """(volumes x voxels in mask, mask, qform affine). The sform of most files is the identity, so the
    qform is used (a finding)."""
    im = nib.Nifti1Image.from_bytes(gzip.decompress(read_bytes(
        files, f"sub-{sub}/func/sub-{sub}_task-main_run-0{run}_bold.nii.gz")))
    Y = np.asanyarray(im.dataobj).astype(np.float32)
    m = Y.mean(3)
    mask = m > 0.1 * np.percentile(m, 98)      # FEAT's brain/background threshold of 10%
    return Y[mask].T, mask, im.get_qform(), im.header


def load_t1(files, sub):
    return nib.Nifti1Image.from_bytes(gzip.decompress(read_bytes(files, f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz")))


def highpass_matrix(T, cutoff=100.0):
    """FSL's high-pass filter (fslmaths -bptf) as a T x T matrix: the Gaussian-weighted local straight
    line fit, sigma = cutoff / (2 TR) volumes, is subtracted (Methods: high-pass above 100 s)."""
    s = cutoff / (2 * TR)
    n = np.arange(T)
    H = np.eye(T)
    for t in range(T):
        x = n - t
        w = np.exp(-0.5 * (x / s) ** 2) * (np.abs(x) <= 3 * s)
        a, b, c = w.sum(), (w * x).sum(), (w * x * x).sum()
        H[t] -= w * (c - b * x) / (a * c - b * b)
    return H


def hrf():
    """Double-gamma response (FSL's default shape: gammas of mean 6 and 16 s, sd 2.45 and 4 s, ratio 6)."""
    t = np.arange(0, 32, FINE)
    return (stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6) * FINE


def sample(neural, T):
    """Convolve a series on the fine grid with the HRF and read it at the middle of each volume, where
    slice-time corrected data are placed."""
    c = np.convolve(neural, hrf())[: len(neural)]
    return c[np.round((np.arange(T) * TR + TR / 2) / FINE).astype(int)]


def neural_series(d, traces, ndt, T, drop=DROPPED, skip=None):
    """Regressors before convolution, on the fine grid, for one run.

    d: trials of the run; traces: (trial, EPOCH) EEG at the best electrode; ndt in s. Onsets are
    tstim - t0 (README: t0 is the EEG time at which the scanner started) less the dropped volumes.
    Decision window: nDT - 100 ms after stimulus onset to 100 ms before the response (Methods, fMRI
    analyses, paragraph 2). The EEG is averaged in bins of the fine grid (standard choice). `skip` marks
    trials that are left out of the EEG and boundary regressors only (noisy trials)."""
    n = int(np.ceil(T * TR / FINE)) + 1
    on = (d.tstim.values - d.t0.values) / 1000 - drop * TR
    re = on + d.rt.values / 1000
    out = {k: np.zeros(n) for k in ["EEG", "EEGs", "EEGl", "VSTIM", "VD", "RT", "RTdm", "Bstim", "Bresp", "Bbox", "PSY"]}
    long = d["slow"].values
    rt = d.rt.values / 1000
    ep = EPOCH / 1000
    bnd = boundaries(d, traces, ndt)
    for i in range(len(d)):
        a, b = int(round(on[i] / FINE)), int(round(re[i] / FINE))
        if a < 0 or a >= n:
            continue
        out["VSTIM"][a] += 1 / FINE
        out["VD"][a] += d.diffV.values[i] / FINE
        eeg = skip is None or not skip[i]
        if eeg:
            out["Bstim"][a] += bnd[i] / FINE
        out["PSY"][a: min(b, n)] = d.diffV.values[i]
        if b < n:
            out["RT"][b] += rt[i] / FINE
            out["RTdm"][b] += (rt[i] - rt.mean()) / FINE
            if eeg:
                out["Bresp"][b] += bnd[i] / FINE
        w = (ep >= -(rt[i] - (ndt - MOTOR)) - 1e-9) & (ep <= -MOTOR + 1e-9)
        if w.sum() < 2 or not eeg:
            continue
        j = np.floor((re[i] + ep[w]) / FINE).astype(int)
        ok = j < n
        num = np.bincount(j[ok], traces[i, w][ok], minlength=n)
        cnt = np.bincount(j[ok], minlength=n)
        frac = cnt * 0.004 / FINE            # share of the bin inside the window
        v = np.where(cnt > 0, num / np.maximum(cnt, 1) * np.minimum(frac, 1), 0)
        out["EEG"] += v
        out["EEGl" if long[i] else "EEGs"] += v
        out["Bbox"][np.unique(j[ok])] += bnd[i]
    return out


def boundaries(d, traces, ndt):
    """Single-trial boundary: EEG at the offset less that at the onset of accumulation, each averaged in
    a 50 ms window centred there (Supplementary Figure 3e legend)."""
    ep = EPOCH / 1000
    off = traces[:, np.abs(ep + MOTOR) <= 0.025 + 1e-9].mean(1)
    st = -(d.rt.values / 1000 - (ndt - MOTOR))
    return np.array([o - x[np.abs(ep - s) <= 0.025 + 1e-9].mean() for o, x, s in zip(off, traces, st)])


def film_fft(Y):
    return sfft.rfft(Y, sfft.next_fast_len(2 * len(Y), real=True), axis=0)


def film(Y, X, mask, zooms, FY=None):
    """GLM with FILM-style prewhitening (Methods: "FMRIB's improved linear model with local
    autocorrelation correction"). Autocorrelation of the OLS residuals, Tukey taper at sqrt(T) lags,
    smoothed in space (Gaussian, sigma 5 mm, where FSL uses SUSAN of that size), GLS in the frequency
    domain. Y, X are demeaned. FY: transform of Y from film_fft, to save repeating it. Returns (betas, their
    variances)."""
    T, P = X.shape
    M = int(round(np.sqrt(T)))
    nf = sfft.next_fast_len(2 * T, real=True)
    FX = sfft.rfft(X, nf, axis=0)
    FY = film_fft(Y) if FY is None else FY
    mult = np.full(len(FX), 2.0)                                   # each frequency stands for itself and its mirror
    mult[0] = 1
    if nf % 2 == 0:
        mult[-1] = 1
    cos = np.cos(2 * np.pi * np.outer(np.arange(len(FX)), np.arange(M + 1)) / nf)
    b0 = np.linalg.pinv(X) @ Y
    Rr = FY.real - (FX.real @ b0).astype(np.float32)               # transform of the OLS residuals
    Ri = FY.imag - (FX.imag @ b0).astype(np.float32)
    ac = (cos.T * mult / nf).astype(np.float32) @ (Rr * Rr + Ri * Ri)
    ac = ac / np.maximum(ac[0], 1e-20)
    sg = 5.0 / np.asarray(zooms[:3])
    vol = np.zeros(mask.shape, np.float32)
    vol[mask] = 1
    den = ndimage.gaussian_filter(vol, sg)[mask]
    A = np.empty((M + 1, Y.shape[1]), np.float32)
    A[0] = 1
    for l in range(1, M + 1):
        vol[:] = 0
        vol[mask] = ac[l]
        A[l] = ndimage.gaussian_filter(vol, sg)[mask] / den * 0.5 * (1 + np.cos(np.pi * l / M))
    W = 1 / np.maximum((cos * np.r_[1, np.full(M, 2.0)]).astype(np.float32) @ A, 0.02)      # (freq, voxel): inverse spectrum
    XX = np.stack([(FX[:, i].conj() * FX[:, j]).real * mult for i in range(P) for j in range(P)]) / nf
    XtX = (XX.astype(np.float32) @ W).reshape(P, P, -1).transpose(2, 0, 1).astype(float)
    W *= (mult / nf).astype(np.float32)[:, None]
    Yr, Yi = FY.real * W, FY.imag * W
    XtY = (FX.real.T.astype(np.float32) @ Yr + FX.imag.T.astype(np.float32) @ Yi).T.astype(float)
    YtY = np.einsum("fv,fv->v", FY.real, Yr) + np.einsum("fv,fv->v", FY.imag, Yi)
    inv = np.linalg.inv(XtX)
    b = np.einsum("vij,vj->vi", inv, XtY)
    s2 = np.maximum(YtY - (b * XtY).sum(1), 1e-12) / (T - P - 1)
    return b.T.astype(np.float32), (np.einsum("vii->vi", inv) * s2[:, None]).T.astype(np.float32)


def to_ants(im, dtype=np.float32):
    import ants
    M = np.diag([-1, -1, 1, 1.0]) @ im.affine
    sp = np.sqrt((M[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(im.dataobj).astype(dtype), origin=list(M[:3, 3]), spacing=list(sp),
                           direction=M[:3, :3] / sp)


def template():
    """MNI152 brain (ICBM 2009a symmetric, shipped with nilearn) at 2 mm, and its brain mask. FSL's own MNI152
    (6th generation, asymmetric), which the paper used, is another template. How far the two differ is
    not measured here."""
    from nilearn.datasets import load_mni152_brain_mask, load_mni152_template
    return load_mni152_template(resolution=2), load_mni152_brain_mask(resolution=2)


def register(means, affines, t1, seed):
    """EPI to T1 (rigid, six parameters) and T1 to MNI (affine, then ANTs SyN, which stands in for
    FNIRT). There is no B0 map in the dataset, so no unwarping. Returns, per run, the transforms EPI to
    MNI with their inversion flags, and the correlation of the warped T1 with the template."""
    import ants
    tim, tmk = template()
    T, Tm = to_ants(tim), to_ants(tmk)
    T3 = ants.resample_image(ants.smooth_image(T, 1.0), (3, 3, 3), False, 0)   # 3 mm is ample for a 10 mm warp
    fi = [to_ants(nib.Nifti1Image(m, q)) for m, q in zip(means, affines)]
    kw = dict(aff_iterations=(500, 500, 250), aff_shrink_factors=(4, 2, 1), aff_smoothing_sigmas=(2, 1, 0),
              aff_random_sampling_rate=0.25)
    ants.config.set_ants_deterministic(True, seed)               # the metric is sampled at random
    a = ants.resample_image(to_ants(t1), (2, 2, 2), False, 0)
    a = ants.n4_bias_field_correction(a, shrink_factor=4, convergence={"iters": [30, 30, 20], "tol": 1e-6})
    m0 = means[0]
    bm = ants.iMath(ants.threshold_image(fi[0], 0.35 * np.percentile(m0[m0 > 0], 90)), "MD", 2)
    r = ants.registration(fi[0], a, "Rigid", **kw)
    b1 = ants.apply_transforms(a, bm, r["fwdtransforms"], whichtoinvert=[True], interpolator="nearestNeighbor")
    r = ants.registration(fi[0], a * b1, "Rigid", initial_transform=r["fwdtransforms"][0], **kw)
    b1 = ants.apply_transforms(a, bm, r["fwdtransforms"], whichtoinvert=[True], interpolator="nearestNeighbor")
    A = ants.registration(T3, a * b1, "Affine", **kw)
    b2 = ants.apply_transforms(a, ants.iMath(Tm, "MD", 2), A["fwdtransforms"], whichtoinvert=[True],
                               interpolator="nearestNeighbor") * b1
    R = ants.registration(T3, a * b2, "SyN", initial_transform=A["fwdtransforms"][0],
                          reg_iterations=(40, 40, 20))
    base = R["fwdtransforms"] + [r["fwdtransforms"][0]]
    inv = [False] * len(R["fwdtransforms"]) + [True]
    w = ants.apply_transforms(T, a * b2, R["fwdtransforms"]).numpy()
    t = T.numpy()
    trs = [(base, inv)]
    if len(fi) > 1:                                               # run 2 to run 1
        c = ants.registration(fi[0], fi[1], "Rigid", **kw)
        trs.append((base + [c["fwdtransforms"][0]], inv + [False]))
    return trs, float(np.corrcoef(w[t > 0], t[t > 0])[0, 1])


def sampler(mask, affine, tr):
    """Sparse matrix that takes in-mask values of one run to the voxels of the MNI brain mask by
    trilinear interpolation, and a flag for MNI voxels that lie at least half inside the run's mask.
    The coordinates come from warping three coordinate volumes once."""
    import ants
    from scipy import sparse
    tim, tmk = template()
    T, brain = to_ants(tim), np.asarray(tmk.dataobj) > 0
    def go(v):
        return ants.apply_transforms(T, to_ants(nib.Nifti1Image(v.astype(np.float32), affine)), tr[0],
                                     whichtoinvert=tr[1], interpolator="linear").numpy()[brain]
    inside = go(np.ones(mask.shape)) > 0.99
    xyz = np.stack([go(g) for g in np.indices(mask.shape)])
    lo = np.floor(xyz).astype(int)
    fr = xyz - lo
    idx = np.full(mask.shape, -1)
    idx[mask] = np.arange(mask.sum())
    R, C, V = [], [], []
    for d in np.ndindex(2, 2, 2):
        c = lo + np.array(d)[:, None]
        w = np.prod([fr[i] if d[i] else 1 - fr[i] for i in range(3)], 0)
        ok = inside & np.all((c >= 0) & (c < np.array(mask.shape)[:, None]), 0)
        j = np.where(ok, idx[tuple(np.clip(c, 0, np.array(mask.shape)[:, None] - 1))], -1)
        k = np.where((j >= 0) & (w > 0))[0]
        R.append(k); C.append(j[k]); V.append(w[k])
    S = sparse.csr_matrix((np.concatenate(V), (np.concatenate(R), np.concatenate(C))),
                          (int(brain.sum()), int(mask.sum())), dtype=np.float32)
    tot = np.asarray(S.sum(1)).ravel()
    ok = tot > 0.5
    return sparse.diags(np.where(ok, 1 / np.maximum(tot, 1e-6), 0).astype(np.float32)) @ S, ok


def to_mni(S, ok, x):
    out = (S @ x.T).T
    out[:, ~ok] = np.nan
    return out


def fixed_effects(b, v):
    """Second level: runs combined by fixed effects (inverse-variance weights). A voxel outside one run's
    field of view takes the other run; NaN where no run has data."""
    w = np.where((v > 0) & np.isfinite(v), 1 / np.where(v > 0, v, 1), 0)
    s = w.sum(0)
    ok = s > 0
    with np.errstate(all="ignore"):
        return np.where(ok, (w * np.nan_to_num(b)).sum(0) / s, np.nan), np.where(ok, 1 / s, np.nan)


def flame1(b, v, iters=40):
    """Third level: one-sample mixed-effects model with known first-level variances v and a
    between-subject variance estimated by restricted maximum likelihood (what FLAME 1 approximates;
    FSL is not installable in a locked Python environment). b, v: (subject, voxel). Returns the Z map,
    from a t with n - 1 degrees of freedom."""
    n = b.shape[0]
    t2 = np.maximum(b.var(0, ddof=1) - v.mean(0), 0)
    for _ in range(iters):                                        # Fisher scoring for REML
        w = 1 / (v + t2)
        w2 = w * w
        s1, s2, s3 = w.sum(0), w2.sum(0), np.einsum("sv,sv->v", w2, w)
        e = b - np.einsum("sv,sv->v", w, b) / s1
        q = np.einsum("sv,sv->v", w2, e * e) - (s1 - s2 / s1)
        t2 = np.maximum(t2 + q / (s2 - 2 * s3 / s1 + (s2 / s1) ** 2), 0)
    w = 1 / (v + t2)
    m = (w * b).sum(0) / w.sum(0)
    t = m * np.sqrt(w.sum(0))
    return np.sign(t) * stats.norm.isf(stats.t.sf(np.abs(t), n - 1)), m


Z_THR = 2.57      # Methods, Resampling procedure
MIN_VOX = {"V1": 76, "V2": 76 * 27 / 8}   # 76 voxels of 2 mm (V1) or of 3 mm (V2), counted on the 2 mm grid


def clusters(z, affine, minvox, thr=Z_THR):
    """Clusters of |z| > thr with at least minvox voxels (26-neighbour, FSL's default). Returns
    (table, {number: mask})."""
    rows, masks = [], {}
    for sign in (1, -1):
        lab, n = ndimage.label(sign * np.nan_to_num(z) > thr, np.ones((3, 3, 3)))
        if not n:
            continue
        size = np.bincount(lab.ravel())
        for k in np.where(size >= minvox)[0]:
            if k == 0:
                continue
            m = lab == k
            i = np.argmax(np.where(m, sign * np.nan_to_num(z), -np.inf))
            x = affine[:3, :3] @ np.array(np.unravel_index(i, z.shape)) + affine[:3, 3]
            rows.append((sign, int(size[k]), float(z.ravel()[i]), *x.astype(int)))
            masks[len(rows) - 1] = m
    return pd.DataFrame(rows, columns=["sign", "voxels", "peakZ", "x", "y", "z"]), masks


def near(mask, affine, xyz):
    """Smallest distance (mm) from a cluster's voxels to a point."""
    ijk = np.argwhere(mask)
    if not len(ijk):
        return np.inf
    return float(np.sqrt((((ijk @ affine[:3, :3].T + affine[:3, 3]) - np.asarray(xyz)) ** 2).sum(1)).min())


# Models of the first level: {name: regressors}. Main model: Methods, fMRI analyses, paragraph 2 (four
# regressors). G1 leaves VD and RT as they are, G2 demeans them within run (claims file; demeaning VD
# changes only the VSTIM coefficient, demeaning RT changes the response-locked regressor).
MODELS = {
    "G1": ["EEG", "VSTIM", "VD", "RT"],
    "G2": ["EEG", "VSTIM", "VDdm", "RTdm"],
    "noVDRT": ["EEG", "VSTIM"],
    "split": ["EEGs", "EEGl", "VSTIM", "VD", "RT"],
    "short": ["EEGs", "VSTIM", "VD", "RT"],
    "long": ["EEGl", "VSTIM", "VD", "RT"],
    "Bstim": ["EEG", "VSTIM", "VD", "RT", "Bstim"],
    "Bresp": ["EEG", "VSTIM", "VD", "RT", "Bresp"],
    "Bbox": ["EEG", "VSTIM", "VD", "RT", "Bbox"],
}


# Regressors whose maps are kept, by position, where not all are needed (saves memory).
KEEP = {"noVDRT": [0], "split": [0, 1], "short": [0], "long": [0], "Bstim": [4], "Bresp": [4], "Bbox": [4]}
PMFC = (8, 2, 40)  # MNI peak of the pMFC cluster (Supplementary Table 1)


def design(series, names, T, H):
    """Convolved, high-pass filtered and demeaned columns, and their heights (max - min)."""
    s = dict(series)
    s["VDdm"] = s["VD"] - s["VSTIM"] * s["VD"].sum() / s["VSTIM"].sum()
    X = np.stack([sample(s[k], T) for k in names], 1)
    X = H @ (X - X.mean(0))
    X -= X.mean(0)
    return X, np.ptp(X, axis=0)


# Runs whose BOLD file is not that run's (sub-05 run 1 holds sub-04 run 1, shown in the notebook).
WRONG_BOLD = {("05", 1)}
# Volumes to take off the onsets where the BOLD response shows another offset than 10 (notebook).
OFFSET = {"14": 12}


def subject_glm(files, sub, d, traces, ndt, noisy, reg_seeds=(0,)):
    """All first- and second-level models of one participant.

    d: trials with a `slow` column; traces: {name: (trial, EPOCH)} with "main" (best electrode) and others
    that replace it under their own name; ndt: {name: s}; noisy: trials flagged by noisy_trials. The main
    trace enters every model of MODELS. The others do too, except G2, as "<name>:<model>". For the name "no late"
    the trials with a response after RT_LIMIT are left out of all regressors. Noisy trials are
    left out of the EEG and boundary regressors (Methods, EEG data analysis: "We excluded noisy trials"; their
    onsets stay in the other regressors), but for the variant "noisy kept" of G1 with the main trace. Returns a dict with `maps`
    {model: (beta, variance)} in the MNI brain mask, `roi` {model: mean coefficients in the 8 mm sphere at
    PMFC} (and "<model>_sc", every regressor scaled to height 1), the samplers, the mean EPI in MNI space, the
    registration quality, and series for the
    timing check. With more than one of reg_seeds, G1 is also given as "G1, registration +<seed>"."""
    runs = [r for r in (1, 2) if (sub, r) not in WRONG_BOLD]
    Y, M, Q, means = {}, {}, {}, []
    for r in runs:
        Y[r], M[r], Q[r], hd = load_bold(files, sub, r)
        v = np.zeros(M[r].shape, np.float32)
        v[M[r]] = Y[r].mean(0)
        means.append(v)
    zooms = hd.get_zooms()[:3]
    t1 = load_t1(files, sub)
    base = zlib.crc32(b"pisauro-2017/fig3c-pmfc-tracks-eeg-accumulation")
    alls, quality = {}, {}
    for k in reg_seeds:
        trs, quality[k] = register(means, [Q[r] for r in runs], t1, (base + k) % 2**31)
        alls[k] = {r: sampler(M[r], Q[r], t) for r, t in zip(runs, trs)}
    S = alls[0]
    acc, inroi, corrs, series, roi_vol, spread, epi = {}, {}, {}, {}, {}, {}, []
    vis = lock_roi()
    tim, tmk = template()
    brain = np.asarray(tmk.dataobj) > 0
    ball = sphere(PMFC, 8, brain, tim.affine)[brain]
    for r in runs:
        w = np.asarray(S[r][0].T @ vis.astype(np.float32)).ravel()
        use = w > 0.5 * np.maximum(np.asarray(S[r][0].sum(0)).ravel(), 1e-6)
        series[r] = (Y[r][:, use].astype(float), Y[r].mean(1).astype(float))
        roi_vol[r] = np.zeros(M[r].shape, bool)
        roi_vol[r][M[r]] = use
        spread[r] = float(Y[r].std(0).mean() / Y[r].mean() * 100)
        epi.append(to_mni(*S[r], Y[r].mean(0)[None])[0] / Y[r].mean())
        y = Y[r] - Y[r].mean(0)
        FY = film_fft(y)
        T = len(y)
        H = highpass_matrix(T)
        k = (d.run == r).values
        dr, nr = d[k].reset_index(drop=True), noisy[k]
        early = (dr.rt / 1000 <= RT_LIMIT).values
        drop = OFFSET.get(sub, DROPPED)
        todo = []                                                  # (name, regressors, series)
        for name, tr in traces.items():
            q = early if name == "no late" else np.ones(len(dr), bool)
            ns = neural_series(dr[q].reset_index(drop=True), tr[k][q], ndt[name], T, drop, nr[q])
            for m, cols in MODELS.items():
                if name == "main":
                    todo.append((m, cols, ns))
                elif m != "G2":
                    todo.append((name + ":" + m, cols, ns))
        todo.append(("noisy kept", MODELS["G1"], neural_series(dr, traces["main"][k], ndt["main"], T, drop)))
        for m, cols, ns in todo:
            X, h = design(ns, cols, T, H)
            if m == "G1":
                corrs[r] = np.corrcoef(X.T)
            b, v = film(y, X, M[r], zooms, FY)
            if m == "G1":
                for q in reg_seeds[1:]:
                    acc.setdefault(f"G1, registration +{q}", []).append((to_mni(*alls[q][r], b), to_mni(*alls[q][r], v), h[:, None]))
            b, v, kind = to_mni(*S[r], b), to_mni(*S[r], v), m.split(":")[-1]
            if kind in ("G1", "G2", "Bstim", "Bresp", "Bbox"):
                inroi.setdefault(m, []).append((b[:, ball], v[:, ball], h[:, None]))
            if ":" in m and kind[0] == "B":
                continue                                           # coefficients in the sphere are enough
            i = KEEP.get(kind, [0] if m == "noisy kept" else slice(None))
            acc.setdefault(m, []).append((b[i], v[i], h[i][:, None]))
    maps, roi = {}, {}
    epi, seen = np.nan_to_num(np.stack(epi)), np.isfinite(epi)
    epi = np.where(seen.any(0), epi.sum(0) / np.maximum(seen.sum(0), 1), np.nan)
    for m, x in acc.items():
        b, v = (np.stack([a[i] for a in x]) for i in range(2))
        maps[m] = tuple(a.astype(np.float32) for a in fixed_effects(b, v))
    for m, x in inroi.items():
        b, v, h = (np.stack([a[i] for a in x]) for i in range(3))
        roi[m] = np.nanmean(fixed_effects(b, v)[0], 1)
        roi[m + "_sc"] = np.nanmean(fixed_effects(b * h, v * h * h)[0], 1)
    return dict(maps=maps, roi=roi, samplers=alls, r_t1=quality, design_corr=np.mean(list(corrs.values()), 0), series=series,
                epi=epi, roi_vol=roi_vol, spread=spread, volumes={r: len(Y[r]) for r in runs})


def lock_roi():
    """Voxels (in the MNI brain mask) within 10 mm of the paper's bilateral occipital and left precentral
    VSTIM peaks (Supplementary Table 1). Used only to check that BOLD and events share a clock."""
    tim, tmk = template()
    brain = np.asarray(tmk.dataobj) > 0
    return np.logical_or.reduce([sphere(p, 10, brain, tim.affine)[brain]
                                 for p in ((-28, -78, -8), (26, -78, -10), (-40, -22, 56))])


def lock_scan(y, d, shifts):
    """Share of variance of BOLD series y (volume, voxel) explained by stimulus and response onsets
    (convolved, high-passed, AR(1) prewhitened) when `shift` seconds are taken off the onsets on the
    scanner's clock (tstim - t0). The right shift is that of the volumes dropped before deposit."""
    T = len(y)
    y = y - y.mean(0)
    m = y.mean(1)
    a = np.corrcoef(m[1:], m[:-1])[0, 1]
    f = lambda v: v[1:] - a * v[:-1]
    yw = f(y)
    H = highpass_matrix(T)
    pad = 1000
    n = int(np.ceil(T * TR / FINE)) + 1
    tv = np.round((np.arange(T) * TR + TR / 2) / FINE).astype(int) + pad
    out = []
    for sh in shifts:
        on = (d.tstim.values - d.t0.values) / 1000 - sh
        X = []
        for q in (on, on + d.rt.values / 1000):
            k = np.round(q / FINE).astype(int) + pad
            k = k[(k >= 0) & (k < n + pad)]
            u = np.zeros(n + pad)
            np.add.at(u, k, 1 / FINE)
            X.append(np.convolve(u, hrf())[tv])
        X = np.stack(X, 1)
        Xw = f(H @ (X - X.mean(0)))
        e = yw - Xw @ (np.linalg.pinv(Xw) @ yw)
        out.append(1 - (e**2).sum() / ((yw - yw.mean(0)) ** 2).sum())
    return np.array(out)


def seed_voxels(bv, brain, affine, roi, zthr=1.645, minvox=10):
    """Methods, Extracting time-series data: the group region within the participant's own second-level
    map of the EEG regressor at P < 0.05 uncorrected, clusters over 10 voxels. When nothing is left the
    whole region is used (an assumption). Returns (voxels in the brain mask, size found)."""
    b, v = bv                                  # coefficient and variance maps, EEG regressor first
    z = np.zeros(brain.shape)
    z[brain] = np.nan_to_num(b[0] / np.sqrt(v[0]))
    lab, n = ndimage.label(roi & (z > zthr), np.ones((3, 3, 3)))
    size = np.bincount(lab.ravel())
    keep = np.isin(lab, [k for k in range(1, n + 1) if size[k] > minvox])
    return (keep if keep.any() else roi)[brain], int(keep.sum())


def load_subject_eeg(files, sub, d):
    """Epochs, alpha power (7 and 5 cycles) and channel correlations of one participant, both runs."""
    E, A7, A5, C, info = [], [], [], 0, []
    for r in (1, 2):
        dr = d[d.run == r]
        Y, f = load_eeg(files, sub, r)
        info.append(dict(sub=sub, run=r, channels=Y.shape[0], seconds=Y.shape[1] / 1000, fd=int(f["fd"]),
                         nan=int(np.isnan(Y).sum()), flagged=int(np.sum(f["chnan"])),
                         after_last_response_s=round((Y.shape[1] - dr.respt.max()) / 1000, 1)))
        E.append(eeg_epochs(Y, dr))
        A7.append(alpha_power(Y, dr, 7))
        A5.append(alpha_power(Y, dr, 5))
        C = C + np.corrcoef(Y[:, ::20]) / 2
    return np.concatenate(E), np.concatenate(A7), np.concatenate(A5), C, info


PPI_MODELS = [a + b for a in "ab" for b in "cd"]


def deconvolve(y, T, up=10, ridge=0.1):
    """Neural estimate of a BOLD series on a grid of TR/up: minimum-norm solution with a ridge of
    `ridge` times the mean eigenvalue (a standard regularised inverse; the paper gives no method)."""
    dt = TR / up
    t = np.arange(0, 32, dt)
    h = (stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6) * dt
    tv = np.round((np.arange(T) * TR + TR / 2) / dt).astype(int)
    lag = tv[:, None] - np.arange(T * up)[None]
    C = np.where((lag >= 0) & (lag < len(h)), h[np.clip(lag, 0, len(h) - 1)], 0)
    G = C @ C.T
    return C.T @ np.linalg.solve(G + ridge * np.trace(G) / T * np.eye(T), y), C


def subject_ppi(files, sub, d, jobs, noisy):
    """PPI (Methods, PPI analysis). jobs: {name: (trace, ndt, sampler of each run, roi, no_late)}, roi being the seed
    voxels within the MNI brain mask, taken back to each run's space through the sampler, and no_late whether
    trials with a response after RT_LIMIT are left out. PSY: boxcar from
    onset to response, height VD. Readings (claims file): a, PSY, PHY and their product only; b, with the four
    regressors of the main model (noisy trials left out of its EEG regressor); c, product of the convolved PSY and the measured seed; d, product formed
    after deconvolving the seed. Returns {name: {model: (beta, variance) of the product}}."""
    acc = {}
    for r in next(iter(jobs.values()))[2]:
        Y, mask, _, hd = load_bold(files, sub, r)
        y = Y - Y.mean(0)
        FY = film_fft(y)
        T = len(y)
        H = highpass_matrix(T)
        f = lambda v: (lambda q: q - q.mean())(H @ (v - v.mean()))
        for name, (trace, ndt, S, roi, no_late) in jobs.items():
            k = (d.run == r).values & ~(no_late & (d.rt.values / 1000 > RT_LIMIT))
            w = np.asarray(S[r][0].T @ roi.astype(np.float32)).ravel()
            tot = np.asarray(S[r][0].sum(0)).ravel()
            share = w / np.maximum(tot, 1e-6)           # part of a native voxel's weight that is in the seed
            use = share > 0.5
            if not use.any():                           # a thin seed: the voxels nearest to it
                use = share >= 0.5 * share.max()
            phy = y[:, use].mean(1).astype(float)
            ns = neural_series(d[k].reset_index(drop=True), trace[k], ndt, T, OFFSET.get(sub, DROPPED), noisy[k])
            psy = sample(ns["PSY"], T)
            main, _ = design(ns, MODELS["G1"], T, H)
            inter = {"c": (psy - (psy.max() + psy.min()) / 2) * phy}
            x, C = deconvolve(phy, T)
            up = len(x) // T
            p = ns["PSY"][np.minimum((np.arange(T * up) * TR / up / FINE).astype(int), len(ns["PSY"]) - 1)]
            inter["d"] = C @ ((p - p.mean()) * x)
            for m in PPI_MODELS:
                X = np.stack([f(inter[m[1]]), f(psy), f(phy)], 1)
                if m[0] == "b":
                    X = np.c_[X, main]
                b, v = film(y, X, mask, hd.get_zooms()[:3], FY)
                acc.setdefault((name, m), []).append((to_mni(*S[r], b[:1]), to_mni(*S[r], v[:1])))
    out = {name: {} for name in jobs}
    for (name, m), x in acc.items():
        out[name][m] = tuple(a.astype(np.float32) for a in fixed_effects(np.stack([q[0] for q in x]), np.stack([q[1] for q in x])))
    return out


def group_z(res, model, i, subs, brain):
    """Third-level Z map (3-D) of regressor i of a model over participants `subs`."""
    b = np.stack([res[s][model][0][i] for s in subs]).astype(float)
    v = np.stack([res[s][model][1][i] for s in subs]).astype(float)
    ok = np.isfinite(b).all(0) & (np.nan_to_num(v) > 0).all(0)
    z = np.full(b.shape[1], np.nan)
    z[ok] = flame1(b[:, ok], v[:, ok])[0]
    out = np.zeros(brain.shape, np.float32)
    out[brain] = z
    return out


# Harvard-Oxford atlas (maximum probability labels at 25%, 2 mm) as TemplateFlow distributes it for FSL's MNI152:
# github.com/templateflow/tpl-MNI152NLin6Asym at commit 318c81a96ed68654e4f07f369866060b538daedd, which names
# each file by the MD5 checked here. The paper names no atlas for Figure 3d; its Discussion places the pMFC
# cluster in the "juxtapositional lobule cortex", a label of this atlas.
ATLAS = {"cortex": ("tpl-MNI152NLin6Asym_atlas-HOCPA_seg-th25_res-2_dseg.nii.gz", "f13bd470dfa89fe9a0fff451edad2d08"),
         "deep": ("tpl-MNI152NLin6Asym_atlas-HOSPA_seg-th25_res-2_dseg.nii.gz", "548ff520a41f3350a53932a03910cf13")}
LABELS = {"frontal medial cortex": ("cortex", (25,)), "juxtapositional lobule": ("cortex", (26,)),
          "subcallosal cortex": ("cortex", (27,)), "paracingulate gyrus": ("cortex", (28,)),
          "anterior cingulate gyrus": ("cortex", (29,)), "caudate": ("deep", (5, 16)),
          "putamen": ("deep", (6, 17)), "accumbens": ("deep", (11, 21))}
# More labels of the same two files, used only to say where a cluster lies.
PLACES = {"superior frontal gyrus": ("cortex", (3,)), "precentral gyrus": ("cortex", (7,)),
          "juxtapositional lobule": ("cortex", (26,)), "paracingulate gyrus": ("cortex", (28,)),
          "anterior cingulate gyrus": ("cortex", (29,)), "posterior cingulate gyrus": ("cortex", (30,))}
TISSUE = {"white matter": ("deep", (1, 12)), "cerebral cortex": ("deep", (2, 13)), "lateral ventricle": ("deep", (3, 14))}


def atlas_labels(brain, affine, labels=LABELS):
    """{label: mask} on the analysis grid. Both grids are 2 mm MNI152 grids and voxels are matched by
    coordinate. The atlas is in FSL's space and the maps in the ICBM 2009a one, a small mismatch that is not
    corrected or measured. `labels`: {name: (file, label numbers)}."""
    vol = {}
    ijk = np.argwhere(brain)
    for k, (name, md5) in ATLAS.items():
        raw = _open("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/" + name)
        assert hashlib.md5(raw).hexdigest() == md5, name
        im = nib.Nifti1Image.from_bytes(gzip.decompress(raw))
        q = np.round((ijk @ affine[:3, :3].T + affine[:3, 3] - im.affine[:3, 3]) @ np.linalg.inv(im.affine[:3, :3]).T).astype(int)
        ok = ((q >= 0) & (q < im.shape)).all(1)
        vol[k] = np.zeros(brain.shape, int)
        vol[k][tuple(ijk[ok].T)] = np.asarray(im.dataobj).astype(int)[tuple(q[ok].T)]
    return {n: np.isin(vol[k], ids) for n, (k, ids) in labels.items()}


def regions(labels, affine):
    """Striatum: caudate, putamen and accumbens. vmPFC: frontal medial and subcallosal cortex, with the
    paracingulate and anterior cingulate gyri in front of y = 24 and up to z = 2, since the paper's own
    "ventromedial prefrontal" peak, (-2, 46, 0) in Supplementary Table 1, has the paracingulate label. The paper
    gives no definition, so both are an assumption."""
    xyz = np.stack([affine[i, 3] + affine[i, i] * g for i, g in enumerate(np.indices(labels["caudate"].shape))])
    low = (xyz[1] >= 24) & (xyz[2] <= 2)
    return {"striatum": labels["caudate"] | labels["putamen"] | labels["accumbens"],
            "vmPFC": labels["frontal medial cortex"] | labels["subcallosal cortex"]
            | (low & (labels["paracingulate gyrus"] | labels["anterior cingulate gyrus"]))}


def sphere(xyz, r, brain, affine):
    i = np.indices(brain.shape).reshape(3, -1).T @ affine[:3, :3].T + affine[:3, 3]
    return ((((i - np.asarray(xyz)) ** 2).sum(1) <= r * r).reshape(brain.shape)) & brain


def match_table(z, affine, peaks, minvox):
    """For each (x, y, z, sign): distance from the nearest surviving cluster of that sign, and the
    largest |Z| of that sign within 8 mm (PEAK MATCH, claims file), and how many voxels of that sphere have no
    value, as a participant's images do not reach them."""
    t, m = clusters(z, affine, minvox)
    inv = np.linalg.inv(affine)
    rows = []
    for x, y, zz, sg in peaks:
        ds = [near(m[k], affine, (x, y, zz)) for k in m if t.sign[k] == sg]
        peak = [t.peakZ[k] for k in m if t.sign[k] == sg]
        j = int(np.argmin(ds)) if ds else -1
        s = sphere((x, y, zz), 8, np.ones(z.shape, bool), affine)
        rows.append((x, y, zz, sg, min(ds) if ds else np.inf, bool(ds) and min(ds) <= 8,
                     peak[j] if ds else np.nan, float(np.nanmax(sg * z[s]) * sg), int(np.isnan(z[s]).sum())))
    return pd.DataFrame(rows, columns=["x", "y", "z", "sign", "mm", "matched", "clusterZ", "localZ", "no_data"])


def match_by_chance(z, affine, brain, minvox):
    """Share of the brain's voxels that would count as matched, for a positive and a negative peak: those with a
    surviving cluster of that sign within 8 mm."""
    t, m = clusters(z, affine, minvox)
    out = []
    for sg in (1, -1):
        any_ = np.zeros(z.shape, bool)
        for k in m:
            if t.sign[k] == sg:
                any_ |= m[k]
        d = ndimage.distance_transform_edt(~any_, sampling=np.abs(np.diag(affine)[:3])) if any_.any() else np.full(z.shape, np.inf)
        out.append(float((d[brain] <= 8).mean()))
    return out
