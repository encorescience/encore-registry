"""Time-resolved spectral slopes of resting EEG, after Racz et al. (2025), from Zenodo 14808296.

Where the parameters come from. "Claims (P)", "(I)" and so on are the shared methods at the top of
claims/racz-2025.yaml, which cite the paper and its code. "Code" is
github.com/samuelracz/schizophrenia_EI_variability at CODE_COMMIT.

- Participants and epochs: miscellaneous/fnames_times_ec.mat of the code (claims S).
- 55 channels, 256 Hz, 0.5 to 100 Hz Butterworth, notches, extended Infomax ICA, MARA, common average:
  claims (P). Filter order is open, so `preprocess` takes it: reading (a) is butter(4) run forward and
  backward, reading (b) is butter(2) run forward and backward (order 4 in total).
- IRASA and the slope fits: claims (I), from amri_sig_fractal.m, amri_sig_filtfft.m, amri_sig_plawfit.m.
- Networks: claims (N), from func_map_to_RSN.m.
- Resampling filter to 256 Hz, FIR notch length and edge padding: the defaults of EEGLAB's pop_resample
  (Kaiser FIR, cutoff 0.9 and transition 0.2 of the new Nyquist limit) and pop_eegfiltnew (Hamming FIR,
  order 3.3 / transition width), the functions script_00_preproc_ec_mara.m calls.
- Infomax constants: the defaults of EEGLAB's runica (block 5*log(frames), annealing 0.98 above 60 degrees,
  stop at 1e-7, at most 512 steps). The starting learning rate is a deviation. The first two notebooks use
  runica's own default, 0.00065/log(channels) = 0.00016. script_00_preproc_ec_mara.m calls pop_runica, which
  passes 0.001 (POP_LRATE; pop_runica.m, line 419 at EEGLAB tag eeglab2021.0). ica_learning_rate.ipynb repeats
  the analysis with 0.001 (`participant_lrate`) and decides the claims on DA and VN. The factor for the restart
  after a blow-up is a second deviation, 0.8 in the first two notebooks and the 0.9 of runica.m (line 174) there.
- MARA: features and linear discriminant written after MARA.m at MARA_COMMIT, trained on the plugin's own
  files fv_training_MARA.mat and inv_matrix_icbm152.mat, which are read from its repository. The curve
  fit uses SciPy's least squares in place of MATLAB's lsqcurvefit.
- Controls on the preprocessing, not in the paper: noise with one known slope through each filter
  (`synthetic_slopes`), component removal found with one filter and applied to the epoch filtered with
  another ("open_a", "open_b" in `participant`), and `participant_controls` (filtering the whole recording
  before the epoch is cut, more ICA seeds and more ICA steps with the authors' filters).
"""

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import concurrent.futures as cf
import hashlib
import io
import multiprocessing as mp
import re
import struct
import threading
import time
import zipfile
import zlib
from fractions import Fraction
from functools import lru_cache

import fsspec
import numba as nb
import numpy as np
import pandas as pd
import scipy.fft as sfft
import scipy.io as sio
import scipy.linalg as sl
import scipy.sparse as sp
import scipy.stats as ss
from scipy.optimize import least_squares
from scipy.signal import butter, detrend, firwin, oaconvolve, resample_poly, sosfiltfilt, upfirdn, welch
from statsmodels.stats.diagnostic import lilliefors

RECORD = "14808296"
BASE = f"https://zenodo.org/api/records/{RECORD}/files/"
CODE_COMMIT = "c8acc84f7ae4f00ec48b9f9df54ae05dbd317e3e"
CODE = f"https://raw.githubusercontent.com/samuelracz/schizophrenia_EI_variability/{CODE_COMMIT}/"
MARA_COMMIT = "24e36719362bf24c7bb09f063bbca7523fb5f404"
MARA_URL = f"https://raw.githubusercontent.com/irenne/MARA/{MARA_COMMIT}/"

CH = (
    "FP1 FPZ FP2 AF3 AF4 F7 F5 F3 FZ F4 F6 F8 FT7 FC5 FC3 FC1 FC2 FC4 FC6 FT8 T7 C5 C3 C1 CZ C2 C4 C6 T8 "
    "CP5 CP3 CP1 CPZ CP2 CP4 CP6 P7 P5 P3 P1 PZ P2 P4 P6 P8 PO7 PO5 PO3 POZ PO4 PO6 PO8 O1 OZ O2"
).split()
RSN = {
    "VN": "P7 P8 PO7 PO5 PO3 POZ PO4 PO6 PO8 O1 OZ O2",
    "SM": "C5 C3 C1 CZ C2 C4 C6 CP1 CPZ CP2",
    "DA": "CP3 CP4 P5 P3 P1 PZ P2 P4 P6",
    "VAL": "F7 F8 FT7 FC5 FC1 FC2 FC6 FT8 T7 T8 CP5 CP6",
    "FP": "F5 F3 F4 F6 FC3 FC4",
    "DMN": "FP1 FPZ FP2 AF3 AF4 FZ",
}
RSN = {k: [CH.index(c) for c in v.split()] for k, v in RSN.items()}
BANDS = {"lo": (1, 4), "hi": (20, 45), "bb": (1, 45)}
HSET = np.round(np.arange(1.1, 2.61, 0.1), 1)
FS, NW, WIN, STEP = 256, 12, 2048, 512
POP_LRATE = 0.001  # the learning rate EEGLAB's pop_runica passes to runica


# ---------------------------------------------------------------- reading
def _retry(fn, n=8):
    for k in range(n):
        try:
            return fn()
        except Exception as e:  # Zenodo answers 429 when asked too often
            err = e
            time.sleep(5 * (k + 1))
    raise err


def fetch(url):
    return _retry(lambda: fsspec.filesystem("https").cat_file(url))


def md5(b):
    return hashlib.md5(b).hexdigest()


def read_tables():
    """The deposited workbook: dict of sheets, and its MD5."""
    b = fetch(BASE + "schizophrenia_EI_dynamics_table.xlsx/content")
    return pd.read_excel(io.BytesIO(b), sheet_name=None), md5(b)


class Archive:
    """The zip of raw Curry recordings, read in place. A recording is one ranged request (small ranges run
    into Zenodo's rate limit), checked against the CRC-32 the zip stores for it."""

    url = BASE + "sch_resting_64ch_ec.zip/content"

    def __init__(self):
        z = _retry(lambda: zipfile.ZipFile(fsspec.filesystem("https").open(self.url, block_size=2**20)))
        self.info = {i.filename.split("/")[-1]: i for i in z.infolist() if not i.is_dir()}
        self.ids = sorted(k[:7] for k in self.info if k.endswith("_ec.dat"))

    def member(self, name, n_bytes=None):
        """A file of the zip, whole (and checked against its CRC-32), or its first n_bytes. The part of the
        compressed stream to ask for is estimated from n_bytes and extended when it falls short."""
        zi = self.info[name]
        frac = 1.0 if n_bytes is None else min(1.0, 1.05 * n_bytes / zi.file_size + 0.02)
        while True:
            a, e = zi.header_offset, zi.header_offset + 1000 + int(frac * zi.compress_size)
            b = _retry(lambda: fsspec.filesystem("https").cat_file(self.url, start=a, end=e))
            n, x = struct.unpack("<HH", b[26:30])
            d = zlib.decompressobj(-15).decompress(b[30 + n + x : 30 + n + x + zi.compress_size])
            if n_bytes is None:
                assert zlib.crc32(d) == zi.CRC, name
                return d
            if len(d) >= n_bytes:
                return d[:n_bytes]
            frac = min(1.0, frac + 0.1)

    def header(self, pid):
        """Recording parameters from the .dap file."""
        p = self.member(f"{pid}_ec.dap").decode("utf-8-sig")
        g = lambda k: re.search(rf"{k}\s*=\s*(\S+)", p)[1]
        t = [int(g("Start" + k)) for k in ("Year", "Month", "Day", "Hour", "Min", "Sec")]
        return {
            "n_samples": int(g("NumSamples")), "n_channels": int(g("NumChannels")), "fs": int(g("SampleFreqHz")),
            "format": g("DataFormat"), "order": g("DataSampOrder"), "unit": g("DataUnit"),
            "start": "{}-{:02}-{:02} {:02}:{:02}:{:02}".format(*t),
        }  # fmt: skip

    def labels(self, pid):
        """The 64 electrode labels from the .rs3 file."""
        r = self.member(f"{pid}_ec.rs3").decode("utf-8-sig")
        return re.search(r"LABELS START_LIST.*?\n(.*?)LABELS END_LIST", r, re.S)[1].split()

    def positions(self, pid):
        """Electrode positions (mm) from the .rs3 file: x to the left, y to the back, z up."""
        r = self.member(f"{pid}_ec.rs3").decode("utf-8-sig")
        t = re.search(r"SENSORS START_LIST.*?\n(.*?)SENSORS END_LIST", r, re.S)[1].split()
        return dict(zip(self.labels(pid), np.array(t, float).reshape(-1, 3)))

    def epoch(self, pid, start, stop, labels, n_channels=69, fs=1000):
        """The 55 analyzed channels from start to stop (s), in microvolts, channels x samples."""
        x = np.frombuffer(self.member(f"{pid}_ec.dat", stop * fs * n_channels * 4), "<f4").reshape(-1, n_channels)
        return x[start * fs :, [labels.index(c) for c in CH]].T.astype(float)

    def recording(self, pid, labels, n_channels=69):
        """The 55 analyzed channels of the whole recording (checked against its CRC-32), channels x samples."""
        x = np.frombuffer(self.member(f"{pid}_ec.dat"), "<f4").reshape(-1, n_channels)
        return x[:, [labels.index(c) for c in CH]].T


def read_epoch_list():
    m = sio.loadmat(io.BytesIO(fetch(CODE + "miscellaneous/fnames_times_ec.mat")), squeeze_me=True)["fnames_ec"]
    return {str(x["name"])[:7]: (int(x["start"]), int(x["stop"])) for x in m}


def read_author_edf(pid):
    """The authors' preprocessed epoch: 55 channels x 7680 samples at 256 Hz."""
    b = fetch(CODE + f"data_ec_mara_avg_256Hz/{pid}_ec_30s.edf")
    hl, nr, ns = int(b[184:192]), int(b[236:244]), int(b[252:256])
    h, p, F = b[256:hl], 0, []
    for w in (16, 80, 8, 8, 8, 8, 8, 80, 8, 32):
        F.append([h[p + i * w : p + (i + 1) * w].decode("latin1").strip() for i in range(ns)])
        p += w * ns
    assert F[0][:55] == CH
    pmin, pmax, dmin, dmax = (np.array(F[i][:55], float)[:, None] for i in (3, 4, 5, 6))
    o = np.r_[0, np.cumsum(np.array(F[8], int))]
    raw = np.frombuffer(b[hl:], "<i2").reshape(nr, -1)
    X = np.stack([raw[:, o[i] : o[i + 1]].ravel() for i in range(55)]).astype(float)
    return ((X - dmin) * (pmax - pmin) / (dmax - dmin) + pmin)[:, :7680]


# ---------------------------------------------------------------- preprocessing
def _pad_fir(x, b, up=1, down=1):
    """Zero-phase FIR (optionally resampling) with the first and last sample repeated at the edges, as in
    EEGLAB's firfilt and pop_resample."""
    half = (len(b) - 1) // 2  # at the upsampled rate
    n = int(np.ceil(half / up / down)) * down
    y = np.concatenate([np.repeat(x[:, :1], n, 1), x, np.repeat(x[:, -1:], n, 1)], 1)
    if up == down == 1:
        y = oaconvolve(y, b[None], axes=1)[:, half + n :]
    else:
        z = -(half + n * up) % down  # leading zeros put the first wanted sample on the output grid
        y = upfirdn(np.r_[np.zeros(z), b], y, up, down, axis=1)[:, (half + n * up + z) // down :]
    return y[:, : int(np.ceil(x.shape[1] * up / down))]


@lru_cache(None)
def _resample_fir(up, down):
    nyq = 1 / max(up, down)
    df, dev = 0.2 * nyq, 0.002
    m = int(np.ceil((-20 * np.log10(dev) - 7.95) / (2.285 * df * np.pi) / 2) * 2)
    return up * firwin(m + 1, 0.9 * nyq, window=("kaiser", 5.65326))


@lru_cache(None)
def _notch_fir(lo, hi, fs):
    df = (hi - lo) / 2  # transition width, capped at half the stop band
    m = int(np.ceil(3.3 / (df / fs) / 2) * 2)
    return firwin(m + 1, [lo + df / 2, hi - df / 2], window="hamming", pass_zero="bandstop", fs=fs)


def filter_epoch(x, reading="a"):
    """1000 Hz epoch to the filtered 256 Hz epoch that goes into the ICA. Readings a and b are the paper's
    Butterworth filter (claims P). "fir" is a variant with the filters found in the authors' output (see the
    notebook): the FIR low-pass of script_00 (pop_eegfiltnew, hicutoff 100), its notches, no high-pass. "none" only resamples."""
    y = _pad_fir(x, _resample_fir(32, 125), 32, 125)
    if reading == "none":
        return y
    if reading == "fir":
        for f in (50, 100):
            y = _pad_fir(y, _notch_fir(f - 0.5, f + 0.5, FS))
        m = int(np.ceil(3.3 / (25 / FS) / 2) * 2)  # transition width 25 Hz, a quarter of the edge
        return _pad_fir(y, firwin(m + 1, 112.5, window="hamming", fs=FS))
    n = {"a": 4, "b": 2}[reading]
    y = sosfiltfilt(butter(n, [0.5, 100], "band", fs=FS, output="sos"), y, axis=1, padlen=3 * 2 * n)
    for f in (50, 100):  # the 150 Hz notch lies above the Nyquist limit
        y = _pad_fir(y, _notch_fir(f - 0.5, f + 0.5, FS))
    return y


@nb.njit(nogil=True, fastmath=True)
def _moments(P):
    m2, m4 = np.zeros(P.shape[1], np.float32), np.zeros(P.shape[1], np.float32)
    for i in range(P.shape[0]):
        for j in range(P.shape[1]):
            q = P[i, j] * P[i, j]
            m2[j] += q
            m4[j] += q * q
    return m2, m4


@nb.njit(nogil=True)
def _infomax(X, seed, lrate, block, nochange, maxsteps, annealdeg, anneal, pdfsize, snap, restart):
    np.random.seed(seed)
    T, n = X.shape
    lr0, X4, R = lrate, X.astype(np.float32), np.empty((pdfsize, n), np.float32)
    while True:
        W, bias, signs = np.eye(n), np.zeros(n), np.ones(n)
        signs[0] = -1.0
        oldk, oldsigns, oldW, olddelta = np.zeros(n), np.zeros(n), W.copy(), np.zeros(n * n)
        ext, cnt, blockno, oldchange, blow, step = 1, 0, 1, 0.0, False, 0
        B, early = np.empty((block, n)), W.copy()
        while step < maxsteps:
            perm = np.random.permutation(T)
            for t in range(0, T - block + 1, block):
                for i in range(block):
                    B[i] = X[perm[t + i]]
                u = B @ W.T + bias
                y = np.tanh(u)
                # W + lrate * (block * I - signs * y'u - u'u) W, multiplied out in the cheaper order
                W = (1 + lrate * block) * W - lrate * (np.ascontiguousarray((signs * y + u).T) @ (u @ W))
                for j in range(n):
                    bias[j] -= lrate * 2.0 * y[:, j].sum()
                if not np.abs(W).max() < 1e8:
                    blow = True
                    break
                if blockno % ext == 0:  # which components are sub-Gaussian
                    for i in range(pdfsize):
                        r = int(np.random.random() * T)
                        for j in range(n):
                            R[i, j] = X4[r, j]
                    P = R @ np.ascontiguousarray(W.T).astype(np.float32)  # single precision is enough for a sign
                    m2, m4 = _moments(P)
                    oldk = 0.5 * oldk + 0.5 * ((m4 / pdfsize) / (m2 / pdfsize) ** 2 - 3.0)
                    signs = np.where(oldk + 0.02 >= 0, 1.0, -1.0)
                    cnt = cnt + 1 if (signs == oldsigns).all() else 0
                    oldsigns = signs.copy()
                    if cnt >= 25:
                        ext, cnt = ext * 2, 0
                blockno += 1
            if blow:
                break
            d = (W - oldW).ravel()
            change = (d * d).sum()
            oldW = W.copy()
            step += 1
            if step <= snap:
                early = oldW  # the weights had the run stopped at snap steps
            ang = 0.0
            if step > 2:
                c = (d * olddelta).sum() / np.sqrt(change * oldchange)
                ang = np.arccos(max(-1.0, min(1.0, c))) * 180 / np.pi
            if ang > annealdeg:
                lrate *= anneal
                olddelta, oldchange = d, change
            elif step == 1:
                olddelta, oldchange = d, change
            if step > 2 and change < nochange:
                break
            elif change > 1e9:
                lrate *= 0.8
        if not blow:
            return W, step, early
        lr0 *= restart
        lrate = lr0


def runica(y, seed, maxsteps=512, lrate=None):
    """Extended Infomax. Returns the unmixing matrix (weights x sphere) and the number of steps. With maxsteps
    above EEGLAB's 512 it returns a third value, the matrix the same run had at 512 steps. lrate is the
    starting learning rate, by default runica's own; after a blow-up it restarts lower, by 0.9 as in runica.m
    when lrate is given and by 0.8 otherwise."""
    n, T = y.shape
    d = y - y.mean(1, keepdims=True)
    S = 2 * np.linalg.inv(sl.sqrtm(np.cov(d)).real)
    block = int(np.ceil(min(5 * np.log(T), 0.3 * T)))
    W, steps, early = _infomax(np.ascontiguousarray((S @ d).T), seed % 2**32, lrate or 0.00065 / np.log(n), block, 1e-7, maxsteps, 60.0, 0.98, min(6000, T), 512, 0.9 if lrate else 0.8)
    return (W @ S, steps) if maxsteps == 512 else (W @ S, steps, early @ S)


class Mara:
    """MARA's six features and its linear discriminant (Winkler et al. 2011; MARA.m)."""

    def __init__(self, train_bytes, inv_bytes):
        fv = sio.loadmat(io.BytesIO(train_bytes), squeeze_me=True)["fv_tr"]
        fv = {k: fv[k].item() for k in ("x", "labels", "pattern", "clab")}
        inv = sio.loadmat(io.BytesIO(inv_bytes), squeeze_me=True)
        tr = {str(c).upper(): i for i, c in enumerate(fv["clab"])}
        self.common = sorted(set(CH) & set(tr))
        self.i_te = [CH.index(c) for c in self.common]
        i_tr = [tr[c] for c in self.common]
        Lc = [str(c) for c in inv["clab"]]
        names = [str(fv["clab"][i]) for i in i_tr]
        self.sel = [k for k, c in enumerate(names) if c in Lc]
        L = np.asarray(inv["L"], float)  # channels x voxels x 3
        n, N, _ = L.shape
        A = L - L.mean(0)
        G = np.einsum("ivd,jvd->ij", A, A)
        Ti = np.linalg.pinv(G)
        Wv = np.einsum("ivd,ij,jve->vde", A, Ti, A)  # sLORETA weights, one 3 x 3 block per voxel
        ev, U = np.linalg.eigh(Wv)
        Wv = np.einsum("vij,vj,vkj->vik", U, ev**-0.5, U)
        F = L[[Lc.index(names[k]) for k in self.sel]]
        H = np.eye(len(F)) - 1 / len(F)
        LW = np.einsum("ivd,vde->ive", np.einsum("ij,jvd->ivd", H, F), Wv).reshape(len(F), -1)
        d, U = np.linalg.eigh(LW @ LW.T)
        di = np.where(d < 1e-10, 0, 1 / (d + 100))
        self.M = LW.T @ (U * di) @ U.T @ H
        P = np.asarray(fv["pattern"], float)[i_tr]
        X = np.asarray(fv["x"], float).copy()
        X[:2] = self._spatial(P)
        lab = np.asarray(fv["labels"])
        lab = lab[0] if lab.ndim == 2 else lab  # 1 where the training component is an artifact is row 2; row 1 is neural
        g0, g1 = X[:, lab == 0], X[:, lab == 1]
        S = ((g0.shape[1] - 1) * np.cov(g0) + (g1.shape[1] - 1) * np.cov(g1)) / (X.shape[1] - 2)
        self.w = np.linalg.solve(S, g0.mean(1) - g1.mean(1))
        self.b = -self.w @ (g0.mean(1) + g1.mean(1)) / 2
        self.train_error = np.mean((self.w @ X + self.b > 0) != (lab == 0))

    def _spatial(self, P):
        P = P / P.std(0, ddof=1)
        return np.stack([np.log(np.sqrt(((self.M @ P[self.sel]) ** 2).sum(0))), np.log(P.max(0) - P.min(0))])

    @staticmethod
    def _temporal(s, fs=128):
        """s: components x samples at 128 Hz, unit variance."""
        fr, px = welch(s, fs, window="boxcar", nperseg=fs, noverlap=fs // 2, nfft=fs, detrend=False)
        px = 10 * np.log10(px * fs / 2)
        f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
        out = np.empty((4, len(s)))
        for i, q in enumerate(px):
            a, b = 5 + np.argmin(q[5:14]), 33 + np.argmin(q[33:40])
            x = np.array([2, 3, a, a - 1, b, b + 1])
            r = least_squares(lambda p: f(p, x) - q[x], [4, -2, 54], method="trf")
            sk = abs(ss.skew(s[i, fs - 1 : 16 * fs]))
            out[:, i] = np.log(sk), r.x[1], q[8:14].mean(), np.log(((f(r.x, np.arange(8, 16)) - q[8:16]) ** 2).sum())
        return out

    def artifacts(self, unmix, y):
        A = np.linalg.pinv(unmix)
        s = unmix @ y[:, ::2]
        s = s / s.std(1, ddof=1, keepdims=True)
        X = np.vstack([self._spatial(A[self.i_te]), self._temporal(s)])
        return self.w @ X + self.b > 0


def cleaner(y, seed, mara, lrate=None):
    """ICA and MARA on a filtered epoch. Returns the 55 x 55 matrix that removes the rejected components and
    applies the common average reference, the number of removed components, and the ICA steps."""
    W, steps = runica(y, seed, lrate=lrate)
    return *remover(W, y, mara), steps


def remover(W, y, mara):
    """The matrix that removes the components MARA rejects and re-references, and their number."""
    bad = mara.artifacts(W, y)
    P = np.eye(len(y)) - np.linalg.pinv(W)[:, bad] @ W[bad]
    return P - P.mean(0), int(bad.sum())


# ---------------------------------------------------------------- IRASA and slopes
def _lowpass(x, fs, hc, trans=0.15):
    n = x.shape[0]
    nfft = 2 ** int(np.ceil(np.log2(n)))
    d = detrend(x, axis=0)
    ih, ip = int(np.floor(hc * nfft / fs + 0.5)), int(np.floor(hc * (1 + trans) * nfft / fs + 0.5))
    H = np.ones(nfft // 2 + 1)
    H[ih : ip + 1] = 0.5 * (1 + np.sin(np.pi / 2 + np.linspace(0, np.pi, ip - ih + 1)))
    H[ip:] = 0
    return sfft.irfft(sfft.rfft(d, nfft, axis=0) * H[:, None], nfft, axis=0)[:n] + (x - d)


@lru_cache(None)
def _resample_op(n, u, d):
    """MATLAB's resample(x, u, d) followed by a periodic Hann taper and the amplitude scaling, as a matrix."""
    M = resample_poly(np.eye(n), u, d, axis=0, window=("kaiser", 5.0)) if u != d else np.eye(n)
    m = len(M)
    M[abs(M) < 1e-12] = 0
    return sp.csr_matrix(M * (0.5 * (1 - np.cos(2 * np.pi * np.arange(m) / m)))[:, None] * 2 / m).astype(np.float32)


def irasa(X, proj, fs=FS, hset=HSET, keep=(1, 45), nsub=15):
    """IRASA of one window, channels x samples, under each channel-by-channel matrix in proj. Everything
    before the power is linear, so the matrices are applied to the Fourier coefficients and the FFTs are
    done once. Returns frequency and a list of fractal spectra (channel x frequency)."""
    w = detrend(np.asarray(X, float), axis=1)
    nc, N = w.shape
    nd = 2 ** int(np.floor(np.log2(N * 0.9)))
    L = (N - nd) // (nsub - 1)
    nfft = 2 ** int(np.ceil(np.log2(np.ceil(hset[-1]) * nd)))
    f = np.arange(nfft // 2 + 1) * fs / nfft
    k = np.flatnonzero((f >= keep[0]) & (f <= keep[1]))
    k = slice(k[0], k[-1] + 1)
    wl = _lowpass(w.T, fs, fs / (2 * np.ceil(hset[-1]))).T
    ix = np.arange(nd)[:, None] + L * np.arange(nsub)[None]
    A, B = (v.T[ix].reshape(nd, -1).astype(np.float32) for v in (w, wl))  # nd x (sub-segment, channel)
    proj = [np.asarray(P, np.float32) for P in proj]

    def power(u, d, S):
        c = sfft.rfft((_resample_op(nd, u, d) @ S).T, nfft, axis=1)[:, k]
        c = np.ascontiguousarray(c).view(np.float32).reshape(nsub, nc, -1)
        return [((P @ c) ** 2).mean(0).reshape(nc, -1, 2).sum(2) for P in proj]

    S = []
    for h in hset:
        r = Fraction(float(h)).limit_denominator(100)
        up, down = power(r.numerator, r.denominator, A), power(r.denominator, r.numerator, B)
        S.append([np.sqrt(a * b) for a, b in zip(up, down)])
    return f[k], [np.median([s[j] for s in S], 0) for j in range(len(proj))]


def slope(f, P, band, interp=True):
    """Minus the slope of log power on log frequency; interp first puts the points evenly in log frequency."""
    k = (f >= band[0]) & (f <= band[1])
    x, y = np.log10(f[k]), np.log10(P[k])
    if interp:
        x2 = np.linspace(x[0], x[-1], len(x))
        i = np.clip(np.searchsorted(x, x2, side="right") - 1, 0, len(x) - 2)
        g = ((x2 - x[i]) / (x[i + 1] - x[i]))[:, None]
        x, y = x2, y[i] * (1 - g) + y[i + 1] * g
    xc = x - x.mean()
    return -(xc @ y) / (xc @ xc)


def window_slopes(y, proj=None):
    """y: 55 x 7680. For each matrix in proj (default, y as it is), the slopes (channel x 12 windows) of each
    range, and the fractal spectra of F5 and P3 averaged over windows."""
    one = proj is None
    proj = [np.eye(len(y))] if one else proj
    W = [irasa(y[:, i * STEP : i * STEP + WIN], proj) for i in range(NW)]
    f, out = W[0][0], []
    for j in range(len(proj)):
        fr = np.stack([w[1][j] for w in W])  # window x channel x frequency
        P = fr.reshape(-1, len(f)).T
        o = {b: slope(f, P, r).reshape(NW, -1).T for b, r in BANDS.items()}
        o.update({b + "_noint": slope(f, P, r, False).reshape(NW, -1).T for b, r in BANDS.items()})
        o["spec"] = fr[:, [CH.index("F5"), CH.index("P3")]].mean(0)
        out.append(o)
    return out[0] if one else out


# ---------------------------------------------------------------- one participant, every condition
def removed_from_rank(a):
    """Components the authors removed: 55 minus the rank of their cleaned epoch, and the ratio of the
    smallest kept singular value to the next one (the size of the gap that defines the rank)."""
    s = np.linalg.svd(a - a.mean(1, keepdims=True), compute_uv=False)
    k = int((s > 1e-3 * s[0]).sum())
    return len(a) - k, s[k - 1] / s[k]


def explained(a, y, band=None):
    """Fraction of the variance of the authors' epoch a that is a linear mixture of the channels of y. ICA
    cleaning and re-referencing are linear, so it is 1 when y is the epoch, filtered as they filtered it."""
    if band:
        q = butter(4, band, "band", fs=FS, output="sos")
        a, y = (sosfiltfilt(q, v, axis=1)[:, WIN // 4 : -WIN // 4] for v in (a, y))
    a, y = (v - v.mean(1, keepdims=True) for v in (a, y))
    B = np.linalg.lstsq(y.T, a.T, rcond=None)[0]
    return 1 - ((a.T - y.T @ B) ** 2).sum() / (a**2).sum()


def mixture(a, y):
    """The channel-by-channel matrix that turns the filtered epoch y into the authors' epoch a (their
    component removal and re-referencing in one), by least squares between 2 and 40 Hz."""
    q = butter(4, [2, 40], "band", fs=FS, output="sos")
    A, Y = (sosfiltfilt(q, v, axis=1)[:, 300:-300] for v in (a, y))
    return np.linalg.lstsq(Y.T, A.T, rcond=None)[0].T


def agreement(a, y):
    """Median over channels of the correlation between two cleaned epochs, 1 to 45 Hz."""
    q = butter(4, (1, 45), "band", fs=FS, output="sos")
    a, y = (sosfiltfilt(q, v, axis=1)[:, FS:-FS] for v in (a, y))
    return float(np.median([np.corrcoef(p, r)[0, 1] for p, r in zip(a, y)]))


def gain(a, y0):
    """Power gain of the authors' filters by frequency (0.1 Hz steps): spectrum of their epoch over that of
    the same mixture of the unfiltered epoch y0."""
    p = mixture(a, y0) @ (y0 - y0.mean(1, keepdims=True))
    P, Q = (welch(v, FS, nperseg=2560, detrend="linear")[1].sum(0) for v in (p, a))
    return Q / P


_mara = None


def _init_worker(train, inv):
    global _mara
    _mara = Mara(train, inv)


def participant(pid, x, a, seeds):
    """All conditions of one participant. x: raw epoch (55 channels, 1000 Hz). a: the authors' preprocessed
    epoch. seeds: {filter reading: list of ICA seeds}."""
    t1 = time.time()
    y0 = _pad_fir(x, _resample_fir(32, 125), 32, 125)
    r = {"pid": pid, "raw_sd": x.std(1), "raw_range": np.ptp(x, axis=1), "gain": gain(a, y0)}
    r["removed_authors"], r["rank_gap"] = removed_from_rank(a)
    r["authors"] = window_slopes(a)
    r["r2_band"] = explained(a, y0, (1, 45))
    first = {}
    for reading, sd in seeds.items():
        y = filter_epoch(x, reading)
        r["r2_" + reading] = explained(a, y)
        C = [cleaner(y, s, _mara) for s in sd]
        r["removed_" + reading] = [c[1] for c in C]
        r["steps_" + reading] = [c[2] for c in C]
        r["agree_" + reading] = [agreement(a, c[0] @ y) for c in C]
        r["agree_none_" + reading] = agreement(a, y - y.mean(0))  # nothing removed, only re-referenced
        if len(C) > 1:  # what another random start changes, as a reference
            r["agree_seeds_" + reading] = agreement(C[0][0] @ y, C[1][0] @ y)
        proj = {f"{reading}{i}": c[0] for i, c in enumerate(C)}
        proj["mix_" + reading] = mixture(a, y)  # the authors' own component removal
        if reading == "fir":  # components found with the Butterworth filter, slopes on an epoch it did not touch
            proj.update({"open_" + k: P for k, P in first.items()})
        first[reading] = C[0][0]
        r.update(zip(proj, window_slopes(y, list(proj.values()))))
    r["seconds"] = time.time() - t1
    return r


def participant_controls(pid, x, start, stop, seeds, long_steps=2048):
    """Controls of one participant. x: the whole recording (55 channels, 1000 Hz). "full_a" and "full_b": the
    recording is filtered whole and the epoch cut from it afterwards. "fir0" and so on: the authors' filters
    on the cut epoch, one ICA per seed. "fir_long": the first of them continued to long_steps."""
    t1 = time.time()
    r = {"pid": pid}
    for k in ("a", "b"):
        y = filter_epoch(x, k)[:, start * FS : stop * FS]
        P, n, steps = cleaner(y, seeds[0], _mara)
        r["full_" + k], r["removed_full_" + k] = window_slopes(y, [P])[0], n
    y = filter_epoch(x[:, start * 1000 : stop * 1000].astype(float), "fir")
    W, steps, early = runica(y, seeds[0], long_steps)
    C = [remover(early, y, _mara) + (min(steps, 512),)] + [cleaner(y, s, _mara) for s in seeds[1:]]
    L = remover(W, y, _mara)
    r["removed_fir"], r["steps_fir"] = [c[1] for c in C], [c[2] for c in C]
    r["removed_fir_long"], r["steps_fir_long"] = L[1], steps
    r["agree_seeds_fir"], r["agree_long_fir"] = agreement(C[0][0] @ y, C[1][0] @ y), agreement(C[0][0] @ y, L[0] @ y)
    names = [f"fir{i}" for i in range(len(C))] + ["fir_long"]
    r.update(zip(names, window_slopes(y, [c[0] for c in C] + [L[0]])))
    r["seconds"] = time.time() - t1
    return r


def kept_components(a, seed, mara, lrate=None):
    """MARA on what the authors kept: ICA within the space their cleaned epoch a spans, then the port of MARA on
    those components. Its features do not change with the common average reference (patterns are divided by
    their SD, and range and current density ignore a constant), so a port that decides as the authors' MARA
    did should reject few. Returns the number of components and how many are rejected."""
    d = a - a.mean(1, keepdims=True)
    U = np.linalg.svd(d, full_matrices=False)[0][:, : len(a) - removed_from_rank(a)[0]]
    W = runica(U.T @ d, seed, lrate=lrate)[0] @ U.T
    return len(W), int(mara.artifacts(W, a).sum())


def participant_lrate(pid, x, a, seeds):
    """The conditions of `participant` that depend on the ICA, with the learning rate pop_runica passes. To save
    time a second seed with the authors' filters is run for every participant whose number divides by 3 only."""
    t1 = time.time()
    r = {"pid": pid, "removed_authors": removed_from_rank(a)[0]}
    r["kept"], r["kept_rejected"] = kept_components(a, seeds["a"][0], _mara, POP_LRATE)
    first = {}
    for reading, sd in seeds.items():
        y = filter_epoch(x, reading)
        sd = sd[:1] if reading == "fir" and int(pid[4:]) % 3 else sd
        C = [cleaner(y, s, _mara, POP_LRATE) for s in sd]
        r["removed_" + reading], r["steps_" + reading] = [c[1] for c in C], [c[2] for c in C]
        r["agree_" + reading] = [agreement(a, c[0] @ y) for c in C]
        r["agree_none_" + reading] = agreement(a, y - y.mean(0))
        if len(C) > 1:
            r["agree_seeds_" + reading] = agreement(C[0][0] @ y, C[1][0] @ y)
        proj = {f"{reading}{i}": c[0] for i, c in enumerate(C)}
        if reading == "fir":
            proj.update({"open_" + k: P for k, P in first.items()})
        first[reading] = C[0][0]
        r.update(zip(proj, window_slopes(y, list(proj.values()))))
    r["seconds"] = time.time() - t1
    return r


def noise(beta, seed, seconds=30, fs=1000):
    """55 channels of Gaussian noise whose power falls as frequency to the power -beta, cut from a series more
    than four times as long."""
    n = 2 ** int(np.ceil(np.log2(4 * seconds * fs)))
    z = np.random.default_rng(seed).standard_normal((2, len(CH), n // 2 + 1))
    f = np.arange(n // 2 + 1) / n * fs
    f[0] = np.inf
    v = sfft.irfft((z[0] + 1j * z[1]) * f ** (-beta / 2), n, axis=1)
    return v[:, n // 2 : n // 2 + seconds * fs]


def synthetic_slopes(job):
    """job: (true slope, filter, seed). Low- and high-range slope of each channel, averaged over windows."""
    beta, reading, seed = job
    o = window_slopes(filter_epoch(noise(beta, seed), reading))
    return o["lo"].mean(1), o["hi"].mean(1)


def run_synthetic(jobs, workers=4):
    with cf.ProcessPoolExecutor(workers, mp.get_context("fork")) as pool:
        return dict(zip(jobs, pool.map(synthetic_slopes, jobs)))


def run_all(archive, labels, epochs, seeds, train, inv, workers=4, readers=3, log=print, controls=False, task=None):
    """Stream every participant's epoch (threads) and analyze it (processes). Raw epochs are not kept. With
    controls, the whole recording is read and participant_controls is run, seeds being a list. task replaces
    `participant` with another function of the same arguments."""
    runica(np.random.default_rng(0).standard_normal((4, 2000)), 0)  # compile before the workers are forked
    t0, gate, out = time.time(), threading.Semaphore(readers + workers), {}
    with cf.ProcessPoolExecutor(workers, mp.get_context("fork"), _init_worker, (train, inv)) as pool:
        for f in [pool.submit(abs, -1) for _ in range(workers)]:
            f.result()

        def one(pid):
            with gate:
                if controls:
                    r = pool.submit(participant_controls, pid, archive.recording(pid, labels), *epochs[pid], seeds).result()
                else:
                    x, a = archive.epoch(pid, *epochs[pid], labels), read_author_edf(pid)
                    r = pool.submit(task or participant, pid, x, a, seeds).result()
            out[pid] = r
            if len(out) % 10 == 0:
                log(f"{len(out)} of {len(epochs)} participants after {(time.time() - t0) / 60:.1f} min")

        with cf.ThreadPoolExecutor(readers + workers) as th:
            list(th.map(one, epochs))
    return [out[p] for p in epochs]


# ---------------------------------------------------------------- statistics
def not_normal(x):
    return lilliefors(x, pvalmethod="table")[1] < 0.05


def group_test(h, s, force=None):
    """Claims (G). Returns test, HC centre, SZ centre, statistic, two-sided p. Positive: HC above SZ."""
    if force == "MWU" or (force is None and (not_normal(h) or not_normal(s))):
        r = ss.mannwhitneyu(h, s, method="asymptotic")
        z = np.sign(r.statistic - len(h) * len(s) / 2) * ss.norm.isf(r.pvalue / 2)
        return "MWU", np.median(h), np.median(s), z, r.pvalue
    r = ss.ttest_ind(h, s)
    return "t", h.mean(), s.mean(), r.statistic, r.pvalue


def paired_test(lo, hi):
    """Criterion of fig3-bimodality-hc. Returns test, centre of lo, centre of hi, p."""
    if not_normal(lo) or not_normal(hi):
        return "W", np.median(lo), np.median(hi), ss.wilcoxon(lo, hi, method="asymptotic", correction=False).pvalue
    return "t", lo.mean(), hi.mean(), ss.ttest_rel(lo, hi).pvalue


def fdr(p):
    """Benjamini-Hochberg adjusted p-values (claims F, the Methods)."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = p[o] * len(p) / np.arange(1, len(p) + 1)
    r = np.empty(len(p))
    r[o] = np.minimum(np.minimum.accumulate(q[::-1])[::-1], 1)
    return r


def fdr_code(p):
    """The code's rule (func_pairwise_FDR.m): stop at the first ordered p*N/rank of 0.05 or more."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    ok = np.cumprod(p[o] * len(p) / np.arange(1, len(p) + 1) < 0.05).astype(bool)
    r = np.zeros(len(p), bool)
    r[o] = ok
    return r


def network_measure(slopes, stat):
    """slopes: participants x 55 x windows. Mean over a network's channels per window, then mean or SD in time."""
    v = np.stack([slopes[:, ix].mean(1) for ix in RSN.values()], 1)
    return v.mean(2) if stat == "mean" else v.std(2, ddof=1)
