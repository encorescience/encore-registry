"""Loading, preprocessing, the simulation and the measures of Hassall et al. (2022), PNAS, "Temporal scaling of human
scalp-recorded potentials", for OpenNeuro ds004200 (production and perception tasks) and ds002734
(decision-making task).

Where the parameters come from. "Criterion" is claims/hassall-2022.yaml (its header and each claim's criterion,
which cite the paper's Methods and code). "Code" is https://github.com/chassall/temporalscaling at commit
8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a, with the file named. The MATLAB functions the code calls (EEGLAB's
pop_resample, pop_eegfiltnew, pop_reref, runica and ICLabel, and imresize) are written out here in Python, or taken from
mne-icalabel (the ICLabel network and its features). Departures from them are stated where they occur.
"""

from __future__ import annotations

import io
import json
import time
import urllib.request
import zlib

import numpy as np
import pandas as pd
import scipy.io as sio
import scipy.signal as ss
import scipy.sparse as sp
from numba import njit
from scipy.fft import next_fast_len

GRAPHQL = "https://openneuro.org/crn/graphql"
DATASET, VERSION = "ds004200", "1.0.1"              # production and perception, the dataset under test
DM_DATASET, DM_VERSION = "ds002734", "1.0.2"        # decision making, the version the paper cites
CODE_COMMIT = "8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a"
CODE_URL = f"https://raw.githubusercontent.com/chassall/temporalscaling/{CODE_COMMIT}/"
PAPER_KEY = "hassall-2022"

FS = 200                                            # Hz after downsampling (Methods, EEG preprocessing)
SUBJECTS = [f"sub-{i:02d}" for i in range(1, 21)]
CONDITIONS = ["short", "medium", "long"]
TARGETS = [0.8, 1.65, 2.5]                          # s (Methods, Apparatus and procedure)
PROBE_TIMES = [[0.512, 0.64, 0.8, 1, 1.25], [1.056, 1.32, 1.65, 2.0625, 2.5781],
               [1.6, 2, 2.5, 3.125, 3.9063]]        # s (SI Table 1; analysis_05_rerps.m)
LAMBDAS_METHODS = [0.001, 0.01, 0, 1, 10, 100, 1000, 10000, 100000]     # Methods, Regression ERPs
LAMBDAS_CODE = LAMBDAS_METHODS + [1e6, 1e7]                             # analysis_05_rerps.m
N_SCALED = 330                                      # Methods, Regression ERPs (production, perception)
N_SCALED_DM = 153                                   # Methods, Regression ERPs (decision making)
STIM = np.arange(-40, 161)                          # -200 to 800 ms, 201 points as in analysis_05_rerps.m
RESP = np.arange(-160, 41)                          # -800 to 200 ms
SCALE_POINTS = 500                                  # 2.5 s, the longest interval (Methods, Scaling index)
DM_SUBJECTS = [f"sub-{i:02d}" for i in (2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21)]
# the participants listed in task4_dm/analysis_01_dm_rerp.m


def seeds(claim: str) -> list[int]:
    """The claim's own seed, then the four extra ones (docs/protocol.md, "Write the entry")."""
    base = zlib.crc32(f"{PAPER_KEY}/{claim}".encode())
    return [base + 1000 * k for k in range(5)]


# --- reading ------------------------------------------------------------------------------------------------------

def snapshot(dataset: str = DATASET, version: str = VERSION) -> dict:
    """The snapshot's files: name -> {size, id, url}, each url pinned to the snapshot."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
             % (dataset, version))
    req = urllib.request.Request(GRAPHQL, json.dumps({"query": query}).encode(), {"Content-Type": "application/json"})
    files = json.loads(fetch(req))["data"]["snapshot"]["files"]
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0]} for f in files}


def fetch(url, tries: int = 5) -> bytes:
    """A file's bytes, in memory."""
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def read_tsv(files: dict, name: str) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(fetch(files[name]["url"])), sep="\t")


def read_beh(files: dict, sub: str) -> pd.DataFrame:
    return read_tsv(files, f"{sub}/beh/{sub}_task-temporalscaling_beh.tsv")


def read_set(files: dict, sub: str) -> dict:
    """The .set file: channel locations and the event list (the signal is in the .fdt file)."""
    m = sio.loadmat(io.BytesIO(fetch(files[f"{sub}/eeg/{sub}_task-temporalscaling_eeg.set"]["url"])),
                    squeeze_me=True, struct_as_record=False)
    ev = m["event"]
    return {"channels": [str(c.labels) for c in m["chanlocs"]],
            "theta": np.array([float(c.theta) for c in m["chanlocs"]]),
            "radius": np.array([float(c.radius) for c in m["chanlocs"]]),
            "srate": float(m["srate"]), "pnts": int(m["pnts"]), "ref": str(m["ref"]),
            "type": np.array([str(e.type) for e in ev]), "latency": np.array([float(e.latency) for e in ev])}


def new_latency(latency, q: int = 5):
    """Event samples (1-based, 1000 Hz) as 0-based samples at 200 Hz, rounded as MATLAB does (pop_resample; the
    rounding is analysis_05_rerps.m's)."""
    return np.floor((np.asarray(latency) - 1) / q + 1 + 0.5).astype(int) - 1


# --- filters ------------------------------------------------------------------------------------------------------

def _kernel(order: int, f: float) -> np.ndarray:
    """Hamming-windowed sinc low-pass with unit gain at 0 Hz (EEGLAB, firws.m); f in Hz."""
    n = np.arange(-order // 2, order // 2 + 1)
    b = np.sinc(2 * f / FS * n) * np.hamming(order + 1)
    return b / b.sum()


def _invert(b: np.ndarray) -> np.ndarray:
    b = -b
    b[len(b) // 2] += 1
    return b


def eegfiltnew(lo: float | None, hi: float, notch: bool = False) -> np.ndarray:
    """The filter pop_eegfiltnew designs: order 3.3 / (transition width / rate), cut-offs half a transition width
    outside a band-pass or low-pass edge and inside a notch edge."""
    edges = [e for e in (lo, hi) if e]
    if notch:
        max_df = (hi - lo) / 2
        df = min(max(max_df * 0.25, 2), max_df)
    else:
        max_df = min(edges[:-1] + [FS / 2 - hi])
        df = min(max(edges[0] * 0.25, 2), max_df)
    order = int(np.ceil(3.3 / (df / FS) / 2) * 2)
    if lo is None:
        return _kernel(order, hi + df / 2)
    sign = -1 if notch else 1
    stop = _kernel(order, lo - sign * df / 2) + _invert(_kernel(order, hi + sign * df / 2))
    return stop if notch else _invert(stop)


def zero_phase(x: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Apply b to each row with its delay removed, the ends padded with the first and last sample (EEGLAB firfilt)."""
    h = len(b) // 2
    return ss.fftconvolve(np.pad(x, ((0, 0), (h, h)), mode="edge"), b[None, :], mode="valid", axes=1)


# --- cleaned EEG (Methods, EEG preprocessing; analysis_03_prep.m) --------------------------------------------------

def load_filtered(files: dict, sub: str) -> dict:
    """The recording at 200 Hz, 0.1-20 Hz and notch filtered, re-referenced to the mean of the mastoids, without the
    ocular channels: 32 channels in uV, before ICA."""
    s = read_set(files, sub)
    raw = np.frombuffer(fetch(files[f"{sub}/eeg/{sub}_task-temporalscaling_eeg.fdt"]["url"]), "<f4")
    raw = raw.reshape(s["pnts"], len(s["channels"]))
    q = int(s["srate"] / FS)
    low = []
    for c in range(raw.shape[1]):
        x = raw[:, c].astype(float)
        low.append(ss.resample_poly(x - x[0], 1, q, padtype="edge"))     # the anti-alias filter differs from
    x = np.array(low)                                                    # EEGLAB's only above 80 Hz
    del raw
    x = zero_phase(x, eegfiltnew(0.1, 20))
    x = zero_phase(x, eegfiltnew(48, 52, notch=True))
    ch = s["channels"]
    x = x - (x[ch.index("LM")] + x[ch.index("RM")]) / 2
    keep = [i for i, c in enumerate(ch) if c not in ("LM", "RM", "LEOG", "REOG", "VEOG")]
    s.update(n_channels=len(ch), trace=x[ch.index("FCz"), :1500 * FS].reshape(-1, 40).mean(1).astype(np.float32),
             data=x[keep], channels=[ch[i] for i in keep], theta=s["theta"][keep], radius=s["radius"][keep],
             lat=new_latency(s["latency"], q))
    return s


def find_artifacts(ep: np.ndarray, max_min=150, level=150, step=40, lowest=0.1, both_ways=False) -> np.ndarray:
    """Bad epochs of (trials, channels, samples): find_artifacts.m, which counts upward steps only. both_ways takes
    the absolute step, as the Methods (ERPs) word it."""
    d = np.diff(ep, axis=2)
    d = np.abs(d) if both_ways else d
    bad = ((np.ptp(ep, axis=2) > max_min) | (np.abs(ep).max(2) > level) | (d > step).any(2)
           | (np.abs(ep) < lowest).all(2))
    return bad.any(1)


@njit(fastmath=True, error_model="numpy")
def _logistic(u, y):
    """y = 1 - 2 / (1 + exp(-u)), with exp as the 256th power of a series so that it vectorizes (error below 1e-13)."""
    for j in range(u.shape[0]):
        for i in range(u.shape[1]):
            v = min(300.0, max(-300.0, -u[j, i])) / 256
            e = 1 + v * (1 + v / 2 * (1 + v / 3 * (1 + v / 4 * (1 + v / 5 * (1 + v / 6 * (1 + v / 7 * (1 + v / 8)))))))
            for _ in range(8):
                e = e * e
            y[j, i] = 1 - 2 / (1 + e)


@njit
def _infomax(x, lrate, block, seed, max_steps, stop, anneal_deg, anneal_step):
    """Logistic infomax (runica.m) on x (samples, components). w is the transpose of runica's weights."""
    np.random.seed(seed)
    T, n = x.shape
    w, bias, bi = np.eye(n), np.zeros(n), block * np.eye(n)
    old_w, old_delta, old_change, step = w.copy(), np.zeros(n * n), 0.0, 0
    start_rate, change = lrate, 0.0
    last = int((T / block - 1) * block + 1)
    buf, y = np.empty((block, n)), np.empty((block, n))
    while step < max_steps:
        order = np.random.permutation(T)
        blowup = False
        for t in range(0, last, block):
            for j in range(block):
                k = order[t + j]
                for i in range(n):
                    buf[j, i] = x[k, i]
            u = buf @ w
            u += bias
            _logistic(u, y)
            g = u.T @ y
            g += bi
            w = w + lrate * (w @ g)
            for j in range(block):
                for i in range(n):
                    bias[i] += lrate * y[j, i]
            if not np.abs(w).max() <= 1e8:
                blowup = True
                break
        if blowup:                                      # restart with a lower rate, as runica does
            step, lrate, change = 0, start_rate * 0.8, 1e8
            start_rate = lrate
            w, bias, old_w = np.eye(n), np.zeros(n), np.eye(n)
            continue
        step += 1
        delta = (w - old_w).ravel()
        old_w = w.copy()
        change = np.dot(delta, delta)
        if step > 2:
            c = np.dot(delta, old_delta) / np.sqrt(change * old_change)
            angle = np.degrees(np.arccos(min(1.0, max(-1.0, c))))
            if angle > anneal_deg:
                lrate *= anneal_step
                old_delta, old_change = delta, change
            if change < stop:
                break
        elif step == 1:
            old_delta, old_change = delta, change
        if change > 1e9:
            lrate *= 0.8
    return w, step, change


def runica(x: np.ndarray, seed: int):
    """EEGLAB's runica with its defaults (logistic infomax, sphering, bias), as pop_runica(EEG, 'runica') runs it.
    Returns the unmixing matrix of the data (weights times sphere), the steps run and the last weight change.
    The order in which samples are visited is random, from `seed`."""
    x = x - x.mean(1, keepdims=True)
    n, T = x.shape
    vals, vecs = np.linalg.eigh(np.cov(x))
    sphere = 2 * (vecs / np.sqrt(vals)) @ vecs.T
    block = int(np.ceil(min(5 * np.log(T), 0.3 * T)))
    w, steps, change = _infomax(np.ascontiguousarray((sphere @ x).T), 0.00065 / np.log(n), block, seed % 2**32, 512, 1e-6,
                                60.0, 0.90)
    return w.T @ sphere, steps, change


def iclabel(x: np.ndarray, unmix: np.ndarray, theta: np.ndarray, radius: np.ndarray) -> np.ndarray:
    """ICLabel's class probabilities (brain, muscle, eye, heart, line, channel, other) for each component, with the
    features and network of mne-icalabel. As ICLabel does in EEGLAB for data not in average reference, the data and
    the maps are first re-referenced to the average and the activations recomputed from the pseudoinverse."""
    import mne
    from types import SimpleNamespace
    from mne_icalabel.iclabel import features as F
    from mne_icalabel.iclabel.network import run_iclabel
    mne.set_log_level("ERROR")
    maps = np.linalg.inv(unmix)
    maps = maps - maps.mean(0)
    act = np.linalg.pinv(maps) @ (x - x.mean(0))
    k = maps.shape[1]
    raw = mne.io.RawArray(np.zeros((1, x.shape[1])), mne.create_info(1, FS, "eeg"))
    ica = SimpleNamespace(n_components_=k)
    topo = np.zeros((32, 32, 1, k), np.float32)
    for i in range(k):
        t = np.nan_to_num(F._topoplotFast(maps[:, i], radius[None].copy(), np.radians(theta)[None].copy()))
        topo[:, :, 0, i] = t / np.abs(t).max()
    psd = F._eeg_rpsd(raw, ica, act)
    ac = F._eeg_autocorr_welch(raw, ica, act)
    return np.asarray(run_iclabel(topo * 0.99, psd * 0.99, ac * 0.99, backend="onnx"))


def clean(s: dict, seed: int) -> dict:
    """Remove ocular components: ICA on 3-s epochs from the fixation cross (criterion, header: epochs with a range or
    absolute value over 500 uV, a step over 40 uV or a flat channel dropped first), ICLabel, and removal from the
    continuous data of the components whose most probable class is "Eye"."""
    x = s["data"]
    fix = s["lat"][np.isin(s["type"], ["11", "21", "31", "41", "51", "61"])]
    fix = fix[fix + 3 * FS <= x.shape[1]]
    ep = np.stack([x[:, a:a + 3 * FS] for a in fix])
    bad = find_artifacts(ep, 500, 500, 40, 0.1)
    unmix, steps, change = runica(np.concatenate(list(ep[~bad]), axis=1), seed)
    p = iclabel(x, unmix, s["theta"], s["radius"])
    eye = np.flatnonzero(p.argmax(1) == 2)
    mix = np.linalg.inv(unmix)
    y = x - mix[:, eye] @ (unmix[eye] @ x)
    kept = np.setdiff1d(np.arange(len(p)), eye)
    removed = [{"p": p[i], "map": mix[:, i] / mix[np.abs(mix[:, i]).argmax(), i], "peak": s["channels"][np.abs(mix[:, i]).argmax()]}
               for i in eye[np.argsort(-p[eye, 2])]]
    return {"data": y, "n_eye": len(eye), "ica_steps": steps, "ica_change": change, "ica_epochs_dropped": int(bad.sum()),
            "ica_epochs": len(bad), "removed": removed, "p_eye_kept": float(p[kept, 2].max())}


# --- imresize -----------------------------------------------------------------------------------------------------

def imresize_matrix(n_in: int, n_out: int, kernel: str) -> np.ndarray:
    """The weights MATLAB's imresize applies along one dimension: out = W @ in. Shrinking widens the kernel
    (antialiasing), and samples beyond the ends are mirrored."""
    scale = n_out / n_in
    width = {"box": 1.0, "cubic": 4.0}[kernel]

    def h(x):
        if kernel == "box":
            return ((x >= -0.5) & (x < 0.5)).astype(float)
        a = np.abs(x)
        return (1.5 * a**3 - 2.5 * a**2 + 1) * (a <= 1) + (-0.5 * a**3 + 2.5 * a**2 - 4 * a + 2) * ((a > 1) & (a <= 2))
    if scale < 1:
        width /= scale
    u = np.arange(1, n_out + 1) / scale + 0.5 * (1 - 1 / scale)
    left = np.floor(u - width / 2)
    idx = left[:, None] + np.arange(int(np.ceil(width)) + 2)[None]
    w = scale * h(scale * (u[:, None] - idx)) if scale < 1 else h(u[:, None] - idx)
    w = w / w.sum(1, keepdims=True)
    k = np.mod(idx.astype(int) - 1, 2 * n_in)
    k = np.where(k >= n_in, 2 * n_in - 1 - k, k)
    out = np.zeros((n_out, n_in))
    np.add.at(out, (np.repeat(np.arange(n_out), idx.shape[1]), k.ravel()), w.ravel())
    return out


# --- GLM (Methods, Regression ERPs; analysis_05_rerps.m) -----------------------------------------------------------

def design(n: int, cue: np.ndarray, end: np.ndarray, span_end: np.ndarray, n_scaled: int, cut: bool) -> sp.csr_matrix:
    """Cue, response or probe, and scaled sticks. The scaled ones run from cue to span_end, both included; with cut,
    rows after `end` are zero (whichGLMModel = 3 of the code)."""
    r, c, v = [], [], []
    for a, b in zip(cue, end):
        r += [a + STIM, b + RESP]
        c += [np.arange(201), 201 + np.arange(201)]
    v = [np.ones(sum(map(len, r)))]
    cache = {}
    for a, b, e in zip(cue, end, span_end):
        m = e - a + 1
        if m not in cache:
            cache[m] = sp.coo_matrix(imresize_matrix(n_scaled, m, "box"))
        w = cache[m]
        keep = w.row < (b - a) if cut else np.ones(len(w.row), bool)
        r.append(a + w.row[keep]); c.append(402 + w.col[keep]); v.append(w.data[keep])
    r, c, v = np.concatenate(r), np.concatenate(c), np.concatenate(v)
    ok = (r >= 0) & (r < n)
    return sp.csr_matrix((v[ok], (r[ok], c[ok])), shape=(n, 402 + n_scaled))


def penalty(p: int, breaks: list[int]) -> np.ndarray:
    """L'L with L half the first difference; at a border only the second entry of the row is zeroed (pinv_reg.m)."""
    L = 0.5 * (np.eye(p - 1, p) - np.eye(p - 1, p, 1))
    for b in breaks:
        L[b - 1, b] = 0
    return L.T @ L


def basicrap(x: np.ndarray, limit=150.0) -> np.ndarray:
    """Samples in 2,000 ms windows, stepped by 1,000 ms, whose peak-to-peak amplitude exceeds the limit at any
    channel (basicrap.m, whose windows start one sample late)."""
    bad = np.zeros(x.shape[1], bool)
    for j in range(0, x.shape[1] - 2 * FS + 1, FS):
        w = slice(j + 1, j + 2 * FS)
        if (np.ptp(x[:, w], axis=1) > limit).any():
            bad[w] = True
    return bad


def vif(X: sp.csr_matrix) -> np.ndarray:
    """Diagonal of the inverse of the columns' correlation matrix (uf_vif.m)."""
    n = X.shape[0]
    m = np.asarray(X.mean(0)).ravel()
    cov = (X.T @ X).toarray() / n - np.outer(m, m)
    d = np.sqrt(np.diag(cov))
    return np.diag(np.linalg.inv(cov / np.outer(d, d)))


def glm(x: np.ndarray, X: sp.csr_matrix, bad: np.ndarray, cv_channels: list[int], rng, free: bool = False) -> dict:
    """Fit with the penalty chosen by 10-fold cross-validation on cv_channels[0] (folds are random partitions of the
    samples, one partition for all penalties), with the summed squared errors of the full and fixed-only models over
    samples where a fixed regressor is active. With free, the weights without a penalty as well (a variant)."""
    active = np.asarray(abs(X).sum(1)).ravel() > 0
    use = active & ~bad
    A, Y = X[use], x[:, use].T
    n, p = A.shape
    P = penalty(p, [201, 402])
    G, B = (A.T @ A).toarray(), A.T @ Y
    fold = rng.permutation(n) % 10
    err = np.zeros((len(cv_channels), len(LAMBDAS_CODE)))
    for f in range(10):
        t = fold == f
        At, Yt = A[t], Y[t][:, cv_channels]
        Gt, Bt, yy = (At.T @ At).toarray(), At.T @ Yt, (Yt**2).sum(0)
        for i, lam in enumerate(LAMBDAS_CODE):
            try:
                b = np.linalg.solve(G - Gt + lam * P, B[:, cv_channels] - Bt)
                err[:, i] += yy - 2 * (b * Bt).sum(0) + (b * (Gt @ b)).sum(0)
            except np.linalg.LinAlgError:
                err[:, i] = np.inf
    k = len(LAMBDAS_METHODS)
    lam = [LAMBDAS_METHODS[i] for i in err[:, :k].argmin(1)]
    beta = np.linalg.solve(G + lam[0] * P, B)
    beta_f = np.linalg.solve(G[:402, :402] + lam[0] * penalty(402, [201]), B[:402])
    fixed = np.asarray(A[:, :402].sum(1)).ravel() > 0
    full = ((Y - A @ beta)[fixed] ** 2).sum(0)
    only = ((Y - A[:, :402] @ beta_f)[fixed] ** 2).sum(0)
    extra = {"beta_free": np.linalg.solve(G, B)} if free else {}
    return {**extra, "beta": beta.astype(np.float32), "lambda": lam, "lambda_code": [LAMBDAS_CODE[i] for i in err.argmin(1)],
            "sse_full": full, "sse_fixed": only, "n_error": int(fixed.sum()), "n_samples": n,
            "removed": 1 - n / active.sum()}


def surrogate(x: np.ndarray, X: sp.csr_matrix, use: np.ndarray, bad: np.ndarray, beta_fixed: np.ndarray, rng) -> np.ndarray:
    """EEG with no scaled component: the fitted fixed-only model plus its residual with the phases of its spectrum drawn
    at random, the same for all channels, which keeps the noise's spectrum and its correlation between channels."""
    fit = (X[:, :402] @ beta_fixed).T
    noise = x - fit
    noise[:, bad] = 0
    m = next_fast_len(x.shape[1], real=True)                 # padded with zeros to a length the transform is fast at
    f = np.fft.rfft(noise, m, axis=1)
    f *= np.exp(1j * rng.uniform(0, 2 * np.pi, f.shape[1]))
    return fit + np.fft.irfft(f, m, axis=1)[:, :x.shape[1]]


def fit_check(x, X, bad, lam, index, seed_list) -> dict:
    """What the comparison of errors and the scaling index give beyond overfitting (the registry's check, not the
    paper's). Summed squared errors, mean over channels, of the full and the fixed-only model, with the penalty lam: on the
    data fitted ("in"), and on held-out tenths of the samples, drawn at random ("random", as in the paper's
    cross-validation) or contiguous in time ("blocks"). The same for one surrogate without a scaled component per seed,
    with index(fixed-only EEG, scaled-only EEG) of each."""
    from scipy.linalg import lu_factor, lu_solve
    use = (np.asarray(abs(X).sum(1)).ravel() > 0) & ~bad
    A = X[use]
    n, p = A.shape
    fixed = np.asarray(A[:, :402].sum(1)).ravel() > 0
    P, Pf, G = penalty(p, [201, 402]), penalty(402, [201]), (A.T @ A).toarray()
    solvers = lambda g: (lu_factor(g + lam * P), lu_factor(g[:402, :402] + lam * Pf))
    whole, F = solvers(G), A[fixed]
    folds = {"random": np.random.default_rng(seed_list[0]).permutation(n) % 10, "blocks": np.arange(n) * 10 // n}
    parts = {}
    for name, fold in folds.items():
        parts[name] = []
        for k in range(10):
            t = fold == k
            At = A[t]
            parts[name].append((t, t & fixed, At, A[t & fixed], solvers(G - (At.T @ At).toarray())))

    def errors(Y, AT, full, only):
        return np.array([((Y - AT @ full) ** 2).sum(0).mean(), ((Y - AT[:, :402] @ only) ** 2).sum(0).mean()])

    def run(y, names):
        Y = y[:, use].T
        B = A.T @ Y
        b, bf = lu_solve(whole[0], B), lu_solve(whole[1], B[:402])
        out = {"in": errors(Y[fixed], F, b, bf)}
        for name in names:
            out[name] = 0
            for t, k, At, Ak, (full, only) in parts[name]:
                C = B - At.T @ Y[t]
                out[name] = out[name] + errors(Y[k], Ak, lu_solve(full, C), lu_solve(only, C[:402]))
        return out, b, bf
    real, _, bf = run(x, ("random", "blocks"))
    null = []
    for seed in seed_list:
        y = surrogate(x, X, use, bad, bf, np.random.default_rng(seed))
        r, b, _ = run(y, ("blocks",))
        r["index"] = index(y - (X[:, 402:] @ b[402:]).T, y - (X[:, :402] @ b[:402]).T)
        null.append(r)
    return {"real": real, "null": null}


# --- epochs --------------------------------------------------------------------------------------------------------

def epochs(x: np.ndarray, at: np.ndarray, start: int, stop: int) -> np.ndarray:
    return np.stack([x[:, a + start:a + stop] for a in at])


def stretched_means(x, cue, end, cond, n_out, channel, n_cond):
    """Epochs from cue to response or probe (both included), resampled to n_out points (imresize, bicubic), the mean of
    the epoch removed, artifacts dropped (analysis_08_sf.m), averaged by condition at one channel."""
    out, dropped = [], 0
    for c in range(n_cond):
        ep = np.stack([x[:, a:b + 1] @ imresize_matrix(b + 1 - a, n_out, "cubic").T
                       for a, b in zip(cue[cond == c], end[cond == c])])
        ep = ep - ep.mean(2, keepdims=True)
        bad = find_artifacts(ep)
        dropped += int(bad.sum())
        out.append(ep[~bad][:, channel].mean(0) if (~bad).any() else np.full(n_out, np.nan))
    return np.array(out), dropped


def rt_bins(rt: np.ndarray) -> np.ndarray:
    """0, 1, 2 for early, on time, late: three equal bins, with MATLAB's quantile (Hazen)."""
    return np.searchsorted(np.quantile(rt, [1 / 3, 2 / 3], method="hazen"), rt, side="left")


def pca_bins(y, cue, cond, r, reject: bool = True) -> dict:
    """Averages of three response-time bins per electrode and interval, cue to target time, baseline 0 to 80 ms (criterion
    of fig5d-pc2-response-time), with the variant without a baseline, the mean over trials, the trials dropped, and the
    size and mean response time of the bins. Without reject, epochs with artifacts are kept (a variant)."""
    g = {"bins": {}, "bins_raw": {}, "mean": {}, "pca_dropped": [], "bin_rt": [], "bin_n": []}
    for k, target in enumerate(TARGETS):
        sel = cond == k
        raw = epochs(y, cue[sel], 0, round(target * FS))
        ep = raw - raw[:, :, :17].mean(2, keepdims=True)              # 0 to 80 ms after the cue
        q = r[sel]
        ok = (q >= 0.2) & (q <= 5)
        if reject:
            ok &= ~find_artifacts(ep)
        b = rt_bins(q[ok])
        g["bins"][k] = np.stack([ep[ok][b == i].mean(0) for i in range(3)]).astype(np.float32)
        g["bins_raw"][k] = np.stack([raw[ok][b == i].mean(0) for i in range(3)]).astype(np.float32)
        g["mean"][k] = ep[ok].mean(0).astype(np.float32)
        g["pca_dropped"].append(int((~ok).sum()))
        g["bin_rt"].append([q[ok][b == i].mean() for i in range(3)])
        g["bin_n"].append([int((b == i).sum()) for i in range(3)])
    return g


def pca_uncentred(m: np.ndarray):
    """Loadings (time by component), scores and percent variance of rows of m, not centred, with the sign rules of
    analysis_06_pca.m."""
    U, S, Vt = np.linalg.svd(m, full_matrices=False)
    coef, score = Vt.T[:, :2].copy(), (U * S)[:, :2].copy()
    if coef[:, 0].mean() > 0:
        coef[:, 0] *= -1; score[:, 0] *= -1
    if coef[:len(coef) // 2, 1].mean() > coef[:, 1].mean():
        coef[:, 1] *= -1; score[:, 1] *= -1
    return coef, score, 100 * S[:2] ** 2 / (S**2).sum()


# --- one participant, production and perception ---------------------------------------------------------------------

def trials(s: dict, beh: pd.DataFrame) -> dict:
    """Cue and response or probe samples of every trial, by task, with the behaviour table's rows in the same order."""
    code = pd.to_numeric(pd.Series(s["type"]), errors="coerce").fillna(-1).astype(int).to_numpy()
    out = {}
    for task, tens in (("production", (1, 2, 3)), ("perception", (4, 5, 6))):
        i = np.flatnonzero((code % 10 == 2) & np.isin(code // 10, tens))
        # The next event is the response or probe, except in one trial of sub-12, where a stray code (36) precedes it.
        j = np.array([next(m for m in range(k + 1, k + 4) if code[m] == code[k] + 1) for k in i])
        b = beh[beh.block.isin(tens)]
        assert (b.block.to_numpy() == code[i] // 10).all(), "events and behaviour are in different orders"
        out[task] = {"cue": s["lat"][i], "end": s["lat"][j], "cond": code[i] // 10 - tens[0],
                     "event_s": (s["latency"][j] - s["latency"][i]) / s["srate"],
                     "beh_s": (b.responseTime if task == "production" else b.computerRT).to_numpy(float)}
    return out


def process(args) -> list[dict]:
    """Everything the notebook needs from one participant, once per seed."""
    files, sub, seed_list = args
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        s = load_filtered(files, sub)
        tr = trials(s, read_beh(files, sub))
        return [_analyse(s, tr, sub, seed, first=(k == 0)) for k, seed in enumerate(seed_list)]


def _analyse(s: dict, tr: dict, sub: str, seed: int, first: bool = True) -> dict:
    rng = np.random.default_rng(seed)
    c = clean(s, int(rng.integers(2**32)))
    x = c.pop("data")
    ch = s["channels"]
    n = x.shape[1]
    out = {"sub": sub, "seed": seed, "channels": ch, **c}
    noisy = basicrap(x)
    fcz, cz = ch.index("FCz"), ch.index("Cz")
    if first:                                       # for the data check
        out["info"] = {"srate": s["srate"], "channels": s["n_channels"], "minutes": s["pnts"] / s["srate"] / 60,
                       "reference": s["ref"], "sd_uV": float(np.median(x[:, ~noisy].std(1)))}
        out["trace"] = s["trace"]
        for task, t in tr.items():
            out[f"timing/{task}"] = 1000 * (t["event_s"] - t["beh_s"])
            ep = epochs(x, t["cue"], -80, 121)[:, fcz]
            ep = ep - ep[:, 40:81].mean(1, keepdims=True)
            ok, late = np.ptp(ep, axis=1) < 150, np.arange(len(ep)) >= len(ep) // 2
            out[f"locked/{task}"] = np.array([ep[ok & ~late].mean(0), ep[ok & late].mean(0), ep[ok].mean(0)])
    # conventional ERPs at FCz (Methods, ERPs): -200 ms to the target time, baseline -200 to 0 ms
    for task, t in tr.items():
        for k, target in enumerate(TARGETS):
            ep = epochs(x, t["cue"][t["cond"] == k], -40, round(target * FS))
            ep = ep - ep[:, :, :41].mean(2, keepdims=True)
            for name, bad in (("methods", find_artifacts(ep, 150, np.inf, 50, -1, both_ways=True)),
                              ("code", find_artifacts(ep, 150, 150, 50, 0.1) if (task, k) == ("production", 0)
                               else find_artifacts(ep, 100, 100, 40, 0.1))):
                out[f"erp/{task}/{k}/{name}"] = ep[~bad][:, fcz].mean(0)
                out[f"erp_dropped/{task}/{k}/{name}"] = int(bad.sum())
    for name, task, cut in (("production", "production", False), ("P1", "perception", False), ("P2", "perception", True)):
        t = tr[task]
        cue, end, cond = t["cue"], t["end"], t["cond"]
        span = cue + np.round(np.array(TARGETS) * FS).astype(int)[cond] if cut else end
        X = design(n, cue, end, span, N_SCALED, cut)
        rt = (end - cue) / FS
        slow = np.zeros(n, bool)
        for a, b in zip(cue[(rt < 0.2) | (rt > 5)], end[(rt < 0.2) | (rt > 5)]):
            slow[a - 40:b + 41] = True
        g = glm(x, X, noisy | slow, [fcz], rng, free=name == "production")
        g["n_rt_out"] = int(((rt < 0.2) | (rt > 5)).sum())
        if first:
            g["vif"] = vif(X)                       # the same under every seed
        beta = g["beta"].astype(float)
        fixed_only = x - (X[:, 402:] @ beta[402:]).T
        scaled_only = x - (X[:, :402] @ beta[:402]).T
        for kind, y in (("fixed", fixed_only), ("scaled", scaled_only)):
            g[f"sf/{kind}"], g[f"sf_dropped/{kind}"] = stretched_means(y, cue, end, cond, SCALE_POINTS, cz, 3)
        if name != "P2":
            g["sf/original"], g["sf_dropped/original"] = stretched_means(x, cue, end, cond, SCALE_POINTS, cz, 3)
        if name == "production":
            r = t["beh_s"]
            g.update(pca_bins(scaled_only, cue, cond, r))
            b_free = g.pop("beta_free")                                    # a variant, no penalty
            free = pca_bins(x - (X[:, :402] @ b_free[:402]).T, cue, cond, r)
            g.update(bins_free=free["bins"], mean_free=free["mean"], scaled_free=b_free[402:].astype(np.float32))
            if first:                                                     # more variants, for the cause of a difference
                g["bins_kept"] = pca_bins(scaled_only, cue, cond, r, reject=False)["bins"]
                x0 = s["data"]
                h = glm(x0, X, basicrap(x0) | slow, [fcz], np.random.default_rng(seed))
                g["bins_no_ica"] = pca_bins(x0 - (X[:, :402] @ h["beta"][:402].astype(float)).T, cue, cond, r, reject=False)["bins"]
                ok = {"both limits": (rt >= 0.2) & (rt <= 5), "up to 5 s": rt <= 5, "up to 10 s": rt <= 10}
                g["vif_without"] = {k: vif(design(n, cue[v], end[v], end[v], N_SCALED, False)) for k, v in ok.items()}
        if first:
            def index(*signals):
                w = [stretched_means(y, cue, end, cond, SCALE_POINTS, cz, 3)[0] for y in signals]
                return [[scaling_index(v, q) for v in w] for q in "ab"]
            g["check"] = fit_check(x, X, noisy | slow, g["lambda"][0], index,
                                   [k + 1 for k in seeds("fig3-model-fit-" + task)])
        out[name] = g
    return out


# --- one participant, decision making -------------------------------------------------------------------------------

def dm_channels() -> list[str]:
    """The 64 channel names in the order of the data, from the paper's code (task4_dm/electrode_info.elp): the
    dataset does not name its channels."""
    txt = fetch(CODE_URL + "task4_dm/electrode_info.elp").decode()
    return [line.split()[0] for line in txt.replace("\r", "\n").split("\n") if line.strip()]


def read_dm_events(files: dict, sub: str) -> list[dict]:
    m = sio.loadmat(io.BytesIO(fetch(files[f"{sub}/EEG/EEG_events_{sub.replace('-', '')}.mat"]["url"])),
                    squeeze_me=True, struct_as_record=False)
    return [{k: np.atleast_1d(getattr(e, k)) for k in e._fieldnames} for e in np.atleast_1d(m["events"])]


# --- statistics ---------------------------------------------------------------------------------------------------

BASE_SCALED = slice(0, 16)           # first 5% of the 330 points (figures_f3_sf5_sf6_sf7_rerps.m, tsBL = 16.5)


def neighbours(channels: list[str]) -> dict:
    """Each channel with its neighbours in FieldTrip's elec1010 template, limited to `channels`; the copy of the
    template in the paper's code is read (statsandfigures/private/elec1010_neighb.mat)."""
    m = sio.loadmat(io.BytesIO(fetch(CODE_URL + "statsandfigures/private/elec1010_neighb.mat")),
                    squeeze_me=True, struct_as_record=False)
    return {str(n.label): [str(n.label)] + [str(c) for c in np.atleast_1d(n.neighblabel) if str(c) in channels]
            for n in m["neighbours"] if str(n.label) in channels}


def _runs(mask: np.ndarray):
    d = np.diff(np.concatenate([[0], mask.astype(int), [0]]))
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))


def cluster_test(b: np.ndarray, channels: list[str], nb: dict, alpha: float, seed: int, n_perm: int = 1000) -> dict:
    """Cluster-based sign-flip test of b (participants, channels, points) against zero (criterion, header). For each
    spatial cluster: the largest temporal cluster's mass and extent (1-based points), p against the null masses of all
    spatial clusters pooled (the main result), with the observed t values summed over the flipped runs as in the code
    (p_code), and against the largest mass over all spatial clusters of each flip (p_max)."""
    from scipy import stats
    n = len(b)
    crit = stats.t.ppf(1 - alpha / 2, n - 1)
    ss_ = (b**2).sum(0)

    def tmap(signs):
        m = np.tensordot(signs, b, 1) / n
        return m / np.sqrt((ss_ / n - m**2) / (n - 1))
    idx = {c: [channels.index(k) for k in v] for c, v in nb.items()}
    obs = tmap(np.ones(n))

    def masses(t, values):
        out = {}
        hit = np.abs(t) > crit
        for c, i in idx.items():
            best = (0.0, None)
            for a, z in _runs(hit[i].all(0)):
                mass = abs(values[i, a:z].sum(1).mean())
                if mass > best[0]:
                    best = (mass, (a + 1, z))
            out[c] = best
        return out
    seen = masses(obs, obs)
    rng = np.random.default_rng(seed)
    null, null_code = np.zeros((n_perm, len(idx))), np.zeros((n_perm, len(idx)))
    for k in range(n_perm):
        t = tmap(rng.choice([-1.0, 1.0], n))
        null[k] = [v[0] for v in masses(t, t).values()]
        null_code[k] = [v[0] for v in masses(t, obs).values()]
    return {c: {"mass": m, "extent": e, "p": float((null >= m).mean()), "p_code": float((null_code >= m).mean()),
                "p_max": float((null.max(1) >= m).mean()),
                "mean": float(b[:, idx[c], e[0] - 1:e[1]].mean()) if e else np.nan}
            for c, (m, e) in seen.items()}


def paired(a: np.ndarray, b: np.ndarray | float = 0.0) -> dict:
    """Two-sided paired (or one-sample) t test, with Cohen's d of the differences."""
    from scipy import stats
    d = np.asarray(a) - b
    t, p = stats.ttest_1samp(d, 0)
    return {"t": float(t), "p": float(p), "d": float(d.mean() / d.std(ddof=1)), "mean": float(d.mean()), "n": len(d)}


def mean_ci(x: np.ndarray, axis: int = 0):
    """Mean and half-width of the t-based 95% confidence interval."""
    from scipy import stats
    n = np.shape(x)[axis]
    return np.mean(x, axis), stats.t.ppf(0.975, n - 1) * np.std(x, axis, ddof=1) / np.sqrt(n)


def rm_anova(x: np.ndarray) -> dict:
    """One-way repeated-measures ANOVA on (participants, bins), no sphericity correction, with partial and
    generalized eta squared as in the Methods (PCA)."""
    from scipy import stats
    n, k = x.shape
    g = x.mean()
    q = n * ((x.mean(0) - g) ** 2).sum()
    s = k * ((x.mean(1) - g) ** 2).sum()
    e = ((x - g) ** 2).sum() - q - s
    F = (q / (k - 1)) / (e / ((k - 1) * (n - 1)))
    return {"F": float(F), "df": (k - 1, (k - 1) * (n - 1)), "p": float(stats.f.sf(F, k - 1, (k - 1) * (n - 1))),
            "eta_p": float(q / (q + e)), "eta_g": float(q / (q + s + e))}


def scaling_index(w: np.ndarray, formula: str) -> float:
    """How well the longest condition's waveform (last row) is predicted by each shorter one, averaged. (a) 1 - SSE/SST
    with the shorter waveform itself as the prediction; (b) the squared Pearson correlation (criterion of
    fig4a-scaling-index-production)."""
    long, out = w[-1], []
    for short in w[:-1]:
        out.append(1 - ((long - short) ** 2).sum() / ((long - long.mean()) ** 2).sum() if formula == "a"
                   else np.corrcoef(long, short)[0, 1] ** 2)
    return float(np.mean(out))


def moving_mean(x: np.ndarray, k: int = 25) -> np.ndarray:
    """Centred moving mean along the last axis, shorter at the ends (MATLAB movmean)."""
    x = np.asarray(x, float)
    one = np.ones(x.shape[-1])
    box = np.ones(k)
    norm = np.convolve(one, box, "same")
    return np.apply_along_axis(lambda v: np.convolve(v, box, "same") / norm, -1, x)


# --- decision making, continued -------------------------------------------------------------------------------------

def load_dm(files: dict, sub: str, names: list[str]) -> dict:
    """Both runs at 200 Hz, low-passed at 20 Hz and re-referenced to the mean of TP7 and TP8, which are then dropped
    (Methods, EEG preprocessing), joined. No offset is removed from a channel: the GLM has no intercept. The code that
    joined the runs and flagged artifacts is not in the paper's repository, so each run is filtered and scanned for
    artifacts on its own, after re-referencing, in the order of the Methods."""
    ev = read_dm_events(files, sub)
    data, before, bad, cue, end, info, start = [], [], [], [], [], [], 0
    keep = [i for i, c in enumerate(names) if c not in ("TP7", "TP8")]
    for k, e in enumerate(ev, 1):
        m = sio.loadmat(io.BytesIO(fetch(files[f"{sub}/EEG/EEG_data_{sub.replace('-', '')}_run_{k:02d}.mat"]["url"])))
        y, fs = m.pop("Y"), int(m["fd"].squeeze())       # `fd` is the rate of Y, `fs` that of the original recording
        info.append({"fs": fs, "shape": y.shape, "nan": int(np.isnan(y).sum()), "last_ms": float(e["respt"].max())})
        x = np.array([ss.resample_poly(r, 1, fs // FS, padtype="edge") for r in y])
        del y, m
        x = zero_phase(x, eegfiltnew(None, 20))
        to = lambda ms: np.floor(np.asarray(ms, float) * FS / 1000 + 0.5).astype(int)
        cue.append(start + to(e["tstim"])); end.append(start + to(e["respt"]))
        before.append(x[keep])
        data.append((x - (x[names.index("TP7")] + x[names.index("TP8")]) / 2)[keep])
        bad.append(basicrap(data[-1])); start += x.shape[1]
    return {"data": np.concatenate(data, 1), "before": np.concatenate(before, 1), "bad": np.concatenate(bad),
            "cue": np.concatenate(cue), "end": np.concatenate(end), "rt": np.concatenate([e["rt"] for e in ev]) / 1000,
            "info": info, "channels": [names[i] for i in keep]}


def process_dm(args) -> dict:
    """GLM (both cross-validation channels, five fold partitions), scaling-index waveforms and PCA bins."""
    files, sub, names, seed_list = args
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        s = load_dm(files, sub, names)
        x, cue, end, ch = s["data"], s["cue"], s["end"], s["channels"]
        X = design(x.shape[1], cue, end, end, N_SCALED_DM, False)
        cv = [ch.index("FCz"), ch.index("Pz")]                # the Methods, and the code
        fits = [glm(x, X, s["bad"], cv, np.random.default_rng(seed), free=(k == 0)) for k, seed in enumerate(seed_list)]
        g = fits[0]
        g["lambda_by_seed"] = [f["lambda"] for f in fits]
        rt = (end - cue) / FS
        late = rt > np.median(rt)
        points = int(round(rt[late].mean() * FS))
        g.update(sub=sub, channels=ch, info=s["info"], rt=s["rt"], n_trials=len(cue), points=points)
        beta = g["beta"].astype(float)
        c1, half, code_split = ch.index("C1"), late.astype(int), ((end - cue + 1) / FS > 0.765).astype(int)
        # "original_code": the code takes the original EEG before re-referencing (task4_dm/analysis_04_sf_and_beh.m)
        kinds = {"original": x, "original_code": s["before"], "fixed": x - (X[:, 402:] @ beta[402:]).T,
                 "scaled": x - (X[:, :402] @ beta[:402]).T}
        # The code resizes every epoch to 64 rows and reads row 35. Its regressed EEG has 62 channels, so that row is not C1.
        rows = imresize_matrix(len(ch), 64, "cubic")
        g["row_35"] = {ch[i]: float(w) for i, w in enumerate(rows[34]) if abs(w) > 0.001}
        for kind in ("fixed", "scaled"):
            y = rows @ kinds[kind]
            g[f"sf/{kind}_row"], _ = stretched_means(y, cue, end, half, points, 34, 2)
            g[f"sf_code/{kind}_row"], _ = stretched_means(y, cue, end, code_split, 153, 34, 2)

        def index(*signals):
            w = [stretched_means(y, cue, end, half, points, c1, 2)[0] for y in signals]
            return [[scaling_index(v, q) for v in w] for q in "ab"]
        g["check"] = fit_check(x, X, s["bad"], g["lambda"][0], index,
                               [k + 1 for k in seeds("fig3-model-fit-decision")])
        for kind, y in kinds.items():
            g[f"sf/{kind}"], g[f"sf_dropped/{kind}"] = stretched_means(y, cue, end, half, points, c1, 2)
            g[f"sf_code/{kind}"], _ = stretched_means(y, cue, end, code_split, 153, c1, 2)
        ep = epochs(kinds["scaled"], cue, 0, 160)
        bad, b = find_artifacts(ep), rt_bins(rt)
        g["bins"] = np.stack([ep[~bad & (b == q)].mean(0) for q in range(3)]).astype(np.float32)
        g["pca_dropped"], g["bin_rt"] = int(bad.sum()), [rt[b == q].mean() for q in range(3)]
        ep = epochs(x - (X[:, :402] @ g.pop("beta_free")[:402]).T, cue, 0, 160)                  # a variant, no penalty
        ok = ~find_artifacts(ep)
        g["bins_free"] = np.stack([ep[ok & (b == q)].mean(0) for q in range(3)]).astype(np.float32)
    return g


# --- simulation (Methods, Simulations; simulations/simulate_eeg.m, "standard") ----------------------------------------

def _gp(x, y, t, length):
    """Mean of a Gaussian process with a squared-exponential kernel through the points (try_gaussian_processes.m)."""
    k = lambda a, b: np.exp(-((a[:, None] - b[None]) / length) ** 2 / 2)
    x = np.asarray(x, float)
    return k(np.asarray(t, float), x) @ np.linalg.solve(k(x, x), np.asarray(y, float))


def simulate(seed: int, noise: float = 0.5, n_trials: int = 50) -> dict:
    """Simulated EEG at 1000 Hz: a cue response, a response-locked ramp and a scaled waveform over intervals of 1, 2
    and 3 s, plus Gaussian noise. Returns the waveforms put in, the regression's estimates of them over the points
    where they are defined, and the cue-locked average cut from cue to response, resampled and averaged over intervals."""
    from scipy.sparse.linalg import lsmr
    intervals = np.array([1000, 2000, 3000])
    cue_wave = _gp(np.arange(0, 401, 50), [0, 1.2, -1.2, 0.6, -0.4, 0.7, 0.5, 0.1, 0], np.arange(401), 25)
    resp_wave = _gp(np.arange(-400, 101, 100), [0, 0.3, 0.8, 1.7, 2.5, 0], np.arange(-400, 101), 50)
    scaled_wave = [_gp(np.arange(6) * n / 5, [0, 0.3, 0.5, 0.3, -0.2, 0], np.arange(n + 1), n / 10) for n in intervals]
    gap = intervals + 2000                                      # from one cue to the next
    first = gap[0] + np.concatenate([[0], np.cumsum(gap)[:-1]])
    start = first + gap.sum() * np.arange(n_trials)[:, None] - 1
    length = start.max() + 1 + gap.max()
    y = noise * np.random.default_rng(seed).standard_normal(length)
    r, c, v = [], [], []
    for j, n in enumerate(intervals):
        w = sp.coo_matrix(imresize_matrix(1000, n, "box"))
        for a in start[:, j]:
            y[a:a + 401] += cue_wave
            y[a:a + n + 1] += scaled_wave[j]
            y[a + n - 400:a + n + 101] += resp_wave
            r += [a + np.arange(1000), a + n - 799 + np.arange(1000), a + w.row]
            c += [np.arange(1000), 1000 + np.arange(1000), 2000 + w.col]
            v += [np.ones(2000), w.data]
    X = sp.csr_matrix((np.concatenate(v), (np.concatenate(r), np.concatenate(c))), shape=(length, 3000))
    b, stop, steps = lsmr(X, y, atol=1e-8, btol=1e-8, maxiter=400)[:3]
    erp = [np.mean([y[a:a + n] for a in start[:, j]], 0) for j, n in enumerate(intervals)]
    return {"true": {"cue": cue_wave, "response": resp_wave, "scaled": scaled_wave[0][:1000]},
            "estimate": {"cue": b[:401], "response": b[1399:1900], "scaled": b[2000:]},
            "erp": np.mean([imresize_matrix(len(e), 1000, "cubic") @ e for e in erp], 0),
            "erp_by_interval": erp, "stop": stop, "steps": steps, "samples": length}
