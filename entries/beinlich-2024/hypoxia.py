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
  of frames, with enclosed holes filled (Methods), computed on the raw motion-corrected frames
  (an assumption: on the detrended stack every pixel's mean is removed, so nearly every pixel
  passes the 25% rule and the area is the whole field; the Methods give the area's purpose as
  "to account for variability in the field of view across animals", which only the raw frames
  serve); z-score of each pixel over time (Eq. 1); no temporal smoothing; detection above the
  98th percentile (Methods).
- Variant ("code"): the code's active area (fraction of frames above the frame mean in the
  detrended stack, IM_Notrend, above the 30th percentile of that fraction), the code's z-score
  (each frame z-scored, then each pixel's trace divided by the square root of its SD;
  normalize_to_z_stat), Gaussian temporal smoothing (smoothdata, window 5 frames) and the 99th
  percentile (PercentileDetectionThres = 99).
- Variant ("code_b"): the "code" detection followed by the code's automatic filters (header D5
  reading (b)) and the code's event start and end (header D7 reading (b)), from
  OxygenDynamics_Master.m: the 20 s gap rule between events of a pocket (STEP 9, lines 330 to
  382), three passes of merging pockets whose smoothed traces correlate above 0.8 and whose
  pixels overlap by more than 70%, dropping pockets flagged as noise (lines 473 to 918), and
  Start and End where the smoothed trace comes within 0.015 of its 7th-degree trend, Duration =
  End - Start (lines 1161 to 1238). See code_filters. The code's amplitude rule (no event above
  2.5) only sets a flag that the pooling script does not use (GetHypoxicEventsStats.m, filter
  commented out), so it is not applied. The manual curation cannot be repeated.
- Variant ("methods_b"): the "methods" detection followed by the same filters and event start
  and end, which the header's readings do not combine; shown for the KX recordings only. The
  filters run on the methods z stack (no temporal smoothing), whose units differ from the
  code's, so the 0.015 tolerance of Start and End is not calibrated for it.
- In all: the 20-pixel border is clipped and the percentile taken over the clipped frame, a
  region with more than half its pixels outside the active area is dropped, and tracking joins a
  later region to a pocket when their overlap exceeds 60% of either (the pocket's union of pixels
  or the new region), as in the code (claims header). A pocket row (an ROI) holds events: runs of
  consecutive frames in which it is detected.
- Circularity is Matlab's regionprops 'Circularity': 4 pi Area / Perimeter^2 with the correction
  (1 - 0.5 / r)^2, r = Perimeter / (2 pi) + 0.5, capped at 1, where Perimeter is the length of
  the traced 8-connected outer boundary (distances between successive boundary pixels, as
  regionprops computes it); see matlab_perimeter.
- Pocket size and diameter: mean over the event's frames of the region area and equivalent
  diameter, times pixel size squared or pixel size (code, claims header).
- Amplitude (D6): from the raw motion-corrected trace averaged over the event's pixels, relative
  to the mean of the 20 s before; (a) the minimum during the event, (b) the mean during it. A
  variant divides the pocket trace by the whole-field trace first, which removes a change of the
  whole field (for example during hypercapnia) from the amplitude.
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
# "code_b" is derived from the "code" detection by code_filters (D5 b, D7 b); "methods_b", a
# variant, from the "methods" detection the same way.
CORR_MERGE = 0.8             # code: Trace_Convo_CrossCor_High threshold
NOISE_PCT = 90               # code: prctile(Trace_Convo_CrossCor_High_sum, 90)
PIX_MERGE = 0.7              # code: overlap of pixel sets for merging
MERGE_PASSES = 3             # code: three identical merge passes
TREND_TOL = 0.015            # code: |trend - trace| < 0.015 for Start and End
GAP_S = 20                   # code: Thesholdtime = 20 * fs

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


def active_area(stack, kind):
    """Active recording tissue area. "methods": on the raw frames, pixels above the frame mean in
    at least 25% of frames, holes filled; "code": on the detrended frames, the fraction of frames
    above the frame mean above its 30th percentile."""
    frac = np.zeros(stack.shape[1:], np.float32)
    for t in range(stack.shape[0]):
        fr = stack[t]
        frac += fr > fr.mean(dtype=np.float64)
    frac /= stack.shape[0]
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


_MOVES = [(0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1), (1, 0), (1, 1)]  # E, NE, ... SE


def matlab_perimeter(image):
    """regionprops 'Perimeter' of a binary region: the 8-connected outer boundary is traced and
    its steps weighted as Matlab's computePerimeterFromBoundary does (Vossepoel and Smeulders
    1982): 0.980 per horizontal or vertical step, 1.406 per diagonal step, minus 0.091 per
    corner (a change of direction)."""
    im = np.pad(np.asarray(image, bool), 1)
    r0, c0 = np.argwhere(im)[0]          # top-most, then left-most pixel
    r, c, d = r0, c0, 7
    steps, first = [], None
    for _ in range(4 * im.size):
        for k in range(8):
            nd = (d + (7 if d % 2 == 0 else 6) + k) % 8
            dr, dc = _MOVES[nd]
            if im[r + dr, c + dc]:
                break
        else:
            return 0.0                   # a single pixel
        if first is None:
            first = nd
        elif r == r0 and c == c0 and nd == first:
            break
        r, c, d = r + dr, c + dc, nd
        steps.append(nd)
    steps = np.array(steps)
    even = steps % 2 == 0
    corner = steps != np.roll(steps, -1)
    return float(even.sum() * 0.980 + (~even).sum() * 1.406 - corner.sum() * 0.091)


def circularity(area, perim):
    """Matlab regionprops circularity (Methods Eq. 2 and 3), with its correction and cap."""
    if perim <= 0:
        return 0.0
    r = perim / (2 * np.pi) + 0.5
    return min(1.0, (4 * np.pi * area / perim ** 2) * (1 - 0.5 / r) ** 2)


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
            c = circularity(a, matlab_perimeter(p.image))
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


def events_from_rois(rois, tables, filter_dur=True):
    """Split each ROI into events (runs of consecutive frames) and keep 3 to 150 frames (all
    runs when filter_dur is False, as the code after merging)."""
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
            if filter_dur and not (MIN_DUR <= len(run) <= MAX_DUR):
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


def event_pixels(labels, events):
    """Flat pixel indices (clipped frame) of each event: the union of its regions."""
    T = labels.shape[0]
    fl = labels.reshape(T, -1)
    return [np.unique(np.concatenate([np.flatnonzero(np.isin(fl[f], labs))
                                      for f, labs in zip(e["frames"], e["labs"])]))
            for e in events]


def amplitudes(raw, pixsets, windows, wf=None):
    """Amplitude (D6): dB/B of the raw trace over each pixel set against the 20 s before the
    window (20 s after its end when it starts within the first 20 s). Returns (min, mean) per
    event, and with wf (the whole-field trace) also (min, mean) of the trace divided by wf."""
    T = raw.shape[0]
    rc = raw[:, BORDER:-BORDER, BORDER:-BORDER].reshape(T, -1)  # a copy, uint16
    out = []
    for pix, (s, en) in zip(pixsets, windows):
        tr = rc[:, pix].mean(axis=1, dtype=np.float64)
        row = []
        for x in ([tr] if wf is None else [tr, tr / wf]):
            base = x[s - BASELINE_S:s].mean() if s >= BASELINE_S else x[en + 1:en + 1 + BASELINE_S].mean()
            during = x[s:en + 1]
            row += [100 * (during.min() / base - 1), 100 * (during.mean() / base - 1)]
        out.append(row)
    return np.array(out).reshape(-1, 2 if wf is None else 4)


def _runs(frames):
    frames = sorted(frames)
    runs, cur = [], [frames[0]]
    for f in frames[1:]:
        if f == cur[-1] + 1:
            cur.append(f)
        else:
            runs.append(cur)
            cur = [f]
    runs.append(cur)
    return runs


def _detrend_rows(X, degree):
    """Subtract a polynomial of each row (polyfit with centering and scaling, as the code)."""
    x = np.linspace(-1, 1, X.shape[1])
    V = np.vander(x, degree + 1)
    return X - (X @ np.linalg.pinv(V).T) @ V.T


def code_filters(zs, labels, rois):
    """The code's automatic steps after tracking (header D5 b) and its event start and end
    (D7 b), from OxygenDynamics_Master.m at a3f4bee. zs is the smoothed z stack (frames, x, y),
    labels the clipped label stack, rois as from track. Returns the pockets as {frame: set of
    region labels}, their smoothed traces, and the events with the code's Start and End.

    1. Runs of 3 to 150 frames are kept (STEP 9, lines 311 to 327).
    2. 20 s gap rule (lines 330 to 382): for two events of a pocket whose gap (start of the
       later minus end of the earlier) is under 20 frames, one is deleted, by the code's cascade
       on the distances of their lengths from 3 and 150 (in effect the shorter).
    3. Three passes (lines 473 to 918): the trace of each pocket (mean smoothed z over the union
       of its pixels in its event frames, all frames, minus a 5th-degree trend) is correlated
       with every other; a pocket is flagged as noise when its count of correlations above 0.8
       exceeds the 90th percentile of the counts. In order, a pocket with partners above 0.8
       that is not flagged absorbs each partner whose pixels overlap its own by more than 70% of
       either (frame by frame union); a pocket without partners is kept; the others (flagged
       with partners, or absorbed) are dropped. The seed's pixels are its own event frames' (the
       code's line 513 indexes the event mask by the position in the sorted list, taken here as
       the intended pocket).
    4. Events are the runs of the merged pockets, not filtered again (as the code). For each,
       with the final trace and its 7th-degree trend: Start is the last frame up to the first
       detected frame where |trend - trace| < 0.015 (else the first detected frame), End the
       first such frame from the last detected frame on (else the last detected frame);
       Duration = End - Start (lines 1161 to 1238)."""
    from scipy import sparse
    T, Hc, Wc = labels.shape
    W = zs.shape[2]
    fl = labels.reshape(T, -1)
    pix_of = {}
    for t in range(T):
        idx = np.flatnonzero(fl[t])
        if len(idx):
            lab = fl[t][idx]
            o = np.argsort(lab, kind="stable")
            u, starts = np.unique(lab[o], return_index=True)
            for k, part in zip(u, np.split(idx[o], starts[1:])):
                pix_of[(t, int(k))] = part

    def pixels(p):
        return np.unique(np.concatenate([pix_of[(f, k)] for f, ks in p.items() for k in ks]))

    # 1 and 2: duration and gap rules
    pockets = []
    m_, M_ = MIN_DUR, MAX_DUR
    for members, _u in rois:
        byf = {}
        for f, k in members:
            byf.setdefault(f, set()).add(int(k))
        runs = [r for r in _runs(byf) if m_ <= len(r) <= M_]
        alive = [True] * len(runs)
        for a in range(len(runs)):
            for b in range(a + 1, len(runs)):
                if not (alive[a] and alive[b]) or runs[b][0] - runs[a][-1] >= GAP_S:
                    continue
                A1, A2 = len(runs[a]), len(runs[b])
                if abs(A2 - m_) < abs(A1 - m_) and abs(A2 - m_) < abs(A1 - M_):
                    alive[b] = False
                elif abs(A2 - M_) < abs(A1 - m_) and abs(A2 - M_) < abs(A1 - M_):
                    alive[b] = False
                elif abs(A1 - m_) < abs(A2 - m_) and abs(A1 - m_) < abs(A2 - M_):
                    alive[a] = False
                elif abs(A1 - M_) < abs(A2 - m_) and abs(A1 - M_) < abs(A2 - M_):
                    alive[a] = False
                elif A1 > A2:
                    alive[b] = False
                else:
                    alive[a] = False
        keep = {f: byf[f] for r, ok in zip(runs, alive) if ok for f in r}
        if keep:
            pockets.append(keep)

    def traces(pk):
        rows, cols, vals = [], [], []
        for i, p in enumerate(pk):
            px = pixels(p)
            full = (px // Wc + BORDER) * W + px % Wc + BORDER
            rows += [i] * len(full)
            cols.append(full)
            vals += [1.0 / len(full)] * len(full)
        Mx = sparse.csr_matrix((vals, (rows, np.concatenate(cols))), shape=(len(pk), zs.shape[1] * W))
        zf = zs.reshape(T, -1)
        tr = np.empty((len(pk), T))
        for t in range(T):
            tr[:, t] = Mx @ zf[t]
        return _detrend_rows(tr, 5)

    # 3: merging passes
    for _pass in range(MERGE_PASSES):
        if len(pockets) < 2:
            break
        tr = traces(pockets)
        with np.errstate(invalid="ignore"):
            C = np.corrcoef(tr)
        hi = (C > CORR_MERGE).sum(axis=1)
        ok = ~(hi > np.percentile(hi, NOISE_PCT))
        pk = [dict(p) for p in pockets]
        new = []
        for i in range(len(pk)):
            row = C[i]
            n_hi = int(np.sum(row > CORR_MERGE))
            if n_hi > 1 and ok[i] and pk[i] is not None:
                partners = np.flatnonzero(row > CORR_MERGE)
                partners = partners[np.argsort(-row[partners], kind="stable")]
                C[i, :] = np.nan
                seed, pk[i] = pk[i], None
                sp = pixels(seed)
                for j in partners:
                    if j == i or pk[j] is None:
                        continue
                    tp = pixels(pk[j])
                    inter = len(np.intersect1d(sp, tp, assume_unique=True))
                    if inter > PIX_MERGE * len(tp) or inter > PIX_MERGE * len(sp):
                        for f, ks in pk[j].items():
                            seed[f] = seed.get(f, set()) | ks
                        C[j, :] = np.nan
                        pk[j] = None
                new.append(seed)
            elif n_hi == 1 and pk[i] is not None:
                new.append(pk[i])
        pockets = new

    # 4: events with the code's Start and End
    events = []
    if not pockets:
        return pockets, np.zeros((0, T)), events
    tr = traces(pockets)
    x = np.linspace(-1, 1, T)
    V = np.vander(x, 8)
    trend = (tr @ np.linalg.pinv(V).T) @ V.T
    close = np.abs(trend - tr) < TREND_TOL
    for i, p in enumerate(pockets):
        for run in _runs(p):
            s, e = run[0], run[-1]
            before = np.flatnonzero(close[i, :s + 1])
            after = np.flatnonzero(close[i, e:])
            start = 0 if s == 0 else (int(before[-1]) if len(before) else s)
            end = e if e == T - 1 else (e + int(after[0]) if len(after) else e)
            events.append(dict(pocket=i, run=run, start=start, end=end, dur=end - start))
    return pockets, tr, events


def _counts(T, ev, tables):
    cnt = np.zeros(T)
    cov = np.zeros(T)
    for e in ev:
        for f, labs in zip(e["frames"], e["labs"]):
            cnt[f] += 1
            cov[f] += sum(next(row[1] for row in tables[f] if row[0] == l) for l in labs)
    return cnt, cov


def _table(ev, amp):
    import pandas as pd
    df = pd.DataFrame([{k: v for k, v in e.items() if k not in ("frames", "labs")} for e in ev])
    if len(df):
        for i, col in enumerate(["amp_min", "amp_mean", "amp_min_wf", "amp_mean_wf"]):
            df[col] = amp[:, i]
    return df


def analyse(path, series=None, readings=("methods", "code", "code_b", "methods_b"), frames=None,
            keep_traces=False):
    """Run the detection on one recording under each reading. Returns a dict per reading with
    the events table, per-frame counts and covered pixels, and recording facts. "code_b" is
    derived from the "code" detection (code_filters), and "methods_b", a variant, from the
    "methods" detection the same way (the filters on the methods z stack, which has no temporal
    smoothing)."""
    raw, px, comments, t_read = load_stack(path, series, frames)
    T, H, W = raw.shape
    wf = raw.reshape(T, -1).mean(axis=1, dtype=np.float64)
    out = dict(path=path, px=px, T=T, H=H, W=W, comments=comments, t_read=t_read,
               whole_field=wf, mean_frame=raw.mean(axis=0, dtype=np.float64).astype(np.float32))
    for name in [r for r in readings if not r.endswith("_b")]:
        r = READINGS[name]
        t0 = time.time()
        z = detrend(raw.astype(np.float32))
        mask = active_area(raw if r["mask"] == "methods" else z, r["mask"])
        extra = {}
        if name == "methods":
            extra["active_px_detrended"] = int(active_area(z, "methods").sum())
        z = zscore(z, r["zscore"])
        labels, tables = detect_regions(z, mask, r["percentile"], r["tsmooth"])
        rois = track(labels, tables)
        ev = events_from_rois(rois, tables)
        amp = amplitudes(raw, event_pixels(labels, ev), [(e["start"], e["end"]) for e in ev], wf)
        cnt, cov = _counts(T, ev, tables)
        df = _table(ev, amp)
        mclip = mask[BORDER:-BORDER, BORDER:-BORDER]
        out[name] = dict(events=df, count=cnt, covered_px=cov, active_px=int(mask.sum()),
                         active_px_clip=int(mclip.sum()), n_rois_all=len(rois),
                         n_rois_events=int(df["roi"].nunique()) if len(df) else 0,
                         seconds=time.time() - t0, **extra)
        if keep_traces:
            out[name]["labels"] = labels
        if f"{name}_b" in readings:
            t0 = time.time()
            pockets, _tr, cev = code_filters(z, labels, rois)
            pev = events_from_rois([([(f, k) for f, ks in p.items() for k in ks], None)
                                    for p in pockets], tables, filter_dur=False)
            fl = labels.reshape(T, -1)
            ppix = [np.unique(np.concatenate([np.flatnonzero(np.isin(fl[f], list(ks)))
                                              for f, ks in p.items()])) for p in pockets]
            amp = amplitudes(raw, [ppix[c["pocket"]] for c in cev],
                             [(c["start"], c["end"]) for c in cev], wf)
            cnt = np.zeros(T)
            cov = np.zeros(T)
            for c in cev:
                cnt[c["start"]:c["start"] + c["dur"]] += 1
                cov[c["start"]:c["start"] + c["dur"]] += len(ppix[c["pocket"]])
            for e, c in zip(pev, cev):
                e.update(det_start=e["start"], det_dur=e["dur"], start=c["start"], end=c["end"],
                         dur=c["dur"])
            df = _table(pev, amp)
            out[f"{name}_b"] = dict(events=df, count=cnt, covered_px=cov,
                                    active_px=out[name]["active_px"],
                                    active_px_clip=out[name]["active_px_clip"],
                                    n_rois_all=len(pockets),
                                    n_rois_events=int(df["roi"].nunique()) if len(df) else 0,
                                    seconds=time.time() - t0)
        del z
    return out


def square_events(stack, px, side_um, thr=-0.206, dmin=MIN_DUR, dmax=MAX_DUR):
    """figs9 reading (b) with a grid in place of manually drawn squares: the frame inside the
    20-pixel border is tiled with squares of side_um (rounded to pixels); each square's mean
    trace is divided by its 3rd-degree polynomial trend (as the detection detrends), and the
    square counts when dB/B stays at or below thr (-20.6%, the claims file) for 3 to 150
    consecutive frames. The grid and the square sides are this attempt's choice (the paper's
    squares were drawn by hand, fig. S9B, and their size is not given). Returns the number of
    squares, the fraction that count and the median of each square's lowest dB/B."""
    s = max(1, int(round(side_um / px)))
    T, X, Y = stack.shape
    tr = np.array([stack[:, x:x + s, y:y + s].mean(axis=(1, 2), dtype=np.float64)
                   for x in range(BORDER, X - BORDER - s + 1, s)
                   for y in range(BORDER, Y - BORDER - s + 1, s)])
    V = np.vander(np.linspace(-1, 1, T), 4)
    coef, *_ = np.linalg.lstsq(V, tr.T, rcond=None)
    dbb = tr / (V @ coef).T - 1
    hit = np.zeros(len(dbb), bool)
    for i, row in enumerate(dbb):
        d = np.diff(np.r_[0, (row <= thr).astype(np.int8), 0])
        lens = np.flatnonzero(d == -1) - np.flatnonzero(d == 1)
        hit[i] = bool(((lens >= dmin) & (lens <= dmax)).any())
    return dict(side_px=s, squares=len(dbb), fraction=float(hit.mean()),
                median_lowest=float(np.median(dbb.min(axis=1))))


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


def calibration_trials(offsets=None):
    """Each calibration session with its whole-field BLI (normalized to the first 60 s, in %)
    and its electrode pO2 on the 1 s frame grid. A session is a trial when it covers the first
    six levels (360 frames) and its pO2 changes by more than 10 mmHg; the larger of the two
    increases in pO2 is taken as the 40% step, the other as 30%, the decrease as 10%.

    The files place the camera and the electrode both at t = 0, which is assumed by default.
    offsets: {session: s}, the camera started s seconds after the electrode, so that frame t is
    electrode time t + s (a variant; see train_offset)."""
    out = {}
    for name, path in CALIBRATION.items():
        f = open_file(path)
        n = f["acquisition"][image_series(f)[0]]["data"].shape[2]
        ts, o2 = electrode(path)
        rec = dict(n_frames=n, ts=ts, o2=o2, trial=False)
        if n >= 360:
            off = (offsets or {}).get(name, 0.0)
            bli = whole_field(path)
            rec["bli"] = 100 * bli / bli[:60].mean()
            rec["po2"] = np.interp(np.arange(n) + 0.5 + off, ts, o2)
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


def train_offset(path, channel="Raw_Sensor4_Analog_MilliVolt_", max_off=40, block=50):
    """Offset of the camera against the electrode clock, from the 10 s pulses of the
    electrode's analog channel (whisker trains, an inference: the files do not label them).
    For each candidate offset s (camera started s seconds after the electrode), the mean
    whole-field BLI change (%) in the 10 s after each pulse onset against the 10 s before it;
    the offset is the one with the largest response. Returns the pulse onsets (electrode clock),
    the offsets tried and the responses, or None when the channel holds fewer than 2 pulses."""
    f = open_file(path)
    g = f["acquisition"][channel]
    x, ts = g["data"][:], g["timestamps"][:]
    hi = x > (x.min() + x.max()) / 2
    on = ts[np.flatnonzero(np.diff(hi.astype(np.int8)) == 1) + 1]
    if len(on) < 2 or np.ptp(x) < 10:
        return None
    n = whole_field(path, block=block)
    n = 100 * n / n.mean()
    offs = np.arange(-max_off, max_off + 1)
    resp = []
    for off in offs:
        r = [n[int(round(o)) - off:int(round(o)) - off + 10].mean()
             - n[int(round(o)) - off - 10:int(round(o)) - off].mean()
             for o in on if 10 <= int(round(o)) - off <= len(n) - 10]
        resp.append(np.mean(r) if r else np.nan)
    return dict(onsets=on, offsets=offs, response=np.array(resp), bli=n)


def analyse_iosi(path, reading, block=50):
    """Detection on an intrinsic optical recording (Methods, "IOS analysis": the raw
    reflectance inverted and normalized, dR/R, then the pocket detection). The stack is read as
    -R / mean(R) - 1 per pixel, in float32, and processed in place under one reading; no raw
    copy is kept (no amplitude is computed), to fit the 1024 x 1024 frames in memory. The
    methods reading's active area is taken on the reflectance R as recorded, before the
    normalization (as for BLI, on the raw frames). Under "code" the result also holds "code_b",
    the code's filters and event boundaries (code_filters)."""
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
    r = READINGS[reading]
    if r["mask"] == "methods":
        mask = active_area(z, "methods")
    mean = z.mean(axis=0)
    mean[mean == 0] = 1
    z /= mean
    z -= 1
    z *= -1
    comments = g.attrs.get("comments")
    comments = comments.decode() if isinstance(comments, bytes) else comments
    px = pixel_size(comments)
    detrend(z)
    if r["mask"] != "methods":
        mask = active_area(z, r["mask"])
    z = zscore(z, r["zscore"])
    labels, tables = detect_regions(z, mask, r["percentile"], r["tsmooth"])
    rois = track(labels, tables)
    ev = events_from_rois(rois, tables)
    cnt, _cov = _counts(T, ev, tables)
    df = pd.DataFrame([{k: v for k, v in e.items() if k not in ("frames", "labs")} for e in ev])
    out = dict(path=path, px=px, T=T, H=d.shape[0], W=d.shape[1], events=df, count=cnt,
               active_px=int(mask.sum()), t_read=t_read)
    if reading == "code":
        pockets, _tr, cev = code_filters(z, labels, rois)
        pev = events_from_rois([([(f_, k) for f_, ks in p.items() for k in ks], None)
                                for p in pockets], tables, filter_dur=False)
        cntb = np.zeros(T)
        for e, c in zip(pev, cev):
            e.update(det_start=e["start"], det_dur=e["dur"], start=c["start"], end=c["end"],
                     dur=c["dur"])
            cntb[c["start"]:c["start"] + c["dur"]] += 1
        out["code_b"] = dict(out, events=pd.DataFrame(
            [{k: v for k, v in e.items() if k not in ("frames", "labs")} for e in pev]), count=cntb)
    del z
    out["seconds"] = time.time() - t0
    return out


# ---------------------------------------------------------------------------
# Microsphere arrivals (fig3tx, claims reading (a)). The paper does not describe the detection;
# these are choices of this attempt, said to be so: a spot is a pixel group of the 580 nm series
# above mean + k SD of the frame after the temporal median image and a 15 pixel local mean are
# removed (k is shown at two values), at least 2 pixels; spots are linked frame to frame when
# their centroids move at most 3 pixels, and a track of at least 3 frames (claims reading (a))
# is an event: arrival its first frame, departure its last. The ROI is the 21 x 21 pixel square
# around the track's mean centroid (claims reading (a)).

MS_HALF, MS_PRE, MS_MIN_AREA, MS_RADIUS, MS_MIN_LEN = 10, 20, 2, 3.0, 3


def microsphere_spots(ms, k, bg_size=15):
    """Per frame, the centroids (row, col) of the spots of a microsphere stack (frames, x, y)."""
    T, X, Y = ms.shape
    med = np.empty((X, Y), np.float32)
    for r in range(0, X, 32):
        med[r:r + 32] = np.median(ms[:, r:r + 32], axis=0)
    out = []
    for t in range(T):
        d = ms[t].astype(np.float32) - med
        d -= ndimage.uniform_filter(d, bg_size)
        d[:BORDER], d[-BORDER:], d[:, :BORDER], d[:, -BORDER:] = 0, 0, 0, 0
        inner = d[BORDER:-BORDER, BORDER:-BORDER]
        lab, n = ndimage.label(d > inner.mean() + k * inner.std())
        if n == 0:
            out.append(np.zeros((0, 2)))
            continue
        idx = np.arange(1, n + 1)
        area = ndimage.sum(np.ones_like(d), lab, idx)
        c = np.array(ndimage.center_of_mass(d, lab, idx)).reshape(-1, 2)
        out.append(c[area >= MS_MIN_AREA])
    return out


def microsphere_tracks(cents):
    """Greedy nearest-neighbour linking of spots between consecutive frames, no gaps."""
    active, done = [], []
    for t, c in enumerate(cents):
        new, used = [], set()
        for tr in active:
            if len(c):
                dist = np.hypot(*(c - tr["last"]).T)
                dist[list(used)] = np.inf
                j = int(np.argmin(dist))
                if dist[j] <= MS_RADIUS:
                    used.add(j)
                    tr["pts"].append(c[j])
                    tr["last"] = c[j]
                    tr["end"] = t
                    new.append(tr)
                    continue
            done.append(tr)
        for j in range(len(c)):
            if j not in used:
                new.append({"start": t, "end": t, "last": c[j], "pts": [c[j]]})
        active = new
    done += active
    return [dict(arr=tr["start"], dep=tr["end"], cen=np.mean(tr["pts"], 0))
            for tr in done if tr["end"] - tr["start"] + 1 >= MS_MIN_LEN]


def _roi_trace(stack, cen):
    r, c = np.round(cen).astype(int)
    return stack[:, r - MS_HALF:r + MS_HALF + 1, c - MS_HALF:c + MS_HALF + 1].astype(np.float32).mean((1, 2))


def _ms_measures(bli, ms, a, d):
    base = bli[a - MS_PRE:a].mean()
    w = slice(a - MS_PRE, d + MS_PRE + 1)
    r = np.corrcoef(bli[w], ms[w])[0, 1]
    return (100 * (bli[a:d + 1].mean() / base - 1), 100 * (bli[a:d + 1].min() / base - 1),
            np.arctanh(r), d - a + 1)


def microsphere_events(ms, bli, tracks, rng, tries=1000):
    """Per event (window inside the recording): BLI change (%, mean and minimum during the stay
    against the 20 s before arrival), Fisher z of BLI against fluorescence over the window from
    20 s before arrival to 20 s after departure, and duration (s). Also a reference at the same
    ROI with the window moved to a random time that overlaps no event window at an overlapping
    ROI."""
    T = ms.shape[0]
    ok = [e for e in tracks if e["arr"] - MS_PRE >= 0 and e["dep"] + MS_PRE < T]
    ev, null = [], []
    for e in ok:
        tb, tm = _roi_trace(bli, e["cen"]), _roi_trace(ms, e["cen"])
        ev.append(_ms_measures(tb, tm, e["arr"], e["dep"]))
        dur = e["dep"] - e["arr"]
        near = [(o["arr"] - MS_PRE, o["dep"] + MS_PRE) for o in tracks
                if np.all(np.abs(o["cen"] - e["cen"]) < 2 * MS_HALF + 1)]
        for _ in range(tries):
            a = int(rng.integers(MS_PRE, T - MS_PRE - dur))
            if all(a + dur + MS_PRE < s or a - MS_PRE > t for s, t in near):
                null.append(_ms_measures(tb, tm, a, a + dur))
                break
    return np.array(ev).reshape(-1, 4), np.array(null).reshape(-1, 4)
