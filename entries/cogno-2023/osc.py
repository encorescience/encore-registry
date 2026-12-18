"""Loading and measures for Gonzalo Cogno et al. (2024), "Minute-scale oscillatory sequences in
medial entorhinal cortex", on EBRAINS dataset 10.25493/SKKX-4W3 (v1).

Every file is streamed from the EBRAINS data proxy into memory (byte ranges of the object the
proxy redirects to); nothing is written to disk.

Where each parameter comes from is said beside it:
  [claim:<id>]  the claims file, claims/cogno-2023.yaml, which cites the paper;
  [M: <section>] a passage of the paper's Methods (author, step 1.6);
  [code]        the paper's code as the claims file's header describes it;
  [assumption]  a choice the paper leaves open, stated in the record;
  [standard]    a standard choice for a detail that cannot change a result.
"""
import ast
import io
import json
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import requests
import scipy.io
import scipy.signal
from scipy.ndimage import gaussian_filter1d, uniform_filter1d

KG_ID = "a25f722e-f9b1-4f32-80bc-37206c2d1536"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
FS_RAW = 30.95  # Hz, imaging rate [M: Two-photon imaging; data descriptor]
DS = 4  # downsampling factor to 129 ms bins [M: Binary deconvolved calcium activity]
FS = FS_RAW / DS  # 7.7375 Hz
BIN = 1 / FS  # ~0.129 s

REGION = {  # [data descriptor, Subjects; paper, Methods]
    "59911": "MEC", "59914": "MEC", "60355": "MEC", "60584": "MEC", "60585": "MEC",
    "59912": "PaS", "60353": "PaS", "60354": "PaS", "60356": "PaS",
    "60961": "VIS", "92227": "VIS", "92229": "VIS",
}
SYNC_MICE = {"60355", "60584", "60585", "60353", "60354", "60356", "60961", "92227", "92229"}

_S = requests.Session()
_S.mount("https://", requests.adapters.HTTPAdapter(pool_connections=32, pool_maxsize=32))


def _get(url, headers=None, tries=5):
    for k in range(tries):
        try:
            r = _S.get(url, headers=headers, timeout=120)
            if r.status_code in (200, 206):
                return r.content
        except requests.RequestException:
            pass
        time.sleep(2 * (k + 1))
    raise IOError(f"failed {url} {headers}")


def list_files():
    """The dataset's file list (path -> bytes) from the data proxy."""
    d = json.loads(_get(f"{BASE}?limit=1000"))
    return {o["name"]: o["bytes"] for o in d["objects"]}


def resolve(path):
    """The object-store URL the data proxy redirects to (it answers no HEAD requests)."""
    for k in range(5):
        try:
            r = _S.get(f"{BASE}/{path}", allow_redirects=False, stream=True, timeout=60)
            loc = r.headers.get("location")
            r.close()
            if loc:
                return loc
        except requests.RequestException:
            pass
        time.sleep(2 * (k + 1))
    raise IOError(path)


def read_bytes(path):
    return _get(f"{BASE}/{path}")


def read_range(url, a, b):
    return _get(url, headers={"Range": f"bytes={a}-{b - 1}"})


def npy_header(url):
    h = read_range(url, 0, 4096)
    hl = int.from_bytes(h[8:10], "little")
    d = ast.literal_eval(h[10:10 + hl].decode("latin1"))
    return d, 10 + hl


def read_npy_rows(path, rows, workers=16, chunk=24):
    """Rows of a C-ordered 2-D .npy file, read as byte ranges (runs of adjacent rows together)."""
    url = resolve(path)
    d, off = npy_header(url)
    n, T = d["shape"]
    dt = np.dtype(d["descr"])
    rb = T * dt.itemsize
    rows = np.asarray(rows)
    runs, s = [], 0
    for k in range(1, len(rows) + 1):
        if k == len(rows) or rows[k] != rows[k - 1] + 1 or k - s >= chunk:
            runs.append((rows[s], rows[k - 1] + 1))
            s = k
    def one(r):
        b = read_range(url, off + r[0] * rb, off + r[1] * rb)
        return np.frombuffer(b, dt).reshape(r[1] - r[0], T)
    with ThreadPoolExecutor(workers) as ex:
        parts = list(ex.map(one, runs))
    return np.concatenate(parts, 0), (n, T)


def read_npy(path):
    return np.load(io.BytesIO(read_bytes(path)), allow_pickle=True)


def sessions(files=None):
    """Imaging sessions: one per subject and date, with the Suite2p folder."""
    files = files or list_files()
    out = {}
    for p in files:
        q = p.split("/")
        if len(q) > 4 and q[1] == "calcium" and p.endswith("Fall.mat"):
            out[(q[2], q[3])] = "/".join(q[:-1])
    rows = []
    for (m, d), folder in sorted(out.items()):
        rows.append(dict(mouse=m, date=d, region=REGION[m], folder=folder,
                         has_npy=f"{folder}/spks.npy" in files,
                         tracking=f"data/calcium/{m}/{d}/{d}_tracking.csv"))
    return rows


# ---------------------------------------------------------------- SNR and binarization
def snr(spks, fcorr, fs=FS_RAW):
    """SNR per cell [M: Analysis of imaging time series, paragraph 2].

    Filtered activity: deconvolved activity above its mean + 1 SD (raw 30.95 Hz samples). Noise: the
    remaining points that lie at least 1 s before and at least 10 s after any filtered activity.
    Returns two readings of "the mean amplitude of Fcorr during episodes of filtered calcium
    activity" [assumption]: (a) the mean of Fcorr itself, (b) its mean above the noise mean; both
    over the SD of Fcorr in noise. A cell with no filtered activity gets 0 (Methods). A cell with
    no noise point left (active at least every 11 s) gets NaN: the Methods do not say what it gets.
    """
    n = spks.shape[0]
    a_out = np.zeros(n)
    b_out = np.zeros(n)
    pre = int(round(1 * fs))
    post = int(round(10 * fs))
    for i in range(n):
        s = spks[i]
        act = s > s.mean() + s.std()
        if not act.any():
            continue
        # excluded: t with an active point in [t - post, t + pre]
        c = np.concatenate([[0], np.cumsum(act)])
        T = len(s)
        lo = np.clip(np.arange(T) - post, 0, T)
        hi = np.clip(np.arange(T) + pre + 1, 0, T)
        noise = (c[hi] - c[lo]) == 0
        if noise.sum() < 2:
            a_out[i] = b_out[i] = np.nan
            continue
        f = fcorr[i]
        sd = f[noise].std()
        a_out[i] = f[act].mean() / sd
        b_out[i] = (f[act].mean() - f[noise].mean()) / sd
    return a_out, b_out


def select_cells(d, reading="b"):
    """Cells kept for analysis. Reading "b" [assumption, main]: SNR (b) > 4, cells with no noise
    point kept (their activity leaves no quiet 11 s; with this reading the example session holds
    484 cells, as the paper says). Reading "iscell": every ROI Suite2p marks as a cell."""
    if reading == "iscell":
        return np.ones(len(d["snr_b"]), bool)
    s = d["snr_b"] if reading == "b" else d["snr_a"]
    return np.isnan(s) | (s > 4)


def downsample(x, k=DS):
    """Mean over windows of k samples (129 ms for k = 4) [M: Binary deconvolved calcium activity]."""
    T = x.shape[-1] // k * k
    return x[..., :T].reshape(*x.shape[:-1], T // k, k).mean(-1)


def binarize(ds, reading="methods", k=1.5):
    """Events where the downsampled activity exceeds mean + 1.5 SD.

    reading "methods": mean and SD over all samples [M: Binary deconvolved calcium activity];
    reading "code": over the non-zero samples only [code, get_spike_matrix_allmice_f.m].
    """
    if reading == "methods":
        th = ds.mean(1) + k * ds.std(1)
    else:
        th = np.array([r[r > 0].mean() + k * r[r > 0].std() if (r > 0).any() else np.inf for r in ds])
    return (ds > th[:, None]).astype(np.int8)


def load_session(s, need_f=True):
    """Stream one imaging session; keep the ROIs Suite2p marks as cells (iscell).

    Returns the downsampled deconvolved activity of those cells, their SNR under both readings,
    their ROI centres (pixels, from stat.npy 'med') and the raw frame count.
    """
    folder = s["folder"]
    if s["has_npy"]:
        iscell = read_npy(f"{folder}/iscell.npy")
        rows = np.flatnonzero(iscell[:, 0] > 0)
        spks, (n, T) = read_npy_rows(f"{folder}/spks.npy", rows)
        stat = read_npy(f"{folder}/stat.npy")
        med = np.array([stat[i]["med"] for i in rows], float)
        if need_f:
            F, _ = read_npy_rows(f"{folder}/F.npy", rows)
            Fn, _ = read_npy_rows(f"{folder}/Fneu.npy", rows)
            fcorr = F.astype(np.float32) - 0.7 * Fn  # neuropil factor 0.7 [M: Analysis of imaging time series]
            del F, Fn
    else:
        m = scipy.io.loadmat(io.BytesIO(read_bytes(f"{folder}/Fall.mat")),
                             variable_names=["F", "Fneu", "spks", "iscell", "stat"],
                             squeeze_me=True, struct_as_record=False)
        iscell = np.atleast_2d(m["iscell"])
        rows = np.flatnonzero(iscell[:, 0] > 0)
        n, T = m["spks"].shape
        spks = m["spks"][rows].astype(np.float32)
        med = np.array([np.ravel(m["stat"][i].med) for i in rows], float)
        if need_f:
            fcorr = m["F"][rows].astype(np.float32) - 0.7 * m["Fneu"][rows]
        del m
    out = dict(s)
    out.update(n_roi=n, n_frames=T, rows=rows, med=med, ds=downsample(spks).astype(np.float32))
    if need_f:
        out["snr_a"], out["snr_b"] = snr(spks, fcorr)
    del spks
    return out


# ---------------------------------------------------------------- PCA, phase, oscillation score
def pca2(X):
    """First two PCs of the matrix with cells as variables and time bins as observations
    [M: PCA method]. Returns loadings (N x 2) and scores (T x 2)."""
    Xc = X - X.mean(1, keepdims=True)
    C = Xc @ Xc.T / (Xc.shape[1] - 1)
    w, v = np.linalg.eigh(C)
    L = v[:, ::-1][:, :2]
    # sign convention as Matlab pca: largest-magnitude loading of each PC positive [standard]
    sgn = np.sign(L[np.abs(L).argmax(0), [0, 1]])
    L = L * sgn
    return L, (Xc.T @ L)


def cell_angles(L):
    return np.arctan2(L[:, 1], L[:, 0])


def phase_of(scores):
    """Phase of the oscillation: angle of (PC1(t), PC2(t)) to the PC1 axis [M: Phase of the oscillation]."""
    return np.arctan2(scores[:, 1], scores[:, 0])


def pwelch(x, nwin, fs=None, detrend="constant"):
    """Welch PSD with Hamming windows, 50% overlap (one-sided, nfft = nwin). Each window has its
    mean removed (detrend "constant") [assumption: Matlab pwelch does not remove it, but without
    removal the zero-frequency power of the non-negative lag distributions hides every peak; the
    notebook shows both]. If x is shorter than the window, the window is the whole signal [standard]."""
    fs = FS if fs is None else fs
    nwin = min(nwin, len(x))
    f, p = scipy.signal.welch(x, fs=fs, window="hamming", nperseg=nwin, noverlap=nwin // 2,
                              nfft=nwin, detrend=detrend, scaling="density")
    return f, p


def prominent_peak_methods(f, p, k_tail, k_min):
    """[claim:edf5d-oscillation-score reading (a), the Methods]: the PSD maximum above 0 Hz; prominent
    when larger than k_tail x the mean PSD above it and k_min x the minimum PSD below it."""
    if len(p) < 3:
        return None
    if p[0] >= p.max() and np.all(np.diff(p) < 0):
        return None
    j = 1 + np.argmax(p[1:])
    tail = p[j + 1:]
    below = p[:j]
    if len(tail) == 0 or len(below) == 0:
        return None
    if p[j] > k_tail * tail.mean() and p[j] > k_min * below.min():
        return j
    return None


def prominent_peak_code(f, p, k_tail, k_min, lo=1, hi=140, ntail=100):
    """[claim:edf5d-oscillation-score reading (b), the code]: the largest PSD value in bins 2 to 140
    (Matlab, 1-based); the tail is the mean of about 100 bins after the first local minimum to the
    right of the peak; the minimum is the local minimum before the peak."""
    hi = min(hi, len(p))
    if hi - lo < 2:
        return None
    j = lo + int(np.argmax(p[lo:hi]))
    k = j + 1
    while k < len(p) - 1 and p[k + 1] < p[k]:
        k += 1
    tail = p[k:k + ntail]
    below = p[:j]
    if len(tail) == 0 or len(below) == 0:
        return None
    if p[j] > k_tail * tail.mean() and p[j] > k_min * below.min():
        return j
    return None


def xcorr_peak_lags(X, maxlag, center=True):
    """Lag (in bins) of the peak cross-correlation for every cell pair i < j, lags in
    [-maxlag, maxlag], in the order of np.triu_indices(N, 1). Positive lag: j follows i.

    center=True: each train has its mean removed first (a cross-covariance) [assumption]; removing
    the mean subtracts a term that falls linearly with |lag| (the overlap shrinks), so it can move
    the argmax. center=False: the raw cross-correlation (Matlab xcorr without options); 'coeff'
    divides it by one number per pair and gives the same argmax. Both are run in the checks
    notebook."""
    import scipy.fft
    N, T = X.shape
    Xc = ((X - X.mean(1, keepdims=True)) if center else X).astype(np.float32)
    nfft = scipy.fft.next_fast_len(T + maxlag + 1)
    Fx = scipy.fft.rfft(Xc, nfft, axis=1, workers=4)
    lags = np.concatenate([np.arange(0, maxlag + 1), np.arange(-maxlag, 0)])
    out = []
    for i in range(N - 1):
        cc = scipy.fft.irfft(np.conj(Fx[i])[None, :] * Fx[i + 1:], nfft, axis=1, workers=4)
        cc = np.concatenate([cc[:, :maxlag + 1], cc[:, -maxlag:]], 1)
        out.append(lags[np.argmax(cc, 1)])
    return np.concatenate(out)


def population_peak(B, reading="methods", detrend="constant", nwin=8192, k=9):
    """Population step of the oscillation score [claim:edf5d-oscillation-score]: PCA of the binary
    matrix (cells as variables), phase = angle of (PC1(t), PC2(t)), Welch PSD of sin(phase), and the
    prominent-peak test with 9 x tail and 9 x minimum. Returns (peak index or None, f, p, f_max,
    loadings, phase); f_max is the frequency of the PSD maximum above 0 Hz (the code: in bins 2 to
    140) whether or not it passes."""
    L, S = pca2(B.astype(np.float32))
    ph = phase_of(S)
    if reading == "code" and B.shape[1] > 1.1 * 16384:
        nwin = 16384
    f, p = pwelch(np.sin(ph), nwin, detrend=detrend)
    if reading == "methods":
        j = prominent_peak_methods(f, p, k, k)
        jm = 1 + int(np.argmax(p[1:]))
    else:
        j = prominent_peak_code(f, p, k, k)
        jm = 1 + int(np.argmax(p[1:min(140, len(p))]))
    return j, f, p, f[jm if j is None else j], L, ph


def joint_hist(B, L, maxlag_s=248.0, nlag=240, nd=11, center=True, k=1):
    """Joint distribution of the peak cross-correlation lag (max lag 248 s, 240 lag bins) and the
    angular distance in the PCA sorting (11 bins), normalized by the number of pairs
    [M: Joint distribution of cross-correlation time lag and angular distance; Oscillation score].
    center: see xcorr_peak_lags. k > 1 sums the binary trains over k bins first (k = 4 gives the
    0.52 s bins the Methods use for the correlation sorting and the code for Neuropixels; a variant)."""
    if k > 1:
        T = B.shape[1] // k * k
        B = B[:, :T].reshape(B.shape[0], T // k, k).sum(2)
    fs = FS / k
    maxlag = int(round(maxlag_s * fs))
    tau = xcorr_peak_lags(B.astype(np.float32), maxlag, center) / fs
    th = cell_angles(L)
    iu = np.triu_indices(len(th), 1)
    dd = np.angle(np.exp(1j * (th[iu[1]] - th[iu[0]])))  # angdiff(th_i, th_j) = th_j - th_i, wrapped
    H, _, _ = np.histogram2d(dd, tau, bins=[np.linspace(-np.pi, np.pi, nd + 1),
                                           np.linspace(-maxlag_s, maxlag_s, nlag + 1)])
    return H / len(tau)


def score_from_hist(H, reading="methods", detrend="constant"):
    """Fraction of distance bins whose lag-distribution PSD (Hamming windows of 128 lag bins, 50%
    overlap) has a peak larger than 10 x its tail and 4.5 x the minimum before it."""
    hits = []
    for i in range(H.shape[0]):
        fi, pi = pwelch(H[i], 128, fs=1.0, detrend=detrend)
        if reading == "methods":
            jj = prominent_peak_methods(fi, pi, 10, 4.5)
        else:
            jj = prominent_peak_code(fi, pi, 10, 4.5, lo=1, hi=len(pi), ntail=100)
        hits.append(jj is not None)
    return float(np.mean(hits)), hits


def oscillation_score(B, reading="methods", detrend="constant", k=9):
    """Oscillation score of a binary matrix (cells x 129 ms bins) [claim:edf5d-oscillation-score]:
    0 when the population PSD has no prominent peak, else the fraction of distance bins with a
    periodic lag distribution. Returns (score, f_max)."""
    j, f, p, fmax, L, ph = population_peak(B, reading, detrend, k=k)
    if j is None:
        return 0.0, fmax
    return score_from_hist(joint_hist(B, L), reading, detrend)[0], fmax


def osc_bin_size(fmax):
    """Oscillation bin size = (1 / f_max) / 10 [M: Oscillation bin size]."""
    return 1.0 / fmax / 10.0


# ---------------------------------------------------------------- sequences
def smooth_gauss(B, width_bins, as_sd=False):
    """Gaussian smoothing of each row. width as Matlab smoothdata 'gaussian' window (SD = window/5)
    or as the SD itself [claim:fig2g-sequences readings]."""
    sd = width_bins if as_sd else width_bins / 5.0
    return gaussian_filter1d(B.astype(np.float32), sd, axis=1, mode="nearest")


def orient_phase(phase):
    """PCA's sign is arbitrary, so the phase can run either way [M: PCA method, paragraph 3]. The
    phase is flipped when it mostly decreases, so that sequences ascend from -pi to pi."""
    st = np.angle(np.exp(1j * np.diff(phase)))
    return phase if st.sum() >= 0 else -phase


def identify_sequences(phase, rule="methods", osc_bin_bins=None, nb=10):
    """Individual sequences from the (oriented) phase of the oscillation [claim:fig2g-sequences].

    The phase is discretized into 10 bins. Between consecutive time points the step is read as
    the shortest way round (-5 to +4 bins). A discontinuity is a step of 3 or more bins either way
    (Methods) or of more than 3 (code); a decrement of 2 bins also ends the run, as only decrements
    of up to 1 bin are allowed. Within a run, the bins are unwrapped.
    Methods rule: a sequence is a full ascending traverse, from the first time point in the first
    bin (phase -pi) to the last time point of the run in the last bin (phase pi), 9 bins further
    on; the next sequence starts at the next time point in the first bin.
    Code rule: the run is cut where the phase wraps from the last bin to the first; a piece is a
    sequence when it spans more than 5 bins and lasts at least 2 oscillation bins.
    Returns a list of (start, stop) indices of 129 ms bins (stop exclusive).
    """
    b = np.floor((phase + np.pi) / (2 * np.pi) * nb).astype(int) % nb
    T = len(b)
    st = (np.diff(b) + nb // 2) % nb - nb // 2  # -5..4
    big = np.abs(st) >= 3 if rule == "methods" else np.abs(st) > 3
    brk = big | (st <= -2)
    edges = np.concatenate([[0], np.flatnonzero(brk) + 1, [T]])
    seqs = []
    for a, z in zip(edges[:-1], edges[1:]):
        if z - a < 2:
            continue
        u = b[a] + np.concatenate([[0], np.cumsum(st[a:z - 1])])
        if rule == "methods":
            i = 0
            n = len(u)
            while i < n:
                cand = np.flatnonzero(u[i:] % nb == 0)
                if len(cand) == 0:
                    break
                s0 = i + cand[0]
                # the last time point at the start value before the phase moves on
                reach = np.flatnonzero(u[s0:] >= u[s0] + nb - 1)
                if len(reach) == 0:
                    break
                e0 = s0 + reach[0]
                e1 = e0
                while e1 + 1 < n and u[e1 + 1] == u[e0]:
                    e1 += 1
                seqs.append((a + s0, a + e1 + 1))
                i = e1 + 1
        else:
            turn = np.floor_divide(u, nb)
            cuts = np.concatenate([[0], np.flatnonzero(np.diff(turn) != 0) + 1, [len(u)]])
            for c0, c1 in zip(cuts[:-1], cuts[1:]):
                span = u[c0:c1].max() - u[c0:c1].min()
                if span > 5 and (c1 - c0) >= 2 * osc_bin_bins:
                    seqs.append((a + c0, a + c1))
    return seqs


def plateau_mask(phase, max_dwell_bins, nb=10):
    """Time points of sustained activity, read as phase plateaus [assumption, a variant]: runs in
    which the phase stays in one of the 10 phase bins for longer than max_dwell_bins time points.
    When the phase advances steadily, it stays about one oscillation bin in each phase bin (the
    oscillation bin is a tenth of the period), so a stay of several oscillation bins is activity
    that does not move on."""
    b = np.floor((phase + np.pi) / (2 * np.pi) * nb).astype(int) % nb
    m = np.zeros(len(b), bool)
    edges = np.concatenate([[0], np.flatnonzero(np.diff(b) != 0) + 1, [len(b)]])
    for a, z in zip(edges[:-1], edges[1:]):
        if z - a > max_dwell_bins:
            m[a:z] = True
    return m


def identify_sequences_no_plateaus(phase, max_dwell_bins, rule="methods", osc_bin_bins=None, nb=10):
    """identify_sequences with plateau points (plateau_mask) disregarded: they break the phase
    into separate stretches, and sequences are identified within each stretch only, so that no
    sequence holds a plateau [assumption, a variant of "points of sustained activity were
    disregarded", Methods, Identification of individual sequences]."""
    pm = plateau_mask(phase, max_dwell_bins, nb)
    out = []
    for a, z in _runs(~pm):
        for s0, s1 in identify_sequences(phase[a:z], rule, osc_bin_bins, nb):
            out.append((a + s0, a + s1))
    return out


def _runs(mask):
    m = np.concatenate([[False], mask, [False]]).astype(int)
    d = np.diff(m)
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))


# ---------------------------------------------------------------- single-cell spectra
def autocorr_psd(x, nwin=8192, maxlag=None):
    """PSD (Welch, Hamming 8,192 bins, 50% overlap) of the autocorrelation of x
    [M: Autocorrelations and spectral analysis of single-cell calcium activity]. The autocorrelation
    is Matlab xcorr(x) over all lags (2T - 1 points), or to maxlag bins when given [code reading]."""
    x = np.asarray(x, float)
    T = len(x)
    nfft = int(2 ** np.ceil(np.log2(2 * T)))
    Fx = np.fft.rfft(x, nfft)
    ac = np.fft.irfft(Fx * np.conj(Fx), nfft)
    ac = np.concatenate([ac[-(T - 1):], ac[:T]])
    if maxlag is not None:
        ac = ac[T - 1 - maxlag:T + maxlag]
    return pwelch(ac, nwin)


def autocorr_psd_batch(X, nwin=8192):
    """autocorr_psd for each row of X (same length rows)."""
    X = np.asarray(X, np.float64)
    T = X.shape[1]
    nfft = int(2 ** np.ceil(np.log2(2 * T)))
    Fx = np.fft.rfft(X, nfft, axis=1)
    ac = np.fft.irfft(np.abs(Fx) ** 2, nfft, axis=1)
    ac = np.concatenate([ac[:, -(T - 1):], ac[:, :T]], 1)
    nw = min(nwin, ac.shape[1])
    f, p = scipy.signal.welch(ac, fs=FS, window="hamming", nperseg=nw, noverlap=nw // 2, nfft=nw,
                              detrend="constant", axis=1)
    return f, p


def epoch_shuffle(x, W_bins, rng):
    """Cut x into epochs of W bins and shuffle their order, keeping the order within epochs
    [M: Autocorrelations and spectral analysis, paragraph 3]. A last partial epoch is kept as one."""
    T = len(x)
    n = int(np.ceil(T / W_bins))
    idx = np.arange(T)
    parts = [idx[k * W_bins:(k + 1) * W_bins] for k in range(n)]
    order = rng.permutation(n)
    return x[np.concatenate([parts[k] for k in order])]


# ---------------------------------------------------------------- locking
def mvl(ph):
    """Mean resultant vector length (circ_r) [M: Locking to the phase of the oscillation]."""
    if len(ph) == 0:
        return np.nan
    return np.abs(np.mean(np.exp(1j * ph)))


def locking_test(events, phase, rng, nshuf=1000, pct=99):
    """Locking degree of one cell and its null from temporal shuffles of the cell's activity with the
    phase fixed: a temporal shuffle of a binary train puts its k events at k distinct random bins."""
    k = int(events.sum())
    if k == 0:
        return np.nan, np.nan
    obs = mvl(phase[events > 0])
    T = len(phase)
    z = np.exp(1j * phase)
    null = np.empty(nshuf)
    for s in range(nshuf):
        idx = rng.choice(T, k, replace=False)
        null[s] = np.abs(z[idx].mean())
    return obs, np.percentile(null, pct)


def participation_index(counts_per_seq, order="descending", q=0.9):
    """Participation index: the smallest fraction of sequences whose cumulative share of the cell's
    events reaches q [M: Participation index]. order: "descending" (code) or "ascending" (Methods)."""
    c = np.asarray(counts_per_seq, float)
    tot = c.sum()
    if tot == 0:
        return np.nan
    fr = np.sort(c / tot)
    if order == "descending":
        fr = fr[::-1]
    cs = np.cumsum(fr)
    k = int(np.argmax(cs >= q - 1e-12)) + 1
    return k / len(c)


def primary_frequency(x, reading="a", seq_mask=None):
    """Primary frequency of one cell: the frequency of the maximum of the PSD of its autocorrelation
    [claim:fig1b-example-primary-frequency]. Reading "a": the maximum over all frequencies above
    0 Hz, autocorrelation over the whole session (Methods). Reading "b": the maximum between 0.003
    and 0.1 Hz, autocorrelation to a maximum lag of 560 s, on the concatenated sequences (code).
    Returns (f_peak, f, p)."""
    if reading == "a":
        f, p = autocorr_psd(x)
        j = 1 + int(np.argmax(p[1:]))
    else:
        xs = x[seq_mask] if seq_mask is not None else x
        f, p = autocorr_psd(xs, maxlag=min(int(round(560 * FS)), len(xs) - 1))
        ok = np.flatnonzero((f >= 0.003) & (f <= 0.1))
        j = int(ok[np.argmax(p[ok])])
    return f[j], f, p


def epoch_shuffle_test(x, W_s, rng, nshuf=200, nwin=8192, pct=95):
    """Is the cell's PSD peak significant against epoch shuffles? [M: Autocorrelations and spectral
    analysis, paragraph 3; claim:fig1-oscillatory-cells-calcium]. The activity is cut into epochs
    of W s (a last partial epoch kept), their order shuffled 200 times; the PSD of the
    autocorrelation (Welch, Hamming 8,192 bins, 50% overlap, window means removed) is evaluated at
    the frequency of the experimental peak (reading "a": maximum above 0 Hz), and the cell is
    oscillatory when the experimental PSD there exceeds the 95th percentile of the shuffled PSDs.
    Returns (oscillatory, peak frequency)."""
    import scipy.fft
    x = np.asarray(x, np.float32)
    T = len(x)
    f, p = autocorr_psd(x, nwin)
    j = 1 + int(np.argmax(p[1:]))
    W = max(int(round(W_s * FS)), 1)
    n = int(np.ceil(T / W))
    blocks = [np.arange(k * W, min((k + 1) * W, T)) for k in range(n)]
    idx = np.empty((nshuf, T), np.int64)
    for s in range(nshuf):
        idx[s] = np.concatenate([blocks[k] for k in rng.permutation(n)])
    X = np.vstack([x[None, :], x[idx]])
    nfft = scipy.fft.next_fast_len(2 * T)
    Fx = scipy.fft.rfft(X, nfft, axis=1, workers=4)
    ac = scipy.fft.irfft(np.abs(Fx) ** 2, nfft, axis=1, workers=4)
    ac = np.concatenate([ac[:, -(T - 1):], ac[:, :T]], 1)
    nw = min(nwin, ac.shape[1])
    win = scipy.signal.get_window("hamming", nw)
    e = np.exp(-2j * np.pi * f[j] / FS * np.arange(nw)) * win
    segs = np.arange((ac.shape[1] - nw) // (nw // 2) + 1) * (nw // 2)
    vals = np.mean([np.abs((ac[:, s0:s0 + nw] - ac[:, s0:s0 + nw].mean(1, keepdims=True)) @ e) ** 2 for s0 in segs], 0)
    return bool(vals[0] > np.percentile(vals[1:], pct)), float(f[j])


# ---------------------------------------------------------------- wheel tracking
CM_PER_COUNT = 53.66 / 4096  # wheel perimeter 53.66 cm [M: Self-paced running]; 4,096 steps per turn [data descriptor]


def load_tracking(path):
    """Wheel tracking CSV [data descriptor, Wheel tracking CSV formatting]. Generation 2 (60353-60356):
    no header, columns timestamp and position. Generation 3 (60584, 60585, VIS mice): 4 header rows
    and a row of column names. Generation 1 (59911, 59912, 59914) is not synchronized to imaging
    and is not read. Returns time (s from the first sample) and position (cm, unwrapped from the
    32-bit counter)."""
    import pandas as pd
    raw = read_bytes(path).decode("latin1")
    lines = raw.splitlines()
    if lines[0].startswith("Rotary"):
        df = pd.read_csv(io.StringIO("\n".join(lines[4:])))
        ts, pos = df["timestamp"], df["position"].astype(np.int64).values
        lap = df["interrupt"].astype(int).values
    else:
        df = pd.read_csv(io.StringIO(raw), header=None, names=["timestamp", "position"])
        ts, pos = df["timestamp"], df["position"].astype(np.int64).values
        lap = None
    t = pd.to_datetime(ts, format="%Y-%m-%d_%H:%M:%S.%f")
    t = (t - t.iloc[0]).dt.total_seconds().values
    dp = np.diff(pos)
    dp = (dp + 2 ** 31) % 2 ** 32 - 2 ** 31  # the counter wraps at 2^32
    cm = np.concatenate([[0], np.cumsum(dp)]) * CM_PER_COUNT
    return t, cm, lap


def speed_on_bins(t, cm, nbins, smooth=15, thresh=2.0):
    """Speed per 129 ms imaging bin [claim:fig4b-running-immobility; code Main_Behaviour_Fig5.m]:
    |d position / d time|, interpolated to the bin centres, moving average over 15 bins (1.9 s),
    values below 2 cm/s set to 0. The tracking clock is taken to start with imaging (data
    descriptor: tracking is triggered at the start of imaging). Returns (speed, raw speed, position
    on the bins)."""
    v = np.abs(np.diff(cm) / np.maximum(np.diff(t), 1e-6))
    tc = (t[1:] + t[:-1]) / 2
    tb = (np.arange(nbins) + 0.5) * BIN
    vb = np.interp(tb, tc, v)
    vs = uniform_filter1d(vb, smooth, mode="nearest")
    out = vs.copy()
    if thresh:
        out[out < thresh] = 0
    return out, vs, np.interp(tb, t, cm)


def bouts(mask):
    """(start, stop) of runs of True."""
    m = np.concatenate([[False], mask, [False]]).astype(int)
    d = np.diff(m)
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))


# ---------------------------------------------------------------- ensembles (as in the MEC notebook)
def ens_order(L, S):
    """Cells in the order in which the oriented phase visits them [M: Division of cells into
    ensembles; PCA method]: ascending loading angle when the phase ascends, descending when it
    had to be flipped (orient_phase)."""
    ph = phase_of(S)
    flipped = np.angle(np.exp(1j * np.diff(ph))).sum() < 0
    th = cell_angles(L)
    return np.argsort(-th if flipped else th)


def ens_sequence(B, order, w, rng=None):
    """Most active of 10 ensembles of adjacent cells in bins of w samples, repeats collapsed
    [M: Transition probabilities; code]. With rng, each cell's events are first moved to random
    bins (a temporal shuffle, drawn with replacement)."""
    N, T = B.shape
    groups = np.array_split(order, 10)
    nb = T // w
    if rng is None:
        C = B[:, :nb * w].reshape(N, nb, w).sum(2).astype(float)
    else:
        k = B[:, :nb * w].sum(1).astype(int)
        cid = np.repeat(np.arange(N), k)
        C = np.bincount(cid * nb + rng.integers(0, nb * w, k.sum()) // w, minlength=N * nb).reshape(N, nb).astype(float)
    A = np.stack([C[g].mean(0) for g in groups])
    act = A.sum(0) > 0
    s = A[:, act].argmax(0)
    keep = np.concatenate([[True], s[1:] != s[:-1]])
    return s[keep]


def p_runs(s, kmin, wrap10=False):
    """Fraction of maximal runs of increasing ensemble numbers that hold kmin or more ensembles
    [M: Probability of sequential activation of ensembles]."""
    L, cur = [], 1
    for a, b in zip(s[:-1], s[1:]):
        if b > a or (wrap10 and a == 9 and b == 0):
            cur += 1
        else:
            L.append(cur)
            cur = 1
    L.append(cur)
    return float((np.array(L) >= kmin).mean())


# ---------------------------------------------------------------- reading (b) epoch-shuffle test
def epoch_shuffle_test_b(x, W_s, rng, nshuf=200, nwin=8192, pct=95, maxlag_s=560.0, band=(0.003, 0.1)):
    """Epoch-shuffle test under reading (b) of the primary frequency
    [claim:fig1b-example-primary-frequency reading (b); claim:fig1ef-neuropixels-oscillatory-units].
    x is the activity to test (for example the concatenated sequences). Its autocorrelation is taken
    to a maximum lag of maxlag_s (Matlab xcorr(x, maxlag, 'coeff'): divided by the zero-lag value),
    its PSD by Welch (Hamming nwin bins, 50% overlap, window means removed, as in pwelch), and the
    peak searched between band[0] and band[1] Hz. x is cut into epochs of W_s s (a last partial
    epoch kept) whose order is shuffled nshuf times; the shuffled PSDs are evaluated at the
    experimental peak frequency, and the unit is oscillatory when the experimental PSD there exceeds
    their pct-th percentile. Returns (oscillatory, peak frequency); (False, nan) without spikes."""
    import scipy.fft
    x = np.asarray(x, np.float64)
    T = len(x)
    if T < 2 or x.sum() == 0:
        return False, np.nan
    L = min(int(round(maxlag_s * FS)), T - 1)
    W = max(int(round(W_s * FS)), 1)
    n = int(np.ceil(T / W))
    blocks = [np.arange(k * W, min((k + 1) * W, T)) for k in range(n)]
    idx = np.empty((nshuf, T), np.int64)
    for s in range(nshuf):
        idx[s] = np.concatenate([blocks[k] for k in rng.permutation(n)])
    X = np.vstack([x[None, :], x[idx]])
    nfft = scipy.fft.next_fast_len(2 * T)
    Fx = scipy.fft.rfft(X, nfft, axis=1, workers=4)
    ac = scipy.fft.irfft(np.abs(Fx) ** 2, nfft, axis=1, workers=4)
    ac = np.concatenate([ac[:, nfft - L:], ac[:, :L + 1]], 1)  # lags -L..L
    ac = ac / ac[:, [L]]  # 'coeff'
    f, p = pwelch(ac[0], nwin)
    ok = np.flatnonzero((f >= band[0]) & (f <= band[1]))
    j = int(ok[np.argmax(p[ok])])
    nw = min(nwin, ac.shape[1])
    win = scipy.signal.get_window("hamming", nw)
    e = np.exp(-2j * np.pi * f[j] / FS * np.arange(nw)) * win
    segs = np.arange((ac.shape[1] - nw) // (nw // 2) + 1) * (nw // 2)
    vals = np.mean([np.abs((ac[:, s0:s0 + nw] - ac[:, s0:s0 + nw].mean(1, keepdims=True)) @ e) ** 2 for s0 in segs], 0)
    return bool(vals[0] > np.percentile(vals[1:], pct)), float(f[j])
