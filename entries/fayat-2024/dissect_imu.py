"""Loading, segmentation, features and measures for EBRAINS:8ATR-V87 (rat head IMU and 3D pose).

Fayat, Sarraudy, Léna, Popa, Latouche & Dugué, "DISSeCT", doi:10.1101/2024.09.20.613901. The files
are streamed from the EBRAINS data proxy into memory. "The code" is github.com/rfayat/DISSeCT at
commit 0503c3f.

Where the parameters come from:
- axes x to the snout, y to the left, z up; quaternions turn head into Earth coordinates (the code,
  notebook 00_preprocessing; the data check of clusters.ipynb tests it);
- gravity, extended Kalman filter with variances 0.002 and 0.75 (Methods, "Estimation of head tilt");
- change points: Gaussian kernel, penalty 14 (Methods, "Change-point detection"), at least 10 samples
  and 1 min blocks (claims file, from S1 Text 1.2 and the code), bandwidth from 10,000 samples (S1
  Text 1.1; formula of the code). REFERENCE is the recording whose mean, SD and bandwidth are used
  for all: the code's notebook 01 says one recording was used and does not name it. Of the 32, it is
  the one that gives back the deposited change points (segmentation.ipynb), an inference from the data;
- the 240 features: S1 Text 2.3 to 2.7, with the details of the code (imu_feature_extraction.py,
  time_frequency.py). The wavelet features are the log10 of the median power of the transform as
  the R package WaveletComp scales it, which was found by matching the deposited features;
- wavelets from 1 to 20 Hz, 20 per octave (S1 Text 2.7), omega0 = 6 (WaveletComp's default);
- immobility: gyroscope norm smoothed with 100 ms, below 20 deg/s (Methods, "Detection of immobility").
"""
import hashlib
import io
import json
import multiprocessing as mp
import time
import urllib.parse
import urllib.request
from concurrent.futures import ProcessPoolExecutor

import fsspec
import numba as nb
import numpy as np
import pandas as pd
import ruptures as rpt
import scipy.fft
from scipy.ndimage import gaussian_filter1d
from scipy.spatial.distance import pdist

DATASET, VERSION, DOI = "8ATR-V87", "v1", "10.25493/8ATR-V87"
REFERENCE = "20211222_AM-RF010-00"
KG_ID = "07cc3f2e-a924-4054-afa2-c3ca85c6f195"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
CODE = "https://raw.githubusercontent.com/rfayat/DISSeCT/0503c3f"
SR = 300.0

AX = "xyz"
GYR = [f"g{a}" for a in AX]
ACC_G = [f"a{a}_G" for a in AX]
ACC_R = [f"a{a}_R" for a in AX]


# ---------------------------------------------------------------- reading
def read_url(url):
    "A file over HTTP, streamed into memory; the data proxy fails now and then, so it is retried."
    for wait in (2, 5, 10, 20, 40, None):
        try:
            return fsspec.filesystem("http").cat_file(url)
        except Exception:
            if wait is None:
                raise
            time.sleep(wait)


def read_bytes(path):
    "One file of the dataset."
    return read_url(f"{BASE}/{path}")


def read_csv(path, **kw):
    return pd.read_csv(io.BytesIO(read_bytes(path)), engine="pyarrow", **kw)


def read_code_table(name):
    """A table of the paper's code release (data_example), read into memory.

    The two pickles were scanned before use (they name only pandas and numpy types); the hash makes
    sure that it is the scanned file that is opened.
    """
    known = {"features": "747448982c13138cab50365a3d25abfad36af94bf0d9e34c8b76225f4d7cc536",
             "summary_table": "c7276ae74a6952af957f9adc5025497d9f0944f393e45a13fb35a9852176e845"}
    b = read_url(f"{CODE}/data_example/{name}.pickle")
    if hashlib.sha256(b).hexdigest() != known[name]:
        raise ValueError(f"{name}.pickle is not the file that was checked")
    return pd.read_pickle(io.BytesIO(b))


def list_files():
    "Every file of the pinned version: name and size."
    out, marker = [], ""
    while True:
        with urllib.request.urlopen(f"{BASE}?limit=500{marker}") as r:
            page = json.load(r)["objects"]
        out += [(o["name"], o["bytes"]) for o in page]
        if len(page) < 500:
            return pd.DataFrame(out, columns=["name", "bytes"])
        marker = "&marker=" + urllib.parse.quote(page[-1]["name"])


def load_segments():
    "The deposited DISSeCT output with the segment limits of its window ids."
    d = read_csv("exports/DISSeCT_output.csv")
    p = d.window_id.str.rsplit("-", n=2, expand=True)
    d["block"], d["start"], d["end"] = p[0], p[1].astype(int), p[2].astype(int)
    d["rat"] = d.block.str.extract(r"(RF\d+)")[0]
    d["dur"] = (d.end - d.start) / SR
    return d


def load_imu(block):
    """IMU of one block: counter, a (g), w (deg/s), q (xyzw, sensor to Earth), aG and anG (g).

    aG is the Earth vertical in the head frame from the deposited quaternions, as in the paper's
    notebook 00_preprocessing; anG = a - aG.
    """
    d = read_csv(f"data/IMU/{block}.csv")
    a, w = d[["ax", "ay", "az"]].values, d[GYR].values
    q = d[["qx", "qy", "qz", "qw"]].values
    g = gravity(q)
    return dict(counter=d.counter.values, a=a, w=w, q=q, aG=g, anG=a - g)


# ---------------------------------------------------------------- attitude
@nb.njit(cache=True)
def gravity(q):
    "Inverse rotation of (0, 0, 1) by the quaternions q (xyzw)."
    out = np.empty((len(q), 3))
    for i in range(len(q)):
        x, y, z, w = q[i]
        out[i, 0] = 2 * (x * z - w * y)
        out[i, 1] = 2 * (y * z + w * x)
        out[i, 2] = 1 - 2 * (x * x + y * y)
    return out


@nb.njit(cache=True)
def rotate(q, v):
    "Rotate the vectors v by the quaternions q (xyzw)."
    out = np.empty((len(q), 3))
    for i in range(len(q)):
        x, y, z, w = q[i]
        a, b, c = v[i]
        out[i, 0] = (1 - 2 * (y * y + z * z)) * a + 2 * (x * y - w * z) * b + 2 * (x * z + w * y) * c
        out[i, 1] = 2 * (x * y + w * z) * a + (1 - 2 * (x * x + z * z)) * b + 2 * (y * z - w * x) * c
        out[i, 2] = 2 * (x * z - w * y) * a + 2 * (y * z + w * x) * b + (1 - 2 * (x * x + y * y)) * c
    return out


@nb.njit(cache=True)
def ekf(gyr_deg, acc, sr=300.0, var_acc=2e-3, var_gyr=0.75):
    """Extended Kalman filter of ahrs (frame ENU, no magnetometer), returned as xyzw.

    Parameters from the Methods, "Estimation of head tilt"; equations of ahrs 0.3.1, filters/ekf.py.
    """
    n, dt = len(acc), 1 / sr
    gyr = np.radians(gyr_deg)
    Q = np.zeros((n, 4))
    a = acc[0] / np.sqrt((acc[0] ** 2).sum())
    ex, ey = np.arctan2(a[1], a[2]), np.arctan2(-a[0], np.sqrt(a[1] ** 2 + a[2] ** 2))
    cx, sx, cy, sy = np.cos(ex / 2), np.sin(ex / 2), np.cos(ey / 2), np.sin(ey / 2)
    q = np.array([cx * cy, sx * cy, cx * sy, -sx * sy])
    q /= np.sqrt((q ** 2).sum())
    Q[0] = q
    P, I = np.eye(4), np.eye(4)
    R = var_acc * np.eye(3)
    for t in range(1, n):
        x = 0.5 * dt * gyr[t]
        F = np.array([[1, -x[0], -x[1], -x[2]], [x[0], 1, x[2], -x[1]],
                      [x[1], -x[2], 1, x[0]], [x[2], x[1], -x[0], 1]])
        W = 0.5 * dt * np.array([[-q[1], -q[2], -q[3]], [q[0], -q[3], q[2]],
                                 [q[3], q[0], -q[1]], [-q[2], q[1], q[0]]])
        a = acc[t] / np.sqrt((acc[t] ** 2).sum())
        p = F @ q
        P = F @ P @ F.T + 0.5 * dt * var_gyr * (W @ W.T)
        w_, x_, y_, z_ = p
        h = np.array([2 * (x_ * z_ - w_ * y_), 2 * (y_ * z_ + w_ * x_), 1 - 2 * (x_ ** 2 + y_ ** 2)])
        H = 2 * np.array([[-y_, z_, -w_, x_], [x_, w_, z_, y_], [0, -2 * x_, -2 * y_, 0]])
        K = P @ H.T @ np.linalg.inv(H @ P @ H.T + R)
        q = p + K @ (a - h)
        q = q / np.sqrt((q ** 2).sum())
        P = (I - K @ H) @ P
        Q[t] = q
    return np.column_stack((Q[:, 1], Q[:, 2], Q[:, 3], Q[:, 0]))


# ---------------------------------------------------------------- segmentation
def bandwidth(X, rng, n=10000, formula="code"):
    """Bandwidth of the Gaussian kernel from a random subset of samples.

    "code": inverse of the median squared distance (changepoint_detection.approximate_gamma);
    "text": inverse of the median inner product, as printed in S1 Text 1.1.
    """
    S = X[rng.choice(len(X), n, replace=False)] if len(X) > n else X
    if formula == "code":
        return 1 / np.median(pdist(S, "sqeuclidean"))
    G = S @ S.T
    return 1 / np.median(G)


def cpd(Xz, gamma, pen=14, chunk=18000, min_size=10, kernel="rbf"):
    """Segment ends from PELT with a Gaussian kernel on chunks of 1 min (S1 Text 1.1 and 1.2).

    The end of a chunk is not a change point (changepoint_detection.kernelcpd_parallel).
    """
    out = []
    n = len(Xz)
    for s in range(0, n, chunk or n):
        x = Xz[s:s + (chunk or n)]
        if len(x) < 2 * min_size:
            continue
        kw = dict(params={"gamma": gamma}) if kernel == "rbf" else {}
        b = rpt.KernelCPD(kernel=kernel, min_size=min_size, jump=1, **kw).fit_predict(x, pen=pen)
        out += [s + e for e in b[:-1]]
    return np.array(out + [n])


# ---------------------------------------------------------------- features
STATS = ["mean", "std", "min", "max", "p25", "median", "p75"]


@nb.njit(cache=True)
def _stats(x, out, k):
    "Mean, SD, minimum, maximum and quartiles (linear interpolation, as numpy) of x."
    n = len(x)
    m = x.mean()
    s = 0.0
    for v in x:
        s += (v - m) ** 2
    y = np.sort(x)
    out[k], out[k + 1], out[k + 2], out[k + 3] = m, np.sqrt(s / n), y[0], y[-1]
    for j, p in enumerate((0.25, 0.5, 0.75)):
        h = (n - 1) * p
        lo = int(h)
        hi = min(lo + 1, n - 1)
        out[k + 4 + j] = y[lo] + (h - lo) * (y[hi] - y[lo])


@nb.njit(cache=True)
def _angle(u, v):
    d = (u * v).sum() / np.sqrt((u ** 2).sum() * (v ** 2).sum())
    return np.degrees(np.arccos(min(1.0, max(-1.0, d))))


@nb.njit(cache=True)
def _vmf(X):
    "Mean direction and dispersion of a von Mises-Fisher distribution (Sra 2011)."
    m = np.array([X[:, 0].mean(), X[:, 1].mean(), X[:, 2].mean()])
    R = np.sqrt((m ** 2).sum())
    return m / R, np.sqrt(max(1 - R * R, 0.0) / (R * (3 - R * R)))


@nb.njit(cache=True)
def _features(S, head, wE, start, end, sr):
    """S holds w, aG, anG (9 columns). Order as in the paper's imu_feature_extraction.py."""
    out = np.empty((len(start), 199))
    for i in range(len(start)):
        x = S[start[i]:end[i]]
        n = len(x)
        o = out[i]
        o[0], o[1] = n / sr, np.log10(n / sr)
        k = 2
        for c in range(9):
            _stats(x[:, c].copy(), o, k)
            k += 7
        g = np.empty(n)
        for c in range(9):
            v = x[:, c]
            g[0], g[n - 1] = v[1] - v[0], v[n - 1] - v[n - 2]
            for t in range(1, n - 1):
                g[t] = (v[t + 1] - v[t - 1]) / 2
            _stats(g, o, k)
            k += 7
        wn = np.sqrt(x[:, 0] ** 2 + x[:, 1] ** 2 + x[:, 2] ** 2)
        an = np.sqrt(x[:, 6] ** 2 + x[:, 7] ** 2 + x[:, 8] ** 2)
        _stats(wn, o, k)
        _stats(an, o, k + 7)
        k += 14
        for c in (0, 1, 2, 6, 7, 8, 3, 4, 5):
            v, z = x[:, c], 0
            for t in range(n - 1):
                if (v[t] <= 0 and v[t + 1] > 0) or (v[t] > 0 and v[t + 1] < 0):
                    z += 1
            o[k] = z
            k += 1
        order = (6, 7, 8, 0, 1, 2)
        for a in range(6):
            for b in range(a):
                u, v = x[:, order[a]], x[:, order[b]]
                du, dv = u - u.mean(), v - v.mean()
                o[k] = (du * dv).sum() / np.sqrt((du ** 2).sum() * (dv ** 2).sum())
                k += 1
        o[k], o[k + 1] = wn.sum(), an.sum()
        k += 2
        G = x[:, 3:6]
        mu, dis = _vmf(G)
        o[k] = dis
        o[k + 1:k + 4] = mu
        o[k + 4:k + 7] = G[-1] - G[0]
        o[k + 7] = _angle(G[0], G[-1])
        o[k + 8] = o[k + 7] / (n / sr)
        o[k + 9:k + 12] = G[0]
        o[k + 12:k + 15] = G[-1]
        k += 15
        h = head[start[i]:end[i]]
        t0 = np.arctan2(h[0, 1], h[0, 0])
        r = np.empty((n, 3))
        r[:, 0] = np.cos(t0) * h[:, 0] + np.sin(t0) * h[:, 1]
        r[:, 1] = -np.sin(t0) * h[:, 0] + np.cos(t0) * h[:, 1]
        r[:, 2] = h[:, 2]
        mu, dis = _vmf(r)
        o[k] = dis
        o[k + 1:k + 4] = mu
        o[k + 4] = _angle(h[0], h[-1])
        o[k + 5] = o[k + 4] / (n / sr)
        k += 6
        z = np.cumsum(wE[start[i]:end[i]]) / sr
        o[k], o[k + 1] = z[-1], z[-1] / (n / sr)
        _stats(z, o, k + 2)
        o[k + 9] = 0.0
    return out


def feature_names():
    nine = GYR + ACC_G + ACC_R
    f = ["duration", "duration_log10"]
    # each statistic of each column, column by column
    f += [f"{c}_{s}" for c in nine for s in STATS]
    f += [f"{c}_gradient_{s}" for c in nine for s in STATS]
    f += [f"{c}_{s}" for c in ("gyr_norm", "acc_R_norm") for s in STATS]
    f += [f"{c}_zerocrossing" for c in GYR + ACC_R + ACC_G]
    six = ACC_R + GYR
    f += [f"corr_{six[a]}_{six[b]}" for a in range(6) for b in range(a)]
    f += ["gyr_energy", "acc_R_energy"]
    f += ["attitude_dispersion"] + [f"attitude_mu{a}" for a in AX]
    f += [f"tilt_change_{a}" for a in AX] + ["tilt_change_angle", "tilt_change_speed"]
    f += [f"tilt_start_{a}" for a in AX] + [f"tilt_end_{a}" for a in AX]
    f += ["azimuth_dispersion"] + [f"azimuth_mu{a}" for a in AX] + ["azimuth3d_angle", "azimuth3d_speed"]
    f += ["azimuth2d_cumulative_change", "azimuth2d_cumulative_speed"]
    f += [f"azimuth2d_change_{s}" for s in STATS]
    return f


def features(m, start, end, sr=SR):
    "The 198 features of S1 Text 2.3 to 2.6 for the segments [start, end) of a loaded block."
    S = np.column_stack([m["w"], m["aG"], m["anG"]])
    x = np.zeros((len(S), 3))
    x[:, 0] = 1
    head = rotate(m["q"], x)
    wE = rotate(m["q"], m["w"])[:, 2].copy()
    F = _features(S, head, wE, np.asarray(start), np.asarray(end), sr)
    return pd.DataFrame(F[:, :198], columns=feature_names())


# ---------------------------------------------------------------- wavelets
N_FREQ = int(np.log2(20) * 20) + 1
FREQ = 20 * 2.0 ** (-np.arange(N_FREQ) / 20)      # 20 to 1 Hz, 20 per octave (S1 Text 2.7)


def cwt_amplitude(x, sr=SR):
    """Amplitude of the Morlet transform as WaveletComp's WaveletTransform computes it.

    omega0 = 6, x standardised over the block, Ampl = |Wave| / sqrt(scale).
    """
    n = len(x)
    N = 2 ** (int(np.log2(n) + 0.5) + 1)
    X = scipy.fft.fft((x - x.mean()) / x.std(ddof=1), N).astype(np.complex64)
    om = 2 * np.pi * sr * np.arange(N // 2 + 1) / N
    out = np.empty((N_FREQ, n), np.float32)
    for j, f in enumerate(FREQ):
        s = 6 / (2 * np.pi * f)
        hi = min(N // 2, int((6 + 7) / s / (2 * np.pi * sr) * N) + 2)
        Y = np.zeros(N, np.complex64)
        Y[1:hi] = X[1:hi] * (np.pi ** 0.25 * np.sqrt(2 * s * sr) * np.exp(-(s * om[1:hi] - 6) ** 2 / 2)).astype(np.float32)
        out[j] = np.abs(scipy.fft.ifft(Y, overwrite_x=True)[:n]) / np.sqrt(s)
    return out


@nb.njit(cache=True)
def seg_median(A, start, end):
    "Median over the samples of each segment, for every row of A."
    out = np.empty((len(start), len(A)), np.float32)
    for j in range(len(A)):
        for i in range(len(start)):
            out[i, j] = np.median(A[j, start[i]:end[i]])
    return out


BANDS = np.linspace(2.5, 20, 8)
SIGNALS = ACC_R + GYR
WAVELET_FEATURES = [f"{c}-{lo:.1f}-{hi:.1f}" for c in SIGNALS for lo, hi in zip(BANDS[:-1], BANDS[1:])]
# frequency ranges of the sniffing score (Methods, "Sniffing score")
SNIFF = [("ax_R", 8.5, 11), ("gy", 8.5, 11), ("gx", 1, 20), ("ax_R", 1, 6), ("ax_R", 14, 20),
         ("ay_R", 1, 20), ("az_R", 1, 20)]


@nb.njit(cache=True)
def seg_max(A, start, end):
    "Maximum over the rows of A and the samples of each segment."
    out = np.empty(len(start), np.float32)
    for i in range(len(start)):
        out[i] = A[:, start[i]:end[i]].max()
    return out


def wavelet_measures(m, segs, spectra=()):
    """Per-segment wavelet measures for several segmentations {name: (start, end)} of a block.

    "band": log10 of the per-segment median of the power (|Wave|^2 / scale, standardised signal)
    averaged in 7 bands (low, high], which recomputes the deposited features. "amp" (only for the
    names in `spectra`): median amplitude per frequency, segments x 6 signals x frequencies.
    "peak": largest amplitude over time and frequency in each range of SNIFF.
    """
    out = {k: dict(band=np.empty((len(v[0]), 42), np.float32)) for k, v in segs.items()}
    for k in spectra:
        n = len(segs[k][0])
        out[k].update(amp=np.empty((n, 6, N_FREQ), np.float32), peak=np.empty((n, len(SNIFF)), np.float32))
    sd = np.empty(6)
    for c, name in enumerate(SIGNALS):
        x = (m["anG"] if c < 3 else m["w"])[:, c % 3]
        sd[c] = x.std(ddof=1)
        A = cwt_amplitude(x)
        for k in spectra:
            out[k]["amp"][:, c] = seg_median(A, *segs[k])
            for j, (s, lo, hi) in enumerate(SNIFF):
                if s == name:
                    f = (FREQ >= lo - 1e-9) & (FREQ <= hi + 1e-9)
                    out[k]["peak"][:, j] = seg_max(np.ascontiguousarray(A[f]), *segs[k])
        A **= 2
        P = np.stack([A[(FREQ > lo + 1e-9) & (FREQ <= hi + 1e-9)].mean(0) for lo, hi in zip(BANDS[:-1], BANDS[1:])])
        for k, v in segs.items():
            out[k]["band"][:, 7 * c:7 * c + 7] = np.log10(seg_median(P, *v))
    return out, sd


def immobile_fraction(m, start, end):
    "Share of samples with a gyroscope norm, smoothed by a Gaussian of 100 ms, below 20 deg/s."
    still = gaussian_filter1d(np.linalg.norm(m["w"], axis=1), 0.1 * SR) < 20
    c = np.r_[0, np.cumsum(still)]
    return (c[end] - c[start]) / (end - start)


def process_block(block, segs, spectra=(), m=None, pose=None):
    """Segment tables of one block for each segmentation of segs.

    "features" (240), "amp" and "peak" (names in `spectra`; see wavelet_measures) and "extra": the
    share of immobile samples, the angle of the whole rotation from the first to the last sample,
    the SDs of the block's signals and, with `pose`, the mean tail base speed of the video frames.
    """
    m = m or load_imu(block)
    segs = {k: (np.asarray(s), np.asarray(e)) for k, (s, e) in segs.items()}
    w, sd = wavelet_measures(m, segs, spectra)
    for k, (s, e) in segs.items():
        f = features(m, s, e)
        w[k]["features"] = pd.concat([f, pd.DataFrame(w[k].pop("band"), columns=WAVELET_FEATURES, dtype=float)], axis=1)
        x = pd.DataFrame({"block": block, "start": s, "end": e, "immobile": immobile_fraction(m, s, e)})
        dot = np.abs((m["q"][s] * m["q"][e - 1]).sum(1)).clip(0, 1)
        x["rotation"] = np.degrees(2 * np.arccos(dot))
        for c, name in enumerate(SIGNALS):
            x["sd_" + name] = sd[c]
        if pose is not None:
            i = np.searchsorted(e, pose["sample"].values, side="right")
            g = pose.groupby(i)
            for c in [c for c in pose if c.startswith(("speed", "height"))]:
                x[c] = g[c].mean().reindex(np.arange(len(s))).values
        w[k]["extra"] = x
    return w


# ---------------------------------------------------------------- pose
POSE = ["counter", "chunk", "fnum", "syllable_run_6", "tailBase_x", "tailBase_y", "snout_z", "forePawR_z",
        "forePawL_z"]


def load_pose(block, columns=POSE):
    "Video frames of one block with the Keypoint-MoSeq syllable of the best run (run 6)."
    import pyarrow.csv as pc
    t = pc.read_csv(io.BytesIO(read_bytes(f"data/3D_pose/by_blocks_with_kpMS_labels/{block}-kpms_label.csv")),
                    convert_options=pc.ConvertOptions(include_columns=columns))
    return t.to_pandas()


def tail_speed(p, smooth=None):
    """Horizontal tail base speed per frame in cm/s; positions are in metres.

    Frame to frame displacement times 30 Hz, within a chunk (the claim's reading a). `smooth`: SD
    in s of a Gaussian applied to the speed (reading b, the smoothing the Methods give for
    angular speed).
    """
    v = np.r_[np.nan, np.hypot(np.diff(p.tailBase_x), np.diff(p.tailBase_y)) * 30.0 * 100]
    v[np.r_[True, np.diff(p.chunk.values) != 0]] = np.nan
    if smooth:
        for c in np.unique(p.chunk):
            k = (p.chunk.values == c) & np.isfinite(v)
            if k.sum() > 1:
                v[k] = gaussian_filter1d(v[k], smooth * 30.0)
    return v


def prepare_pose(block, counter):
    "Frames of a block with their IMU sample (by the counter), tail speed (cm/s) and heights (cm)."
    p = load_pose(block)
    p["sample"] = np.searchsorted(counter, p.counter.values).clip(0, len(counter) - 1)
    p["on_sample"] = counter[p["sample"].values] == p.counter.values
    p["speed"], p["speed_smooth"] = tail_speed(p), tail_speed(p, 0.1)
    p["height_snout"] = p.snout_z * 100
    p["height_paws"] = p[["forePawR_z", "forePawL_z"]].mean(axis=1) * 100
    p["block"] = block
    return p.drop(columns=["snout_z", "forePawR_z", "forePawL_z"])


# ---------------------------------------------------------------- the whole dataset
def reference(seed, block=REFERENCE):
    "Mean and SD of aG and angular velocity, and kernel bandwidth, of the reference recording."
    m = load_imu(block)
    Z = np.column_stack([m["aG"], m["w"]])
    mu, sd = Z.mean(0), Z.std(0)
    return mu, sd, bandwidth((Z - mu) / sd, np.random.default_rng(seed))


def _one_block(a):
    block, dep, ref, windows, spectra, with_pose = a
    m = load_imu(block)
    n = len(m["a"])
    pose = prepare_pose(block, m["counter"]) if with_pose else None
    segs = {"dep": dep}
    if ref is not None:
        e = cpd((np.column_stack([m["aG"], m["w"]]) - ref[0]) / ref[1], ref[2])
        segs["own"] = (np.r_[0, e[:-1]], e)
    if windows:
        s = np.arange(0, n - windows + 1, windows)
        segs["win"] = (s, s + windows)
    return process_block(block, segs, [k for k in spectra if k in segs], m, pose), n, pose


def tables(seed=None, windows=None, spectra=(), pose=False, workers=4):
    """Segment tables of all blocks: "dep" (the deposited segments), "own" (change points detected
    here, when a seed is given) and "win" (fixed windows of `windows` samples)."""
    d = load_segments()
    blocks = list(dict.fromkeys(d.block))
    ref = None if seed is None else reference(seed)
    jobs = [(b, (g.start.values, g.end.values), ref, windows, spectra, pose) for b, g in d.groupby("block", sort=False)]
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        R = list(ex.map(_one_block, jobs))
    out = {"d": d, "n": pd.Series({b: r[1] for b, r in zip(blocks, R)})}
    if pose:
        out["pose"] = pd.concat([r[2] for r in R], ignore_index=True)
    for k in R[0][0]:
        out[k] = {x: pd.concat([r[0][k][x] for r in R], ignore_index=True) for x in ("features", "extra")}
        if k in spectra:
            out[k].update({x: np.concatenate([r[0][k][x] for r in R]) for x in ("amp", "peak")})
    return out
