"""Loading and measures for DANDI:002175 (startle gap detection) and DANDI:002037 (Abeta42 histology).

Wright, Weible, Estes & Wehr (2025), Front. Aging Neurosci. 17:1505908, doi:10.3389/fnagi.2025.1505908.
Letters such as (S), (C), (P) are the shared methods of claims/wright-2025.yaml. Files are streamed from the archive
at the pinned versions and reduced as they load. Nothing is written to disk and no random numbers are drawn.

Behavior, where the parameters come from
- Startle of a trial: area of the rectified piezo signal, 0 to 100 ms after startle onset (Methods, Data analysis),
  stored per trial as `startle_area`. Gap detection: 100 (1 - median gap / median pure startle) per session (same place).
- The first session of a mouse is acclimation and is left out (Methods, Data analysis). The p45 value is the second
  session (claims file, C). The acute baseline is the second session and "post" the mean of the next seven (A).
- Mann-Whitney and signed-rank p-values (T1) use the normal approximation without continuity correction: the largest
  signed-rank Z for 7 pairs is then 2.37, and the printed eta2 of 0.89 (Table 3, WT-Ket, 4 ms) is 2.37 / sqrt(7). With a
  continuity correction it could not be reached. T2 is the exact distribution.
- `EXTRA_MOUSE`: mouse 1465 is an eighth chronic 5XFAD-Ket mouse where the paper has seven. See the notebook.

Histology, where the parameters come from
- The archive does not record the imaged region. `SECTIONS` was read by eye from the 12.5X overviews (shown in the
  notebook): every mouse has a pontine section, then a cortical section. It gives the run number of the first
  overview of the cortical section, and the 100X images of the cortex under it, the middle one second.
- The middle 100X image is taken as primary auditory cortex (ACtx), and the 200X stacks of the pontine section as PRNc.
  ASSUMPTIONS. The paper counted on 200X images (Methods, Imaging). `place_fields` finds those of the cortical section
  in the 100X images, and the area they cover is run as a second reading of ACtx ("fields").
- `PIA_LEFT`, the side of the pia in each mouse's cortical images, was read by eye. A first version took the largest dark
  region as the outside of the brain. In the middle images of mice 2013 and 1983 that was dark tissue or a gap under the
  white matter, and their layers were counted from the wrong side. The first verification round found this for 2013.
- Layers 1, 2, 3, 4, 5a, 5b, 6a, 6b are each 12.5% of the thickness from the pia (Methods, Imaging).
- `UM_200X`: Figure 2A's inset of mouse 1484 shows the field of runs 28124 to 28134, at 1.75 image pixels per figure pixel, and its
  100 um bar is 110 figure pixels long, so a pixel is 100 / (1.75 * 110) = 0.52 um. The sidecar says 0.3225. Images of
  acq-100x are 2 times coarser and overviews 4 times coarser again, measured in the notebook. A constant scale does not
  change % coverage or any rank test or correlation.
- Plaques were outlined by hand in the paper. Here they are pixels brighter than the local background (median filter,
  160 um) by a threshold. ASSUMPTION: the main threshold is 5 robust standard deviations (1.4826 MAD), a common choice in
  fluorescence segmentation, fixed by the author before any group comparison (the notebook cannot show this). `METHODS` lists the other thresholds run.
  Objects under 40 um2 (smaller than a nucleus) or over 5000 um2 (fibres, folds) are dropped, as are those that reach
  into the outer 20 um under the pia, where the tissue edge is bright. (A first version cut such objects at 20 um and
  kept the inner part. It was corrected after the results had been seen. It changes layer 1 only.)
- `ROUND`: the main threshold without elongated objects (minor over major axis of the object's second moments under 0.5),
  a variant that drops vessel-like shapes. The paper gives no shape criterion. 0.5 is a standard choice, not the paper's.
"""
from __future__ import annotations

import io
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import cv2
import h5py
import numpy as np
import pandas as pd
import remfile
import requests
import tifffile
from scipy import ndimage as ndi
from scipy import stats
from skimage.filters import threshold_otsu

BEHAVIOR_ID, BEHAVIOR_VERSION = "002175", "0.261215.2105"
HISTOLOGY_ID, HISTOLOGY_VERSION = "002037", "0.261215.2105"
API = "https://api.dandiarchive.org/api"
EXTRA_MOUSE = "1465"
GAPS = (4, 32, 256)
PERIODS = ["p45", "p60", "p90", "p120", "p150"]
GROUPS = ["WT-Ket", "WT-Sal", "5XFAD-Ket", "5XFAD-Sal"]
cv2.setNumThreads(1)


# --- archive ------------------------------------------------------------------

def _get(url, tries=6):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=90)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(1 + 2 * k)


def list_assets(dandiset, version):
    """Path, size and asset id of every file of a published version."""
    url, rows = f"{API}/dandisets/{dandiset}/versions/{version}/assets/?page_size=1000", []
    while url:
        page = _get(url).json()
        rows += [(a["path"], a["size"], a["asset_id"]) for a in page["results"]]
        url = page["next"]
    return pd.DataFrame(rows, columns=["path", "size", "asset_id"])


def asset_url(asset_id):
    return f"{API}/assets/{asset_id}/download/"


def open_nwb(asset_id, tries=6):
    for k in range(tries):
        try:
            return h5py.File(remfile.File(asset_url(asset_id)), "r")
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(1 + 2 * k)


# --- behavior -----------------------------------------------------------------

def _session(job):
    path, asset_id = job
    for k in range(5):
        try:
            f = open_nwb(asset_id)
            s = {key: f[f"general/subject/{key}"][()].decode() for key in f["general/subject"]}
            t = f["intervals/trials"]
            gap, area, pre = t["gap_duration"][()], t["startle_area"][()], t["prepulse_area"][()]
            onset = t["pulse_onset_time"][()]
            summary = f["processing/behavior/gpias_summary"]
            stored = dict(zip(summary["gap_duration"][()], summary["percent_gpias_area"][()]))
            break
        except OSError:
            if k == 4:
                raise
            time.sleep(1 + 2 * k)
    protocol, treatment = s["description"].split(".")[0].split(" protocol, ")
    genotype = "WT" if s["genotype"].startswith("wild type") else "5XFAD"
    pure = np.median(area[gap == 0])
    row = {"path": path, "asset_id": asset_id, "mouse": s["subject_id"], "genotype": genotype, "sex": s["sex"],
           "protocol": protocol, "treatment": {"ketamine": "Ket", "saline": "Sal"}[treatment],
           "age": int(s["age"].strip("PD")), "start": f["session_start_time"][()].decode(),
           "platform": list(f["general/devices"].values())[0].attrs["description"].split('platform "')[1].split('"')[0],
           "colony": s["description"].split("database): ")[1].split(". Litter")[0],
           "note": f["general/notes"][()].decode(), "subject_fields": ",".join(sorted(f["general/subject"])),
           "trials": len(gap), "pure_trials": int((gap == 0).sum()), "min_gap_trials": int(min((gap == g).sum() for g in GAPS)),
           "startle": pure, "startle_mean": area[gap == 0].mean(), "prepulse": np.median(pre[gap == 0]),
           "area_min": area.min(), "area_max": area.max(), "first_areas": tuple(np.round(area[:20], 6)),
           "first_onset": onset[0]}
    for g in GAPS:
        row[f"gap{g}"] = 100 * (1 - np.median(area[gap == g]) / pure)
        row[f"stored{g}"] = stored[g]
    return row


def load_sessions(workers=12):
    """One row per session: subject, age, pure startle (S1 median, S2 mean) and gap detection (S)."""
    a = list_assets(BEHAVIOR_ID, BEHAVIOR_VERSION)
    a = a[a.path.str.contains("desc-processed")]
    with ProcessPoolExecutor(workers) as ex:
        d = pd.DataFrame(ex.map(_session, zip(a.path, a.asset_id), chunksize=8))
    d["group"] = d.genotype + "-" + d.treatment
    d = d.sort_values(["mouse", "start"]).reset_index(drop=True)
    d["session"] = d.groupby("mouse").cumcount()
    return d


def period(age):
    """The chronic protocol's periods. The files' ages run from 1 day before to 9 days after a period's first day."""
    for name, lo, hi in (("p45", 43, 47), ("p60", 59, 68), ("p90", 90, 98), ("p120", 121, 129), ("p150", 151, 159)):
        if lo <= age <= hi:
            return name
    return None


MEASURES = ["startle", "startle_mean", "gap4", "gap32", "gap256"]


def chronic_values(sessions, combine="mean", drop=(EXTRA_MOUSE,)):
    """One value per mouse and age (C): the baseline session at p45, the mean (C1) or median (C2) of the sessions of
    each later period. Mouse 1397 has one p45 session, which its note calls "baseline day 2"."""
    c = sessions[(sessions.protocol == "Chronic") & ~sessions.mouse.isin(drop)].copy()
    c["period"] = c.age.map(period)
    acclimation = (c.session == 0) & ~c.note.str.contains("baseline day 2")
    c = c[~acclimation]
    return c.groupby(["mouse", "genotype", "treatment", "group", "sex", "period"])[MEASURES].agg(combine).reset_index()


def acute_values(sessions):
    """Per mouse: the baseline session (A), the mean of the 7 post-injection sessions (R1), and the first of them (R2)."""
    a = sessions[sessions.protocol == "Acute"]
    ids = ["mouse", "genotype", "treatment", "group", "sex"]
    base = a[a.session == 1].set_index(ids)[MEASURES]
    post = a[a.session >= 2].groupby(ids)[MEASURES].mean()
    first = a[a.session == 2].set_index(ids)[MEASURES]
    return tuple(x.sort_index().reset_index() for x in (base, post, first))


def raw_piece(asset_id, onset, before=0.35, after=0.35):
    """Piezo signal (V) of a raw file around one pulse, and the sampling rate."""
    f = open_nwb(asset_id)
    data, rate = f["acquisition/startle_piezo/data"], f["acquisition/startle_piezo/starting_time"].attrs["rate"]
    i = int(round(onset * rate))
    return data[i - int(before * rate): i + int(after * rate)] * float(data.attrs["conversion"]), rate


# --- statistics ---------------------------------------------------------------

def mann_whitney(a, b):
    """T1 (normal approximation) and T2 (exact) p, eta2 = Z^2 / N, and the difference of means a - b."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    p = stats.mannwhitneyu(a, b, use_continuity=False, method="asymptotic").pvalue
    exact = stats.mannwhitneyu(a, b, method="exact").pvalue
    return {"p": p, "p_exact": exact, "eta2": stats.norm.isf(p / 2) ** 2 / (len(a) + len(b)), "diff": a.mean() - b.mean(),
            "n": f"{len(a)}/{len(b)}"}


def kruskal(values, groups):
    """Kruskal-Wallis p and eta2 = (H - k + 1) / (N - k)."""
    g = [np.asarray(v, float) for _, v in pd.Series(np.asarray(values)).groupby(np.asarray(groups))]
    h, p = stats.kruskal(*g)
    n, k = sum(map(len, g)), len(g)
    return {"p": p, "eta2": (h - k + 1) / (n - k), "n": n}


def signed_rank(before, after):
    """Signed-rank test of paired values: T1, T2, the effect size Z / sqrt(n) that Table 3 prints, and the mean change."""
    d = np.asarray(after, float) - np.asarray(before, float)
    p = stats.wilcoxon(d, method="asymptotic", correction=False).pvalue
    return {"p": p, "p_exact": stats.wilcoxon(d, method="exact").pvalue, "Z/sqrt(n)": stats.norm.isf(p / 2) / len(d) ** .5,
            "change": d.mean(), "rises": int((d > 0).sum()), "n": len(d)}


def scheirer_ray_hare(values, a, b):
    """Interaction of two factors on ranks: H = SS(interaction | main effects) / MS(total), chi2. eta2 = SS / SS total."""
    y = stats.rankdata(values)
    A = pd.get_dummies(np.asarray(a), drop_first=True).to_numpy(float)
    B = pd.get_dummies(np.asarray(b), drop_first=True).to_numpy(float)
    AB = np.column_stack([A[:, i] * B[:, j] for i in range(A.shape[1]) for j in range(B.shape[1])])
    one = np.ones((len(y), 1))

    def rss(*parts):
        X = np.hstack(parts)
        return ((y - X @ np.linalg.lstsq(X, y, rcond=None)[0]) ** 2).sum()

    ss = rss(one, A, B) - rss(one, A, B, AB)
    h = ss / np.var(y, ddof=1)
    return {"p": stats.chi2.sf(h, AB.shape[1]), "eta2": ss / rss(one), "H": h, "n": len(y)}


def pearson(x, y):
    r, p = stats.pearsonr(x, y)
    return {"r": r, "r2": r * r, "p": p, "n": len(x)}


# --- histology ----------------------------------------------------------------

UM_200X = 100 / (1.75 * 110)
UM_100X = 2 * UM_200X
STATED_UM = {"200X": 0.3225, "100X": 0.645, "12.5X": 5.16}
# mouse: (first overview of the cortical section, (100X images: one end, middle, other end)). Mouse 2013 has two,
# and two are left out: run 31990 of 1975 does not match its overview at the ratio of the others, and run 27779 of 1471
# shows the torn edge of the section, out of focus, with almost no pia.
SECTIONS = {
    "1400": (26954, (26959, 26960, 26963)), "1402": (27076, (27081, 27082, 27085)), "1403": (27216, (27222, 27223, 27226)),
    "1469": (27658, (27663, 27664, 27667)), "1471": (27770, (27775, 27776)), "1481": (27932, (27937, 27938, 27941)),
    "1484": (28099, (28104, 28105, 28110)), "1526": (28672, (28677, 28678, 28681)), "1527": (28771, (28776, 28777, 28780)),
    "1528": (28876, (28881, 28883, 28886)), "1530": (28991, (28996, 28997, 29000)), "1531": (29091, (29095, 29098, 29099)),
    "1574": (30474, (30479, 30480, 30483)), "1577": (30533, (30538, 30540, 30542)), "1975": (31985, (31994, 31993)),
    "1976": (32116, (32121, 32122, 32125)), "1983": (32261, (32266, 32267, 32270)), "2002": (31357, (31362, 31363, 31366)),
    "2007": (31497, (31502, 31503, 31506)), "2008": (32499, (32504, 32505, 32507)), "2013": (32653, (32659, 32658)),
    "2109": (33442, (33447, 33448, 33451)), "2112": (33743, (33748, 33749, 33752)), "2118": (34026, (34031, 34032, 34035))}
PIA_LEFT = ("1400", "1402", "1469", "1471", "1530", "1531", "1577", "2007", "2109")   # the pia is right in the other mice
HALF_SCALE = ("1975", "1976")   # pontine stacks labelled 200X that are at the 100X scale (finding-stack-magnification)
METHODS = ["5 MAD", "3 MAD", "8 MAD", "12 MAD", "10% over bg", "20% over bg", "30% over bg", "half maximum"]
ROUND, MIN_AXIS_RATIO = "5 MAD, round", 0.5
LAYERS = ["1", "2", "3", "4", "5a", "5b", "6a", "6b"]
MIN_AREA, MAX_AREA, PIA_RIM = 40.0, 5000.0, 20.0   # um2, um2, um


def load_images_table():
    """One row per image (the scans.tsv files), with its asset id, joined to participants.tsv."""
    a = list_assets(HISTOLOGY_ID, HISTOLOGY_VERSION).set_index("path").asset_id
    read = lambda p: pd.read_csv(io.BytesIO(_get(asset_url(a[p])).content), sep="\t")
    paths = [p for p in a.index if p.endswith("_scans.tsv")]
    with ThreadPoolExecutor(8) as ex:
        d = pd.concat([t.assign(mouse=p.split("/")[0][4:]) for p, t in zip(paths, ex.map(read, paths))])
    d["run"] = d.filename.str.extract(r"run-(\d+)")[0].astype(int)
    d["asset_id"] = [a[f"sub-{m}/{f}"] for m, f in zip(d.mouse, d.filename)]
    people = read("participants.tsv")
    people["mouse"] = people.participant_id.str[4:]
    people["treatment"] = people.treatment.map({"ketamine": "Ket", "saline": "Sal"})
    return d.sort_values(["mouse", "run"]).reset_index(drop=True), people


def image(asset_id):
    with tifffile.TiffFile(io.BytesIO(_get(asset_url(asset_id)).content)) as f:
        return f.asarray().astype(np.float32)


def _flat(x, s=6):
    x = x.astype(np.float32)
    return x - cv2.GaussianBlur(x, (0, 0), s)


def scale_ratio(fine, coarse, ratios):
    """How many times finer `fine` is than `coarse`, for two images of the same tissue: shrink `fine` by each ratio and
    match it inside `coarse`. Returns (best ratio, its correlation, the best correlation at the other ratios, the box of
    `fine` in `coarse` as x, y, width, height)."""
    scores, boxes, coarse = {}, {}, _flat(coarse)
    for r in ratios:
        t = cv2.resize(fine, None, fx=1 / r, fy=1 / r, interpolation=cv2.INTER_AREA)
        m = 12   # let the smaller image be cropped, so that a ratio of 1 can be tried
        t = t[m:-m, m:-m]
        if t.shape[0] < coarse.shape[0] and t.shape[1] < coarse.shape[1]:
            _, scores[r], _, (x, y) = cv2.minMaxLoc(cv2.matchTemplate(coarse, _flat(t), cv2.TM_CCOEFF_NORMED))
            boxes[r] = (x - m, y - m, t.shape[1] + 2 * m, t.shape[0] + 2 * m)
    best = max(scores, key=scores.get)
    return best, scores[best], max(v for k, v in scores.items() if k != best), boxes[best]


def _background(im, um, window=160.0):
    f = int(round(4 * UM_100X / um))    # computed on pixels of about 4 um, for speed
    small = cv2.resize(im, None, fx=1 / f, fy=1 / f, interpolation=cv2.INTER_AREA)
    b = ndi.median_filter(small, size=int(window / um / f) | 1, mode="reflect")
    return cv2.resize(b, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_LINEAR)


def _objects(excess, bg, sigma, method):
    kind = method.split()
    if kind[-1] == "MAD":
        return excess > float(kind[0]) * sigma
    if kind[-1] == "bg":
        return excess > float(kind[0].rstrip("%")) / 100 * bg
    lab, n = ndi.label(excess > 5 * sigma)       # each 5 MAD object cut at half of its own peak
    peak = ndi.maximum(excess, lab, np.arange(1, n + 1))
    return excess > np.r_[np.inf, np.asarray(peak) / 2][lab]


def _pia(im, dark, side, pad=400):
    """The region outside the pia, as a mask over the image widened by `pad` pixels on every side. In the image it is the
    largest dark region that touches the pial side of the frame. Where the pia leaves the frame it is continued straight,
    along the line fitted to its last 300 pixels."""
    lab, n = ndi.label(dark)
    touches = np.zeros(n + 1, bool)
    touches[lab[:, 0 if side == "L" else -1]] = True
    touches[0] = False
    outside = ndi.binary_fill_holes(lab == np.where(touches, np.bincount(lab.ravel()), 0).argmax())
    y, x = np.nonzero(outside & ndi.binary_dilation(~outside))
    seen = (y > 2) & (y < im.shape[0] - 3) & (x > 2) & (x < im.shape[1] - 3)
    edge = np.c_[x, y][seen].astype(float)
    centre = edge.mean(0)
    axes = np.linalg.svd(edge - centre, full_matrices=False)[2]          # along the pia, across it
    along, across = ((edge - centre) @ axes.T).T
    first, last = along.min(), along.max()
    fits = [np.polyfit(along[k], across[k], n) for k, n in ((along < first + 300, 1), (along > -np.inf, 2), (along > last - 300, 1))]

    def beyond(xy):
        u, v = ((xy - centre) @ axes.T).T
        return v - np.select([u < first, u > last], [np.polyval(fits[0], u), np.polyval(fits[2], u)], np.polyval(fits[1], u))

    sign = np.sign(np.median(beyond(np.argwhere(outside)[:, ::-1])))
    yy, xx = np.mgrid[-pad:im.shape[0] + pad, -pad:im.shape[1] + pad]
    wide = (beyond(np.c_[xx.ravel(), yy.ravel()]) * sign > 0).reshape(xx.shape)
    wide[pad:-pad, pad:-pad] = outside
    return wide, pad


def cortex(im, side, um=UM_100X):
    """Depth below the pia (pixels, -1 outside the tissue) and the depths of the lower edge of layer 6b and of the
    white matter. `side` is the side of the image where the pia is. Dark: below halfway between the darkest and the median
    tissue level. The white matter is the first dark band below 520 um in the median brightness of the tissue against
    depth, gaps left out. Layer 6b ends where the brightness has fallen halfway to it."""
    g = ndi.gaussian_filter(im, 4)
    tissue = np.median(g[g > np.exp(threshold_otsu(np.log(g)))])
    dark = g < (np.percentile(g, .5) + tissue) / 2
    wide, pad = _pia(im, dark, side)
    d = cv2.distanceTransform((~wide).astype(np.uint8), cv2.DIST_L2, cv2.DIST_MASK_PRECISE)[pad:-pad, pad:-pad]
    d[wide[pad:-pad, pad:-pad]] = -1
    x = np.arange(5, 1300, 10)
    prof = np.array([np.median(g[m]) if (m := (d >= c - 5) & (d < c + 5) & ~dark).sum() > 200 else np.nan for c in x])
    x, prof = x[~np.isnan(prof)], prof[~np.isnan(prof)]
    prof = ndi.gaussian_filter1d(prof, 2)
    plateau = np.median(prof[(x > 200) & (x < 500)])
    low = len(x) - 1
    for k in range(np.searchsorted(x, 520 / um), len(x) - 1):
        if prof[k] <= prof[max(0, k - 10):k + 11].min() and prof[k] < .95 * plateau:
            low = k
            break
    m = low
    while m > 0 and prof[m] < (plateau + prof[low]) / 2:
        m -= 1
    return d, x[m], x[low]


def _areas(lab, n, um):
    """Area (um2) and minor over major axis (from the second moments) of each labelled object."""
    y, x = np.nonzero(lab)
    k = lab[y, x]
    mean = lambda v: np.bincount(k, v, minlength=n + 1)[1:] / size
    size = np.bincount(k, minlength=n + 1)[1:]
    mx, my = mean(x), mean(y)
    xx, yy, xy = mean(x * x) - mx ** 2 + 1 / 12, mean(y * y) - my ** 2 + 1 / 12, mean(x * y) - mx * my
    root = np.sqrt((xx - yy) ** 2 + 4 * xy ** 2)
    return size * um ** 2, np.sqrt(np.maximum(xx + yy - root, 0) / (xx + yy + root))


def _with_round(rows_of, ok, ratio, method):
    """Rows for a threshold, and for the main one also those without elongated objects."""
    rows = rows_of(method, ok)
    return rows + rows_of(ROUND, ok & (ratio >= MIN_AXIS_RATIO)) if method == METHODS[0] else rows


def cortex_first(im, um=UM_100X):
    """`cortex` as in the first version of this attempt, kept only to show what its correction changed. The outside is the
    largest dark region wherever it lies, the pia is not continued beyond the frame, and gaps stay in the profile."""
    g = ndi.gaussian_filter(im, 4)
    tissue = np.median(g[g > np.exp(threshold_otsu(np.log(g)))])
    lab, _ = ndi.label(g < (np.percentile(g, .5) + tissue) / 2)
    size = np.bincount(lab.ravel())
    size[0] = 0
    outside = lab == size.argmax()
    d = ndi.distance_transform_edt(~outside)
    d[outside] = -1
    x = np.arange(5, 1300, 10)
    prof = np.array([np.median(g[m]) if (m := (d >= c - 5) & (d < c + 5)).sum() > 200 else np.nan for c in x])
    prof = ndi.gaussian_filter1d(np.where(np.isnan(prof), np.nanmin(prof), prof), 2)
    plateau = np.median(prof[(x > 200) & (x < 500)])
    low = len(x) - 1
    for k in range(np.searchsorted(x, 520 / um), len(x) - 1):
        if prof[k] <= prof[max(0, k - 5):k + 6].min() and prof[k] < .92 * plateau:
            low = k
            break
    m = low
    while m > 0 and prof[m] < (plateau + prof[low]) / 2:
        m -= 1
    return d, x[m], x[low]


def _cortex_job(job):
    mouse, position, asset_id, boxes, first = job
    um, im = UM_100X, image(asset_id)
    d, bottom, wm = cortex_first(im) if first else cortex(im, "L" if mouse in PIA_LEFT else "R")
    inside = (d >= 0) & (d < bottom)
    bg = _background(np.where(d < 0, np.median(im[d >= 0]), im), um)
    excess = ndi.gaussian_filter(im, .8) - bg
    v = excess[inside]
    sigma = 1.4826 * np.median(np.abs(v - np.median(v)))
    layer = np.clip((d / bottom * 8).astype(int), 0, 7)
    regions = {"image": np.ones(im.shape, bool)}
    if boxes:
        regions["fields"] = np.zeros(im.shape, bool)
        for x, y in boxes:
            regions["fields"][max(y, 0):y + im.shape[0] // 2, max(x, 0):x + im.shape[1] // 2] = True
    area = {k: np.bincount(layer[inside & r], minlength=8) * um ** 2 / 1e6 for k, r in regions.items()}
    rows, shown = [], None
    for method in METHODS:
        lab, n = ndi.label(ndi.binary_fill_holes(_objects(excess, bg, sigma, method)))
        at_edge = np.isin(np.arange(1, n + 1), lab[(d < PIA_RIM / um)])
        a, ratio = _areas(lab, n, um)
        cy, cx = np.array(ndi.center_of_mass(lab > 0, lab, np.arange(1, n + 1))).reshape(-1, 2).astype(int).T
        ok = (a >= MIN_AREA) & (a <= MAX_AREA) & inside[cy, cx] & ~at_edge

        def rows_of(name, ok):
            q = {(r, k): ok & mask[cy, cx] & (layer[cy, cx] == k) for r, mask in regions.items() for k in range(8)}
            return [(mouse, position, r, name, LAYERS[k], area[r][k], int(v.sum()), a[v].sum()) for (r, k), v in q.items()]

        rows += _with_round(rows_of, ok, ratio, method)
        if method == METHODS[0]:
            shown = np.r_[0, np.where(ok, np.where(ratio >= MIN_AXIS_RATIO, 1, 2), 0)][lab]
    s = 3
    y, x = (int(np.median(v)) for v in np.nonzero(inside & (layer >= 4)))      # a close-up of the deep layers
    y, x = np.clip(y, 150, im.shape[0] - 150), np.clip(x, 200, im.shape[1] - 200)
    close = np.s_[y - 150:y + 150, x - 200:x + 200]
    return rows, {"mouse": mouse, "close_im": im[close], "close_plaques": shown[close], "position": position, "thickness_um": bottom * um, "white_matter_um": wm * um,
                  "sigma": sigma, "background": np.median(bg[inside]), "im": im[::s, ::s], "plaques": shown[::s, ::s],
                  "depth": d[::s, ::s] / bottom}


def _field_job(job):
    mouse, fields, big = job
    coarse = [np.pad(_flat(cv2.resize(image(a), None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), 4), 60) for a in big]
    rows = []
    for run, planes, asset_id in fields:
        t = _flat(cv2.resize(image(asset_id), None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA), 4)
        found = [cv2.minMaxLoc(cv2.matchTemplate(c, t, cv2.TM_CCOEFF_NORMED)) for c in coarse]
        k = int(np.argmax([f[1] for f in found]))
        rows.append((mouse, run, planes, k, found[k][1], (found[k][3][0] - 60) * 4, (found[k][3][1] - 60) * 4))
    return rows


def place_fields(images, workers=4):
    """Where the 200X Abeta42 stacks of the cortical section lie in the 100X images. A stack is a set of consecutive runs,
    and its middle plane is matched. `position` is the 100X image it fits best, x and y its corner there (pixels)."""
    key = images.set_index(["mouse", "run"]).asset_id
    d, jobs = images[(images.stain == "Abeta42") & (images.magnification == "200X")], []
    for m, (start, runs) in SECTIONS.items():
        q = d[(d.mouse == m) & (d.run >= start)]
        stacks = [s for _, s in q.groupby((q.run.diff() != 1).cumsum())]
        jobs.append((m, [(s.run.iloc[len(s) // 2], len(s), s.asset_id.iloc[len(s) // 2]) for s in stacks], [key[m, r] for r in runs]))
    with ProcessPoolExecutor(workers) as ex:
        return pd.DataFrame([r for o in ex.map(_field_job, jobs) for r in o],
                            columns=["mouse", "run", "planes", "position", "r", "x", "y"])


def measure_cortex(images, fields, workers=4, first=False):
    """Plaques per layer in the 100X images of auditory cortex, for every threshold. `position` 1 is the middle image.
    `region` is the whole image, or the part of it that the 200X fields cover (those matched with r of 0.5 or more).
    With `first`, the middle images only, with the layers of the first version of this attempt (`cortex_first`)."""
    key = images.set_index(["mouse", "run"]).asset_id
    f = fields[fields.r >= .5]
    boxes = lambda m, i: f.loc[(f.mouse == m) & (f.position == i), ["x", "y"]].values.tolist()
    jobs = [(m, i, key[m, r], boxes(m, i), first) for m, (_, runs) in SECTIONS.items() for i, r in enumerate(runs) if i == 1 or not first]
    with ProcessPoolExecutor(workers) as ex:
        out = list(ex.map(_cortex_job, jobs))
    rows = pd.DataFrame([r for o in out for r in o[0]], columns=["mouse", "position", "region", "method", "layer", "mm2", "n", "um2"])
    return rows, [o[1] for o in out]


def pontine_stacks(images):
    """The 200X Abeta42 stacks of the pontine section: consecutive snapshots, split where a DAPI image comes between or
    where the numbers jump. Splits by image content are checked in `_stack_job`."""
    d = images[(images.stain == "Abeta42") & (images.magnification == "200X")]
    return {m: d[(d.mouse == m) & (d.run < start)][["run", "asset_id"]].values.tolist() for m, (start, _) in SECTIONS.items()}


def _stack_job(job):
    """Split a mouse's pontine images into fields (a new field where the picture changes) and measure the sharpest
    plane of each. Single snapshots are left out."""
    mouse, planes = job
    um = UM_100X if mouse in HALF_SCALE else UM_200X
    fields, previous, best = [], None, None
    with ThreadPoolExecutor(6) as ex:
        for i in range(0, len(planes), 12):
            part = planes[i:i + 12]
            for (run, _), im in zip(part, ex.map(image, [a for _, a in part])):
                small = np.clip(_flat(cv2.resize(im, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA), 8), -200, 800)
                same = previous is not None and cv2.matchTemplate(
                    previous, small[12:-12, 12:-12], cv2.TM_CCOEFF_NORMED).max() > .35
                sharp = cv2.Laplacian(cv2.GaussianBlur(im, (0, 0), 1.5), cv2.CV_32F).var() / np.median(im) ** 2
                if not same:
                    fields.append({"runs": [], "sharp": -1})
                f = fields[-1]
                f["runs"].append(run)
                if sharp > f["sharp"]:
                    f.update(sharp=sharp, best=run, im=im)
                previous = small
    rows, info, side = [], [], UM_200X / um     # `side`: the length of a 200X field over that of this image
    for j, f in enumerate([f for f in fields if len(f["runs"]) > 1]):
        im = f["im"]
        bg = _background(im, um)
        excess = ndi.gaussian_filter(im, .8 * UM_100X / um) - bg
        sigma = 1.4826 * np.median(np.abs(excess - np.median(excess)))
        for method in METHODS:
            lab, n = ndi.label(ndi.binary_fill_holes(_objects(excess, bg, sigma, method)))
            a, ratio = _areas(lab, n, um)
            ok = (a >= MIN_AREA) & (a <= MAX_AREA)
            if n:
                cy, cx = np.array(ndi.center_of_mass(lab > 0, lab, np.arange(1, n + 1))).reshape(-1, 2).T
            else:
                cy = cx = np.zeros(0)
            centre = (np.abs(cy / im.shape[0] - .5) < side / 2) & (np.abs(cx / im.shape[1] - .5) < side / 2)
            rows += _with_round(lambda name, v: [(mouse, j, "field", name, im.size * um ** 2 / 1e6, int(v.sum()), a[v].sum()),
                                                 (mouse, j, "centre", name, im.size * um ** 2 / 1e6 * side ** 2, int((v & centre).sum()), a[v & centre].sum())],
                                ok, ratio, method)
            if method == METHODS[0]:
                shown = np.r_[0, np.where(ok, np.where(ratio >= MIN_AXIS_RATIO, 1, 2), 0)][lab]
        info.append({"mouse": mouse, "field": j, "planes": len(f["runs"]), "run": f["best"], "im": im[::6, ::6],
                     "plaques": shown[::6, ::6]})
    return rows, info


def measure_pons(images, workers=4):
    """Plaques per field of the pontine section, for every threshold. `region` is the whole field, or its centre of the size
    of a 200X field, which differs only for the mice in `HALF_SCALE`, whose fields are four times as large."""
    with ProcessPoolExecutor(workers) as ex:
        out = list(ex.map(_stack_job, pontine_stacks(images).items()))
    rows = pd.DataFrame([r for o in out for r in o[0]], columns=["mouse", "field", "region", "method", "mm2", "n", "um2"])
    return rows, [i for o in out for i in o[1]]


def plaque_measures(rows, how="pooled"):
    """% coverage, plaques per mm2 and mean size (um2) per mouse and threshold. `pooled` sums counts and areas over the
    rows of a mouse (P1, P3), any column name averages the values of its levels (P2 by field, P4 by layer)."""
    def measures(g):
        g = g[["mm2", "n", "um2"]].sum()
        return pd.DataFrame({"coverage": g.um2 / g.mm2 / 1e4, "density": g.n / g.mm2, "size": g.um2 / g.n})
    if how == "pooled":
        return measures(rows.groupby(["method", "mouse"])).reset_index()
    return measures(rows.groupby(["method", "mouse", how])).groupby(["method", "mouse"]).mean().reset_index()


# --- checks of the two datasets ------------------------------------------------

def _trace_job(job):
    """For one session: does startle_area equal the rectified area of the stored trace, does the raw file hold the same
    signal at the stated pulse times, and are the two files' trial tables the same?"""
    mouse, processed, raw = job
    f, r = open_nwb(processed), open_nwb(raw)
    t, u = f["intervals/trials"], r["intervals/trials"]
    same = all(np.array_equal(t[c][()], u[c][()], equal_nan=t[c].dtype.kind == "f") for c in u if c != "id")
    rows = np.flatnonzero(t["gap_duration"][()] == 0)[:3]
    area, onset = t["startle_area"][()], t["pulse_onset_time"][()]
    err, corr, rates, best = [], [], [], []
    for i in rows:
        trace = t["piezo_trace"][int(i)]
        err.append(abs(np.abs(trace[10500:13500]).sum() / area[i] - 1))
        x, rate = raw_piece(raw, onset[i])
        corr.append(np.corrcoef(x[:len(trace)], trace[:len(x)])[0, 1])
        rates.append(rate)
        energy = np.convolve(np.abs(trace), np.ones(300), "valid")
        best.append((energy.argmax() - 10500) / 30)
    names = []
    r.visit(names.append)
    fields = {n for n in names if n.startswith("general/") and isinstance(r[n], h5py.Dataset)}
    return {"mouse": mouse, "raw_general_fields": tuple(sorted(fields)),
            "raw_names_with_weight": sum("weight" in n.lower() for n in names), "same_tables": same, "area_error": max(err), "raw_corr": min(corr), "rate": rates[0],
            "peak_ms": np.median(best)}


def check_traces(sessions, workers=8):
    """`_trace_job` for the first session of every mouse."""
    a = list_assets(BEHAVIOR_ID, BEHAVIOR_VERSION).set_index("path").asset_id
    first = sessions.groupby("mouse").first().reset_index()
    jobs = [(m, a[p], a[p.replace("desc-processed", "desc-raw")]) for m, p in zip(first.mouse, first.path)]
    with ProcessPoolExecutor(workers) as ex:
        return pd.DataFrame(ex.map(_trace_job, jobs))


def _scale_job(job):
    """For each image of `fine`, the best match over the overviews in `coarse` (lists of run and asset id)."""
    mouse, pair, fine, coarse, ratios = job
    coarse, rows = [(run, image(a)) for run, a in coarse], []
    for run, a in fine:
        im = image(a)
        best, over = max(((scale_ratio(im, c, ratios), r) for r, c in coarse), key=lambda o: o[0][1])
        rows.append({"mouse": mouse, "pair": pair, "fine_run": run, "coarse_run": over, "ratio": best[0], "r": best[1],
                     "r_next_best": best[2], "box": best[3]})
    return rows


def check_scales(images, workers=4):
    """Ratio of pixel sizes between the magnification classes, from images of the same tissue. For every mouse: the
    middle 100X image of the cortex, and one image of the first pontine stack, each matched in the section's 12.5X
    overviews."""
    key = images.set_index(["mouse", "run"]).asset_id
    ab, jobs = images[images.stain == "Abeta42"], []
    pick = lambda d: d[["run", "asset_id"]].values.tolist()
    for m, (start, runs) in SECTIONS.items():
        d = ab[ab.mouse == m]
        over = d[d.magnification == "12.5X"]
        jobs.append((m, "cortex, 100X in 12.5X", [(runs[1], key[m, runs[1]])], pick(over[over.run.between(start, min(runs))]),
                     [2, 3, 4, 5, 6, 8, 10]))
        jobs.append((m, "pons, 200X stack in 12.5X", pick(d[(d.magnification == "200X") & (d.run < start)].iloc[[3]]),
                     pick(over[over.run < start]), [2, 3, 4, 5, 6, 8, 10, 12, 16]))
    with ProcessPoolExecutor(workers) as ex:
        return pd.DataFrame([r for rows in ex.map(_scale_job, jobs) for r in rows])


def place_in_overviews(images, pons_info, workers=4):
    """Ratio and position of every 100X image of the cortex and of every pontine field (its sharpest plane) in the 12.5X
    overviews of its section."""
    key = images.set_index(["mouse", "run"]).asset_id
    over = images[(images.stain == "Abeta42") & (images.magnification == "12.5X")]
    jobs = []
    for m, (start, runs) in SECTIONS.items():
        o = over[over.mouse == m]
        cortical, pontine = (q[["run", "asset_id"]].values.tolist() for q in (o[o.run.between(start, min(runs))], o[o.run < start]))
        jobs.append((m, "cortex", [(r, key[m, r]) for r in runs], cortical, [2, 3, 4, 6, 8]))
        jobs.append((m, "pons", [(i["run"], key[m, i["run"]]) for i in pons_info if i["mouse"] == m], pontine, [3, 4, 6, 8, 12, 16]))
    with ProcessPoolExecutor(workers) as ex:
        return pd.DataFrame([r for rows in ex.map(_scale_job, jobs) for r in rows])
