"""Loading and measures for Malfatti, Velica et al. (2026) on DANDI:002056.

Everything is streamed from the archive at the pinned version; nothing is written to disk.

Where each parameter comes from:

- Prehension detection (`detect_prehensions`). Blocks of frames where the DeepLabCut
  likelihood of the left paw and its three fingers is above 0.7 (Methods, "Pellet prehension
  task analysis": "prehensions were reliably detected as blocks where the tracking likelihood
  for the left paw and its three fingers was above 70%"). The paper's code
  (MS_PRT_Reaches.py, BehavOnly.py, LFP_PRT_Reaches.py at commit 86efdf1) tests only LPaw and
  LFinger1 (`for b in range(5,7)`), fills single-frame gaps, drops single-frame blocks and
  keeps the first onset in each rounded second (`np.unique(np.round(Time[TTLs]))`); the
  claims file's opening comment fixes the Methods' four body parts as the main reading and the
  code's two as a variant. The code finds onsets with sciscripts `QuantifyTTLs(Reaches)`, whose
  default threshold is the mean plus 2.5 standard deviations of the 0/1 signal; onsets are
  taken here as the rising edges of the blocks, as the claims file says ("takes block onsets").
- Accuracy (`classify_prehensions`). A line-by-line port of `ReachClassify` in
  M1MartinottiOnMovement_Core.py (commit 86efdf1), with the sciscripts helpers it calls
  (EucDist, QuantifyTTLs, PolygonArea, RMS; SciScripts commit 15d9dac). Every class other than
  'Success' is pooled as failed, as the code does (claims file, opening comment). The video
  size is the camera's 1920 x 1080 at 50 frames/s (Methods; the code's defaults); as tracked x
  never exceeds 795 px, an 800 x 1080 frame is run as a variant (`success_crop`).
- LFP band power (`band_spectrum`, `band_power`). A second-order Butterworth band-pass per band
  (Methods, "LFP electrophysiology analysis"), applied forwards and backwards as sciscripts
  FilterSignal does, then a spectrogram, normalised, and averaged over the frequency bins inside
  the band. The spectrogram window and the normalisation are not given by the paper; the claims
  file (fig4d-theta-genotype, readings c and d) names the readings, and all are run. The Methods'
  "cumulative mean" (l.433) may also mean the mean over all of a mouse's sessions; that reading is
  run as a variant (`*_mouse` in NORMS) and asked of a reader. The signal is first reduced from
  30 kHz to 1 kHz (polyphase, anti-aliased), a standard choice that cannot change band power
  below 100 Hz.
- Clock readings for the LFP (`erp_lag_scan`, `realign_lag`, `mouse_lag_shifts`): the paper
  synchronised LFP and video by an LED in the video (Methods, l.425-428), which the dandiset does
  not hold. The files' clock, the files whose clock the prehension-triggered LFP supports, a
  realignment by each file's triggered LFP lag, and a realignment by each offset mouse's lag over
  its files are this attempt's readings.
- Beta band 13-30 Hz: not defined in the paper; a standard choice named in the claims file
  (supfig7-lfp-nonprehension).
- Mixed ANOVA (`mixed_anova`): univariate split-plot ANOVA with type III (unweighted means)
  sums of squares and sphericity assumed, the "mixed-models ANOVA" of the Statistical analysis
  section.
- ANOVA-type statistics (`ats`): the paper's choice for data that Shapiro's test finds not normal
  (Statistical analysis; reference 41, nparLD), computed as nparLD computes them (Brunner, Domhof
  and Langer 2002) and tested on F(f, inf) as the paper reports. Whether Shapiro's test is applied
  to the values or to the model's residuals is not said; both are run (`shapiro_p`,
  `shapiro_residuals_p`).
"""

import json
import warnings
from functools import lru_cache

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy import signal, stats

DANDISET_ID = "002056"
DANDISET_VERSION = "0.261113.1541"
API = "https://api.dandiarchive.org/api"

# Body parts in the order of the paper's DeepLabCut network (config.yaml of
# Mice-Fingers_Forepaws_Nose_Pellet-PRT-Front in the paper's repository); the code indexes
# columns 5 (LPaw), 6 (LFinger1) and -1 (Pellet1).
BODY_PARTS = ["Nose", "RPaw", "RFinger1", "RFinger2", "RFinger3",
              "LPaw", "LFinger1", "LFinger2", "LFinger3", "Pellet1"]
LH_CUTOFF = 0.7          # Methods; Core.LHCutOff
VIDEO_FPS = 50           # Methods; code default
VIDEO_W, VIDEO_H = 1920, 1080   # Methods; code default
# Variant: the tracked x positions never exceed 795 px, so the tracked video may have been cropped;
# the smallest frame of the Methods' height that holds every tracked position (an assumption of this
# attempt, the real frame size is not in the dandiset).
VIDEO_CROP = (800, 1080)
DETECT_PARTS = {"methods": ["LPaw", "LFinger1", "LFinger2", "LFinger3"],
                "code": ["LPaw", "LFinger1"]}

BANDS = {  # Methods, "LFP electrophysiology analysis"; beta is a standard choice (see above)
    "full": (1, 100), "theta": (4, 12), "low_theta": (4, 7), "high_theta": (8, 12),
    "beta": (13, 30), "gamma": (30, 90), "low_gamma": (30, 40), "high_gamma": (60, 90),
}
LFP_FS = 1000


# --------------------------------------------------------------------------- archive

@lru_cache(maxsize=1)
def list_assets():
    """All assets of the pinned version: list of dicts with path, asset_id and size."""
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000"
    out = []
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        j = r.json()
        out += j["results"]
        url = j["next"]
    return out


def asset_url(asset_id, tries=4):
    """The asset's download address, retried on a timeout (the archive's storage is sometimes slow)."""
    for k in range(tries):
        try:
            r = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60)
            return r.url
        except (requests.Timeout, requests.ConnectionError):
            if k == tries - 1:
                raise


def open_nwb(path):
    """Stream one NWB file of the pinned version with h5py."""
    aid = {a["path"]: a["asset_id"] for a in list_assets()}[path]
    return h5py.File(remfile.File(asset_url(aid)), "r")


def nwb_table():
    """One row per NWB file: subject, session number, trial, kind."""
    rows = []
    for a in list_assets():
        p = a["path"]
        if not p.endswith(".nwb"):
            continue
        sub = p.split("/")[0].replace("sub-", "")
        ses = p.split("_ses-")[1].split("_")[0]
        num = int(ses.replace("Session", "").split("Trial")[0])
        trial = int(ses.split("Trial")[1])
        kind = p.rsplit("_", 1)[1].replace(".nwb", "")
        group = {"behavior": "learning", "ecephys+behavior": "lfp", "ophys+behavior": "miniscope"}[kind]
        rows.append(dict(path=p, subject=sub, session=num, trial=trial, group=group, size=a["size"]))
    return pd.DataFrame(rows).sort_values(["group", "subject", "session", "trial"]).reset_index(drop=True)


# --------------------------------------------------------------------------- behaviour

def load_tracking(f):
    """DeepLabCut x, y and likelihood (frames x 10, in BODY_PARTS order), rate and start time."""
    b = f["processing/behavior"]
    lh = np.column_stack([b[f"{p}Likelihood/data"][:] for p in BODY_PARTS])
    xy = [b[f"Position/{p}Position/data"][:] for p in BODY_PARTS]
    x = np.column_stack([v[:, 0] for v in xy])
    y = np.column_stack([v[:, 1] for v in xy])
    st = b["LPawLikelihood/starting_time"]
    return dict(x=x, y=y, lh=lh, rate=float(st.attrs["rate"]), t0=float(st[()]))


def _eucdist(a, b):
    """sciscripts Analysis.EucDist: distance and angle between consecutive points."""
    return (np.diff(a) ** 2 + np.diff(b) ** 2) ** 0.5, np.arctan2(np.diff(b), np.diff(a))


def _quantify_ttls(data, std_no=2.5, edge="rise"):
    """sciscripts Analysis.QuantifyTTLs, positional StdNo as the code calls it."""
    thr = data.mean() + std_no * data.std()
    if edge == "rise":
        return np.where((data[:-1] < thr) * (data[1:] > thr))[0]
    return np.where((data[:-1] > thr) * (data[1:] < thr))[0]


def _polygon_area(x, y):
    """sciscripts Analysis.PolygonArea (vertices sorted by angle around their mean)."""
    x, y = np.copy(x), np.copy(y)
    nan = np.isnan(x) + np.isnan(y)
    x, y = x[~nan], y[~nan]
    if len(x) == 0:
        return 0.0
    c = np.array([x.mean(), y.mean()])
    vert = np.array(sorted(np.array((x, y)).T.tolist(), key=lambda v: np.arctan2(v[1] - c[1], v[0] - c[0])))
    x, y = vert.T
    if x[0] != x[-1] or y[0] != y[-1]:
        x, y = np.append(x, x[0]), np.append(y, y[0])
    return 0.5 * np.abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1)))


def _rms(v):
    return np.mean(v ** 2) ** 0.5


def detect_prehensions(lh, rate=VIDEO_FPS, parts="methods"):
    """Prehension blocks and onsets (code: MS_PRT_Reaches.py, lines 'Good' to 'TTLsSec').

    Returns (reaches, onset_frames): the 0/1 block signal after gap filling and the onset frame
    of each kept prehension (first onset in each rounded second)."""
    idx = [BODY_PARTS.index(p) for p in DETECT_PARTS[parts]]
    good = np.all(lh[:, idx] > LH_CUTOFF, axis=1)
    r = good.astype(float)
    single = np.where((r[:-2] == 1) * (r[1:-1] == 0) * (r[2:] == 1))[0] + 1
    r[single] = 1
    single = np.where((r[:-2] == 0) * (r[1:-1] == 1) * (r[2:] == 0))[0] + 1
    r[single] = 0
    ttls = np.where((r[:-1] < 0.5) & (r[1:] > 0.5))[0]
    time = np.arange(len(r)) / rate
    keep = np.unique(np.round(time[ttls]).astype(int), return_index=True)[1]
    return r, ttls[keep]


def classify_prehensions(reaches, onsets, x, y, lh, fps=VIDEO_FPS, width=VIDEO_W, height=VIDEO_H):
    """Port of Core.ReachClassify. Returns (classes, valid_onsets); onsets within half a second
    of the file's edges are dropped, as the code drops them (TTLsInvalid)."""
    time = np.arange(x.shape[0]) / fps
    lpaw = _eucdist(x[:, 5], y[:, 5])[0]
    rb = reaches[1:].astype(bool)
    lpaw[~rb] = 0
    pellet, pangle = _eucdist(x[:, -1], y[:, -1])
    pellet[~rb] = 0
    pangle[~rb] = 0
    full_area = width * height
    w = fps // 2
    classes, valid = [], []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=RuntimeWarning)
        for ttl in onsets:
            t0, t1 = ttl - w, ttl + w
            if t0 < 0 or t1 > time.shape[0]:
                continue
            ends = _quantify_ttls(reaches[t0:t1], LH_CUTOFF, "fall")
            end = ends[0] + 1 if len(ends) else reaches[t0:t1].shape[0]
            tr = reaches[t0:t1].copy()
            tr[end:] = 0
            rng = np.where(tr)[0]
            bl = time[t0:t1] < time[ttl]
            tp, tlh, tpa = pellet[t0:t1], lh[t0:t1, -1], pangle[t0:t1]
            tpa_up = np.pi / 2 - 0.5 < np.mean(tpa[rng]) < np.pi / 2 + 0.5
            pa = _polygon_area(x[t0:t1, -1][~bl], y[t0:t1, -1][~bl]) / full_area < 5e-4
            tpm = 0.01 < np.mean(tp[rng]) < 0.5
            tlh_m, tlh_bl, tlh_rs = tlh.mean() > LH_CUTOFF, tlh[bl].mean() > LH_CUTOFF, tlh[~bl].mean() > LH_CUTOFF
            ppd = _eucdist(x[t0:t1][:, [5, -1]].ravel(), y[t0:t1][:, [5, -1]].ravel())[0][::2]
            ppd_bl, ppd_rs = ppd[bl].mean(), ppd[~bl].mean()
            mx, my = _rms(np.diff(x[t0:t1, -1][~bl])), _rms(np.diff(y[t0:t1, -1][~bl]))
            if tlh_m and pa and tpm:
                c = "HitMiss"
            elif pa and tlh_bl == tlh_rs:
                c = "Miss"
            elif tlh_bl and not tlh_rs and not tpa_up and mx > my and ppd_rs > ppd_bl:
                c = "HitDrop"
            elif not tlh_bl:
                c = "NoPellet"
            else:
                c = "Success"
            classes.append(c)
            valid.append(ttl)
    return np.array(classes), np.array(valid, dtype=int)


def session_prehensions(path):
    """Prehensions of one file under both detection readings.

    Returns a dict: 'methods' and 'code', each a DataFrame with onset (s, on the file's clock),
    frame and class; 'duration' (s of tracking); and a summary of the tracking values."""
    with open_nwb(path) as f:
        trk = load_tracking(f)
    out = {}
    for parts in DETECT_PARTS:
        reaches, onsets = detect_prehensions(trk["lh"], trk["rate"], parts)
        cls, valid = classify_prehensions(reaches, onsets, trk["x"], trk["y"], trk["lh"])
        cls_crop, _ = classify_prehensions(reaches, onsets, trk["x"], trk["y"], trk["lh"],
                                           width=VIDEO_CROP[0], height=VIDEO_CROP[1])
        df = pd.DataFrame(dict(frame=valid, onset=trk["t0"] + valid / trk["rate"], cls=cls))
        df["success"] = df.cls == "Success"
        df["success_crop"] = cls_crop == "Success"
        df["n_onsets"] = len(onsets)
        out[parts] = df
    out["duration"] = trk["x"].shape[0] / trk["rate"]
    out["tracking"] = dict(path=path, frames=trk["x"].shape[0], rate=trk["rate"], t0=trk["t0"],
                           lh_min=float(np.nanmin(trk["lh"])), lh_max=float(np.nanmax(trk["lh"])),
                           x_min=float(np.nanmin(trk["x"])), x_max=float(np.nanmax(trk["x"])),
                           y_min=float(np.nanmin(trk["y"])), y_max=float(np.nanmax(trk["y"])),
                           lpaw_lh=trk["lh"][:, 5].copy())
    return out


def all_prehensions(paths, workers=4):
    """session_prehensions for many files, a few at a time (each file is about 8 MB)."""
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(workers) as ex:
        return dict(zip(paths, ex.map(session_prehensions, paths)))


# --------------------------------------------------------------------------- LFP

def load_lfp(f):
    """Single LFP channel, reduced to 1 kHz. Returns (signal, t0, raw_rate, raw_stats)."""
    es = f["acquisition/ElectricalSeries"]
    raw = es["data"][:].astype(np.float64)
    rate = float(es["starting_time"].attrs["rate"])
    t0 = float(es["starting_time"][()])
    st = dict(n=raw.shape[0], rate=rate, t0=t0, min=float(raw.min()), max=float(raw.max()),
              sd=float(raw.std()), unit=es["data"].attrs["unit"], conversion=float(es["data"].attrs["conversion"]))
    x = signal.resample_poly(raw, 1, int(round(rate / LFP_FS)))
    return x, t0, st


def band_spectrum(x, band, win_s=1.0, fs=LFP_FS):
    """Spectrogram of the band-passed signal, before normalisation.

    win_s: Hann window length (claims file reading d: 1 s, 50% overlap; 0.5 s variant).
    Returns (times in s from the signal's first sample, the band's bins x time (float32), the
    mean over all bins up to 120 Hz and all times, which the 'global' normalisation divides by)."""
    lo, hi = BANDS[band]
    b, a = signal.butter(2, [lo / (fs / 2), hi / (fs / 2)], "bandpass")
    xf = signal.filtfilt(b, a, x, padtype="odd", padlen=0)
    n = int(win_s * fs)
    fr, t, s = signal.spectrogram(xf, fs, window="hann", nperseg=n, noverlap=n // 2, nfft=n)
    keep = fr <= 120
    fr, s = fr[keep], s[keep]
    inb = (fr >= lo) & (fr <= hi)
    return t, s[inb].astype(np.float32), float(s.mean())


# Normalisations ("dividing each power value by the cumulative mean", Methods l.433). The claims
# file (fig4d-theta-genotype, reading c) names the two per-recording ones; the mouse-level ones
# divide by the mean over all of a mouse's CLZ sessions (asked of a reader, round 1 of
# verification), and 'none' keeps absolute power.
NORMS = ("per_bin", "global", "per_bin_mouse", "global_mouse", "none")


def band_power(spec, norm, mouse_den=None):
    """Band power per time bin from band_spectrum's output under one normalisation.

    'per_bin': each frequency bin divided by its mean over the recording; 'global': each value
    divided by the mean over all time and frequency bins of the recording; '*_mouse': the same
    over all of the mouse's recordings (mouse_den: per-bin vector or scalar); 'none': raw."""
    t, s, all_mean = spec
    if norm == "per_bin":
        s = s / s.mean(axis=1, keepdims=True)
    elif norm == "global":
        s = s / all_mean
    elif norm in ("per_bin_mouse", "global_mouse"):
        s = s / (mouse_den[:, None] if np.ndim(mouse_den) else mouse_den)
    return t, s.mean(axis=0)


def window_means(t, p, onsets, before=(-1.0, 0.0), during=(0.0, 1.0)):
    """Mean power in the before and during windows of each onset (time-bin centres inside)."""
    out = []
    for o in onsets:
        mb = (t >= o + before[0]) & (t < o + before[1])
        md = (t >= o + during[0]) & (t < o + during[1])
        out.append((p[mb].mean() if mb.any() else np.nan, p[md].mean() if md.any() else np.nan))
    return np.array(out).reshape(-1, 2)


def outside_mean(t, p, onsets, half=1.0):
    """Mean power over time bins outside every -1 to 1 s prehension window."""
    m = np.ones(len(t), bool)
    for o in onsets:
        m &= ~((t >= o - half) & (t < o + half))
    return p[m].mean(), int(m.sum())


# --------------------------------------------------------------------------- statistics

def _contrasts(k):
    """Orthonormal contrasts (k x k-1) for a factor of k levels."""
    h = np.zeros((k, k - 1))
    for j in range(1, k):
        h[:j, j - 1] = 1
        h[j, j - 1] = -j
    return h / np.linalg.norm(h, axis=0)


def mixed_anova(df, dv, subject, between, within):
    """Split-plot ANOVA, one between factor (or None) and any within factors, complete cases.

    Type III (unweighted means) sums of squares, sphericity assumed. Returns a DataFrame with
    effect, F, df1, df2, p, and the number of subjects used."""
    within = list(within)
    levels = [sorted(df[w].unique()) for w in within]
    if len(within) > 1:
        cells = pd.MultiIndex.from_product(levels, names=within)
    elif within:
        cells = pd.Index(levels[0], name=within[0])
    if within:
        wide = df.pivot_table(index=subject, columns=within, values=dv, aggfunc="mean")
        wide = wide.reindex(columns=cells).dropna()
    else:
        wide = df.groupby(subject)[dv].mean().to_frame()
    subj = wide.index
    if between is not None:
        g = df.drop_duplicates(subject).set_index(subject).loc[subj, between]
        glev = sorted(g.unique())
        gcode = np.column_stack([np.ones(len(subj))] + [((g == l).astype(float) - (g == glev[-1]).astype(float)).values
                                                       for l in glev[:-1]])
    else:
        glev = [None]
        gcode = np.ones((len(subj), 1))
    y = wide.values
    n, G = len(subj), len(glev)
    rows = []

    def fit(z, label):
        # z: n x d scores; test intercept (effect) and group terms (effect x between)
        d = z.shape[1]
        beta, *_ = np.linalg.lstsq(gcode, z, rcond=None)
        res = z - gcode @ beta
        sse = (res ** 2).sum()
        dfe = (n - G) * d
        xtx_inv = np.linalg.inv(gcode.T @ gcode)
        out = []
        # intercept
        ss_int = sum(beta[0, j] ** 2 / xtx_inv[0, 0] for j in range(d))
        out.append((label, ss_int / d / (sse / dfe), d, dfe))
        if G > 1:
            L = np.eye(gcode.shape[1])[1:]
            m = np.linalg.inv(L @ xtx_inv @ L.T)
            ss_g = sum(float((L @ beta[:, j]) @ m @ (L @ beta[:, j])) for j in range(d))
            lab = between if label == "Intercept" else f"{between} x {label}"
            out.append((lab, ss_g / ((G - 1) * d) / (sse / dfe), (G - 1) * d, dfe))
        return out

    k = [len(l) for l in levels]
    ncell = int(np.prod(k)) if k else 1
    res = fit(y.mean(axis=1, keepdims=True) * np.sqrt(ncell), "Intercept")
    rows += [r for r in res if r[0] != "Intercept"]
    import itertools
    for r in range(1, len(within) + 1):
        for combo in itertools.combinations(range(len(within)), r):
            mats = [(_contrasts(k[i]) if i in combo else np.ones((k[i], 1)) / np.sqrt(k[i])) for i in range(len(within))]
            C = mats[0]
            for m in mats[1:]:
                C = np.kron(C, m)
            z = y @ C
            rows += fit(z, " x ".join(within[i] for i in combo))
    out = pd.DataFrame(rows, columns=["effect", "F", "df1", "df2"])
    out["p"] = stats.f.sf(out.F, out.df1, out.df2)
    out.attrs["n_subjects"] = n
    out.attrs["subjects"] = list(subj)
    return out


def _wide(df, dv, subject, between, within):
    """Subjects x within cells (complete cases), and the group of each subject."""
    within = list(within)
    levels = [sorted(df[w].unique()) for w in within]
    if len(within) > 1:
        cells = pd.MultiIndex.from_product(levels, names=within)
    else:
        cells = pd.Index(levels[0], name=within[0])
    wide = df.pivot_table(index=subject, columns=within, values=dv, aggfunc="mean").reindex(columns=cells).dropna()
    if between is None:
        g = pd.Series("all", index=wide.index)
    else:
        g = df.drop_duplicates(subject).set_index(subject).loc[wide.index, between]
    return wide, g, [len(l) for l in levels]


def ats(df, dv, subject, between, within):
    """ANOVA-type statistic (Brunner, Domhof and Langer 2002), as nparLD computes it for the
    F1-LD-F1, F1-LD-F2 and LD-F1 designs the paper names: mid-ranks over all observations,
    relative effects p per group and within cell, V = N * Cov(p), and for each effect with
    contrast matrix C and T = C'(CC')^-C, ATS = N p'Tp / tr(TV) on F(f, inf) with
    f = tr(TV)^2 / tr(TVTV). Complete cases; the paper's reference [41] is nparLD.
    Returns a DataFrame like mixed_anova's (df2 is inf)."""
    wide, g, k = _wide(df, dv, subject, between, within)
    within = list(within)
    y = wide.values
    n_sub, t = y.shape
    r = stats.rankdata(y.ravel()).reshape(y.shape) / y.size
    glev = sorted(g.unique())
    a = len(glev)
    p, blocks, N = [], [], n_sub
    for lev in glev:
        rg = r[(g == lev).values]
        p.append(rg.mean(axis=0))
        cov = np.cov(rg, rowvar=False, ddof=1).reshape(t, t) if len(rg) > 1 else np.full((t, t), np.nan)
        blocks.append(N / len(rg) * cov)
    p = np.concatenate(p)
    V = np.zeros((a * t, a * t))
    for i, b in enumerate(blocks):
        V[i * t:(i + 1) * t, i * t:(i + 1) * t] = b

    def P(m):
        return np.eye(m) - np.ones((m, m)) / m

    def J(m):
        return np.ones((m, m)) / m

    import itertools
    factors = ([between] if between is not None else []) + within
    sizes = ([a] if between is not None else []) + k
    rows = []
    for rr in range(1, len(factors) + 1):
        for combo in itertools.combinations(range(len(factors)), rr):
            mats = [P(sizes[i]) if i in combo else J(sizes[i]) for i in range(len(factors))]
            if between is None:
                mats = [J(1)] + mats
            C = mats[0]
            for mm in mats[1:]:
                C = np.kron(C, mm)
            T = C.T @ np.linalg.pinv(C @ C.T) @ C
            TV = T @ V
            tr = np.trace(TV)
            stat = N / tr * float(p @ T @ p)
            f = tr ** 2 / np.trace(TV @ TV)
            rows.append((" x ".join(factors[i] for i in combo), stat, f, np.inf))
    out = pd.DataFrame(rows, columns=["effect", "F", "df1", "df2"])
    out["p"] = stats.chi2.sf(out.F * out.df1, out.df1)
    out.attrs["n_subjects"] = n_sub
    out.attrs["subjects"] = list(wide.index)
    return out


def shapiro_p(values):
    v = np.asarray(values, float)
    v = v[np.isfinite(v)]
    return float(stats.shapiro(v).pvalue) if len(v) >= 3 else np.nan


def shapiro_residuals_p(df, dv, subject, between, within):
    """Shapiro's test on the residuals of the split-plot model: each subject's cell value minus
    its group's mean in that cell. A reading of the paper's normality rule (Statistical analysis),
    which does not say whether the raw values or the residuals are tested."""
    wide, g, _ = _wide(df, dv, subject, between, within)
    res = wide.values - wide.groupby(g.values).transform("mean").values
    return shapiro_p(res.ravel())


LAGS = np.round(np.arange(-20, 20.001, 0.25), 2)


def erp_lag_scan(x, t0, onsets, lags=LAGS, fs=LFP_FS):
    """Clock check: RMS of the prehension-triggered average of the 1-100 Hz LFP (-1 to 1 s),
    with the onsets shifted by each lag (s). A shared clock puts the peak at lag 0.
    Returns (lags, rms, z) with z the RMS standardised over all lags."""
    b, a = signal.butter(2, [1 / (fs / 2), 100 / (fs / 2)], "bandpass")
    xf = signal.filtfilt(b, a, x, padtype="odd", padlen=0)
    out = []
    for lag in lags:
        idx = np.round((onsets + lag - t0) * fs).astype(int)
        idx = idx[(idx > fs) & (idx < len(xf) - fs)]
        if len(idx) < 3:
            out.append(np.nan)
            continue
        seg = np.stack([xf[i - fs:i + fs] for i in idx])
        out.append(np.sqrt(np.mean(seg.mean(axis=0) ** 2)))
    v = np.array(out)
    z = (v - np.nanmedian(v)) / np.nanstd(v) if np.isfinite(v).sum() > 2 else v * np.nan
    return lags, v, z


def realign_lag(lags, z, zmin=3.0, near=1.0):
    """Lag used by the realigned variant: the lag of the largest triggered average when it stands
    out (z >= zmin) and lies more than `near` s from 0; otherwise 0 (file clock kept). This is a
    choice of this attempt, not the paper's method (the paper aligned by an LED in the video,
    which the dandiset does not hold)."""
    if not np.isfinite(z).any():
        return 0.0
    i = int(np.nanargmax(z))
    return float(lags[i]) if (z[i] >= zmin and abs(lags[i]) > near) else 0.0


def lfp_session_spectra(path, prehensions, wins=(1.0, 0.5), bands=tuple(BANDS)):
    """Spectra and clock check of one LFP file.

    prehensions: the dict from session_prehensions for the same file. Returns (spectra, scan, stats):
    spectra[(win, band)] is band_spectrum's output with times on the file's clock; scan is the
    clock check per detection reading; stats holds the raw signal's summary and the realigned
    variant's shift per detection reading."""
    with open_nwb(path) as f:
        x, t0, st = load_lfp(f)
    scan, shift = {}, {}
    for parts in DETECT_PARTS:
        lags, v, z = erp_lag_scan(x, t0, prehensions[parts].onset.values)
        scan[parts] = dict(lags=lags, rms=v, z=z)
        shift[parts] = realign_lag(lags, z)
    spectra = {}
    for win in wins:
        for band in bands:
            t, s, am = band_spectrum(x, band, win)
            spectra[(win, band)] = (t + t0, s, am)
    st["shift"] = shift
    return spectra, scan, st


def mouse_denominators(spectra_by_file):
    """Mouse-level normalisation denominators from a list of one mouse's spectra dicts: per (win,
    band), the per-bin mean and the overall mean pooled over all time bins of all its files."""
    out = {}
    for key in spectra_by_file[0]:
        specs = [sp[key] for sp in spectra_by_file]
        n = np.array([s[1].shape[1] for s in specs], float)
        per_bin = sum(s[1].sum(axis=1, dtype=np.float64) for s in specs) / n.sum()
        glob = float(np.sum([s[2] * k for s, k in zip(specs, n)]) / n.sum())
        out[key] = dict(per_bin_mouse=per_bin, global_mouse=glob)
    return out


def mouse_lag_shifts(scan_table, zmin=3.0, near=1.0, keep_within=2.0):
    """Shifts of the 'mouse_lag' clock reading, one per (subject, session, detection reading).

    scan_table has one row per file and detection reading with subject, session, parts, z_at_0,
    best_lag_s, z_best and shift_used_s (realign_lag's shift). A mouse none of whose files has a
    clock consistent with the tracking (best lag within `near` s of 0 and z at lag 0 >= zmin) is
    taken to have one offset for all its files: the median of its files' realign_lag shifts that
    are not 0, over both detection readings, rounded to the scan's 0.25 s steps. Each of its files
    keeps its own shift when that lies within `keep_within` s of the mouse's offset and takes the
    mouse's offset otherwise (no clear peak, or a peak far from it). Files of the other mice keep
    realign_lag's shift. Like realign_lag, a choice of this attempt (the paper aligned by an LED)."""
    sc = scan_table.copy()
    ok = (sc.best_lag_s.abs() <= near) & (sc.z_at_0 >= zmin)
    offset_mice = sorted(set(sc.subject) - set(sc[ok].subject))
    lag = {}
    for s in offset_mice:
        v = sc[(sc.subject == s) & (sc.shift_used_s != 0)].shift_used_s
        if len(v):
            lag[s] = float(np.round(np.median(v) * 4) / 4)
    out = {}
    for r in sc.itertuples():
        sh = r.shift_used_s
        if r.subject in lag and (sh == 0 or abs(sh - lag[r.subject]) > keep_within):
            sh = lag[r.subject]
        out[(r.subject, r.session, r.parts)] = float(sh)
    return out, lag


def lfp_session_power(spectra, prehensions, shift, mouse_den, norms=NORMS, clocks=None):
    """Band power around and outside prehensions for one LFP file.

    Returns rows, one per clock ('file', or 'realigned' by the lag of realign_lag), window,
    normalisation, band, detection reading, accuracy and phase (mean over prehensions), plus phase
    'outside' (accuracy 'all'). `clocks`, when given, maps clock names to a shift per detection
    reading and replaces those two clocks."""
    clocks = clocks or {"file": {k: 0.0 for k in DETECT_PARTS}, "realigned": shift}
    rows = []
    for (win, band), spec in spectra.items():
        for norm in norms:
            t, p = band_power(spec, norm, mouse_den[(win, band)].get(norm))
            for parts in DETECT_PARTS:
                d = prehensions[parts]
                for clock, sh in ((c, v[parts]) for c, v in clocks.items()):
                    for acc, dd in (("successful", d[d.success]), ("failed", d[~d.success])):
                        wm = window_means(t, p, dd.onset.values + sh)
                        for k, ph in enumerate(("before", "during")):
                            rows.append(dict(clock=clock, win=win, norm=norm, band=band, parts=parts,
                                             accuracy=acc, phase=ph,
                                             power=np.nanmean(wm[:, k]) if len(wm) else np.nan, n=len(wm)))
                    om, nb = outside_mean(t, p, d.onset.values + sh)
                    rows.append(dict(clock=clock, win=win, norm=norm, band=band, parts=parts, accuracy="all",
                                     phase="outside", power=om, n=nb))
    return rows
