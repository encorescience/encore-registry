"""Loading and EEG measures for OPENNEURO:ds003039 (walking over even and uneven terrain).

Data are streamed from the pinned snapshot 1.0.2 (openneuro:ds003039/1.0.2). Four recordings that
1.0.2 lost are read from the earlier snapshot 1.0.0 (openneuro:ds003039/1.0.0) for a variant only.

Where the parameters come from. "Criterion" is the criterion of gpm-cz-pattern-all-conditions or
stride-time-terrain in claims/jacobsen-2022-mobile.yaml, which cites the Methods and the authors'
code. "Code" is github.com/NadineJac/gaitEEG_task_terrain, tag v1.0.1.

- 250 Hz, FIR 0.2 to 60 Hz (orders 4126 and 56), channel rejection (5 s, 0.8, 4), ASR (cut-off 20,
  calibrated on standing), zapline at 50 Hz, spherical interpolation, full-rank average reference,
  ICA on 1-s epochs after a 1 Hz high-pass, 350 microvolts and 3 SD, IClabel eye > 0.9, wavelets of
  2 to 60 Hz with FWHM log2(f) at 1 Hz, 100 points per stride, dB to standing: criterion.
- Data span, from 60 s before start_restEEG to the last event: code (task_prep_ICA.m).
- ASR window 0.5 s, step half a window, at most 66% of dimensions: defaults of clean_rawdata 2.3.
- Channel rejection by RANSAC (50 samples of 25% of channels, 5-s windows, at most 50% broken time):
  defaults of clean_rawdata 2.3 as the code calls it, through pop_clean_rawdata (task_prep_ICA.m).
  clean_artifacts.m passes ChannelCriterionMaxBadTime = 0.5 on; the 0.4 inside clean_channels.m only
  holds when that function is called alone.

Substitutions, as the MATLAB tools cannot run here: extended Infomax by Picard for AMICA (both are
maximum-likelihood ICA; only eye components are removed), ONNX IClabel (same network), an own
zapline with 150-s chunks for zapline plus, and a spherical head for the dipole fits of pipelines C
and D.

Rounding. ASR thresholds, the ICA and k-means amplify differences in the last digits, which depend on the
routines that OpenBLAS and numpy pick for the processor. Set OPENBLAS_CORETYPE=Haswell and turn
off numpy's AVX512 code (NPY_DISABLE_CPU_FEATURES, as in the notebook's first cell) before numpy loads,
to get its numbers on another x86 processor.
"""
import io
import json
import re
import urllib.request
import warnings
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy import fft as sfft
from scipy import signal

DATASET = "ds003039"
VERSION = "1.0.2"
EARLIER = "1.0.0"
CODE_URL = "https://raw.githubusercontent.com/NadineJac/gaitEEG_task_terrain/v1.0.1/"
BST_URL = ("https://raw.githubusercontent.com/brainstorm-tools/brainstorm3/"
           "c7a8356442d100f2986785a2685c1de263cd7f78/defaults/anatomy/ICBM152/tess_cortex_pial_low.mat")

CONDITIONS = {"ST even": "easy", "DT even": "easy_button", "ST uneven": "difficult",
              "DT uneven": "difficult_button"}
CONDS = list(CONDITIONS)
ORDER = ["RightHS", "LeftTO", "LeftHS", "RightTO", "RightHS"]
# sub-018 of 1.0.2 names its gait events differently (IC = initial contact, TO = toe-off)
ALIASES = {"IC_Right": "RightHS", "IC_Left": "LeftHS", "TO_Right": "RightTO", "TO_Left": "LeftTO"}
FREQS = np.arange(2, 61, 2)
FS = 250
LATERAL = ("Fp1 Fp2 Fpz AF7 AF8 F7 F8 F9 F10 FT7 FT8 FT9 FT10 T7 T8 TP7 TP8 TP9 TP10 P7 P8 P9 P10 "
           "PO7 PO8 PO9 PO10 O1 Oz O2 I1 I2").split()
NECK_L, NECK_R = ["PO9", "PO7", "O1", "I1"], ["PO10", "PO8", "O2", "I2"]
RHS_PNTS, LHS_PNTS = np.arange(0, 18), np.arange(49, 68)  # points 1 to 18 and 50 to 68


# ---------------------------------------------------------------- reading
def get(url, start=None, stop=None):
    headers = {} if start is None else {"Range": f"bytes={start}-{stop - 1}"}
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=120) as r:
                data = r.read()
            if start is None or len(data) == stop - start:
                return data
        except OSError:
            if attempt == 4:
                raise
    raise OSError(f"short read of {url}")


def list_files(tag):
    query = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
             % (DATASET, tag))
    request = urllib.request.Request("https://openneuro.org/crn/graphql",
                                     data=json.dumps({"query": query}).encode(),
                                     headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request) as r:
        files = json.load(r)["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files}


def recording(files, subject, kind):
    """The file of a subject that ends in `kind`, such as events.tsv or eeg.fdt."""
    return next(f for name, f in files.items() if name.startswith(subject + "/") and name.endswith(kind))


def read_table(entry):
    return pd.read_csv(io.BytesIO(get(entry["urls"][0])), sep="\t")


def read_events(entry):
    d = read_table(entry)
    d["name"] = d["value"].replace(ALIASES)
    return d


def bounds(events, name):
    return (events.onset[events["name"] == "start_" + name].iloc[0],
            events.onset[events["name"] == "end_" + name].iloc[-1])


def strides(events):
    """Every interval between successive right heel strikes within each walking condition, with the
    time limits (0.5 to 1.5 s) and the event order of the criterion, and the code's looser check."""
    rows, name, t = [], events["name"].to_numpy(), events.onset.to_numpy()
    for cond, key in CONDITIONS.items():
        a, b = bounds(events, key)
        hs = np.flatnonzero((name == "RightHS") & (t >= a) & (t <= b))
        for i, j in zip(hs[:-1], hs[1:]):
            seq = [n for n in name[i:j + 1] if n in ORDER]
            dt = t[j] - t[i]
            rows.append({"cond": cond, "start": t[i], "stop": t[j], "dt": dt, "time_ok": 0.5 <= dt <= 1.5,
                         "order_ok": seq == ORDER,
                         "code_ok": 0.5 <= dt * FS and dt <= 1.5 and set(ORDER) <= set(seq)})
    d = pd.DataFrame(rows)
    d["plausible"] = d.time_ok & d.order_ok
    return d


def load_eeg(fdt, n_chan, start, stop, streams=4):
    """64 EEG channels, start to stop in seconds at 500 Hz, by range requests into memory."""
    a, b = int(round(start * 500)), int(round(stop * 500))
    step, edges = 4 * n_chan, np.linspace(a, b, streams + 1).astype(int)
    with ThreadPoolExecutor(streams) as pool:
        parts = pool.map(lambda k: np.frombuffer(get(fdt["urls"][0], edges[k] * step, edges[k + 1] * step),
                                                 "<f4").reshape(-1, n_chan)[:, :64].copy(), range(streams))
    return np.concatenate(list(parts)).T


# ---------------------------------------------------------------- the clock of the gait events
def head_acceleration(job):
    """The head accelerometer (channels x_dir, y_dir, z_dir) at 100 Hz over the four walks."""
    st = job["strides"]
    start, stop = max(st.start.min() - 20, 0), min(st.stop.max() + 20, job["duration"] - 0.1)
    a, b = int(start * 500), int(stop * 500)
    step, edges = 4 * job["n_chan"], np.linspace(a, b, 5).astype(int)
    with ThreadPoolExecutor(4) as pool:
        parts = pool.map(lambda k: np.frombuffer(get(job["fdt"]["urls"][0], edges[k] * step, edges[k + 1] * step),
                                                 "<f4").reshape(-1, job["n_chan"])[:, 64:67].copy(), range(4))
    return np.concatenate(list(parts))[::5].astype(float), a / 500


def stride_waveform(acc, t0, st, offset=0.0, rate=0.0, mid=0.0, points=25):
    """Head acceleration of each stride on a common 0 to 100% axis, with the event times moved to
    t + offset + rate * (t - mid). Returns the mean waveform and the locking, the share of the
    variance that the mean waveform explains (1 when every stride is alike, near 0 when the events
    are unrelated to the movement)."""
    s = st[st.time_ok]
    t = s.start.to_numpy()[:, None] + np.arange(points) / points * s.dt.to_numpy()[:, None]
    i = ((t + offset + rate * (t - mid) - t0) * 100).astype(int)
    i = i[(i.min(1) >= 0) & (i.max(1) < len(acc))]
    w = acc[i] - acc[i].mean((0, 1))
    mean = w.mean(0)
    return mean, (mean ** 2).sum() / (w ** 2).mean(0).sum()


def circular_lag(wave, template):
    """Shift, as a fraction of a stride (-0.5 to 0.5), that best aligns a waveform to a template."""
    n = len(wave)
    fit = [np.corrcoef(np.roll(wave, -k, 0).ravel(), template.ravel())[0, 1] for k in range(n)]
    k = int(np.argmax(fit))
    return (k if k <= n // 2 else k - n) / n, fit[k], fit[0]


def fit_clock(acc, t0, st, template):
    """Offset and rate of the gait events' clock against the EEG file's, from the summed locking
    of the four walks, then the phase within the stride from the template of other participants."""
    mid = st.start.mean()
    walks = [st[st.cond == c] for c in CONDS]
    score = lambda o, r: np.mean([stride_waveform(acc, t0, w, o, r, mid, 12)[1] for w in walks])
    grid = [(score(o, r), o, r) for r in np.arange(-0.006, 0.00601, 0.0005) for o in np.arange(-6, 6.01, 0.2)]
    _, o, r = max(grid)
    fine = [(score(u, v), u, v) for v in r + np.arange(-5, 6) * 1e-4 for u in o + np.arange(-6, 7) * 0.1]
    best, o, r = max(fine)
    wave = stride_waveform(acc, t0, st, o, r, mid, 50)[0]
    lag, _, _ = circular_lag(wave, template)
    return {"offset": o + lag * st.dt[st.time_ok].mean(), "rate": r, "mid": mid, "locking": best}


def move(st, clock):
    out = st.copy()
    for col in ("start", "stop"):
        out[col] = st[col] + clock["offset"] + clock["rate"] * (st[col] - clock["mid"])
    return out


# ---------------------------------------------------------------- preprocessing
def fir(x, order, cutoff, kind):
    h = signal.firwin(order + 1, cutoff, window="hamming", pass_zero=(kind == "low"), fs=FS)
    pad = order // 2
    ext = np.concatenate([np.repeat(x[:, :1], pad, 1), x, np.repeat(x[:, -1:], pad, 1)], axis=1)
    return signal.oaconvolve(ext, h[None].astype(np.float32), mode="valid", axes=1).astype(np.float32)


def highpass(x, passband):
    """EEGLAB's pop_eegfiltnew: cut-off half the transition band below the passband edge."""
    order, cutoff = {0.2: (4126, 0.1), 1: (826, 0.5), 2: (414, 1.0)}[passband]
    return fir(x, order, cutoff, "high")


def spline(pos_from, pos_to):
    from mne.channels.interpolation import _make_interpolation_matrix
    return _make_interpolation_matrix(pos_from, pos_to, alpha=1e-5)


def bad_channels(x, pos, rng, broken=0.5):
    """clean_rawdata 2.3: flat for 5 s, RANSAC correlation below 0.8 in more than `broken` of the
    windows, line noise above 4 SD. Returns the rejected channels, each channel's share of windows
    below 0.8, and its line-noise z."""
    flat = np.array([max((len(m) for m in re.findall(b"\x01+", (np.abs(np.diff(c)) < 20 * np.finfo(np.float32).eps)
                                                    .astype(np.uint8).tobytes())), default=0) > 5 * FS for c in x])
    h = signal.firwin2(101, [0, 90 / FS, 100 / FS, 1], [1, 1, 0, 0])
    low = signal.oaconvolve(x, np.convolve(h, h[::-1])[None].astype(np.float32), mode="same", axes=1)
    mad = lambda a: np.median(np.abs(a - np.median(a, -1, keepdims=True)), -1)
    noise = mad(x - low) / np.maximum(mad(low), 1e-12)
    z = (noise - np.median(noise)) / (1.4826 * np.median(np.abs(noise - np.median(noise))))
    n, size, win = len(x), int(round(0.25 * len(x))), 5 * FS
    projectors = np.zeros((50, n, n), np.float32)
    for k in range(50):
        pick = rng.choice(n, size, replace=False)
        projectors[k][:, pick] = spline(pos[pick], pos)
    n_win = low.shape[1] // win
    flagged = np.zeros((n, n_win), bool)
    for w in range(n_win):
        s = low[:, w * win:(w + 1) * win]
        guess = np.partition(projectors @ s, 24, axis=0)[24]
        r = (s * guess).sum(1) / np.sqrt((s ** 2).sum(1) * (guess ** 2).sum(1) + 1e-20)
        flagged[:, w] = r < 0.8
    return flat | (flagged.mean(1) > broken) | (z > 4), flagged.mean(1), z


def clean_channels_port(x, pos, rng):
    """clean_channels.m of clean_rawdata 2.3 (commit d79d2c8) line by line, with its own filter design
    (design_fir.m) and spline (sphericalSplineInterpolate.m), to check bad_channels. Returns the share
    of windows below 0.8 and the line-noise z of each channel."""
    from scipy.interpolate import PchipInterpolator

    def legendre_sum(c):
        before, now, total = np.ones_like(c), c.copy(), 3 * c / 2 ** 4.
        for n in range(2, 501):
            before, now = now, ((2 * n - 1) * c * now - (n - 1) * before) / n
            total += (2 * n + 1) * now / (n * n + n) ** 4.
        return total / (4 * np.pi)

    def spherical(src, dest):
        n = len(src)
        c = np.ones((n + 1, n + 1))
        c[:n, :n], c[n, n] = legendre_sum(src @ src.T) + 1e-5 * np.eye(n), 0
        return np.column_stack([legendre_sum(dest @ src.T), np.ones(len(dest))]) @ np.linalg.pinv(c)[:, :n]
    x, n, nfft, win = x.astype(float), len(x), 512, 5 * FS
    h = PchipInterpolator(np.round(np.array([0, 90 / FS, 100 / FS, 1]) * nfft), [1, 1, 0, 0])(np.arange(nfft + 1))
    h = h * np.exp(-50j * np.pi * np.arange(nfft + 1) / nfft)
    h = np.fft.ifft(np.concatenate([h, h[-2:0:-1].conj()])).real[:101] * np.hamming(101)
    low = signal.oaconvolve(x, np.convolve(h, h[::-1])[None], "same", axes=1)
    mad = lambda a: np.median(np.abs(a - np.median(a, -1, keepdims=True)), -1)
    noise = mad(x - low) / mad(low)
    z = (noise - np.median(noise)) / (1.4826 * mad(noise))
    p = np.zeros((50, n, n))
    for k in range(50):
        pick = rng.choice(n, int(round(0.25 * n)), replace=False)
        p[k][:, pick] = spherical(pos[pick], pos)
    starts = range(0, x.shape[1] - win, win)
    below = np.zeros(n)
    for a in starts:
        s = low[:, a:a + win]
        y = np.sort(p @ s, axis=0)[24]
        below += (s * y).sum(1) / np.sqrt((s ** 2).sum(1) * (y ** 2).sum(1)) < 0.8
    return below / len(starts), z


def compare_asr(x, calibration, a, b, cutoff=20):
    """`asr` against asrpy's own processing loop on samples a to b, same calibration and step."""
    from asrpy import asr_calibrate, asr_process
    m, t = asr_calibrate(calibration.astype(float), FS, cutoff=cutoff)
    seg = x[:, a:b]
    mine = asr(seg, calibration, cutoff)[0].astype(float)
    ref = asr_process(np.concatenate([seg, 2 * seg[:, -1:] - seg[:, -2:-2 - FS // 4:-1]], 1).astype(float), FS, m, t,
                      stepsize=FS // 4, mem_splits=1)
    ref = ref[:, FS // 4:][:, :b - a]
    cut = slice(FS, ref.shape[1] - FS)                      # the first second holds the filter's start
    r = [np.corrcoef(u, v)[0, 1] for u, v in zip(mine[:, cut], ref[:, cut])]
    rms = lambda q: np.sqrt((q[:, cut] ** 2).mean())
    return {"r, median": np.median(r), "r, lowest channel": min(r), "rms difference / rms of what ASR removed": rms(mine - ref) / rms(seg[:, :ref.shape[1]] - ref)}


def asr(x, calibration, cutoff=20):
    """Artifact subspace reconstruction (clean_asr 2.3), calibrated on the standing baseline."""
    from asrpy import asr_calibrate
    from asrpy.asr import yulewalk_filter
    m, t = asr_calibrate(calibration.astype(float), FS, cutoff=cutoff)
    c, n = x.shape
    win, look, step = FS // 2, FS // 4, FS // 4
    ext = np.concatenate([x, 2 * x[:, -1:] - x[:, -2:-2 - look:-1]], axis=1).astype(float)
    filtered = yulewalk_filter(ext, FS)[0]
    out, floor = x.copy(), np.arange(c) + 1 < c - round(0.66 * c)
    last, last_trivial, begin, changed = np.eye(c), True, 0, 0
    for end in range(step, n + step, step):
        end = min(end, n)
        if end <= begin:
            break
        seg = filtered[:, max(0, end + look - win):end + look]
        d, v = np.linalg.eigh(seg @ seg.T / seg.shape[1])
        keep = (d < ((t @ v) ** 2).sum(0)) | floor
        trivial = keep.all()
        r = np.eye(c) if trivial else m @ np.linalg.pinv(keep[:, None] * (v.T @ m)) @ v.T
        if not (trivial and last_trivial):
            blend = (1 - np.cos(np.pi * np.arange(1, end - begin + 1) / (end - begin))) / 2
            out[:, begin:end] = blend * (r @ x[:, begin:end]) + (1 - blend) * (last @ x[:, begin:end])
            changed += end - begin
        begin, last, last_trivial = end, r, trivial
    return out, changed / n


def zapline(x, line=50, chunk=150):
    """Line-noise removal after zapline plus: in each chunk, spatial filters (DSS) that maximise
    power at 50 Hz in what a one-period smoother leaves; components beyond 3 SD of the scores are
    removed (at least 1, at most a fifth)."""
    out, edges = x.copy(), np.linspace(0, x.shape[1], max(1, x.shape[1] // (chunk * FS)) + 1).astype(int)
    period, removed = FS // line, []
    for a, b in zip(edges[:-1], edges[1:]):
        s = x[:, a:b].astype(float)
        smooth = signal.oaconvolve(np.pad(s, ((0, 0), (period // 2, period // 2)), "edge"),
                                   np.ones((1, period)) / period, "valid", axes=1)
        res = s - smooth
        spectrum = sfft.rfft(res, axis=1)
        f = sfft.rfftfreq(res.shape[1], 1 / FS)
        narrow = sfft.irfft(spectrum * (np.abs(f - line) < 0.25), res.shape[1], axis=1)
        d, v = np.linalg.eigh(res @ res.T)
        good = d > d.max() * 1e-9
        white = v[:, good] / np.sqrt(d[good])
        score, u = np.linalg.eigh(white.T @ (narrow @ narrow.T) @ white)
        score, w = score[::-1], (white @ u)[:, ::-1]
        n = 0
        while n < len(x) // 5 and score[n] > score[n:].mean() + 3 * score[n:].std():
            n += 1
        n = max(n, 1)
        noise = w[:, :n].T @ res
        out[:, a:b] = smooth + res - (res @ noise.T) @ np.linalg.inv(noise @ noise.T) @ noise
        removed.append(n)
    return out, removed


def average_reference(x):
    """fullRankAveRef 0.10: the (zero) online reference counts as a channel in the mean."""
    return x - x.sum(0, keepdims=True) / (len(x) + 1)


def joint_probability(e):
    """EEGLAB's jointprob: minus the summed log density (1000 bins) of an epoch, as z over epochs."""
    lo, hi = e.min(), e.max()
    idx = np.minimum(((e - lo) / (hi - lo) * 1000).astype(int), 999)
    p = np.bincount(idx.ravel(), minlength=1000) / idx.size
    j = -np.log(p[idx]).sum(1)
    return (j - j.mean()) / j.std(ddof=1)


def iclabel(raw, ica):
    """The IClabel network (ONNX copy in mne-icalabel); two threads that do not spin while idle."""
    from importlib.resources import files

    import onnxruntime as ort
    from mne_icalabel.iclabel import get_iclabel_features
    from mne_icalabel.iclabel.network.onnx import _format_input_for_onnx
    from mne_icalabel.iclabel.network.utils import _format_input
    options = ort.SessionOptions()
    options.intra_op_num_threads, options.inter_op_num_threads = 2, 1
    options.add_session_config_entry("session.intra_op.allow_spinning", "0")
    options.log_severity_level = 3
    net = ort.InferenceSession(files("mne_icalabel.iclabel.network") / "assets" / "ICLabelNet.onnx", options)
    topo, psd, auto = _format_input_for_onnx(*_format_input(*get_iclabel_features(raw, ica)))
    return net.run(None, {"topo": topo, "psds": psd, "autocorr": auto})[0]


def warm_start(unmix, back):
    """An earlier unmixing matrix expressed in a new whitened space (components by dimensions)."""
    from scipy.linalg import null_space, qr
    w = unmix @ back
    n = back.shape[1]
    w = w / np.linalg.norm(w, axis=1, keepdims=True)
    if len(w) > n:
        w = w[np.sort(qr(w.T, pivoting=True)[2][:n])]
    return np.concatenate([w, null_space(w).T]) if len(w) < n else w


def decompose(x, n_comp, passband, labels, start=None):
    """ICA on clean 1-s epochs of a high-passed copy; returns unmixing, maps and IClabel output.
    `start` is an unmixing matrix to begin from, which saves iterations; without it the ICA begins
    at the whitened axes, so nothing here is random."""
    import mne
    from picard import picard
    mne.set_log_level("ERROR")
    h = highpass(x, passband)
    n_ep = h.shape[1] // FS
    e = h[:, :n_ep * FS].reshape(len(h), n_ep, FS)
    e = e[:, (np.abs(e) <= 350).all(axis=(0, 2))]
    local = np.array([joint_probability(c) for c in e])
    glob = joint_probability(e.transpose(1, 0, 2).reshape(e.shape[1], -1))
    ok = (np.abs(local) <= 3).all(0) & (np.abs(glob) <= 3)
    train = e[:, ok].reshape(len(x), -1).astype(float)
    del h, e
    train -= train.mean(1, keepdims=True)
    d, v = np.linalg.eigh(train @ train.T / train.shape[1])
    d, v = d[::-1][:n_comp], v[:, ::-1][:, :n_comp]
    white, back = (v / np.sqrt(d)).T, v * np.sqrt(d)
    w0 = np.eye(n_comp) if start is None else warm_start(start, back)
    with warnings.catch_warnings(record=True) as said:
        warnings.simplefilter("always")
        settings = dict(whiten=False, centering=False, ortho=False, extended=True, tol=1e-3,
                        return_n_iter=True)
        # first on every fifth sample, to come near the optimum cheaply, then on all of them
        z = white @ train
        w0, n_first = picard(z[:, ::5].copy(), w_init=w0, max_iter=300, **settings)[1::2]
        said.clear()
        w, n_iter = picard(z, w_init=w0, max_iter=100, **settings)[1::2]
        left = [float(re.search(r"gradient norm : (\S+?)\.? ", str(m.message))[1]) for m in said if "did not converge" in str(m.message)]
        del z
        unmix = w @ white
        unmix /= (unmix @ train).std(1, keepdims=True)
        train = train[:, :60 * FS].copy()
        # an mne ICA object with this solution, for the IClabel features
        info = mne.create_info(labels, FS, "eeg")
        info.set_montage("standard_1005")
        raw = mne.io.RawArray(x * 1e-6, info).set_eeg_reference("average")
        ica = mne.preprocessing.ICA(n_comp, method="picard", max_iter=1,
                                    fit_params=dict(ortho=False, extended=True, w_init=np.eye(n_comp)))
        ica.fit(mne.io.RawArray(train * 1e-6, info))
        ica.pca_components_ = np.linalg.svd(back, full_matrices=False)[0].T
        ica.n_components_ = n_comp
        ica.pre_whitener_ = np.ones_like(ica.pre_whitener_)
        ica.pca_mean_ = np.zeros(ica.pca_components_.shape[1])
        ica.unmixing_matrix_ = unmix * 1e6 @ ica.pca_components_.T
        ica.mixing_matrix_ = np.linalg.pinv(ica.unmixing_matrix_)
        proba = iclabel(raw, ica)
    return {"unmix": unmix, "maps": np.linalg.pinv(unmix), "proba": proba, "n_iter": (n_first, n_iter),
            "gradient": left[0] if left else None,  # None: below the tolerance of 0.001
            "epochs": n_ep, "epochs_used": int(ok.sum())}


# ---------------------------------------------------------------- time-frequency
def wavelets(n):
    """Transforms of Brainstorm's complex Morlet wavelets, central frequency 1 Hz, FWHM log2(f) s."""
    t = np.fft.fftfreq(n, 1 / n) / FS
    sigma = np.log2(FREQS) / FREQS / np.sqrt(8 * np.log(2))
    w = np.exp(-t ** 2 / (2 * sigma[:, None] ** 2)) * np.exp(2j * np.pi * FREQS[:, None] * t)
    return sfft.fft(w / np.abs(w).sum(1, keepdims=True), axis=1).astype(np.complex64)


def magnitude(x, w):
    """Channels in chunks: |TF| of one channel (frequencies by samples)."""
    n = w.shape[1]
    return np.abs(sfft.ifft(sfft.fft(x.astype(np.complex64), n) * w, axis=1))[:, :len(x)]


def gait_ersp(x, t0, stand, segments, st, rules, peak, center=True):
    """Mean |TF| per condition over the kept strides, and over standing.

    x: 64 by samples from time t0. peak: largest absolute amplitude per sample, before the channel mean
    is subtracted (`center`, as the code does before the wavelets). rules: name -> (threshold, margin in s, stride column of st).
    Returns for each rule the dB change to standing, per condition and for all strides together, as
    points by channels by frequencies, and the numbers of strides kept. The code's average with
    rows of zeros is the same map lowered by 20 log10(kept / detected)."""
    if center:
        x = x - x.mean(0, keepdims=True)
    ix = lambda t: int(round((t - t0) * FS))
    a, b = ix(stand[0]), ix(stand[1])
    n_sfft = sfft.next_fast_len(b - a + 2 * FS)
    ws = wavelets(n_sfft)
    names = list(rules)

    def bad(thr, margin):
        flag = peak > thr
        return np.convolve(flag, np.ones(2 * int(margin * FS) + 1), "same") > 0.5 if margin else flag
    masks = {r: bad(*rules[r][:2]) for r in names}
    stand_w = np.array([~masks[r][a + 10:b - 10] for r in names], np.float32)
    rest = np.zeros((len(names), len(x), len(FREQS)))
    for c in range(len(x)):
        m = magnitude(x[c, a:b], ws)[:, 10:b - a - 10]
        rest[:, c] = (stand_w @ m.T) / stand_w.sum(1, keepdims=True)
    total = np.zeros((len(names), len(CONDS), 100, len(x), len(FREQS)))
    count = np.zeros((len(names), len(CONDS)), int)
    for k, cond in enumerate(CONDS):
        s = st[st.cond == cond]
        lo, hi = ix(segments[cond][0]) - FS, ix(segments[cond][1]) + FS
        e0 = np.array([ix(v) for v in s.start]) - lo
        length = np.array([ix(v) for v in s.stop]) - lo - e0
        cum = {r: np.concatenate([[0], np.cumsum(masks[r][lo:hi])]) for r in names}
        keep = np.array([s[rules[r][2]].to_numpy() & (cum[r][e0 + length] - cum[r][e0] == 0) for r in names])
        count[:, k] = keep.sum(1)
        used = keep.any(0)
        if not used.any():
            continue
        pos = e0[used, None] + np.arange(100) * length[used, None] / 100
        i0 = pos.astype(int)
        frac, weight = (pos - i0).astype(np.float32), keep[:, used].astype(np.float32)
        w = wavelets(sfft.next_fast_len(hi - lo + 2 * FS))
        for c in range(len(x)):
            m = magnitude(x[c, lo:hi], w)
            for f in range(len(FREQS)):
                mf = m[f]
                total[:, k, :, c, f] = weight @ (mf[i0] * (1 - frac) + mf[i0 + 1] * frac)
    out = {}
    for r, name in enumerate(names):
        with np.errstate(divide="ignore", invalid="ignore"):
            db = 20 * np.log10(total[r] / count[r][:, None, None, None] / rest[r])
            all_ = 20 * np.log10(total[r].sum(0) / count[r].sum() / rest[r])
        out[name] = {"cond": db.astype(np.float32), "all": all_.astype(np.float32), "kept": count[r]}
    return out


def make_jobs(files, earlier, distinct, restored, seeds):
    """One job per distinct recording: `distinct` from 1.0.2, `restored` (new name -> name in 1.0.0)."""
    jobs = {}
    for name, (table, subject) in {**{s: (files, s) for s in distinct},
                                   **{n: (earlier, o) for n, o in restored.items()}}.items():
        ev = read_events(recording(table, subject, "events.tsv"))
        el = read_table(recording(files, "sub-001", "electrodes.tsv")).iloc[:64]
        pos = el[["x", "y", "z"]].to_numpy(float)
        fdt = recording(table, subject, "eeg.fdt")
        duration = json.loads(get(recording(table, subject, "eeg.json")["urls"][0]))["RecordingDuration"]
        jobs[name] = {"events": ev, "labels": list(el["name"]), "duration": duration, "fdt": fdt,
                      "pos": pos / np.linalg.norm(pos, axis=1, keepdims=True), "strides": strides(ev),
                      "n_chan": round(fdt["size"] / 4 / 500 / duration), "seeds": seeds,
                      "reseed": name in distinct}
    return jobs


def run_jobs(jobs, workers=3):
    """Process the recordings in parallel, each worker single-threaded; prints progress."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor, as_completed
    out = {}
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), max_tasks_per_child=1) as pool:
        waiting = {pool.submit(process, job): name for name, job in jobs.items()}
        for done in as_completed(waiting):
            name = waiting[done]
            out[name] = done.result()
            print(f"{name} {out[name]['seconds']:.0f} s", flush=True)
    return {k: out[k] for k in jobs}


def process(job):
    """The whole chain for one recording; only small arrays come back."""
    import time

    import numexpr
    from threadpoolctl import threadpool_limits
    numexpr.set_num_threads(1)
    with threadpool_limits(1):
        t_start = time.time()
        ev, labels, pos = job["events"], job["labels"], job["pos"]
        stand = bounds(ev, "standing")
        seg = {c: bounds(ev, k) for c, k in CONDITIONS.items()}
        t0 = ev.onset[ev["name"] == "start_restEEG"].iloc[0] - 60
        end = min(ev.onset.max(), job["duration"] - 0.1)
        x = load_eeg(job["fdt"], job["n_chan"], t0, end)
        t_read = time.time() - t_start
        x = signal.resample_poly(x - x[:, :1], 1, 2, axis=1).astype(np.float32)
        x = fir(highpass(x, 0.2), 56, 67.5, "low")
        draws = job["seeds"] if job.get("reseed", False) else job["seeds"][:1]
        checks = [bad_channels(x, pos, np.random.default_rng(s)) for s in draws]
        bads = [c[0] for c in checks]
        out = {"stand": stand, "segments": seg, "bads": [[labels[i] for i in np.flatnonzero(b)] for b in bads], "t_read": t_read,
               "strides": job["strides"], "versions": {}, "below": checks[0][1], "line_z": checks[0][2]}
        if job.get("compare"):
            out["port"] = clean_channels_port(x, pos, np.random.default_rng(draws[0]))
            i, k = (int((v - t0) * FS) for v in stand)
            a = int((seg["ST uneven"][0] - t0) * FS)
            out["asr_check"] = compare_asr(x[~bads[0]], x[~bads[0]][:, i:k], a, a + 60 * FS)
        done = {}
        for k, bad in enumerate(bads):
            key = bad.tobytes()
            if key in done:
                out.setdefault("reseeded", {})[k] = done[key]
                continue
            res = after_channels(x, bad, job, stand, seg, t0, labels, pos, k == 0,
                                 None if k == 0 else out["ica"]["unmix"])
            done[key] = {v: res["versions"][v]["350"] for v in ("main", "raw")}
            if k == 0:
                out.update(res)
            else:
                out.setdefault("reseeded", {})[k] = done[key]
        out["seconds"] = time.time() - t_start
        return out


def after_channels(x, bad, job, stand, seg, t0, labels, pos, full, start=None):
    good = ~bad
    n_comp = 64 - int(bad.sum()) - 1
    fill = spline(pos[good], pos[bad]) if bad.any() else None

    def finish(y):
        z = np.empty((64, y.shape[1]), np.float32)
        z[good] = y
        if bad.any():
            z[bad] = fill @ y
        return average_reference(z)
    peak = lambda y: np.abs(y).max(0)
    st = job["strides"]
    out = {"versions": {}, "n_bad": int(bad.sum())}
    a, b = int((stand[0] - t0) * FS), int((stand[1] - t0) * FS)
    y, out["asr_changed"] = asr(x[good], x[good][:, a:b])
    zap, out["zap_removed"] = zapline(y)
    ref = {"zap": finish(zap)}
    main_rules = {"350": (350, 0, "plausible"), "300+-1s": (300, 1, "code_ok")}
    ica = decompose(ref["zap"], n_comp, 1, labels, start)
    eye = ica["proba"][:, 2] > 0.9

    def clean(data, dec, drop):
        return (dec["maps"][:, ~drop] @ (dec["unmix"][~drop] @ data)).astype(np.float32)
    z = clean(ref["zap"], ica, eye)
    raw = finish(x[good])
    raw_rules = {"350": (350, 0, "plausible"), "600": (600, 0, "plausible"), "600+-1s": (600, 1, "code_ok")}
    one = {"350": (350, 0, "plausible")}
    out["versions"]["main"] = gait_ersp(z, t0, stand, seg, st, main_rules if full else one, peak(z))
    out["versions"]["raw"] = gait_ersp(raw, t0, stand, seg, st, raw_rules if full else one, peak(raw))
    if not full:
        return out
    alt = job.get("alt_strides")  # a second set of gait events for the same recording
    if alt is not None:
        out["versions"]["main_alt"] = gait_ersp(z, t0, stand, seg, alt, main_rules, peak(z))
        out["versions"]["raw_alt"] = gait_ersp(raw, t0, stand, seg, alt, raw_rules, peak(raw))
    del raw
    out["ica"] = ica
    out["eye"] = eye
    p = ica["proba"]
    for name, drop in {"A": p[:, 0] < 0.7, "B": (p[:, 2] >= 0.9) | (p[:, 1] >= 0.9)}.items():
        z = clean(ref["zap"], ica, drop)
        out["versions"][name] = gait_ersp(z, t0, stand, seg, st, one, peak(z))
    if job.get("keep_sources", True):
        span = {"stand": stand, **seg}
        act = ica["unmix"] @ ref["zap"]
        out["sources"] = {k: act[:, int((v[0] - t0 - 1) * FS):int((v[1] - t0 + 1) * FS)].astype(np.float32)
                          for k, v in span.items()}
        out["t_sources"] = {k: v[0] - 1 for k, v in span.items()}
        out["features"] = component_features(act, st, t0)
    dec = decompose(ref["zap"], n_comp, 2, labels, ica["unmix"])
    drop = dec["proba"][:, 2] > 0.9
    z = clean(ref["zap"], dec, drop)
    out["versions"]["hp2"] = gait_ersp(z, t0, stand, seg, st, one, peak(z))
    plain = finish(y)
    dec = decompose(plain, n_comp, 2, labels, dec["unmix"])
    drop = dec["proba"][:, 2] > 0.9
    z = clean(plain, dec, drop)
    out["versions"]["nozap"] = gait_ersp(z, t0, stand, seg, st, main_rules, peak(z))
    out["code_components"] = (n_comp, int(drop.sum()))
    if alt is not None:
        out["versions"]["nozap_alt"] = gait_ersp(z, t0, stand, seg, alt, main_rules, peak(z))
    return out


def component_features(act, st, t0):
    """Per component, for the clustering of pipelines C and D: gait ERP (0 to 1.2 s after RHS, epoch
    mean subtracted, 3 to 25 Hz) and log spectrum from 3 to 25 Hz (supplement, section 1.3)."""
    sos = signal.butter(4, [3, 25], "band", fs=FS, output="sos")
    s = st[st.order_ok]
    first = np.array([int(round((v - t0) * FS)) for v in s.start])
    n = int(1.2 * FS)
    first = first[first + n < act.shape[1]]
    e = np.stack([act[:, i:i + n] for i in first], 1)
    e = e - e.mean(2, keepdims=True)
    glob = joint_probability(e.transpose(1, 0, 2).reshape(e.shape[1], -1))
    local = np.array([joint_probability(c) for c in e])
    e = e[:, (np.abs(glob) <= 3) & (np.abs(local) <= 3).all(0)] if (
        ((np.abs(glob) <= 3) & (np.abs(local) <= 3).all(0)).sum() > 20) else e[:, np.abs(glob) <= 3]
    erp = signal.sosfiltfilt(sos, e.mean(1), axis=1)[:, ::3]
    f, p = signal.welch(e, FS, nperseg=n, axis=2)
    keep = (f >= 3) & (f <= 25)
    return {"erp": erp, "spec": 10 * np.log10(p.mean(1)[:, keep]), "epochs": e.shape[1]}


# ---------------------------------------------------------------- group measures
def spca(all_, conds):
    """Spectral PCA (specPCAdenoising.m): the first eigenvector of the frequency covariance, over
    channels, of the time-averaged ERSP of all conditions is removed from every map."""
    d, v = np.linalg.eigh(np.cov(all_.mean(0), rowvar=False))
    first = v[:, [np.argmax(d)]]
    strip = lambda m: m - (m @ first) @ first.T
    return strip(all_), np.array([strip(m) for m in conds])


def gpm(ersp):
    return ersp - ersp.mean(axis=-3, keepdims=True)


def footprint(ersp, labels):
    """Features B to F of the footprint code (gaitEEGfootprint_lite); ersp points x chan x freq."""
    ix = lambda names: [labels.index(n) for n in names]
    lat = np.isin(np.arange(64), ix(LATERAL))
    r = np.corrcoef(ersp.mean(1).T)[np.triu_indices(ersp.shape[2], 1)]
    b = np.tanh(np.arctanh(np.clip(r, -1 + 1e-12, 1 - 1e-12)).mean()) ** 2
    plus = np.where(ersp < 0, np.nan, ersp)
    c = np.nanmean(plus[:, lat]) / np.nanmean(plus[:, ~lat])
    part = lambda p, n: np.nansum(plus[np.ix_(p, ix(n))])
    d = (part(RHS_PNTS, NECK_L) + part(LHS_PNTS, NECK_R)) / (part(LHS_PNTS, NECK_L) + part(RHS_PNTS, NECK_R))
    double = ersp[np.concatenate([RHS_PNTS, LHS_PNTS])].sum()
    return np.array([b, c, d, double / (ersp.sum() - double), ersp.mean()])


def dipoles(maps, labels, step=0.006):
    """Best equivalent dipole of each scalp map: grid search in a three-shell sphere fitted to the
    standard 10-05 positions (pipelines C and D fit in a BEM). Returns MNI-like coordinates in mm and
    the residual variance."""
    import mne
    mne.set_log_level("ERROR")
    info = mne.create_info(labels, FS, "eeg")
    montage = mne.channels.make_standard_montage("standard_1005")
    info.set_montage(montage)
    sphere = mne.make_sphere_model("auto", "auto", info, relative_radii=(0.88, 0.92, 1.0),
                                   sigmas=(0.33, 0.0042, 0.33))
    radius, centre = 0.88 * sphere["layers"][-1]["rad"] - 0.004, sphere["r0"]
    axis = np.arange(-0.1, 0.1, step)
    grid = np.array(np.meshgrid(axis, axis, axis, indexing="ij")).reshape(3, -1).T
    grid = grid[np.linalg.norm(grid, axis=1) < radius] + centre
    src = mne.setup_volume_source_space(pos=dict(rr=grid, nn=np.tile([0, 0, 1.0], (len(grid), 1))))
    fwd = mne.make_forward_solution(info, trans=None, src=src, bem=sphere, meg=False, mindist=0)
    lead = fwd["sol"]["data"].reshape(64, len(grid), 3).transpose(1, 0, 2)
    lead = lead - lead.mean(1, keepdims=True)
    q = np.linalg.qr(lead)[0]
    m = maps - maps.mean(0)
    m = m / np.linalg.norm(m, axis=0)
    rv = 1 - ((q.transpose(0, 2, 1) @ m) ** 2).sum(1)
    best = rv.argmin(0)
    back = mne.transforms.invert_transform(mne.channels.compute_native_head_t(montage))
    return 1000 * mne.transforms.apply_trans(back, grid[best]), rv.min(0)


def talairach(mni):
    """Brett's mni2tal, the piecewise linear transform EEGLAB uses."""
    up = np.array([[.99, 0, 0], [0, .9688, .0460], [0, -.0485, .9189]])
    down = np.array([[.99, 0, 0], [0, .9688, .0420], [0, -.0485, .8390]])
    return np.where(mni[:, 2:] >= 0, mni @ up.T, mni @ down.T)


def cluster_maps(job):
    """ERSPs of a participant's components in the best cluster: projected to the 64 channels and
    summed (for the footprint), and each component's own (for the cluster GPM). With `channels_only`
    the first alone."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        src, begin = job["sources"], job["t_sources"]
        t0 = min(begin.values())
        n = max(int((begin[k] - t0) * FS) + v.shape[1] for k, v in src.items())
        act = np.zeros((job["maps"].shape[1], n), np.float32)
        for k, v in src.items():
            i = int((begin[k] - t0) * FS)
            act[:, i:i + v.shape[1]] = v
        rule, stand, seg = {"350": (350, 0, "plausible")}, job["stand"], job["segments"]
        x = (job["maps"] @ act).astype(np.float32)
        if job.get("channels_only"):
            return gait_ersp(x, t0, stand, seg, job["strides"], rule, np.abs(x).max(0))["350"]["all"]
        own = gait_ersp(act, t0, stand, seg, job["strides"], rule, np.abs(x).max(0), center=False)["350"]["all"]
        if len(act) == 1:  # one component: its change from standing is the same at every channel
            chan = np.repeat(own, 64, axis=1)
        else:
            chan = gait_ersp(x, t0, stand, seg, job["strides"], rule, np.abs(x).max(0))["350"]["all"]
        return chan, own


def cluster_job(args):
    blocks, xyz, rv, subject, seed = args
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        return repeated_clustering(blocks, xyz, rv, subject, np.random.default_rng(seed))


def pool_map(f, jobs, workers=3):
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as pool:
        return list(pool.map(f, jobs))


def repeated_clustering(blocks, xyz, rv, subject, rng, n_rep=1000, k=50, roi=(-1, -26, 62)):
    """Repetitive clustering (supplement, section 1.3). blocks: component arrays with their weights,
    each reduced to at most 10 principal components and scaled to unit variance of the first; k-means with 50
    clusters, outliers beyond 3 SD of the distances to the centroid; each solution's cluster nearest
    the region of interest is scored by the weights 3, -1, -1, -1, -2, -1."""
    from sklearn.cluster import KMeans
    parts = []
    for data, weight in blocks:
        u, d, _ = np.linalg.svd(data - data.mean(0), full_matrices=False)
        pc = (u * d)[:, :min(10, data.shape[1])]
        parts.append(weight * pc / pc[:, 0].std())
    z = np.concatenate(parts, 1)
    solutions = []
    for _ in range(n_rep):
        fit = KMeans(k, n_init=1, max_iter=100, random_state=int(rng.integers(2 ** 31))).fit(z)
        dist = np.linalg.norm(z - fit.cluster_centers_[fit.labels_], axis=1)
        inside = dist <= dist.mean() + 3 * dist.std()
        centres = np.array([xyz[inside & (fit.labels_ == j)].mean(0) if (inside & (fit.labels_ == j)).any()
                            else [1e3] * 3 for j in range(k)])
        j = np.linalg.norm(centres - roi, axis=1).argmin()
        m = np.flatnonzero(inside & (fit.labels_ == j))
        n_sub = len(set(subject[m]))
        solutions.append((m, [n_sub, len(m) / n_sub, ((xyz[m] - centres[j]) ** 2).sum(1).mean(),
                              rv[m].mean(), np.linalg.norm(centres[j] - roi)]))
    q = np.array([s[1] for s in solutions])
    dev = q - np.median(q, 0)
    maha = np.sqrt(np.maximum((dev @ np.linalg.pinv(np.cov(q, rowvar=False)) * dev).sum(1), 0))
    q = np.column_stack([q, maha])
    spread = q.std(0)
    score = ((q - q.mean(0)) / np.where(spread > 0, spread, 1)) @ np.array([3, -1, -1, -1, -2, -1])
    best = score.argmax()
    return solutions[best][0], q[best]


def source_model():
    """The authors' Brainstorm inversion kernel (BS_kernel.mat in the analysis code, dSPM with fixed
    orientations, sources by the 64 channels) and the regions of the Desikan-Killiany atlas on the
    same default cortex, from brainstorm3 at a commit of January 2020."""
    from scipy.io import loadmat
    load = lambda url: loadmat(io.BytesIO(get(url)), squeeze_me=True, struct_as_record=False)
    kernel = load(CODE_URL + "BS_kernel.mat")
    cortex = load(BST_URL)
    atlas = next(a for a in cortex["Atlas"] if a.Name == "Desikan-Killiany")
    regions = {s.Label: (s.Region, np.atleast_1d(s.Vertices).astype(int) - 1) for s in atlas.Scouts}
    return kernel, cortex, regions


def cluster_test(diff, rng, n_perm=4000, alpha=0.05):
    """Cluster-based permutation test of paired differences (units x freq x points): dependent-samples
    t, two-sided cluster-forming p 0.05, maximum summed t, sign flips, two-sided p (criterion of
    gpm-terrain-effect). The released code instead compares the p of one tail, half of this one, with
    0.05, since EEGLAB 2020.0 sets correcttail = 'alpha' (statcondfieldtrip.m), FieldTrip then leaves p
    undoubled, and plot_ERSP_stats.m thresholds that p. Returns the t map and the clusters, smallest p first."""
    from scipy import ndimage, stats
    n = len(diff)
    crit = stats.t.ppf(1 - alpha / 2, n - 1)
    flat = diff.reshape(n, -1).astype(np.float64)
    ss = (flat ** 2).sum(0)

    def tmaps(signs):
        m = signs @ flat / n
        return m / np.sqrt((ss / n - m ** 2) / (n - 1))

    def sums(tm):
        """Label the clusters of a stack of maps at once: points join within a map, never across."""
        res = []
        for sgn in (1, -1):
            lab, k = ndimage.label(sgn * tm > crit, structure=[np.zeros((3, 3)), [[0, 1, 0], [1, 1, 1], [0, 1, 0]],
                                                               np.zeros((3, 3))])
            res.append((lab, np.bincount(lab.ravel(), tm.ravel(), k + 1)[1:]))
        return res
    shape = diff.shape[1:]
    t = tmaps(np.ones((1, n)))[0].reshape(shape)
    signs = rng.choice([-1.0, 1.0], size=(n_perm, n))
    null = np.zeros((n_perm, 2))
    for start in range(0, n_perm, 500):
        tm = tmaps(signs[start:start + 500]).reshape(-1, *shape)
        for side, (lab, values) in enumerate(sums(tm)):
            owner = np.zeros(len(values), int)  # the map each cluster is in
            owner[lab[lab > 0] - 1] = np.nonzero(lab)[0]
            np.maximum.at(null[start:, side], owner, np.abs(values))
    null[:, 1] *= -1
    out = []
    for side, (lab, values) in enumerate(sums(t[None])):
        for k, v in enumerate(values):
            hits = (null[:, 0] >= v).sum() if side == 0 else (null[:, 1] <= v).sum()
            out.append({"p": min(1.0, 2 * (hits + 1) / (n_perm + 1)), "sum_t": v, "mask": lab[0] == k + 1})
    return t, sorted(out, key=lambda c: (c["p"], -abs(c["sum_t"])))


def rm_anova(table):
    """2 x 2 repeated measures ANOVA from participants x [ST even, DT even, ST uneven, DT uneven].
    With two levels per factor each effect is a paired t-test, F = t squared."""
    from scipy import stats
    y = np.asarray(table, float)
    n = len(y)
    out = {}
    for name, w in {"terrain": [.5, .5, -.5, -.5], "task": [.5, -.5, .5, -.5],
                    "interaction": [1, -1, -1, 1]}.items():
        d = y @ np.array(w)
        t = d.mean() / (d.std(ddof=1) / np.sqrt(n))
        out[name] = {"F": t ** 2, "df": n - 1, "p": 2 * stats.t.sf(abs(t), n - 1),
                     "eta2p": t ** 2 / (t ** 2 + n - 1), "d": d.mean() / d.std(ddof=1)}
    return pd.DataFrame(out).T


# ---------------------------------------------------------------- group samples
def sample(results, tables, members, version="main", rule="350", raw_rule="350", zero_rows=False, seed=0):
    """Group arrays for a list of participants (a name ending in ~ uses the recording's second set of
    gait events). all: cleaned ERSP of all conditions; cond: the same per condition; raw: ERSP
    without attenuation. zero_rows lowers each map by
    20 log10(kept / detected), as the released code's average with rows of zeros does. seed > 0
    takes the run with another random draw in the channel rejection."""
    out = {k: [] for k in ("all", "cond", "raw", "kept", "raw_kept", "detected")}
    for m in members:
        name, alt = m.rstrip("~"), "_alt" if m.endswith("~") else ""
        r = results[name]
        if seed:
            again = r["reseeded"][seed]
            clean, raw = again["main"], again["raw"]
        else:
            clean, raw = r["versions"][version + alt][rule], r["versions"]["raw" + alt][raw_rule]
        n = tables[m].groupby("cond").size().reindex(CONDS).to_numpy()

        def lower(w):
            a, c = w["all"].astype(float), w["cond"].astype(float)
            if zero_rows:
                a = a + 20 * np.log10(w["kept"].sum() / n.sum())
                c = c + 20 * np.log10(w["kept"] / n)[:, None, None, None]
            return a, c
        a, c = spca(*lower(clean))
        out["all"].append(a)
        out["cond"].append(c)
        out["raw"].append(lower(raw)[0])
        out["kept"].append(clean["kept"])
        out["raw_kept"].append(raw["kept"])
        out["detected"].append(n)
    return {k: np.array(v) for k, v in out.items()}
