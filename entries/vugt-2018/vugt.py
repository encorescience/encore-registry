"""Loading and measures for EBRAINS dataset REHY-EEX (van Vugt et al. 2018, Science 360, 537-542).

"Multiunit recordings from visual areas in monkeys performing a detection task", DOI
10.25493/REHY-EEX, version v1 (Knowledge Graph id 26e3a8c8-ac21-44cb-bf0d-ead2dcd1c4bb). Files are
read through the EBRAINS data proxy, which redirects each file to the object store at CSCS; every
file is read into memory, never written to disk.

What the files hold (from the dataset's readme.txt files, checked against the values in the
notebook):

- `Visual Stimulation/<area>/Data/DATA_POPULATION_POOLED_<area>.mat`: trial-averaged MUA,
  baseline-subtracted and normalized to the texture response, per category (CATEGORIE1 to 3) for
  hits (`correct`), misses (`missed`) and both (`SM`), and for texture, false alarm and correct
  rejection trials. V1 and V4 are sessions x samples x channels; dlPFC is rows x samples. The
  `_SACCADE` files hold the same aligned to saccade onset. The dataset's own scripts
  (population_*.m, seenmiss_fractions_V1_V4_dlPFC.m) read these files to draw Fig. 1E, 2A, 2B and S3;
  they plot CATEGORIE1 as "P (Hit) < 40%" (difficult) and CATEGORIE3 as "P (Hit) > 80%" (easy).
- `.../<monkey>/Sessions/<area>_SESSION_<session>.mat`: per session, the same MUA for the
  RF-overlapping channels, per trial.
- `.../<monkey>/Pre-stimulus brain state markers/<session>_{MUA,LFP,PUPIL,INTERTRIAL}.mat`
  (MATLAB 7.3): per trial, -300 to 500 ms around stimulus onset, all channels, with the hits and
  misses of every contrast (`LUM/psMS_S`, `LUM/psMS_M`), false alarms and correct rejections.
  INTERTRIAL holds one value per trial (the time to attain fixation), so its trial counts give the
  behaviour of every contrast.
- `Electrical Stimulation/Data/DATA_POPULATION_POOLED.mat`: V4 MUA per V1-V4 pair (columns),
  averaged over the sessions of a pair, for hits and misses per current category (MSCAT1 to 3).

Where the parameters come from:

- Window means (0 to 300 ms; 0 to 150 ms for microstimulation; 300 ms before onset; 200 ms before
  the saccade), the 1% hit-response rule, the miss fraction as ActivityMiss/ActivityHit and the
  contrast categories (thetaLow at 40%, thetaHigh at 80% correct) are from the claims file, which
  cites the supplementary Data analysis.
- `matlab_smooth` (span 20 for the visual task, 25 for microstimulation) and averaging a site's
  traces over sessions before taking the ratio are taken from the dataset's scripts
  seenmiss_fractions_V1_V4_dlPFC.m and Electrical Stimulation/Analyses/seenmiss_fraction.m, which
  the paper names as its analysis code (Acknowledgments: "The data and analysis code are curated
  ... hbp-data-000789"). The smoothing changes a window mean only at the window's edges.
- The psychometric function (logistic or Weibull fitted by maximum likelihood to the hit counts
  of each contrast, or linear interpolation) is reading O1 of the claims file; the paper does not
  name it.
- `auroc` is the area under the ROC curve (Mann-Whitney U over n1 n2), positive class first; a
  standard definition.
- `pooled_sites_of_session` matches a session file's trial-averaged texture traces to the pooled
  file within 0.05 (normalized units) at every sample; matched traces differ by at most about 0.01
  (reproduce_vugt_2018.ipynb prints the largest difference per session).
- `prestim_markers` reads the dataset's precomputed joint measures; what its fields hold is read from
  the dataset's pre-stim_brainstate_markers.m and Functions/Get_Data.m.
"""

from __future__ import annotations

import io
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import requests
import scipy.io
from scipy import optimize, stats

KG_ID = "26e3a8c8-ac21-44cb-bf0d-ead2dcd1c4bb"
DOI = "10.25493/REHY-EEX"
VERSION = "v1"
PROXY = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"

AREA_DIR = {"V1": "Area1_V1", "V4": "Area2_V4", "dlPFC": "Area3_dlPFC"}
MONKEYS = {"V1": ("B", "D"), "V4": ("B", "D"), "dlPFC": ("E", "J")}
CATS = {1: "difficult", 2: "intermediate", 3: "easy"}   # population_*.m titles


# ----------------------------------------------------------------------------- reading
def list_files() -> list[dict]:
    """Every object the data proxy lists for the dataset (name and bytes)."""
    out, marker = [], None
    while True:
        params = {"limit": 1000}
        if marker:
            params["marker"] = marker
        r = _get(PROXY, params=params, allow_redirects=True).json()
        objs = r["objects"]
        out += objs
        if len(objs) < 1000:
            return out
        marker = objs[-1]["name"]


def _get(url, tries=12, **kw):
    for i in range(tries):
        try:
            r = requests.get(url, timeout=900, **kw)
            if r.status_code < 400:
                return r
            if r.status_code == 404:
                raise FileNotFoundError(url)
        except requests.RequestException:
            pass
        time.sleep(2 + 2 * i)
    raise IOError(f"could not read {url}")


def fetch(path: str) -> bytes:
    """Read one file of the dataset into memory. The proxy answers with a redirect to CSCS; it
    sometimes answers 500, so the redirect is retried."""
    url = PROXY + "/" + urllib.parse.quote(path)
    r = _get(url, allow_redirects=False)
    target = r.headers.get("Location", url) if r.status_code in (301, 302, 307, 308) else None
    if target is None:
        return r.content
    return _get(target).content


def fetch_many(paths, workers=4):
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(fetch, paths))


def loadmat(path_or_bytes):
    b = fetch(path_or_bytes) if isinstance(path_or_bytes, str) else path_or_bytes
    return scipy.io.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)


def h5(path_or_bytes) -> h5py.File:
    b = fetch(path_or_bytes) if isinstance(path_or_bytes, str) else path_or_bytes
    return h5py.File(io.BytesIO(b), "r")


def h5_ref(f, ref):
    """A MATLAB 7.3 cell element; MATLAB's empty arrays come back as None."""
    d = f[ref]
    if d.attrs.get("MATLAB_empty", 0):
        return None
    return d[()]


# ----------------------------------------------------------------------------- pooled MUA
def pooled_path(area, saccade=False):
    return f"Visual Stimulation/{AREA_DIR[area]}/Data/DATA_POPULATION_POOLED_{area}{'_SACCADE' if saccade else ''}.mat"


def pooled(area, saccade=False):
    """The pooled file as a dict: time, and arrays keyed ('correct', 1), ('missed', 3), ('SM', 2),
    'text', 'fa', 'cr'. V1 and V4 arrays are sessions x samples x channels; dlPFC rows x samples
    is returned as rows x samples x 1 so that the two shapes are handled alike."""
    P = loadmat(pooled_path(area, saccade))["POPULATION_POOLED"]
    out = {"time": np.asarray(P.TIME, float)}
    for c in (1, 2, 3):
        C = getattr(P, f"CATEGORIE{c}")
        for k in C._fieldnames:
            out[(k, c)] = np.asarray(getattr(C, k), float)
    out["text"] = np.asarray(P.TEXT.text, float)
    out["fa"] = np.asarray(P.FA.fa, float)
    out["cr"] = np.asarray(P.CR.cr, float)
    for k, v in list(out.items()):
        if k != "time" and v.ndim == 2:
            out[k] = v[:, :, None]
    return out


def site_traces(arr, area):
    """Per-site traces (sites x samples), as seenmiss_fractions_V1_V4_dlPFC.m forms them: V1 and V4
    sites are channels averaged over the sessions that recorded them; dlPFC sites are rows. Returns
    (traces, site ids); sites with no data in arr are NaN rows."""
    if area == "dlPFC":
        return arr[:, :, 0], np.arange(arr.shape[0])
    with np.errstate(all="ignore"):
        tr = np.nanmean(arr, axis=0).T
    return tr, np.arange(arr.shape[2])


def matlab_smooth(y, span):
    """MATLAB smooth(y, span): moving average; an even span is reduced by one, and the span
    shrinks at the ends so that the window stays centred."""
    y = np.asarray(y, float)
    span = span - 1 if span % 2 == 0 else span
    h = span // 2
    n = len(y)
    out = np.empty(n)
    for i in range(n):
        k = min(h, i, n - 1 - i)
        out[i] = np.mean(y[i - k:i + k + 1])
    return out


def window_mean(traces, time, t0, t1, smooth_span=None):
    """Mean of each trace over t0 < t < t1 (strict, as the scripts' find(TIME>0 & TIME<0.3)),
    optionally after MATLAB smooth of the windowed samples (as the scripts do)."""
    w = (time > t0) & (time < t1)
    x = traces[..., w]
    if smooth_span:
        x = np.apply_along_axis(matlab_smooth, -1, x, smooth_span)
    with np.errstate(all="ignore"):
        return np.nanmean(x, axis=-1)


# ----------------------------------------------------------------------------- behaviour
def _read(d):
    return None if d.attrs.get("MATLAB_empty", 0) else d[()]


def _ntrials(d):
    """Number of trials in a MATLAB 7.3 per-trial array (one value per trial in INTERTRIAL, trials
    first in PUPIL and MUA); MATLAB stores an empty array as a 2-element placeholder marked
    MATLAB_empty."""
    if d.attrs.get("MATLAB_empty", 0):
        return 0
    return int(d.size) if d.parent.name == "/FIX" else (d.shape[0] if d.ndim == 3 else 1)


def intertrial_counts(area, monkey, session):
    """Trial counts of one session from its INTERTRIAL file: per contrast the hits and misses, the
    category the file assigns, and whether the contrast was included (at least 3 hits and 3 misses),
    and the false alarms, correct rejections and texture trials."""
    path = f"Visual Stimulation/{AREA_DIR[area]}/Data/{monkey}/Pre-stimulus brain state markers/{session}_INTERTRIAL.mat"
    try:
        f = h5(path)
        g = f["FIX"]
    except IOError:
        # One V1 session (B20141215_1) has no INTERTRIAL file; its PUPIL file holds the same trials.
        path = path.replace("_INTERTRIAL.mat", "_PUPIL.mat")
        f = h5(path)
        g = f["EYE"]

    def n(ref):
        v = h5_ref(f, ref)
        if v is None:
            return 0
        return int(np.size(v)) if g.name == "/FIX" else (v.shape[0] if v.ndim == 3 else 1)

    hits = np.array([n(r) for r in g["LUM/psMS_S"][:, 0]])
    misses = np.array([n(r) for r in g["LUM/psMS_M"][:, 0]])
    info = g["INFO"]
    if "Contrast_values" not in info:
        # The dlPFC INTERTRIAL files hold only the categories; the contrasts are read from the
        # session's MUA file (2 to 6 MB for dlPFC), whose LUM entries are in the same order.
        m = h5(path.replace("_INTERTRIAL.mat", "_MUA.mat"))
        info = m[list(m.keys() - {"#refs#"})[0]]["INFO"]
        if info["Contrast_values"].size != len(hits):
            info = {"Contrast_values": np.full(len(hits), np.nan), "Categorie": g["INFO/Categorie"],
                    "current_included": np.full(len(hits), np.nan)}
    return {
        "contrast": np.asarray(info["Contrast_values"][:]).ravel(),
        "category": np.asarray(info["Categorie"][:]).ravel(),
        "included": np.asarray(info["current_included"][:]).ravel(),
        "hits": hits, "misses": misses,
        "fa": _ntrials(g["psMS_fa"]), "cr": _ntrials(g["psMS_cr"]), "text": _ntrials(g["psMS_text"]),
        "source": path.rsplit("_", 1)[1][:-4],
    }


def _nll(p_fun, x, k, n):
    def f(theta):
        p = np.clip(p_fun(x, *theta), 1e-6, 1 - 1e-6)
        return -np.sum(k * np.log(p) + (n - k) * np.log(1 - p))
    return f


def logistic(x, a, b):
    return 1.0 / (1.0 + np.exp(-(x - a) / b))


def weibull(x, a, b):
    return 1.0 - np.exp(-(np.maximum(x, 1e-9) / a) ** b)


def threshold(x, hits, misses, level, reading):
    """The stimulus strength at which the hit rate reaches `level`, by reading O1: 'logistic' or
    'weibull' (maximum-likelihood fit to the hit counts, no lapse or guess rate), or 'interp'
    (linear interpolation of the observed hit rates, sorted by strength, first crossing)."""
    x = np.asarray(x, float)
    k = np.asarray(hits, float)
    n = k + np.asarray(misses, float)
    keep = n > 0
    x, k, n = x[keep], k[keep], n[keep]
    if len(x) < 2:
        return np.nan
    if reading == "interp":
        o = np.argsort(x)
        xs, ps = x[o], (k / n)[o]
        if ps[0] >= level:
            return xs[0]
        for i in range(1, len(xs)):
            if ps[i] >= level:
                return xs[i - 1] + (level - ps[i - 1]) * (xs[i] - xs[i - 1]) / (ps[i] - ps[i - 1])
        return np.nan
    fun = logistic if reading == "logistic" else weibull
    x0 = [np.median(x), max(np.std(x), 1e-3) / 2] if reading == "logistic" else [np.median(x), 3.0]
    best = None
    for s in (0.5, 1.0, 2.0):
        start = [x0[0], x0[1] * s]
        r = optimize.minimize(_nll(fun, x, k, n), start, method="Nelder-Mead",
                              options={"xatol": 1e-6, "fatol": 1e-8, "maxiter": 4000})
        if best is None or r.fun < best.fun:
            best = r
    a, b = best.x
    if reading == "logistic":
        return a + b * np.log(level / (1 - level))
    if a <= 0 or b <= 0:
        return np.nan
    return a * (-np.log(1 - level)) ** (1 / b)


# ----------------------------------------------------------------------------- statistics
def auroc(pos, neg):
    """Area under the ROC curve for separating pos from neg (pos the positive class)."""
    pos, neg = np.asarray(pos, float), np.asarray(neg, float)
    pos, neg = pos[np.isfinite(pos)], neg[np.isfinite(neg)]
    if len(pos) == 0 or len(neg) == 0:
        return np.nan
    u = stats.mannwhitneyu(pos, neg, alternative="two-sided").statistic
    return u / (len(pos) * len(neg))


def holm(p):
    """Holm-Bonferroni adjusted p-values."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    m = len(p)
    adj = np.empty(m)
    run = 0.0
    for r, i in enumerate(o):
        run = max(run, (m - r) * p[i])
        adj[i] = min(1.0, run)
    return adj


# ----------------------------------------------------------------------------- pre-stimulus MUA
def prestim_session(area, monkey, session):
    """Per-trial MUA of one session from its pre-stimulus MUA file (MATLAB 7.3), reduced as it
    loads to per-trial, per-channel window means: `pre` (300 ms before stimulus onset), `post` (0 to
    300 ms after onset) and `peak` (largest value of the trial-averaged texture response 0 to 150
    ms, per channel). Returned with every channel; `excluded` marks the channels listed in
    INFO/ChannelsExcluded (the readme: excluded from the analyses and set to NaN) and `overlap` those
    listed under INFO/RFoverlap/<area>overlap (RF overlapping the stimulus); `overlap_conflict` is
    true when that list shares channels with the area's nonoverlap list. The dlPFC files hold one
    channel and neither list."""
    path = f"Visual Stimulation/{AREA_DIR[area]}/Data/{monkey}/Pre-stimulus brain state markers/{session}_MUA.mat"
    f = h5(path)
    g = f[list(f.keys() - {"#refs#"})[0]]
    t = g["INFO/Time"][:].ravel()
    pre = (t >= -0.3) & (t < 0)
    post = (t > 0) & (t < 0.3)
    nch = g["psMS_cr"].shape[1] if g["psMS_cr"].ndim == 3 else 1
    info = g["INFO"]
    excl = set(int(c) for c in info["ChannelsExcluded"][:].ravel()) if "ChannelsExcluded" in info else set()
    ov, nonov = set(), set()
    if "RFoverlap" in info:
        for k in info["RFoverlap"]:
            # The file's own area only: V1overlap in V1 files, V4overlap (or V4, in the 2013 V4
            # sessions) in V4 files; V1 files also list V4 channels.
            if k.startswith(area):
                (nonov if "non" in k else ov).update(int(c) for c in info["RFoverlap"][k][:].ravel())
    else:
        ov = set(range(1, nch + 1))

    def reduce(x):
        if x is None or x.size <= 2:
            return None
        if x.ndim == 2:   # MATLAB drops the trial axis of a single trial
            x = x[None] if x.shape[0] == nch else x[:, None, :]
        with np.errstate(all="ignore"):
            return {"pre": np.nanmean(x[:, :, pre], axis=2), "post": np.nanmean(x[:, :, post], axis=2)}

    tex = _read(g["psMS_text"])
    with np.errstate(all="ignore"):
        tx = tex if tex.ndim == 3 else (tex[None] if tex.shape[0] == nch else tex[:, None, :])
        peak = np.nanmax(np.nanmean(tx, axis=0)[:, (t > 0) & (t < 0.15)], axis=1)
    out = {"contrast": info["Contrast_values"][:].ravel(), "category": info["Categorie"][:].ravel(),
           "fa": reduce(_read(g["psMS_fa"])), "cr": reduce(_read(g["psMS_cr"])),
           "text": reduce(tex), "hits": [], "misses": [], "peak": peak,
           "excluded": np.array([c + 1 in excl for c in range(nch)]),
           "overlap": np.array([c + 1 in ov for c in range(nch)]), "time": (t[0], t[-1], len(t)),
           "overlap_conflict": len(ov & nonov) > 0}
    for key, name in (("psMS_S", "hits"), ("psMS_M", "misses")):
        for ref in g["LUM"][key][:, 0]:
            out[name].append(reduce(h5_ref(f, ref)))
    f.close()
    return out


# ----------------------------------------------------------------------------- sites of the pooled files
def session_key(session):
    """A session name without the underscore some file names put after the monkey letter
    (V4 session files `D_20151012_1`, pre-stimulus files `D20151012_1`)."""
    return session[0] + session[1:].lstrip("_")


def pooled_sites_of_session(path, pooled_area, tol=0.05):
    """The pooled-file sites one session file contributes. Each row of the session file's
    trial-averaged texture response (`Conditions.AverageTrials.Text`; row k is channel
    `SessionInfo.RF_overlap[k]`) is matched against every pooled row and channel (largest absolute
    difference over samples below `tol`). Returns a list of (channel number, pooled row, pooled
    column), one per matched channel."""
    D = loadmat(path)["DATA_SESSION"]
    tx = np.atleast_2d(np.asarray(D.Conditions.AverageTrials.Text, float).T)
    ts = np.asarray(D.SessionInfo.Time, float)
    chans = np.atleast_1d(D.SessionInfo.RF_overlap).astype(int)
    X = pooled_area["text"]
    if len(ts) != len(pooled_area["time"]):
        tx = np.array([np.interp(pooled_area["time"], ts, row) for row in tx])
    out = []
    for k, row in enumerate(tx):
        if np.isnan(row).all():
            continue
        with np.errstate(all="ignore"):
            d = np.nanmax(np.abs(X - row[None, :, None]), axis=1)
        if np.isfinite(d).any() and np.nanmin(d) < tol:
            r, c = np.unravel_index(np.nanargmin(d), d.shape)
            out.append((int(chans[k]) if k < len(chans) else -1, int(r), int(c)))
    return out


# ----------------------------------------------------------------------------- deposited joint measures
PRESTIM_MARKERS = "Visual Stimulation/Area1_V1/Data/DATA_POPULATION_POOLED_prestim_markers.mat"


def prestim_markers():
    """The dataset's DATA_POPULATION_POOLED_prestim_markers.mat (730 MB, MATLAB 5), the input of its
    pre-stim_brainstate_markers.m. `DATA_AUC_AREA{area, 2}` (hits against misses) and
    `{area, 4}` (false alarms against correct rejections) hold per-session AUROC minus 0.5 for each
    bar of Fig. 3A, in the script's order (TF, pup, dpup, MUA, alpha, beta, gamma1, gamma2, J or B,
    S, -, CP); `DATA_AREA{area}{session}` holds per trial the joint measures J0 (J), B0 (B) and J12
    (S) the authors computed, with the trial-resampled MUA (-0.3 to 0.3 s, 229 samples) of Fig. 3C
    to E."""
    return scipy.io.loadmat(io.BytesIO(fetch(PRESTIM_MARKERS)), squeeze_me=True, struct_as_record=False)
