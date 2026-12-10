"""Loading and hypoxic pocket detection for dandiset 000891.

Beinlich et al. (2024), Science 383, 1471, doi:10.1126/science.adn1011, "Oxygen imaging of
hypoxic pockets in the mouse cerebral cortex".

Each NWB file holds one recording: a motion-corrected bioluminescence (BLI) image series of
shape (x, y, frames) at 1 Hz, whose `comments` give the pixel size ("Resolution: 2.35
um/pixel"), the condition and the drug. Most files also hold eight unlabelled 1 kHz channels
(`clamp1` to `clamp8`); in the files read here clamp1 carries the camera frame trigger and
another channel the air puff pulses. The calibration sessions hold the O2 electrode
(`Sensor1_O2_mmHg_`, with timestamps). Files are streamed from the archive at the pinned version;
nothing is written to disk.

Where the parameters come from (claims file header, D1 to D9, which cites the Methods,
"Hypoxic Pocket detection", and the code OxygenDynamics_Master.m at commit a3f4bee):

- Detrending each pixel with a 3rd degree polynomial over time, the 21 x 21 pixel mean filter,
  regions of 100 to 6400 pixels with circularity at least 0.3 (Eq. 2 and 3), durations of 3 to
  150 frames, the 20 s baseline before an event (20 s after it for events in the first 20 s):
  Methods.
- Main reading ("methods"): the active area is the pixels above the frame mean in at least 25%
  of frames, with enclosed holes filled (Methods); z-score of each pixel over time (Eq. 1); no
  temporal smoothing; detection above the 98th percentile (Methods).
- Variant ("code"): the code's active area (fraction of frames above the frame mean, above the
  30th percentile of that fraction), the code's z-score (each frame z-scored, then each pixel's
  trace divided by the square root of its SD; normalize_to_z_stat), Gaussian temporal smoothing
  (smoothdata, window 5 frames) and the 99th percentile (PercentileDetectionThres = 99).
- In both: the 20-pixel border is clipped and the percentile taken over the clipped frame, a
  region with more than half its pixels outside the active area is dropped, and tracking joins a
  later region to a pocket when their overlap exceeds 60% of either (the pocket's union of pixels
  or the new region), as in the code (claims header). A pocket row (an ROI) holds events: runs of
  consecutive frames in which it is detected.
- Not run: the code's correlation-based merging and noise filters, the 20 s minimum gap between
  events of a ROI, and the manual curation (header D5 reading (a), the Methods). Circularity uses
  scikit-image's perimeter, which is close to but not the same as Matlab's.
- Pocket size and diameter: mean over the event's frames of the region area and equivalent
  diameter, times pixel size squared or pixel size (code, claims header).
- Amplitude (D6): from the raw motion-corrected trace averaged over the event's pixels, relative
  to the mean of the 20 s before; (a) the minimum during the event, (b) the mean during it.
"""

from __future__ import annotations

import re
import time

import h5py
import numpy as np
import remfile
from dandi.dandiapi import DandiAPIClient
from scipy import ndimage
from skimage import measure

DANDISET_ID = "000891"
DANDISET_VERSION = "0.240215.0831"

SMOOTH = 10                  # code: 21 x 21 window = 2 * SMOOTH + 1
BORDER = 20                  # code: Pixel_frame = 2 * SMOOTH
MIN_AREA, MAX_AREA = 100, 6400
MIN_CIRC = 0.3
MIN_DUR, MAX_DUR = 3, 150    # frames at 1 Hz
OVERLAP = 0.6                # code: sink_overlap_thres
BASELINE_S = 20

READINGS = {
    "methods": dict(percentile=98, mask="methods", zscore="pixel", tsmooth=False),
    "code": dict(percentile=99, mask="code", zscore="code", tsmooth=True),
}

_client = None
_assets = {}


def dandiset():
    global _client
    if _client is None:
        _client = DandiAPIClient()
    return _client.get_dandiset(DANDISET_ID, DANDISET_VERSION)


def asset_url(path):
    if path not in _assets:
        _assets[path] = dandiset().get_asset_by_path(path).get_content_url(
            follow_redirects=1, strip_query=True)
    return _assets[path]


def open_file(path):
    return h5py.File(remfile.File(asset_url(path)), "r")


def image_series(f):
    """Names of the image series in a file (the 3-d acquisitions)."""
    return [k for k, g in f["acquisition"].items() if "data" in g and g["data"].ndim == 3]


def pixel_size(comments):
    """um per pixel from the series' comments ('Resolution: 2.35 um/pixel')."""
    return float(re.search(r"Resolution:\s*([\d.]+)", comments).group(1))


def load_stack(path, series=None, frames=None, block=100):
    """Read an image series as uint16 (frames, x, y), with its pixel size and comments."""
    f = open_file(path)
    name = series or image_series(f)[0]
    g = f["acquisition"][name]
    d = g["data"]
    lo, hi = (0, d.shape[2]) if frames is None else frames
    t0 = time.time()
    stack = np.empty((hi - lo, d.shape[0], d.shape[1]), d.dtype)
    for i in range(lo, hi, block):
        j = min(i + block, hi)
        stack[i - lo:j - lo] = np.moveaxis(d[:, :, i:j], 2, 0)
    comments = g.attrs.get("comments")
    comments = comments.decode() if isinstance(comments, bytes) else comments
    return stack, pixel_size(comments), comments, time.time() - t0


def detrend(stack, degree=3, block=32768):
    """Subtract a per-pixel polynomial in time (least squares), in place."""
    T = stack.shape[0]
    x = np.linspace(-1, 1, T)
    X = np.vander(x, degree + 1)
    P = np.linalg.pinv(X).astype(np.float32)
    X = X.astype(np.float32)
    flat = stack.reshape(T, -1)
    for i in range(0, flat.shape[1], block):
        b = flat[:, i:i + block]
        b -= X @ (P @ b)
    return stack


def active_area(detr, kind):
    """Active recording tissue area (Methods, or the code's reading)."""
    mean_f = detr.mean(axis=(1, 2))
    frac = np.zeros(detr.shape[1:], np.float32)
    for t in range(detr.shape[0]):
        frac += detr[t] > mean_f[t]
    frac /= detr.shape[0]
    if kind == "methods":
        return ndimage.binary_fill_holes(frac >= 0.25)
    return frac > np.percentile(frac, 30)


def zscore(detr, kind, block=32):
    """z-score in place, in blocks of rows so that no full-size temporary is made."""
    if kind == "code":
        # code: z-score each frame, then each pixel over time divided by sqrt(SD)
        for t in range(detr.shape[0]):
            fr = detr[t]
            fr -= fr.mean()
            fr /= fr.std()
    for i in range(0, detr.shape[1], block):
        b = detr[:, i:i + block]
        mu = b.mean(axis=0)
        sd = b.std(axis=0)
        if kind == "code":
            sd = np.sqrt(sd)
        sd[sd == 0] = 1
        b -= mu
        b /= sd
    return detr


def circularity(area, perim):
    """Matlab regionprops circularity (Methods Eq. 2 and 3)."""
    if perim <= 0:
        return 0.0
    r = perim / (2 * np.pi) + 0.5
    return (4 * np.pi * area / perim ** 2) * (1 - 0.5 / r) ** 2


def detect_regions(z, mask, percentile, tsmooth):
    """Per frame, regions of the inverted, filtered z-stack above the percentile.

    Returns a label stack (frames, x, y) of the clipped field and a list of per-frame region
    tables (label, area, equivalent diameter, circularity).
    """
    for t in range(z.shape[0]):
        z[t] = ndimage.uniform_filter(z[t], size=2 * SMOOTH + 1, mode="constant")
    if tsmooth:
        # Matlab smoothdata(...,'gaussian',5): window of 5 frames, sigma = window / 5
        for i in range(0, z.shape[1], 32):
            z[:, i:i + 32] = ndimage.gaussian_filter1d(z[:, i:i + 32], sigma=1.0, axis=0,
                                                       truncate=2.0, mode="nearest")
    mclip = mask[BORDER:-BORDER, BORDER:-BORDER]
    labels = np.zeros((z.shape[0], z.shape[1] - 2 * BORDER, z.shape[2] - 2 * BORDER), np.int16)
    tables = []
    for t in range(z.shape[0]):
        zc = -z[t, BORDER:-BORDER, BORDER:-BORDER]
        lab, n = ndimage.label(zc > np.percentile(zc, percentile))
        rows = []
        k = 0
        for p in measure.regionprops(lab):
            a = p.area
            if a < MIN_AREA or a > MAX_AREA:
                continue
            c = circularity(a, p.perimeter)
            if c < MIN_CIRC:
                continue
            coords = p.coords
            if (~mclip[coords[:, 0], coords[:, 1]]).mean() > 0.5:
                continue
            k += 1
            labels[t, coords[:, 0], coords[:, 1]] = k
            rows.append((k, a, p.equivalent_diameter_area, c, p.centroid))
        tables.append(rows)
    return labels, tables


def track(labels, tables):
    """Join regions across frames by overlap (code, STEP 8). Returns ROIs: lists of
    (frame, region label) and their pixel unions (flat indices into the clipped frame)."""
    T = labels.shape[0]
    flat = labels.reshape(T, -1)
    used = [set() for _ in range(T)]
    sizes = [{r[0]: r[1] for r in rows} for rows in tables]
    rois = []
    for i in range(T - MIN_DUR):
        for (k, a, *_r) in tables[i]:
            if k in used[i]:
                continue
            used[i].add(k)
            union = np.flatnonzero(flat[i] == k)
            members = [(i, k)]
            f = i + 1
            while f < T:
                sub = flat[f:, union]
                hit = np.flatnonzero((sub > 0).any(axis=1))
                grown = False
                for h in hit:
                    ff = f + h
                    labs, counts = np.unique(sub[h][sub[h] > 0], return_counts=True)
                    new = []
                    for lab_, cnt in zip(labs, counts):
                        if lab_ in used[ff]:
                            continue
                        if cnt > OVERLAP * sizes[ff][lab_] or cnt > OVERLAP * len(union):
                            new.append(lab_)
                    if new:
                        for lab_ in new:
                            used[ff].add(lab_)
                            members.append((ff, lab_))
                        pix = np.flatnonzero(np.isin(flat[ff], new))
                        union = np.union1d(union, pix)
                        f = ff + 1
                        grown = True
                        break
                if not grown:
                    break
            rois.append((members, union))
    return rois


def events_from_rois(rois, tables):
    """Split each ROI into events (runs of consecutive frames) and keep 3 to 150 frames."""
    props = [{r[0]: r for r in rows} for rows in tables]
    events = []
    for roi_id, (members, _union) in enumerate(rois):
        byf = {}
        for f, lab in members:
            byf.setdefault(f, []).append(lab)
        frames = sorted(byf)
        runs, cur = [], [frames[0]]
        for f in frames[1:]:
            if f == cur[-1] + 1:
                cur.append(f)
            else:
                runs.append(cur)
                cur = [f]
        runs.append(cur)
        for run in runs:
            if not (MIN_DUR <= len(run) <= MAX_DUR):
                continue
            areas, diams, circs, cents = [], [], [], []
            for f in run:
                labs = byf[f]
                a = sum(props[f][l][1] for l in labs)
                areas.append(a)
                diams.append(np.sqrt(4 * a / np.pi) if len(labs) > 1 else props[f][labs[0]][2])
                circs.append(np.mean([props[f][l][3] for l in labs]))
                cents.append(np.mean([props[f][l][4] for l in labs], axis=0))
            events.append(dict(roi=roi_id, start=run[0], end=run[-1], dur=len(run),
                               frames=run, labs=[byf[f] for f in run],
                               area_px=float(np.mean(areas)), diam_px=float(np.mean(diams)),
                               circ=float(np.mean(circs)),
                               cy=float(np.mean([c[0] for c in cents])) + BORDER,
                               cx=float(np.mean([c[1] for c in cents])) + BORDER))
    return events


def amplitudes(raw, labels, events):
    """Amplitude (D6): dB/B of the raw trace over the event's pixels against the 20 s before
    (20 s after the end when the event starts within the first 20 s). Returns (min, mean)."""
    T = raw.shape[0]
    rc = raw[:, BORDER:-BORDER, BORDER:-BORDER].reshape(T, -1)  # a copy, uint16
    fl = labels.reshape(T, -1)
    out = []
    for e in events:
        pix = np.unique(np.concatenate([np.flatnonzero(np.isin(fl[f], labs))
                                        for f, labs in zip(e["frames"], e["labs"])]))
        tr = rc[:, pix].mean(axis=1, dtype=np.float64)
        s, en = e["start"], e["end"]
        if s >= BASELINE_S:
            base = tr[s - BASELINE_S:s].mean()
        else:
            base = tr[en + 1:en + 1 + BASELINE_S].mean()
        during = tr[s:en + 1]
        out.append((100 * (during.min() / base - 1), 100 * (during.mean() / base - 1)))
    return np.array(out).reshape(-1, 2)


def analyse(path, series=None, readings=("methods", "code"), frames=None, keep_traces=False):
    """Run the detection on one recording under each reading. Returns a dict per reading with
    the events table, per-frame counts and covered pixels, and recording facts."""
    import pandas as pd
    raw, px, comments, t_read = load_stack(path, series, frames)
    T, H, W = raw.shape
    out = dict(path=path, px=px, T=T, H=H, W=W, comments=comments, t_read=t_read,
               whole_field=raw.reshape(T, -1).mean(axis=1, dtype=np.float64))
    for name in readings:
        r = READINGS[name]
        t0 = time.time()
        z = detrend(raw.astype(np.float32))
        mask = active_area(z, r["mask"])
        z = zscore(z, r["zscore"])
        labels, tables = detect_regions(z, mask, r["percentile"], r["tsmooth"])
        del z
        rois = track(labels, tables)
        ev = events_from_rois(rois, tables)
        amp = amplitudes(raw, labels, ev)
        cnt = np.zeros(T)
        cov = np.zeros(T)
        for e in ev:
            for f, labs in zip(e["frames"], e["labs"]):
                cnt[f] += 1
                cov[f] += sum(next(row[1] for row in tables[f] if row[0] == l) for l in labs)
        df = pd.DataFrame([{k: v for k, v in e.items() if k not in ("frames", "labs")}
                           for e in ev])
        if len(df):
            df["amp_min"] = amp[:, 0]
            df["amp_mean"] = amp[:, 1]
        mclip = mask[BORDER:-BORDER, BORDER:-BORDER]
        out[name] = dict(events=df, count=cnt, covered_px=cov, active_px=int(mask.sum()),
                         active_px_clip=int(mclip.sum()), n_rois_all=len(rois),
                         n_rois_events=int(df["roi"].nunique()) if len(df) else 0,
                         seconds=time.time() - t0)
        if keep_traces:
            out[name]["labels"] = labels
    return out


# ---------------------------------------------------------------------------
# Whole-field traces, clamp channels and the O2 electrode

def whole_field(path, series=None, block=50, mask=None):
    """Mean BLI over the whole field of view (or a boolean mask) per frame, read in blocks."""
    f = open_file(path)
    d = f["acquisition"][series or image_series(f)[0]]["data"]
    out = []
    for i in range(0, d.shape[2], block):
        b = d[:, :, i:i + block].astype(np.float32)
        out.append(b.mean(axis=(0, 1)) if mask is None else b[mask].mean(axis=0))
    return np.concatenate(out)


def pulse_onsets(path, channel, gap_s=1.0):
    """Rising edges of a 1 kHz TTL channel, in s from its start; with the first edge of each
    train (edges separated by more than gap_s)."""
    f = open_file(path)
    g = f["acquisition"][channel]
    x = g["data"][:]
    rate = float(g["starting_time"].attrs["rate"])
    hi = x > (x.min() + x.max()) / 2
    edges = np.flatnonzero(np.diff(hi.astype(np.int8)) == 1) / rate
    trains = edges[np.r_[True, np.diff(edges) > gap_s]] if len(edges) else edges
    return edges, trains


def electrode(path):
    """O2 electrode trace (Sensor1_O2_mmHg_): timestamps in s and pO2 in mmHg."""
    f = open_file(path)
    g = f["acquisition"]["Sensor1_O2_mmHg_"]
    return g["timestamps"][:], g["data"][:]


# ---------------------------------------------------------------------------
# Sessions of the dataset, by experiment (from the files' comments and session descriptions)

def _p(sub, ses):
    return f"sub-{sub}/sub-{sub}_ses-{ses}_image.nwb"


KX = {s: _p(s, f"{s}-baseline") for s in ["FB2311", "FB2316", "FB2317", "FB2318", "FB2319",
                                          "FB2320"]}
KX.update({s: _p(s, s) for s in ["FB237", "FB238", "FB239"]})
AWAKE = {s: _p(s, s) for s in ["F120", "F134", "F136", "M189"]}
AWAKE.update({s: _p(s, f"{s}-baseline-awake") for s in ["FB2312", "FB2314", "FB2315"]})
AWAKE.update({f"ID{n}": _p(f"ID{n}", f"M{n}-01-baseline-awake") for n in [400, 401, 402, 403]})
ISO = {s: _p(s, f"{s}-baseline-iso") for s in ["FB2312", "FB2314", "FB2315"]}
ISO.update({f"ID{n}": _p(f"ID{n}", f"M{n}-03-baseline-iso") for n in [400, 401, 402, 403]})
RUNNING = {"ID01-Geriatric": _p("ID01-Geriatric", "ID01-20201204"),
           "ID02-Geriatric": _p("ID02-Geriatric", "ID02-20201204"),
           "ID03-Geriatric": _p("ID03-Geriatric", "ID03-20201204"),
           "ID13": _p("ID13", "ID13-20200917"), "ID14": _p("ID14", "ID14-20200929"),
           "ID18": _p("ID18", "ID18-20201008"), "ID20": _p("ID20", "ID20-20201013"),
           "ID23": _p("ID23", "ID23-20201013"), "ID25": _p("ID25", "ID25-20201020"),
           "ID26": _p("ID26", "ID26-20201020")}
HYPERCAPNIA = {s: _p(s, f"{s}-Hypercapnia") for s in ["FB2359", "FB2360"]}
HYPERCAPNIA.update({s: _p(s, s) for s in ["M441", "M442", "M443", "M444"]})
HYPEROXIA = {s: _p(s, s) for s in ["FB2356", "FB2357", "FB2358"]}
HYPEROXIA.update({s: _p(s, f"{s}-Hyperoxia") for s in ["FB2359", "FB2360"]})
MICROSPHERES = {s: _p(s, s) for s in ["FB2352", "FB2353", "FB2354", "FB2355", "FB2364"]}
WHISKER_KX30 = {s: _p(s, f"{s}-whisker") for s in ["FB2311", "FB2316", "FB2317", "FB2318",
                                                   "FB2319", "FB2320"]}
WHISKER_AWAKE = {}
WHISKER_KX = {}
for _s, _d in [("leica191115-A1", "leica191115-A1"), ("leica191118-A2", "leica191118-A2"),
               ("nm200109-A3", "nm200109-A3"), ("nm200113-A1", "nm200113-A1"),
               ("nm200330-A2", "nm200330-A2"), ("nm200416-A1", "nm200416-A1"),
               ("nm200417-A2", "nm200417-A2"), ("nm200423-A2", "nm200423-A2")]:
    WHISKER_AWAKE[_s] = _p(_s, f"{_d}-awake")
    WHISKER_KX[_s] = _p(_s, f"{_d}-KX")
CALIBRATION = {"nm190819": _p("nm190819", "nm190819"), "nm190823": _p("nm190823", "nm190823"),
               "nm190906": _p("nm190906", "nm190906"),
               "nm190910-01001": _p("nm190910", "nm190910-01001"),
               "nm190910-01002": _p("nm190910", "nm190910-01002"),
               "nm190911-A1": _p("nm190911-A1", "nm190911"),
               "nm190912-A1": _p("nm190912-A1", "nm190912")}
IOSI = {s: _p(s, s) for s in ["FB2328", "FB2361", "FB2362"]}
MNEONGREEN = _p("FB2411", "FB2411")


# ---------------------------------------------------------------------------
# Statistics shared by the notebooks

def rm_anova(Y):
    """One-way repeated measures ANOVA on Y (subjects x conditions), with the
    Greenhouse-Geisser epsilon and Tukey comparisons on the pooled error (as Prism does)."""
    from scipy import stats
    n, k = Y.shape
    gm = Y.mean()
    ss_cond = n * ((Y.mean(0) - gm) ** 2).sum()
    ss_subj = k * ((Y.mean(1) - gm) ** 2).sum()
    ss_err = ((Y - gm) ** 2).sum() - ss_cond - ss_subj
    df1, df2 = k - 1, (k - 1) * (n - 1)
    F = (ss_cond / df1) / (ss_err / df2)
    C = np.cov(Y, rowvar=False)
    Cc = C - C.mean(0) - C.mean(1)[:, None] + C.mean()
    eps = min(1.0, np.trace(Cc) ** 2 / ((k - 1) * (Cc ** 2).sum()))
    p = stats.f.sf(F, df1 * eps, df2 * eps)
    mse = ss_err / df2
    tukey = {}
    for i in range(k):
        for j in range(i + 1, k):
            q = abs(Y[:, i].mean() - Y[:, j].mean()) / np.sqrt(mse / n)
            tukey[(i, j)] = float(stats.studentized_range.sf(q, k, df2))
    return dict(F=float(F), df=(df1 * eps, df2 * eps), eps=float(eps), p=float(p), tukey=tukey)


def lme(df, value, group, subject="mouse", levels=None):
    """See _lme; a fit that fails returns NaN statistics, reported as failed."""
    import warnings
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return _lme(df, value, group, subject, levels)
    except Exception as err:  # noqa: BLE001 - reported in the notebook as a failed fit
        levels = levels or sorted(df[group].unique())
        pairs = {(a, b): dict(diff=np.nan, t=np.nan, p=np.nan)
                 for i, a in enumerate(levels) for b in levels[i + 1:]}
        return dict(chi2=np.nan, df=len(levels) - 1, p=np.nan, pairs=pairs, model=None,
                    error=repr(err))


def _lme(df, value, group, subject="mouse", levels=None):
    """Linear mixed model value ~ group with a random intercept per subject (the Methods' nlme
    model), and Tukey-adjusted pairwise comparisons of the group means (emmeans)."""
    import statsmodels.formula.api as smf
    from scipy import stats
    levels = levels or sorted(df[group].unique())
    d = df[[value, group, subject]].dropna().copy()
    d[group] = pd_categorical(d[group], levels)
    m = smf.mixedlm(f"{value} ~ C({group})", d, groups=d[subject]).fit(reml=True)
    names = [n for n in m.fe_params.index if n.startswith("C(")]
    # Wald test of the group effect
    idx = [list(m.fe_params.index).index(n) for n in names]
    b = m.fe_params.values[idx]
    V = m.cov_params().values[np.ix_(idx, idx)]
    W = float(b @ np.linalg.solve(V, b))
    p_group = float(stats.chi2.sf(W, len(idx)))
    # pairwise contrasts on the group means
    k = len(levels)
    L = {levels[0]: np.zeros(len(m.fe_params))}
    for lev, n in zip(levels[1:], names):
        v = np.zeros(len(m.fe_params))
        v[list(m.fe_params.index).index(n)] = 1
        L[lev] = v
    Vfull = m.cov_params().values[:len(m.fe_params), :len(m.fe_params)]
    pairs = {}
    for i in range(k):
        for j in range(i + 1, k):
            c = L[levels[j]] - L[levels[i]]
            est = float(c @ m.fe_params.values)
            se = float(np.sqrt(c @ Vfull @ c))
            t = est / se
            p = float(stats.studentized_range.sf(abs(t) * np.sqrt(2), k, 1e6)) if k > 2 else \
                float(2 * stats.norm.sf(abs(t)))
            pairs[(levels[i], levels[j])] = dict(diff=est, t=t, p=p)
    return dict(chi2=W, df=len(idx), p=p_group, pairs=pairs, model=m)


def pd_categorical(s, levels):
    import pandas as pd
    return pd.Categorical(s, categories=levels)


def summarise(path, series=None, ttl=False):
    """Detection under both readings on one recording, reduced to what the notebooks use:
    the events tables, per-frame counts and covered pixels, recording facts and, for the
    whisker recordings, the frame times (clamp1) and the air-puff train onsets."""
    if series is None:
        f = open_file(path)
        names = image_series(f)
        series = next((n for n in names if "BLI" in n), names[0])
    o = analyse(path, series)
    if ttl:
        f = open_file(path)
        frames_t, _ = pulse_onsets(path, "clamp1")
        best = None
        for c in [k for k in f["acquisition"] if k.startswith("clamp") and k != "clamp1"]:
            edges, trains = pulse_onsets(path, c)
            if 100 <= len(edges) <= 5000 and 3 <= len(trains) <= 20:
                best = (c, edges, trains)
                break
        o["frame_times"] = frames_t
        o["puff_channel"] = best[0] if best else None
        o["puff_edges"] = best[1] if best else None
        o["puff_trains"] = best[2] if best else None
    return o


# ---------------------------------------------------------------------------
# O2 calibration (Methods, "In vivo oxygen calibration")

# "BLI recordings were normalized to the average BLI of the first 60 seconds at normoxic
# conditions. Intensity changes upon O2 concentration change were calculated as the average of
# the last 30 seconds of each indicated O2 level (e.g. 30 - 60 s for 20%, 90 - 120 s for 40%)":
# one-minute levels starting at 0, 60, 120, ... s.
LEVEL_STARTS = np.arange(0, 420, 60)
STEP_INDEX = {"increase_a": 1, "increase_b": 3, "decrease": 5}


def calibration_trials():
    """Each calibration session with its whole-field BLI (normalized to the first 60 s, in %)
    and its electrode pO2 on the 1 s frame grid. A session is a trial when it covers the first
    six levels (360 frames) and its pO2 changes by more than 10 mmHg; the larger of the two
    increases in pO2 is taken as the 40% step, the other as 30%, the decrease as 10%."""
    out = {}
    for name, path in CALIBRATION.items():
        f = open_file(path)
        n = f["acquisition"][image_series(f)[0]]["data"].shape[2]
        ts, o2 = electrode(path)
        rec = dict(n_frames=n, ts=ts, o2=o2, trial=False)
        if n >= 360:
            bli = whole_field(path)
            rec["bli"] = 100 * bli / bli[:60].mean()
            rec["po2"] = np.interp(np.arange(n) + 0.5, ts, o2)
            starts = [s for s in LEVEL_STARTS if s + 60 <= n]
            rec["lv_bli"] = np.array([rec["bli"][s + 30:s + 60].mean() for s in starts]) - 100
            rec["lv_po2"] = (np.array([rec["po2"][s + 30:s + 60].mean() for s in starts])
                             - rec["po2"][:60].mean())
            rec["trial"] = bool(np.ptp(o2) > 10)
            a, b = STEP_INDEX["increase_a"], STEP_INDEX["increase_b"]
            i40, i30 = (a, b) if rec["lv_po2"][a] >= rec["lv_po2"][b] else (b, a)
            rec["steps"] = {"40": i40, "30": i30, "10": STEP_INDEX["decrease"]}
        out[name] = rec
    return out


def analyse_iosi(path, reading, block=50):
    """Detection on an intrinsic optical recording (Methods, "IOS analysis": the raw
    reflectance inverted and normalized, dR/R, then the pocket detection). The stack is read as
    -R / mean(R) - 1 per pixel, in float32, and processed in place under one reading; no raw
    copy is kept (no amplitude is computed), to fit the 1024 x 1024 frames in memory."""
    import pandas as pd
    f = open_file(path)
    name = image_series(f)[0]
    g = f["acquisition"][name]
    d = g["data"]
    T = d.shape[2]
    t0 = time.time()
    z = np.empty((T, d.shape[0], d.shape[1]), np.float32)
    for i in range(0, T, block):
        j = min(i + block, T)
        z[i:j] = np.moveaxis(d[:, :, i:j], 2, 0)
    t_read = time.time() - t0
    mean = z.mean(axis=0)
    mean[mean == 0] = 1
    z /= mean
    z -= 1
    z *= -1
    comments = g.attrs.get("comments")
    comments = comments.decode() if isinstance(comments, bytes) else comments
    px = pixel_size(comments)
    r = READINGS[reading]
    detrend(z)
    mask = active_area(z, r["mask"])
    z = zscore(z, r["zscore"])
    labels, tables = detect_regions(z, mask, r["percentile"], r["tsmooth"])
    del z
    rois = track(labels, tables)
    ev = events_from_rois(rois, tables)
    df = pd.DataFrame([{k: v for k, v in e.items() if k not in ("frames", "labs")} for e in ev])
    return dict(path=path, px=px, T=T, H=d.shape[0], W=d.shape[1], events=df,
                active_px=int(mask.sum()), t_read=t_read, seconds=time.time() - t0)
