"""Loading and analysis of OpenNeuro ds005935 (snapshot 1.0.0), the fNIRS data of Li et al. (2020).

Where each parameter comes from
-------------------------------
M1 to M9 and R1 to R7 are the numbered items of the common method at the top of claims/li-2020.yaml,
which cites the paper's Methods ("Data analysis and statistics") and the HOMER functions. The functions
below are ports of these MATLAB functions, read at the commits the claims file names:

- github.com/BUNPC/tCCA-GLM at e51f1b3e6e6a5ce822de237dfaa2b042bbf9c37b: enPruneChannels, hmrIntensity2OD,
  hmrBandpassFilt, hmrOD2Conc, GetExtinctions (spectrum 1), hmrDeconvHRF_DriftSS;
- github.com/BUNPC/Homer3 at a2bdfcf65e932478110cd9abdd4f0d1b773c5217: hmrR_MotionCorrectSplineSG,
  hmrR_tInc_baselineshift_Ch_Nirs, hmrR_MotionCorrectSpline.

hmrIntensity2OD, the motion correction and hmrDeconvHRF_DriftSS were also run themselves in GNU Octave 11.3 (signal 1.4.9, csaps of splines
1.3.5) on sub-6082 run-1, sub-6084 run-3 and sub-6101 run-3. Same samples flagged; signals and HRFs equal to within 1e-11.

Added by this attempt
- R8, stimulus marks. The SNIRF files store -1 in place of 1 for some trials. (a) only trials marked 1, the base:
  the Methods estimate the HRF with hmrDeconvHRF_DriftSS, which uses only marks equal to 1 (`s==1`), and HOMER's
  enStimRejection writes negative marks for trials it excludes; (b) all 35 trials of a run: the Methods report no
  trial exclusion. The first version of this attempt had (b) as its base. The base was changed after the first
  verification round, when the results of both were known.
- R4(c). "Six-order Butterworth" can also mean six poles in the whole band-pass (three per edge).
- Pruning and the short channel's choice are made per run, as HOMER2 processes each run by itself.
- In R6(b), one GLM over the concatenated runs, a channel is out when it fails M1 in any run.
"""
import io
import hashlib
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache

import h5py
import numpy as np
import pandas as pd
import requests
from scipy import linalg, signal, stats

DATASET, VERSION = "ds005935", "1.0.0"
CONDITIONS = ["EasyObservation", "DifficultObservation", "EasyExecution", "DifficultExecution", "Control"]
OS, OC, ES, EC, VC = range(5)     # observation simple/complex, execution simple/complex, visual control
FS = 25.0
N_CH = 60
SHORT = [3, 12, 21, 28, 33, 42, 51, 58]                                  # M7
LONG = [c for c in range(1, N_CH + 1) if c not in SHORT]
ROI = {                                                                   # M7, Table S2
    "R IFG/PMv": [17, 18, 22, 30], "R M1": [27, 29], "R IPL/SMG": [9, 13, 24, 25, 26],
    "R MOG": [4], "R TPJ": [2, 5, 8], "R STS": [7, 10],
    "L IFG/PMv": [35, 38, 39, 54], "L M1": [55, 56], "L IPL/SMG": [44, 47, 57, 59, 60],
    "L MOG": [53], "L TPJ": [48, 49, 52], "L STS": [41, 45],
}
REGIONS = list(ROI)
CONTRASTS = {                                                             # M8: (higher, lower, window)
    "EC-ES": (EC, ES, (2, 8)), "OC-VC": (OC, VC, (7, 10)), "OC-OS": (OC, OS, (6, 12)),
}
TRANGE = (-2, 15)                                                         # M5
N_PRE, N_POST = round(TRANGE[0] * FS), round(TRANGE[1] * FS)
T_HRF = np.arange(N_PRE, N_POST + 1) / FS
EXT = np.array([[415.5, 2141.8], [1008.0, 778.0]]) * 2.303 / 10           # GetExtinctions, 690 and 830 nm, per mm per M
PPF = 6.0                                                                 # M4
DUPLICATE_RUN = "sub-6110_ses-01_task-MirrorNeuron_run-3"                 # run-2 again, cropped (see the notebook)

_ONE_CHANGE = {  # each reading changes one item of the base
    "base": {}, "R4b HOMER2 filter": {"filt": "homer"}, "R4c six poles in all": {"filt": "bp3"},
    "R5b drift order 0": {"drift": 0}, "R6b runs concatenated": {"concat": True},
}
PIPELINES = {(marks, k): dict(o, marks=marks == "marked 1") for marks in ("marked 1", "all trials") for k, o in _ONE_CHANGE.items()}
BASE = ("marked 1", "base")
# A check, not a reading: the base with the trials whose window runs past the end of the run kept, the window cut short.
TAILS = ("marked 1", "cut-off trials kept")
PIPELINES[TAILS] = {"marks": True, "tails": True}


# --- the archive ---------------------------------------------------------------------------------
@lru_cache
def files():
    """The snapshot's files: name -> {size, id, urls}."""
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": q % (DATASET, VERSION)}, timeout=60)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def fetch(url):
    for attempt in range(4):
        try:
            r = requests.get(url, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if attempt == 3:
                raise


def read_text(name):
    return fetch(files()[name]["urls"][0]).decode()


def read_run(info):
    """One run, read into memory. info = (name, snirf file record, events url)."""
    name, rec, ev_url = info
    raw = fetch(rec["urls"][0])
    sha_ok = hashlib.sha256(raw).hexdigest() == rec["id"].split("--")[1]
    ev = pd.read_csv(io.BytesIO(fetch(ev_url)), sep="\t").sort_values("onset").reset_index(drop=True)
    with h5py.File(io.BytesIO(raw)) as h:
        n = h["nirs"]
        d, t = n["data1/dataTimeSeries"][()], n["data1/time"][()]
        ml = [(int(n[f"data1/measurementList{i+1}/sourceIndex"][0]), int(n[f"data1/measurementList{i+1}/detectorIndex"][0]),
               int(n[f"data1/measurementList{i+1}/wavelengthIndex"][0])) for i in range(d.shape[1])]
        src, det = n["probe/sourcePos2D"][()], n["probe/detectorPos2D"][()]
        stim = {k: n[k + "/data"][()] for k in n if k.startswith("stim")}
        aux1 = n["aux1/dataTimeSeries"][()]
        text = lambda v: v.decode() if isinstance(v, bytes) else str(v)
        tags = {k: text(np.ravel(v[()])[0]) for k, v in n["metaDataTags"].items()}
        fields = sorted(k for k in n if not k.startswith("stim")) + sorted("probe/" + k for k in n["probe"])
    mark = np.full(len(ev), np.nan)                       # the SNIRF amplitude of each trial of events.tsv
    for i, c in enumerate(CONDITIONS, 1):
        s = stim[f"stim{i}"]
        for k in np.where(ev.trial_type == c)[0]:
            j = np.argmin(abs(s[:, 0] - ev.onset[k]))
            if abs(s[j, 0] - ev.onset[k]) < 0.05:
                mark[k] = s[j, 2]
    ev["mark"] = mark
    return dict(name=name, sub=name[:8], run=name.split("_")[-1], d=d, t=t, ml=ml, src=src, det=det, ev=ev, aux1=aux1,
                stim=stim, sha_ok=sha_ok, date=tags["MeasurementDate"], tags=tags, fields=fields)


def run_list():
    out = []
    for f in sorted(files()):
        if f.endswith("_nirs.snirf"):
            out.append((f.split("/")[-1].replace("_nirs.snirf", ""), files()[f],
                        files()[f.replace("_nirs.snirf", "_events.tsv")]["urls"][0]))
    return out


# --- M1 to M4 ------------------------------------------------------------------------------------
def level_db(d, factor=20):
    """Channel level in dB: factor * log10 of the mean raw intensity (R2: factor 20 (a) or 10 (b))."""
    return factor * np.log10(np.abs(d).mean(0))


def active(d, factor=20):
    db = level_db(d, factor)
    ok = (db >= 80) & (db <= 140)
    return ok[:N_CH] & ok[N_CH:]                          # either wavelength fails: the channel is out


def lowpass(y, fc):
    """hmrBandpassFilt's low-pass, third order, forwards and backwards."""
    return signal.sosfiltfilt(signal.butter(3, fc, fs=FS, output="sos"), y, axis=0, padlen=9)


def shifts(x):
    """hmrR_tInc_baselineshift_Ch_Nirs for one channel: (True where data are kept, its SNR)."""
    q = lambda v, p: np.quantile(v, p, method="hazen")    # MATLAB's quantile
    n, win, ext = len(x), round(FS), round(12 * FS)
    s1 = lowpass(x, 2)
    s2 = lowpass(s1, 0.5)
    sd = np.lib.stride_tricks.sliding_window_view(s2, win + 1)[:n - win].std(1, ddof=1)
    a, b = q(sd, .25), q(sd, .75)
    bad = np.zeros(n, bool)
    hit = np.where((sd > b + 2 * (b - a)) | (sd < a - 2 * (b - a)))[0]
    bad[np.minimum(hit + 13, n - 1)] = True               # round(25 / 2) = 13 in MATLAB
    grad = np.convolve(s1, [-1, 0, 1])
    a, b = q(grad, .25), q(grad, .75)
    bad |= ((grad > b + 1.5 * (b - a)) | (grad < a - 1.5 * (b - a)))[:n]
    snr = abs(x.mean()) / x.std(ddof=1)
    if not bad.any():
        return np.ones(n, bool), snr
    s = np.concatenate([np.full(ext, s1[0]), s1, np.full(ext, s1[-1])])
    sig = np.ones(len(s), int)
    sig[ext:-ext][bad] = 0
    step = np.diff(sig)
    start, end = np.where(step == -1)[0], np.where(step == 1)[0]
    kind = abs(s[start] - s[end])
    f = lowpass(s, 2)
    lag, moves, ratio = 13, [np.zeros(1)], []             # round(0.5 * 25) = 13 in MATLAB
    for i, j in zip(np.r_[0, end + 1], np.r_[start + 1, len(s)]):
        if j - i > lag:
            moves.append(abs(f[i + lag:j] - f[i:j - lag]))
        if j - i > 3 * FS:
            ratio.append(abs(s[i:j].mean()) / (s[i:j].std(ddof=1) + np.finfo(float).eps))
    thr = np.median(np.concatenate(moves))
    keep = np.ones(len(s), bool)
    for i, j, k in zip(start, end, kind):
        m = j - i
        if k > thr or 0.1 * FS < m < 0.49999 * FS or m > FS:
            keep[i:j + 1] = False
    if len(ratio) > 2:
        snr = np.mean(ratio[1:-1])
    return keep[ext:-ext], snr


def csaps(y, p=0.99):
    """MATLAB's csaps smoothing spline on samples 1/FS apart, evaluated at the samples."""
    n, h = len(y), 1 / FS
    if n < 3:
        return y.copy()
    six = 6 * (1 - p)
    ab = np.zeros((3, n - 2))                             # 6(1-p) Q'Q + p R, upper banded
    ab[2] = six * 6 / h**2 + p * 4 * h
    ab[1, 1:] = -six * 4 / h**2 + p * h
    ab[0, 2:] = six / h**2
    u = linalg.solveh_banded(ab, np.diff(y, 2) / h)
    return y - six * np.diff(np.concatenate([[0, 0], u, [0, 0]]), 2) / h


def spline_correct(dod, keep, p=0.99):
    """hmrR_MotionCorrectSpline for one channel. Indices are MATLAB's (from 1), read through cut()."""
    n = len(dod)
    if keep.all():
        return dod.copy()
    out = dod.copy()
    step = np.diff(keep.astype(int))
    ms, mf = list(np.where(step == -1)[0] + 1), list(np.where(step == 1)[0] + 1)
    mf = mf or [n]
    ms = ms or [1]
    if ms[0] > mf[0]:
        ms = [1] + ms
    if ms[-1] > mf[-1]:
        mf = mf + [n]
    length = [b - a for a, b in zip(ms, mf)]
    cut = lambda a, b: slice(a - 1, b)                    # MATLAB a:b
    wind = lambda m: m if m < 0.3 * FS else int(0.3 * FS) if m < 3 * FS else m // 10
    for a, b in zip(ms, mf):
        if b > a:
            out[cut(a, b - 1)] = dod[cut(a, b - 1)] - csaps(dod[cut(a, b - 1)], p)
    a, b = ms[0], mf[0] - 1                               # first segment
    if ms[0] > 1:
        prev = out[cut(a - wind(ms[0] - 1), a - 1)].mean()
        out[cut(a, b)] += prev - out[cut(a, a + wind(length[0]) - 1)].mean()
    else:
        m = ms[1] - mf[0] + 1 if len(ms) > 1 else n - mf[0] + 1
        nxt = out[cut(b + 1, b + wind(m))].mean()
        out[cut(a, b)] += nxt - out[cut(max(b - wind(length[0]), 1), max(b - 1, 1))].mean()
    for k in range(len(ms) - 1):                          # quiet, then motion
        a, b = mf[k], ms[k + 1] - 1
        m = b - a + 1
        prev = out[cut(a - wind(length[k]), a - 1)].mean()
        out[cut(a, b)] = dod[cut(a, b)] - dod[cut(a, a + wind(m) - 1)].mean() + prev
        a, b = ms[k + 1], mf[k + 1] - 1
        prev = out[cut(a - wind(m), a - 1)].mean()
        out[cut(a, b)] += prev - out[cut(a, a + wind(length[k + 1]) - 1)].mean()
    if mf[-1] < n:                                        # last quiet stretch
        a = mf[-1] - 1
        prev = out[cut(a - wind(length[-1]), a - 1)].mean() if a > 1 else out[0]
        out[cut(a, n)] = dod[cut(a, n)] - dod[cut(a, a + wind(n - a + 1) - 1)].mean() + prev
    return out


def optical_density(d):
    return -np.log(np.abs(d) / np.abs(d).mean(0))         # hmrIntensity2OD


def motion_correct(od, frame_s=10):
    """hmrR_MotionCorrectSplineSG (M2, R3: p 0.99, frame 10 s). od: time x (2 x channels). Returns (od, kept)."""
    n_t, m = od.shape
    keep, snr = np.ones(od.shape, bool), np.zeros(m)
    for c in range(m):
        keep[:, c], snr[c] = shifts(od[:, c])
    for c in range(m // 2):                               # noisy channels are left out of the spline step
        a, b = c, c + m // 2
        if snr[a] < 3 and snr[b] < 3:
            keep[:, [a, b]] = True
        elif snr[a] > 3 and snr[b] < 3:
            keep[:, b] = keep[:, a]
        elif snr[a] < 3 and snr[b] > 3:
            keep[:, a] = keep[:, b]
    ext = round(12 * FS)
    pad = lambda v: np.concatenate([np.repeat(v[:1], ext, 0), v, np.repeat(v[-1:], ext, 0)])
    x, k = lowpass(pad(od), 2), pad(keep)
    x = np.stack([spline_correct(x[:, c], k[:, c]) for c in range(m)], 1)[ext:-ext]
    frame = round(frame_s * FS)
    return signal.savgol_filter(x, frame + 1 - frame % 2, 3, axis=0), keep


def bandpass(y, kind="bp6"):
    """M3, 0.01 to 0.5 Hz. R4: bp6 (a), homer (b), bp3 (c)."""
    if kind == "homer":
        hp = signal.butter(5, 0.01, "high", fs=FS, output="sos")
        return signal.sosfiltfilt(hp, lowpass(y, 0.5), axis=0, padlen=15)
    sos = signal.butter({"bp6": 6, "bp3": 3}[kind], [0.01, 0.5], "bandpass", fs=FS, output="sos")
    return signal.sosfiltfilt(sos, y, axis=0)


def concentration(od, rho):
    """hmrOD2Conc: time x 2 (HbO, HbR) x channels, in M."""
    m = od.shape[1] // 2
    y = np.stack([od[:, :m], od[:, m:]], 1) / (rho * PPF)
    return np.einsum("ij,tjc->tic", np.linalg.inv(EXT), y)


# --- M5 and M6 -----------------------------------------------------------------------------------
def basis():
    n_b = int(TRANGE[1] - TRANGE[0]) - 1
    return np.exp(-(T_HRF[:, None] - (TRANGE[0] + np.arange(1, n_b + 1))) ** 2 / 2)


def design(n_t, ev, marks_only, tails=False):
    """HRF columns of one run and the trials used per condition. tails: keep trials whose window is cut by the end."""
    b, n_b = basis(), basis().shape[1]
    x, used = np.zeros((n_t, 5 * n_b)), np.zeros(5, int)
    for i, c in enumerate(CONDITIONS):
        sel = (ev.trial_type == c) & ((ev.mark == 1) | (not marks_only))
        for k in np.round(ev.onset[sel].values * FS).astype(int):
            if k + N_PRE >= 0 and k + N_POST < n_t:       # as the function: the whole window must fit in the run
                x[k + N_PRE:k + N_POST + 1, i * n_b:(i + 1) * n_b] += b
                used[i] += 1
            elif tails and 0 <= k + N_PRE < n_t:
                x[k + N_PRE:, i * n_b:(i + 1) * n_b] += b[:n_t - k - N_PRE]
                used[i] += 1
    return x, used


def glm(ys, evs, act, drift=3, marks_only=False, tails=False):
    """hmrDeconvHRF_DriftSS by ordinary least squares, over one run or several with a drift for each.
    Returns HRF (condition x HbO/HbR x channel x time, baseline subtracted), trials used, and whether every
    design had full rank."""
    n_b, xs, dr, used = basis().shape[1], [], [], np.zeros(5, int)
    for y, ev in zip(ys, evs):
        x, u = design(len(y), ev, marks_only, tails)
        xs.append(x)
        used += u
        dr.append((np.arange(1, len(y) + 1)[:, None] / len(y)) ** np.arange(drift + 1))
    X, y = np.hstack([np.vstack(xs), linalg.block_diag(*dr)]), np.concatenate(ys)
    cond = used > 0
    X = X[:, np.r_[np.repeat(cond, n_b), np.ones(X.shape[1] - 5 * n_b, bool)]]
    hrf = np.full((5, 2, N_CH, len(T_HRF)), np.nan)
    short = np.array([c - 1 for c in SHORT if act[c - 1]])
    live = np.array([c - 1 for c in LONG if act[c - 1]])
    scale = np.abs(X).max(0)
    Q, R = np.linalg.qr(X / scale)
    full = bool(np.abs(np.diag(R)).min() > 1e-10 * np.abs(np.diag(R)).max())
    clean = lambda v: v - Q @ (Q.T @ v)
    for k in range(2):
        z = stats.zscore(y[:, k], axis=0)
        best = short[np.argmax(z[:, live].T @ z[:, short], 1)]    # the short channel most correlated with each
        s, v = y[:, k][:, best], y[:, k][:, live]
        rs = clean(s)
        gain = (rs * clean(v)).sum(0) / (rs ** 2).sum(0)          # its coefficient in the joint least squares
        beta = linalg.solve_triangular(R, Q.T @ (v - s * gain)) / scale[:, None]
        beta = beta[:cond.sum() * n_b].reshape(cond.sum(), n_b, -1)
        hrf[np.ix_(cond, [k], live)] = np.einsum("tb,cbh->cht", basis(), beta)[:, None]
    return hrf - hrf[..., :-N_PRE].mean(-1, keepdims=True), used, full


def pulses(r):
    """Times of the trigger pulses in aux1, on the clock of the optical data (s from its first sample)."""
    a = r["aux1"]
    return (np.where(np.diff((a > (a.min() + a.max()) / 2).astype(int)) == 1)[0] + 1) / FS


def subject(infos, trigger_times=False):
    """All pipelines for one participant: {pipeline: HRF}, plus what was dropped.
    trigger_times: take each trial's onset from the nearest aux1 pulse, when one is within 1.5 s (a check)."""
    runs = [read_run(i) for i in infos]
    if trigger_times:
        for r in runs:
            up = pulses(r)
            near = np.array([up[np.argmin(abs(up - o))] for o in r["ev"].onset])
            r["ev"]["onset"] = np.where(abs(near - r["ev"].onset) < 1.5, near, r["ev"].onset)
    out, info = {}, []
    for r in runs:
        r["act"] = active(r["d"])
        cols = np.r_[np.where(r["act"])[0], np.where(r["act"])[0] + N_CH]
        od, keep = motion_correct(optical_density(r["d"][:, cols]))
        r["od"] = np.zeros(r["d"].shape)
        r["od"][:, cols] = od
        rho = np.array([np.linalg.norm(r["src"][s - 1] - r["det"][q - 1]) for s, q, w in r["ml"][:N_CH]])
        r["conc"] = {f: concentration(bandpass(r["od"], f), rho) for f in ("bp6", "homer", "bp3")}
        db = level_db(r["d"])
        flagged = np.full(2 * N_CH, np.nan)
        flagged[cols] = 1 - keep.mean(0)
        info.append(dict(name=r["name"], db=np.minimum(db[:N_CH], db[N_CH:]), flagged=np.fmax(flagged[:N_CH], flagged[N_CH:]),
                         excluded=[c + 1 for c in np.where(~r["act"])[0]],
                         excluded_10log=int((~active(r["d"], 10)).sum()), motion=1 - keep.mean(),
                         marks=r["ev"].mark.values, trial_motion=[
                             1 - keep[max(k + N_PRE, 0):k + N_POST].mean()
                             for k in np.round(r["ev"].onset.values * FS).astype(int)]))
        del r["d"]
    for name, o in PIPELINES.items():
        f, drift, marks = o.get("filt", "bp6"), o.get("drift", 3), o.get("marks", False)
        if o.get("concat"):
            act = np.all([r["act"] for r in runs], 0)
            out[name], n, full = glm([r["conc"][f] for r in runs], [r["ev"] for r in runs], act, drift, marks)
        else:
            h, n, full = zip(*[glm([r["conc"][f]], [r["ev"]], r["act"], drift, marks, o.get("tails", False)) for r in runs])
            h, n = np.array(h), np.array(n)               # R6(a): mean over runs weighted by trials
            w = n[:, :, None, None, None] * ~np.isnan(h)
            with np.errstate(invalid="ignore"):
                out[name] = np.nansum(np.nan_to_num(h) * w, 0) / w.sum(0)
            if name == BASE:
                for i, x in zip(info, h):
                    i["hbo"] = x[:, 0].astype("float32")  # each run's own HbO HRF: condition x channel x time
            if name[1] == "base" or name == TAILS:
                info[0]["trials " + (name[0] if name[1] == "base" else name[1])] = n.sum(0)
        info[0]["full_rank"] = info[0].get("full_rank", True) and bool(np.all(full))
    return infos[0][0][:8], out, info


def process_all(workers=4):
    """{pipeline: participant x condition x HbO/HbR x channel x time}, participants, per-run information."""
    by = {}
    for i in run_list():
        if i[0] != DUPLICATE_RUN:
            by.setdefault(i[0][:8], []).append(i)
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(subject, by.values()))
    return {p: np.stack([r[1][p] for r in res]) for p in PIPELINES}, [r[0] for r in res], [i for r in res for i in r[2]]


# --- M7 to M9 ------------------------------------------------------------------------------------
def regions(hrf, extra14=False):
    """Mean over a region's remaining channels: participant x condition x HbO/HbR x region x time."""
    chans = {k: v + [14] if extra14 and k == "R IPL/SMG" else v for k, v in ROI.items()}
    out = []
    for v in chans.values():
        x = hrf[:, :, :, [c - 1 for c in v]]
        n = (~np.isnan(x)).sum(3)
        with np.errstate(invalid="ignore"):
            out.append(np.nansum(x, 3) / np.where(n > 0, n, np.nan))
    return np.stack(out, 3)


def window(x, w):
    return x[..., (T_HRF >= w[0] - 1e-9) & (T_HRF <= w[1] + 1e-9)].mean(-1)


def bh(p):
    """Benjamini-Hochberg adjusted p over the last axis; NaN are left out."""
    p = np.asarray(p, float)
    out = np.full(p.shape, np.nan)
    for i in np.ndindex(p.shape[:-1]):
        ok = np.where(~np.isnan(p[i]))[0]
        q = p[i][ok]
        o = np.argsort(q)
        a = np.minimum.accumulate((q[o] * len(q) / np.arange(1, len(q) + 1))[::-1])[::-1]
        r = np.empty(len(q))
        r[o] = np.minimum(a, 1)
        out[i][ok] = r
    return out


def paired(diff):
    """Two-sided paired t test on differences (participants first), ignoring missing: mean, t, p, n."""
    n = (~np.isnan(diff)).sum(0)
    m, s = np.nanmean(diff, 0), np.nanstd(diff, 0, ddof=1)
    t = m / (s / np.sqrt(n))
    return m, t, 2 * stats.t.sf(abs(t), n - 1), n


def signed_rank(diff):
    """Two-sided Wilcoxon signed-rank p for each column, ignoring missing (a check where normality fails)."""
    return np.array([stats.wilcoxon(d[~np.isnan(d)]).pvalue for d in diff.T])


def fdr12(p):
    """M9: Benjamini-Hochberg over the six regions of each hemisphere (right first in REGIONS)."""
    return np.concatenate([bh(p[..., :6]), bh(p[..., 6:])], -1)


def difference(roi, a, b, w):
    """Participant x region: window mean of HbO in condition a minus condition b."""
    return window(roi[:, a, 0], w) - window(roi[:, b, 0], w)


def region_tests(roi, a, b, w):
    """M8 and M9 for one contrast: a table over the twelve regions (HbO)."""
    d = difference(roi, a, b, w)
    m, t, p, n = paired(d)
    q = fdr12(p)
    dz = m / np.nanstd(d, 0, ddof=1)
    return pd.DataFrame(dict(diff_nM=m * 1e9, dz=dz, t=t, n=n, p=p, p_fdr=q), index=REGIONS)


def shapiro_francia(x):
    """Shapiro-Francia W' and p (Royston 1993), as reported beside the paper's t tests."""
    x = np.sort(x[~np.isnan(x)])
    n = len(x)
    m = stats.norm.ppf((np.arange(1, n + 1) - 0.375) / (n + 0.25))
    w = np.corrcoef(x, m)[0, 1] ** 2
    u, v = np.log(n), np.log(np.log(n))
    z = (np.log(1 - w) - (-1.2725 + 1.0521 * (v - u))) / (1.0308 - 0.26758 * (v + 2 / u))
    return w, stats.norm.sf(z)
