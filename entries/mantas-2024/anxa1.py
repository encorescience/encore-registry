"""Loading and measures for DANDI:001828 (Mantas, Contestabile, Skara et al. 2024).

Every NWB file is read as a stream into memory, reduced to the arrays the analysis uses, and
dropped; nothing is written to disk. The files are small (median 2.5 MB, 1.9 GB in all).

Where the parameters come from
- Claim criterion (claims/mantas-2024.yaml): the photometry windows (1 s and 2 s around the touch),
  the event readings, the evoked-release windows and baselines, the AUC of 0 to 1 s after a motif
  onset, the reach thresholds (0.1 and 0.2 cm) and the preferred-limb readings, the test of each claim.
- Paper, Methods: 30 fps behaviour video and 60 fps photometry; "The resulting z-scored fluorescence
  signals" (Fiber photometry recordings), so the deposited dF/F is z-scored here; "detect entries into
  the corridor end zones" (Arrow maze choice task), from which the maze transitions are rebuilt.
- Assumptions (each is stated in the notebook and the record): the size of the maze end zones (60 px
  in the main run, the size whose transition counts agree best with Figure S6A and S6B) and the tracked
  point that enters them (body), the point that gives the maze speed and distance (tail base), the
  smoothing of maze positions over 3 frames before the speed is taken (without it two p-values near
  0.05 cross it), the immobility thresholds, and the baseline of the second z-score reading (6 to 4 s
  before the touch, the 2 s before the earliest window of either reading; other baselines are run).
- Choices whose effect the notebook shows (cell `pose-settings`): DeepLabCut points below 0.9
  confidence are interpolated, and steps faster than 1500 px/s (tracking jumps) are left out, for the mean
  of six points in each point before the mean is taken.
- The Sidak family is every comparison of its kind in the ANOVA (Prism's "one family for all
  comparisons"); other families are shown where they matter.
"""
import collections
import gzip
import io
import json
import time
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
from scipy import stats

DANDISET_ID = "001828"
DANDISET_VERSION = "0.261203.1528"
API = "https://api.dandiarchive.org/api"
GEO_COUNTS = ("https://ftp.ncbi.nlm.nih.gov/geo/series/GSE282nnn/GSE282753/suppl/"
              "GSE282753_counts_mitopark.txt.gz")
GEO_SHA256 = "8ccfc714b8f73d190c46d7d1aef94e9502b63456928f4c9e91cf86883956bb2a"

KIN = "processing/behavior/Kinematics/"
VAME = "processing/behavior/VAME_42/MotifSeries"
POSE = "processing/behavior/PoseEstimationDeepLabCut/PoseEstimationSeries"
REACH = "processing/behavior/reaching_events/"
DFF = "processing/ophys/FiberPhotometrySeriesDfOverF"
OPTO = "intervals/optogenetic_epochs/"
SIX = ["Snout", "Leftfrontpaw", "Rightfrontpaw", "Leftbackpaw", "Rightbackpaw", "Tailbase"]

# Short names of the groups, by cohort and group in general/session_metadata.
OFT_GROUPS = {("oft_Tetx", "ctrl"): "Ctrl-Tdtomato", ("oft_Tetx", "Tetx"): "Anxa1-TeTx",
              ("oft_6OHDA", "asc_acid"): "Ctrl-Asc Acid", ("oft_6OHDA", "6OHDA"): "6OHDA-low",
              ("oft_mitopark_10-11weeks", "Ctrl 10-11 wks"): "Ctrl-early",
              ("oft_mitopark_10-11weeks", "KO 10-11 wks"): "MP-early",
              ("oft_mitopark_15-18weeks", "Ctrl 15-18 wks"): "Ctrl-middle",
              ("oft_mitopark_15-18weeks", "KO 15-18 wks"): "MP-middle"}
PAIRS = [("Ctrl-Tdtomato", "Anxa1-TeTx"), ("Ctrl-Asc Acid", "6OHDA-low"),
         ("Ctrl-early", "MP-early"), ("Ctrl-middle", "MP-middle")]
FP_GROUPS = {"anxa1-flp": "Anxa1 GCaMP-dCP", "fp_anxa1": "Anxa1 GCaMP-dCP", "dat-cre": "DAT GCaMP-dCP",
             "fp_dat": "DAT GCaMP-dCP", "dLight_dStr": "dLight-dCP", "dLight_vStr": "dLight-cCP"}
FP_ORDER = ["Anxa1 GCaMP-dCP", "DAT GCaMP-dCP", "dLight-dCP", "dLight-cCP"]


def seed(claim, extra=0):
    """The claim's seed (docs/protocol.md), plus `extra`."""
    return zlib.crc32(f"mantas-2024/{claim}".encode()) + extra


# --- loading -------------------------------------------------------------------------------------

def _fetch(url, tries=5):
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except OSError:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def list_assets():
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000"
    out = []
    while url:
        page = json.loads(_fetch(url))
        out += page["results"]
        url = page["next"]
    return out


def _s(x):
    return x.decode() if isinstance(x, bytes) else x


def _times(f, name):
    """Time stamps of a series, from `timestamps` or from its start and rate."""
    g = f[name]
    if "timestamps" in g:
        return g["timestamps"][:]
    st = g["starting_time"]
    return float(st[()]) + np.arange(g["data"].shape[0]) / float(st.attrs["rate"])


def _raw(f, part):
    """A pose point as deposited: positions and confidence."""
    return f[f"{POSE}{part}/data"][:].astype(float), f[f"{POSE}{part}/confidence"][:]


def clean(xy, conf, cut=0.9):
    """A pose point with frames below `cut` confidence interpolated; and the fraction kept."""
    ok = (conf >= cut) & np.isfinite(xy).all(1)
    if ok.sum() < 100:
        return np.full(xy.shape, np.nan), ok.mean()
    i = np.arange(len(xy))
    return np.c_[np.interp(i, i[ok], xy[ok, 0]), np.interp(i, i[ok], xy[ok, 1])], ok.mean()


def load_session(asset):
    """One file reduced to what the analysis uses. `task` is oft, maze, reach, water or opto."""
    f = h5py.File(io.BytesIO(_fetch(f"{API}/assets/{asset['asset_id']}/download/")), "r")
    meta, sub = f["general/session_metadata"].attrs, f["general/subject"]
    s = {"path": asset["path"], "session": asset["path"].split("_ses-")[1].split(".")[0].split("_")[0],
         "subject": _s(sub["subject_id"][()]), "genotype": _s(sub["genotype"][()]),
         "cohort": _s(meta.get("cohort", "")), "group": _s(meta["group"]), "day": _s(meta.get("day", "")),
         "light": _s(meta.get("light_condition", "")), "start": _s(f["session_start_time"][()]),
         "dob": _s(sub["date_of_birth"][()]) if "date_of_birth" in sub else "",
         "subject_note": _s(sub["description"][()]) if "description" in sub else "",
         "description": " ".join(_s(f["session_description"][()]).split())}
    s["task"] = ("oft" if s["cohort"].startswith("oft_") else "maze" if s["cohort"].startswith("tmaze") else
                 "reach" if s["cohort"].startswith("reaching") else "opto" if OPTO + "start_time" in f else "water")
    video = [k for k in f["acquisition"] if k.startswith("Video")]
    if video:
        v = f["acquisition"][video[0]]
        s["video_n"] = int(v["num_samples"][()])
        s["video_s"] = s["video_n"] / float(v["starting_time"].attrs["rate"])
    if DFF in f:
        x = f[DFF + "/data"][:]
        s["dff"], s["fp_t"] = x, _times(f, DFF)
        s["z"] = (x - x.mean()) / x.std()      # z-scored over the whole session
        s["indicator"] = ",".join(f["general/fiber_photometry/fiber_photometry_indicators"])
        s["site"] = _s(f["general/fiber_photometry/fiber_photometry_table/location"][0])
    if s["task"] == "oft":
        s["speed"] = f[KIN + "linear_velocity/data"][:]                       # cm/s (conversion 0.01 to m/s)
        s["angular"] = np.degrees(f[KIN + "angular_velocity/data"][:])        # deg/s
        s["accel"] = f[KIN + "linear_acceleration/data"][:]                   # cm/s^2
        s["units"] = {k: (f[KIN + k + "/data"].attrs["unit"], float(f[KIN + k + "/data"].attrs["conversion"]))
                      for k in ("linear_velocity", "angular_velocity", "linear_acceleration")}
        s["kin_t0"] = float(f[KIN + "linear_velocity/starting_time"][()])
        s["motif"], s["motif_t0"] = f[VAME + "/data"][:], float(f[VAME + "/starting_time"][()])
        s["tail"] = clean(*_raw(f, "Tailbase"))[0]
    if s["task"] == "maze":
        s["body"], s["body_ok"] = clean(*_raw(f, "Body"))
        s["snout"] = clean(*_raw(f, "Snout"))[0]
        s["tail"] = clean(*_raw(f, "Tailbase"))[0]
        raw = {p: _raw(f, p) for p in SIX + ["Body"]}
        if s["cohort"] == "tmaze_anxa1_tet" and s["day"] in ("day01", "day04"):
            s["six"] = np.array([clean(*raw[p])[0] for p in SIX])
            s["raw"] = raw                    # kept for the days the claims use, to vary the settings
        s["contents"] = [k for k in f["processing/behavior"]] + [k for k in f.get("intervals", [])]
    if s["task"] in ("reach", "water") and REACH + "label" in f:
        s["events"] = pd.DataFrame({k: ([_s(v) for v in f[REACH + k][:]] if k in ("label", "paw") else f[REACH + k][:])
                                    for k in ("timestamp", "label", "paw", "distance_cm", "distance_px", "reference_px",
                                              "paw_x", "paw_y", "target_x", "target_y")})
    if s["task"] == "opto":
        on, off = f[OPTO + "start_time"][:], f[OPTO + "stop_time"][:]
        s["trains"], s["train_s"] = on[off - on > 0.5], off - on     # a few epochs hold one pulse
        s["power"] = float(np.unique(f[OPTO + "power_in_mW"][:])[0])
        s["virus"] = " ".join(_s(v.attrs["description"]) for v in
                              f["general/optogenetic_experiment_metadata/optogenetic_viruses"].values())
        s["n_powers"] = len(np.unique(f[OPTO + "power_in_mW"][:]))
    f.close()
    return s


def load_all(workers=8):
    assets = list_assets()
    nwb = sorted((a for a in assets if a["path"].endswith(".nwb")), key=lambda a: a["path"])
    with ThreadPoolExecutor(workers) as ex:
        return assets, list(ex.map(load_session, nwb))


def geo_counts():
    """Counts of GSE282753, one column per mouse (technical libraries summed), and the library table."""
    import hashlib
    raw = _fetch(GEO_COUNTS)
    assert hashlib.sha256(raw).hexdigest() == GEO_SHA256, "the GEO file has changed"
    d = pd.read_csv(io.BytesIO(gzip.decompress(raw)), sep="\t")
    libs = [c for c in d.columns if c.startswith(("Control_", "MitoPark_"))]
    names = d.drop_duplicates("ensemblID").set_index("ensemblID")["gene.name"]
    lib = d.drop_duplicates("ensemblID").set_index("ensemblID")[libs]
    return lib.T.groupby([c.rsplit("_", 1)[0] for c in libs]).sum().T, lib, names


# --- statistics (as GraphPad Prism computes them) ------------------------------------------------

def sidak(p, m):
    return 1 - (1 - p) ** m


def rm_anova(m):
    """RM one-way ANOVA with the Geisser-Greenhouse correction, and Sidak post hoc paired t-tests."""
    n, k = m.shape
    g = m.mean()
    ss_c = n * ((m.mean(0) - g) ** 2).sum()
    ss_e = ((m - g) ** 2).sum() - ss_c - k * ((m.mean(1) - g) ** 2).sum()
    F = (ss_c / (k - 1)) / (ss_e / ((k - 1) * (n - 1)))
    h = np.eye(k) - 1 / k
    q = h @ np.cov(m.T) @ h
    eps = np.trace(q) ** 2 / ((k - 1) * np.trace(q @ q))
    df = (eps * (k - 1), eps * (k - 1) * (n - 1))
    post = {}
    for i, j in ((0, 1), (1, 2), (0, 2)):
        post[(i + 1, j + 1)] = (m[:, j].mean() - m[:, i].mean(),
                                sidak(stats.ttest_rel(m[:, j], m[:, i]).pvalue, k * (k - 1) // 2))
    return {"F": F, "df": df, "p": stats.f.sf(F, *df), "post": post, "mean": m.mean(0), "n": n}


def rm_anova_many(m):
    """`rm_anova` for many samples at once (samples x recordings x windows): p, and the paired differences."""
    _, n, k = m.shape
    c = m.mean(1, keepdims=True)
    x = m - c
    ss_c = n * ((c - m.mean((1, 2), keepdims=True)) ** 2).sum((1, 2))
    ss_e = ((x - x.mean(2, keepdims=True)) ** 2).sum((1, 2))
    h = np.eye(k) - 1 / k
    q = h @ (np.einsum("bni,bnj->bij", x, x) / (n - 1)) @ h
    eps = np.trace(q, axis1=1, axis2=2) ** 2 / ((k - 1) * (q * q).sum((1, 2)))
    F = (ss_c / (k - 1)) / (ss_e / ((k - 1) * (n - 1)))
    post = {}
    for i, j in ((0, 1), (1, 2), (0, 2)):
        d = m[:, :, j] - m[:, :, i]
        raw = 2 * stats.t.sf(abs(d.mean(1)) / (d.std(1, ddof=1) / np.sqrt(n)), n - 1)
        post[(i + 1, j + 1)] = (d.mean(1), sidak(raw, 3), raw)
    return stats.f.sf(F, eps * (k - 1), eps * (k - 1) * (n - 1)), post


def mixed_anova(y, group, order):
    """RM two-way ANOVA, group (between) by day (within, two days), with Sidak post hoc tests.

    Day 1 against day 4 within a group uses the residual mean square; groups on one day use the pooled
    subject and residual mean squares. Raw p-values are kept so that other families can be shown.
    """
    y, group = np.asarray(y, float), np.asarray(group)
    n = np.array([(group == g).sum() for g in order])
    a, N = len(order), n.sum()
    s, d = y.mean(1), y[:, 1] - y[:, 0]
    ss_s = 2 * sum(((s[group == g] - s[group == g].mean()) ** 2).sum() for g in order)
    ss_r = sum(((d[group == g] - d[group == g].mean()) ** 2).sum() for g in order) / 2
    df, ms_s, ms_r = N - a, ss_s / (N - a), ss_r / (N - a)
    dm, sm = np.array([d[group == g].mean() for g in order]), np.array([s[group == g].mean() for g in order])
    F_int = (n * (dm - (n * dm).sum() / N) ** 2).sum() / 2 / (a - 1) / ms_r
    F_grp = 2 * (n * (sm - (n * sm).sum() / N) ** 2).sum() / (a - 1) / ms_s
    F_day = (dm.mean() * a) ** 2 / (2 * ms_r * (1 / n).sum())
    cells = np.array([y[group == g].mean(0) for g in order])
    days, groups = {}, {}
    for i, g in enumerate(order):
        p = 2 * stats.t.sf(abs(dm[i]) / np.sqrt(2 * ms_r / n[i]), df)
        days[g] = (dm[i], sidak(p, a), p)
    pairs = [(i, j) for i in range(a) for j in range(i + 1, a)]
    pooled = (ss_s + ss_r) / (2 * df)
    for k, day in enumerate((1, 4)):
        for i, j in pairs:
            diff = cells[j, k] - cells[i, k]
            p = 2 * stats.t.sf(abs(diff) / np.sqrt(pooled * (1 / n[i] + 1 / n[j])), 2 * df)
            groups[(order[i], order[j], day)] = (diff, sidak(p, 2 * len(pairs)), p)
    return {"n": dict(zip(order, n.tolist())), "cells": pd.DataFrame(cells, index=order, columns=["day 1", "day 4"]),
            "interaction": (F_int, a - 1, df, stats.f.sf(F_int, a - 1, df)),
            "group": (F_grp, a - 1, df, stats.f.sf(F_grp, a - 1, df)),
            "day": (F_day, 1, df, stats.f.sf(F_day, 1, df)), "days": days, "groups": groups}


def describe(r, digits=3):
    """The ANOVA of `mixed_anova` in a few lines."""
    out = ["  " + "; ".join(f"{k} F({r[k][1]},{r[k][2]}) = {r[k][0]:.2f}, p = {r[k][3]:.4f}"
                            for k in ("interaction", "group", "day"))]
    out.append("  means " + "; ".join(f"{g} {r['cells'].loc[g, 'day 1']:.{digits}f} -> {r['cells'].loc[g, 'day 4']:.{digits}f}"
                                      f" (Sidak p = {r['days'][g][1]:.4f})" for g in r["cells"].index))
    out.append("  " + "; ".join(f"day {k[2]} {k[1]} - {k[0]} {v[0]:+.{digits}f} (Sidak p = {v[1]:.4f})"
                                for k, v in r["groups"].items()))
    return "\n".join(out)


def edger_lrt(counts, treated):
    """edgeR (its Python port in InMoose) with TMM factors, tagwise dispersions and the likelihood-ratio test."""
    import patsy
    from inmoose.edgepy import DGEList, glmLRT
    from statsmodels.stats.multitest import multipletests
    x, n = counts.values.astype(float), counts.values.sum(0)
    q = np.array([np.quantile(x[:, j] / n[j], 0.75) for j in range(x.shape[1])])
    ref, factors = int(np.argmin(abs(q - q.mean()))), []
    for j in range(x.shape[1]):                       # TMM: trim 30% of M and 5% of A, precision weights
        ok = (x[:, j] > 0) & (x[:, ref] > 0)
        a, b = x[ok, j] / n[j], x[ok, ref] / n[ref]
        m, e, v = np.log2(a / b), np.log2(a * b) / 2, (1 - a) / x[ok, j] + (1 - b) / x[ok, ref]
        rm, re, k = stats.rankdata(m), stats.rankdata(e), ok.sum()
        keep = (rm > 0.3 * k) & (rm <= 0.7 * k) & (re > 0.05 * k) & (re <= 0.95 * k)
        factors.append(1.0 if j == ref else 2 ** ((m[keep] / v[keep]).sum() / (1 / v[keep]).sum()))
    y = DGEList(counts.values, group=np.asarray(treated, int))
    y.samples["norm_factors"] = np.array(factors) / np.exp(np.log(factors).mean())
    design = patsy.dmatrix("~t", pd.DataFrame({"t": np.asarray(treated, int)}))
    y.estimateGLMCommonDisp(design)
    y.estimateGLMTagwiseDisp(design)
    t = glmLRT(y.glmFit(design))
    t = getattr(t, "table", t)
    out = pd.DataFrame({"log2FC": np.asarray(t["log2FoldChange"]), "p": np.asarray(t["pvalue"])}, index=counts.index)
    out["FDR"] = multipletests(out.p, method="fdr_bh")[1]
    return out


# --- photometry around an event -------------------------------------------------------------------

DROP_CONTACT = {"correct": ["correct"], "contact": ["correct", "drop", "semidrop"]}


def touch_auc(s, width, events, norm, mouth_only=False):
    """AUC (z s) in three windows of `width` s: -2w to -w, -w to 0 and 0 to w; mean over touches.

    norm "session" uses the z-score over the session; "pre" the z-score against 6 to 4 s before the touch;
    a pair such as (8, 4) the z-score against that many seconds before the touch.
    Returns the three AUCs and the number of touches used; touches whose window leaves the signal are dropped.
    """
    e = s["events"]
    use = e.label.isin(DROP_CONTACT[events]) & ((e.paw == "mouth") | (not mouth_only))
    n, rows, base = int(60 * width), [], {"session": None, "pre": (6, 4)}.get(norm, norm)
    pre = max(360, 60 * base[0]) if base else 360
    for t in e.timestamp[use]:
        i = np.searchsorted(s["fp_t"], t)
        if t - pre / 60 < s["fp_t"][0] or i < pre or i + 120 > len(s["z"]):
            continue
        seg = s["z"][i - pre:i + 120]
        if base:
            b = seg[pre - 60 * base[0]:pre - 60 * base[1]]
            seg = (seg - b.mean()) / b.std()
        rows.append([seg[pre + k * n:pre + (k + 1) * n].mean() * width for k in (-2, -1, 0)])
    return (np.mean(rows, 0) if rows else None), len(rows), int(use.sum())


def peri(s, times, before, after, step=1):
    """z-scored signal around each time (seconds), one row per time with a full window."""
    out = []
    for t in times:
        i = np.searchsorted(s["fp_t"], t)
        if i - 60 * before >= 0 and i + 60 * after <= len(s["z"]) and t >= s["fp_t"][0]:
            out.append(s["z"][int(i - 60 * before):int(i + 60 * after)])
    out = np.array(out)
    return out.reshape(len(out), -1, step).mean(2) if step > 1 and len(out) else out


def stretched(s):
    """The session with its photometry clock scaled to end with the video, where the two lengths differ by 5% or less.

    If the difference in length were drift, this would correct it.
    """
    r = s["video_s"] / s["fp_t"][-1]
    return {**s, "fp_t": s["fp_t"] * r} if abs(r - 1) <= 0.05 else s


def fp_on_frames(s):
    """The photometry signal averaged onto the 30 fps video frames of the kinematics (NaN where absent)."""
    b = np.floor((s["fp_t"] - s["kin_t0"]) * 30).astype(int)
    n = len(s["speed"])
    ok = (b >= 0) & (b < n)
    with np.errstate(invalid="ignore"):
        return np.bincount(b[ok], s["z"][ok], n) / np.bincount(b[ok], minlength=n)


# --- maze ------------------------------------------------------------------------------------------

# Ends of the three corridors in video pixels, read off the occupancy of the 112 sessions (the data-check
# section shows it). The camera is below the floor, so the mouse's left on leaving the central corridor is
# the vertical arm at the image's left edge; the arm controls come to prefer confirms that it is the rewarded one.
MAZE_ENDS = {"centre": (590, 215), "left": (115, 240), "right": (565, 685)}


def maze_entries(xy, radius):
    """Sequence of end-zone entries: consecutive frames in one zone, and returns to it, count once."""
    z = np.full(len(xy), "", dtype="<U6")
    for name, end in MAZE_ENDS.items():
        z[np.hypot(xy[:, 0] - end[0], xy[:, 1] - end[1]) < radius] = name
    z = z[z != ""]
    return z[np.r_[True, z[1:] != z[:-1]]] if len(z) else z


def maze_counts(xy, radius):
    """Rewarded (centre to left) and error (centre to right) transitions, and visits to the centre zone."""
    q = maze_entries(xy, radius)
    a, b = q[:-1], q[1:]
    return int(((a == "centre") & (b == "left")).sum()), int(((a == "centre") & (b == "right")).sum()), int((q == "centre").sum())


def maze_moves(xy, radius):
    """Every move from one end zone to another, counted by (from, to)."""
    q = maze_entries(xy, radius)
    return collections.Counter(zip(q[:-1].tolist(), q[1:].tolist()))


def track_speed(xy, smooth=3, cap=1500):
    """Speed in px/s of a tracked point (frames x 2), or of the mean of several (points x frames x 2).

    Steps above `cap` (tracking jumps) are left out point by point, before the mean over the points is taken:
    a jump of one point divided by the number of points would pass under the cap.
    """
    k, d = np.ones(smooth) / smooth, []
    for p in (xy if xy.ndim == 3 else xy[None]):
        d.append(np.diff(np.c_[np.convolve(p[:, 0], k, "valid"), np.convolve(p[:, 1], k, "valid")], axis=0) * 30)
    d = np.array(d)
    ok = np.isfinite(d).all(2)
    if cap:
        ok &= np.hypot(d[..., 0], d[..., 1]) <= cap
    n = ok.sum(0)
    with np.errstate(invalid="ignore"):
        return np.hypot(*(np.where(ok[..., None], d, 0).sum(0) / np.where(n, n, np.nan)[:, None]).T)


# --- reaching ---------------------------------------------------------------------------------------

def preferred(paws):
    return "left" if (paws == "left").sum() >= (paws == "right").sum() else "right"


def reach_accuracy(sessions, threshold, events, limb, before="2024-12-22", days=("test1", "test4")):
    """Per mouse, the fraction of reaches with the preferred forelimb within `threshold` cm, on two days.

    events "all": every labelled reach with a distance; "drop": without empty-spout and unknown events.
    limb "mouse": the forelimb used most over all the mouse's sessions; "session": most in that session.
    """
    group = {"ctrl": "Ctrl", "arch_ctrl": "Ctrl", "tet": "Anxa1-TeTx", "arch_anxa1": "Anxa1-Arch"}
    rows = []
    ours = [s for s in sessions if s["cohort"] in ("reaching_test_anxa1_tet", "reaching_test_anxa1_arch") and "events" in s]
    for m in sorted({s["subject"] for s in ours}):
        mine = [s for s in ours if s["subject"] == m]
        if before and min(s["start"] for s in mine) >= before:
            continue
        always = preferred(pd.concat([s["events"].paw for s in mine]))
        row = {"mouse": m, "group": group[mine[0]["group"]]}
        for d in days:
            e = [s["events"] for s in mine if s["day"] == d]
            if not e:
                row[d] = row["n " + d] = np.nan
                continue
            e = pd.concat(e)
            ok = np.isfinite(e.distance_cm) & (e.paw == (always if limb == "mouse" else preferred(e.paw)))
            if events == "drop":
                ok &= ~e.label.isin(["empty", "unknown"])
            row[d], row["n " + d] = ((e.distance_cm[ok] < threshold).mean() if ok.any() else np.nan), int(ok.sum())
        rows.append(row)
    return pd.DataFrame(rows)
