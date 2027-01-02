"""Loading and measures for Tanmy, Wang & Lu (2026) on DANDI 002058.

The dandiset holds, per slice, an NWB file with the raw GCaMP6f movie (no ROIs, no
traces) and, under /scratch, the authors' own analysis files: the Excel workbook of the
Time Series Analyzer output and the GraphPad Prism project (a zip archive) in which the
ROI-averaged trace was normalized and its area under the curve computed. Ten further
files hold whole-cell recordings (AxoGraph) without stimulus labels.

Where each parameter comes from:
- VERSION: the only published version of the dandiset (the paper cites none).
- FRAME_MIN: 0.05 min per frame for bath application, "200 images were acquired at the
  interval of 3 s" (Methods, Calcium Imaging); 1/60 min for stimulation, "the frame rate
  was increased to 1 Hz" (same passage). The Prism sheets' x columns use these steps,
  except one bath sheet whose x column counts frames, put in minutes by bath_table.
- Normalization: "normalized by setting the initial response at 100%" (Methods, Data
  Analyses). Baseline reading (a), the first frame, follows that sentence. Reading (b),
  the mean of the frames before drug onset (claims file, D1): the files do not record
  the onset, and N_BASE (40 frames for NMDA, AMPA and GABA, 20 for DHPG) is taken from
  Table 1, whose per-cell baselines are exactly these means in the example ROIs; GABA,
  with no example, takes the 40 of the other 10-min bath protocols (an assumption). A
  variant estimates the onset from each trace (baseline_value 'trace', PRE_WIN, N_ONSET).
  N_PRE = 10 frames (30 s), the frames whose SD sets the D2 reading (b) threshold, is a
  standard choice.
- Area: "from the response onset to the time point where the response returned to the
  baseline" (Methods, Data Analyses). Reading (a): the contiguous segment around the
  peak above baseline; reading (b): the same with a baseline + 2 SD threshold (claims
  file, D2). Units: percent times minutes is what the authors' Prism AUC analyses
  compute (x in minutes); the claims file's readings (fraction x s, percent x s,
  percent x frames) are also returned (D3).
- Group ages: P7 group P7-P8, P14 group P14-P15, P21 group P21-P22 (Methods, Brain
  Slice Preparation).
"""
from __future__ import annotations

import csv
import io
import json
import re
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests

DANDISET = "002058"
VERSION = "0.261204.1934"
API = "https://api.dandiarchive.org/api"
FRAME_MIN_BATH = 0.05
FRAME_MIN_STIM = 1 / 60
N_PRE = 10
PRE_WIN = 40
N_ONSET = 5
N_BASE = {"NMDA": 40, "AMPA": 40, "DHPG": 20, "GABA": 40}
AGONISTS = ["NMDA", "AMPA", "DHPG", "GABA"]
AGE_GROUP = {7: "P7", 8: "P7", 14: "P14", 15: "P14", 21: "P21", 22: "P21"}


# ---------------------------------------------------------------- archive access
def list_assets() -> pd.DataFrame:
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        r = requests.get(url, timeout=60).json()
        out += r["results"]
        url = r.get("next")
    return pd.DataFrame(out)[["asset_id", "path", "size"]]


def _s3_url(asset_id: str) -> str:
    r = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60)
    return r.url


def read_scratch(asset_id: str, path: str) -> dict:
    """Stream one NWB file and return its metadata and the authors' analysis files.

    Reads only /general/subject, /session_description and /scratch (the embedded Excel
    tables and Prism projects); the movie and the electrophysiology are not read."""
    for attempt in range(4):
        try:
            f = h5py.File(remfile.File(_s3_url(asset_id)), "r")
            rec = {"path": path, "asset_id": asset_id}
            g = f["general/subject"]
            rec["subject_id"] = g["subject_id"][()].decode()
            rec["age"] = g["age"][()].decode() if "age" in g else None
            rec["dob"] = g["date_of_birth"][()].decode() if "date_of_birth" in g else None
            rec["session_start"] = f["session_start_time"][()].decode()
            rec["session_description"] = f["session_description"][()].decode()
            s = f["scratch"] if "scratch" in f else {}
            rec["source_files"] = json.loads(s["source_files"][()]) if "source_files" in s else []
            rec["excel"], rec["prism"] = [], []
            for k in s:
                notes = str(s[k].attrs.get("notes", ""))
                if k.startswith("excel_tables"):
                    rec["excel"].append(json.loads(s[k][()]))
                elif k.startswith("supporting_file") and ".prism" in notes:
                    rec["prism"].append((notes, s[k][()].tobytes()))
            acq = f["acquisition"] if "acquisition" in f else {}
            rec["acquisition"] = {k: (acq[k]["data"].shape if "data" in acq[k] else None) for k in acq}
            f.close()
            return rec
        except Exception as e:  # network hiccups
            err = e
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"{path}: {err!r}")


def load_all(assets: pd.DataFrame, n_jobs: int = 12) -> list[dict]:
    with ThreadPoolExecutor(n_jobs) as ex:
        return list(ex.map(lambda r: read_scratch(r.asset_id, r.path), assets.itertuples()))


def movie_sources(recs: list[dict]) -> pd.DataFrame:
    """One row per movie stored in a file: the series that holds it, and the name and MD5 checksum of the
    TIFF movie it was made from, as the file itself records them (/scratch/source_files)."""
    rows = []
    for r in recs:
        for s in r["source_files"]:
            if s.get("action") == "movie_pixels_embedded":
                name = s["original_name"]
                hz = re.search(r"(\d+)\s*Hz", name)
                rows.append({"path": r["path"], "asset_id": r["asset_id"], "file": r["path"].split("/")[0],
                             "age": age_days(r), "kind": kind_of(r), "hz": int(hz.group(1)) if hz else None,
                             "series": s["nwb_objects"].split("/")[-1], "md5": s["source_md5"], "tiff": name})
    return pd.DataFrame(rows)


def read_frames(asset_id: str, series: str) -> tuple[int, np.ndarray]:
    """The number of frames of a movie, and its first, middle and last frames, streamed."""
    for attempt in range(4):
        try:
            with h5py.File(remfile.File(_s3_url(asset_id)), "r") as f:
                d = f[f"acquisition/{series}/data"]
                n = d.shape[0]
                return n, np.stack([d[i] for i in (0, n // 2, n - 1)])
        except Exception as e:  # network hiccups
            err = e
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"{asset_id} {series}: {err!r}")


# ---------------------------------------------------------------- Prism projects
def parse_prism(b: bytes) -> tuple[list[dict], list[dict]]:
    """Return the XY data sheets (title, array of rows) and the area-under-curve results
    of a Prism (.prism, zip) project."""
    z = zipfile.ZipFile(io.BytesIO(b))
    names = set(z.namelist())
    sheets = []
    for n in sorted(names):
        if not (n.startswith("data/sheets/") and n.endswith("sheet.json")):
            continue
        s = json.loads(z.read(n))
        t = s.get("table", {})
        p = f"data/tables/{t.get('uid')}/data.csv"
        if t.get("format") != "xy" or p not in names:
            continue
        rows = list(csv.reader(io.StringIO(z.read(p).decode("utf-8", "replace"))))
        ncol = max((len(r) for r in rows), default=0)
        arr = np.full((len(rows), ncol), np.nan)
        for i, r in enumerate(rows):
            for j, v in enumerate(r):
                try:
                    arr[i, j] = float(v)
                except ValueError:
                    pass
        sheets.append({"title": s.get("title", ""), "arr": arr})
    aucs = []
    for n in sorted(names):
        if not (n.startswith("analyses/") and n.endswith("/sheet.json")):
            continue
        s = json.loads(z.read(n))
        if s.get("analysisClass") != "AREA_UNDER_CURVE":
            continue
        base = n.rsplit("/", 1)[0]
        try:
            res = json.loads(z.read(base + "/results.json"))["content"]["samples"]
        except (KeyError, json.JSONDecodeError):
            continue
        for v in res.values():
            val = v.get("value", {})
            if val.get("status") != "VALID":
                continue
            sm = val["summary"]
            pk = val.get("peaks", {})
            aucs.append({"input": [x["title"] for x in s.get("inputSheets", [])],
                         "baseline": sm["baseline"], "totalArea": sm["totalArea"],
                         "totalPeakArea": sm.get("totalPeakArea", np.nan),
                         "peakY": max([p["peakY"] for p in pk.values()], default=np.nan)})
    return sheets, aucs


def trace_of(sheet: dict, frame_min: float) -> tuple[np.ndarray, np.ndarray]:
    """x (min) and y of the first Y column of an XY sheet, rows with no y dropped.
    Missing x values are filled from the frame interval."""
    a = sheet["arr"]
    if a.shape[1] < 2:
        return np.array([]), np.array([])
    x, y = a[:, 0].copy(), a[:, 1].copy()
    keep = ~np.isnan(y)
    x, y = x[keep], y[keep]
    if np.isnan(x).any():
        x = np.arange(len(y)) * frame_min
    return x, y


# ---------------------------------------------------------------- classification
def age_days(rec: dict) -> int | None:
    m = re.match(r"P(\d+)D", rec["age"] or "")
    return int(m.group(1)) if m else None


def kind_of(rec: dict) -> str:
    """'ephys', 'stim', an agonist name, or 'other'. The agonist is taken from the file
    name (the authors' folder name); stimulation sessions from the Prism sheet titles."""
    if any(s["format_category"].startswith("AxoGraph") for s in rec["source_files"]):
        return "ephys"
    up = rec["path"].upper()
    ag = [a for a in AGONISTS if a in up]
    if len(ag) == 1:
        return ag[0]
    titles = [s["title"] for _, b in rec["prism"] for s in parse_prism(b)[0]]
    if any(re.search(r"\d+\s*Hz", t) for t in titles):
        return "stim"
    ag = [a for a in AGONISTS if any(a in t.upper() for t in titles)]
    return ag[0] if len(set(ag)) == 1 else "other"


_EXCLUDE = re.compile(r"response only|auc|ap5|dnqx|flatten|average|corrected", re.I)


def pick_bath_sheet(rec: dict, agonist: str) -> tuple[dict | None, str]:
    """The authors' ROI-averaged trace for the agonist, and the tier it was found by.

    Tier 1: a Prism XY sheet named for the agonist and 'normalized' (or 'Norm'),
    excluding the 'response only' windows, area-under-curve outputs, antagonist sheets
    and per-cell tables, of at least 100 frames. Tier 2: the same named '...-area'.
    Tier 3: a bleach-corrected ROI average ('<agonist>-corrected'). Tier 4: any other
    single-trace sheet named for the agonist ('-original', 'only', the bare name), not an
    area window, a baseline fit or an average table. Tier 5: a tier 1 or 2 sheet of 20
    to 99 frames (a window the authors cut). Within a tier, the sheet starting within 5% of 100 is
    preferred, then the longest. A raw (not normalized) trace is normalized by the
    measures below, so tiers differ only in which of the authors' sheets is read."""
    key = agonist
    sheets = [s for _, b in rec["prism"] for s in parse_prism(b)[0]]
    norm = lambda t: re.search(r"norm", t, re.I) and not _EXCLUDE.search(t)
    tiers = [
        (lambda t: norm(t) and not re.search(r"area", t, re.I), 100),
        (lambda t: norm(t) and re.search(r"area", t, re.I), 100),
        (lambda t: re.search(r"corrected", t, re.I) is not None, 100),
        (lambda t: not re.search(r"area|auc|baseline|average|response|ap5|dnqx|regression", t, re.I), 100),
        (norm, 20),
    ]
    for tier, (ok, nmin) in enumerate(tiers, start=1):
        cands = []
        for s in sheets:
            t = s["title"]
            if key in t.upper() and ok(t):
                x, y = trace_of(s, FRAME_MIN_BATH)
                if len(y) >= nmin:
                    cands.append((abs(y[0] - 100) > 5, -len(y), s))
        if cands:
            cands.sort(key=lambda c: (c[0], c[1]))
            return cands[0][2], f"prism tier {tier}"
    return None, "none"


def excel_cells(rec: dict) -> np.ndarray | None:
    """Per-cell raw fluorescence columns of the authors' Excel workbook (Time Series
    Analyzer output): numeric columns of at least 100 frames with median above 150 AU
    that are not a time or frame axis. Returns frames x cells, or None."""
    best = None
    for wb in rec["excel"]:
        for t in wb.values():
            if not t["data"]:
                continue
            df = pd.DataFrame(t["data"], columns=t["columns"]).apply(pd.to_numeric, errors="coerce")
            cols = []
            for c in df.columns:
                v = df[c].dropna().values
                if len(v) >= 100 and np.median(v) > 150:
                    d = np.diff(v[:50])
                    if not np.allclose(d, d.mean()):
                        cols.append(c)
            if cols and (best is None or len(cols) > best.shape[1]):
                best = df[cols].dropna().values
    return best


def pick_stim_sheets(rec: dict) -> dict:
    """Per frequency (10, 50, 100 Hz), the authors' 'Response Normalized <f> Hz' sheet
    (the response window they cut for measurement) and, separately, a full
    'Normalized <f> Hz' trace when present."""
    out = {}
    for _, b in rec["prism"]:
        for s in parse_prism(b)[0]:
            t = s["title"].strip()
            m = re.search(r"(\d+)\s*Hz", t)
            if not m or int(m.group(1)) not in (10, 50, 100):
                continue
            f = int(m.group(1))
            kind = "response" if t.lower().startswith("response") else "full"
            if kind == "full" and "original" in t.lower():
                continue
            out.setdefault((f, kind), []).append(s)
    return out


# ---------------------------------------------------------------- measures
def baseline_value(y: np.ndarray, mode: str, n_first: int = 40, pre_win: int | None = PRE_WIN,
                   n_onset: int = N_ONSET) -> float:
    """D1: 'first' = the first frame (reading a, "normalized by setting the initial
    response at 100%"); 'pre' = the mean of the frames before drug onset (reading b), the
    first n_first frames. Table 1's per-cell baselines are exactly the mean of the first
    40 frames (NMDA, AMPA) and the first 20 frames (DHPG) of the example ROIs' cells
    (notebook, table1-percent-change-consistent), so N_BASE gives n_first per agonist.
    'trace' = a variant that estimates the onset from the trace, as the lowest frame in
    the pre_win frames before the peak (every frame before it when None), the baseline
    being the mean of n_onset frames ending there; PRE_WIN = 40 and N_ONSET = 5 are the
    author's choices, varied in the notebook."""
    if mode == "first":
        return float(y[0])
    if mode == "pre":
        return float(np.mean(y[:n_first]))
    ip = int(np.argmax(y))
    lo = 0 if pre_win is None else max(0, ip - pre_win)
    if ip == 0:
        return float(y[0])
    im = lo + int(np.argmin(y[lo:ip]))
    return float(np.mean(y[max(0, im - n_onset + 1):im + 1]))


def amplitude(y: np.ndarray, mode: str = "first", **kw) -> float:
    """Normalized peak amplitude (%): the maximal percent change from the baseline,
    with the trace re-expressed so that the baseline is 100% (Methods, Data Analyses)."""
    b = baseline_value(y, mode, **kw)
    return float((np.max(y) - b) / b * 100)


def total_area(x: np.ndarray, y: np.ndarray, base_mode: str = "first", n_first: int = 40) -> float:
    """Variant: the area between the normalized trace and its baseline over the whole
    recording, counting the parts below the baseline as positive (percent x minutes).
    This is how GraphPad Prism computes the 'totalArea' of its area-under-curve analysis:
    on the authors' own analyses it reproduces their totalArea (notebook,
    fig1j-nmda-amplitude), whereas their 'totalPeakArea' is the area of the peak above
    the baseline, as area() reading D2a. Not the paper's definition of the area."""
    yb = y / baseline_value(y, base_mode, n_first) * 100 - 100
    return float(np.trapezoid(np.abs(yb), x)) if len(yb) > 1 else 0.0


def noise_amplitude(y: np.ndarray, n_first: int = 40) -> float:
    """The amplitude measure (maximum over the baseline, %) applied to the pre-drug
    frames alone: what noise gives before the drug arrives. Subtracted from the D1b
    amplitude as a variant (verifier round 2, R3)."""
    b = float(np.mean(y[:n_first]))
    return float((np.max(y[:n_first]) - b) / b * 100)


def area(x: np.ndarray, y: np.ndarray, base_mode: str = "first", end_mode: str = "cross",
         unit: str = "pct_min", n_first: int = 40) -> float:
    """Area under the normalized trace above the baseline, from response onset to the
    return to baseline, around the peak (Methods, Data Analyses).

    end_mode 'cross' (D2 reading a): the contiguous run of frames above the baseline that
    contains the peak (or to the end of the recording); 'sd' (D2 reading b): the run
    above baseline + 2 SD of the first N_PRE frames, integrated above the baseline.
    The run is found the same way under both baselines (no onset frame is imposed).
    unit (D3): 'pct_min' (percent x minutes, as the authors' Prism analyses), 'pct_s',
    'pct_frame', 'frac_s'."""
    yb = y / baseline_value(y, base_mode, n_first) * 100 - 100  # percent change
    thr = 0.0 if end_mode == "cross" else 2 * float(np.std(yb[:N_PRE], ddof=1))
    ip = int(np.argmax(yb))
    if yb[ip] <= thr:
        return 0.0
    i0 = ip
    while i0 > 0 and yb[i0 - 1] > thr:
        i0 -= 1
    i1 = ip
    while i1 < len(yb) - 1 and yb[i1 + 1] > thr:
        i1 += 1
    seg = np.clip(yb[i0:i1 + 1], 0, None)
    xs = x[i0:i1 + 1]
    a = float(np.trapezoid(seg, xs)) if len(seg) > 1 else 0.0
    dt = float(np.median(np.diff(x))) if len(x) > 1 else 1.0
    return {"pct_min": a, "pct_s": a * 60, "pct_frame": a / dt, "frac_s": a * 60 / 100}[unit]


def response_window_measures(x: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    """Amplitude (% points above the window's first value) and area (% x min of the
    positive part above that value) of an authors' cut 'Response' window, as the
    authors' Prism AUC analyses of these sheets set the baseline to the first value."""
    b = float(y[0])
    seg = np.clip(y - b, 0, None)
    return float(np.max(y) - b), float(np.trapezoid(seg, x)) if len(y) > 1 else 0.0


def trace_hash(y: np.ndarray) -> str:
    return str(hash(tuple(np.round(y[:60], 3))))


# ---------------------------------------------------------------- tables
def named_sheet(rec: dict, title: str) -> dict | None:
    """The file's Prism sheet of this title, or None."""
    return next((s for _, b in rec["prism"] for s in parse_prism(b)[0] if s["title"].strip() == title), None)


def bath_table(recs: list[dict], sheets: dict[str, str] | None = None) -> pd.DataFrame:
    """One row per bath-application file: the agonist, age, the trace used, and the
    measures under each reading of D1 (baseline), D2 (area limits) and D3 (area units).
    sheets: for the paths it names, the title of the sheet to read in place of the one
    pick_bath_sheet chooses."""
    rows = []
    for r in recs:
        k = kind_of(r)
        if k not in AGONISTS:
            continue
        s, src = pick_bath_sheet(r, k)
        if sheets and r["path"] in sheets:
            s, src = named_sheet(r, sheets[r["path"]]), "named sheet"
        if s is not None:
            x, y = trace_of(s, FRAME_MIN_BATH)
            title = s["title"]
            if len(x) > 1 and abs(float(np.median(np.diff(x))) - 1) < 1e-6:
                # an x column in frames (1, 2, 3, ...), not minutes: put it in minutes
                x = (x - x[0]) * FRAME_MIN_BATH
                src += ", x in frames"
        else:
            m = excel_cells(r)
            if m is None:
                continue
            y = m.mean(axis=1)
            x = np.arange(len(y)) * FRAME_MIN_BATH
            src, title = "excel mean of cells", ""
        d = age_days(r)
        row = {"path": r["path"], "subject_id": r["subject_id"], "agonist": k, "age": d,
               "group": AGE_GROUP.get(d), "source": src, "sheet": title, "frames": len(y),
               "dt_min": float(np.median(np.diff(x))) if len(x) > 1 else np.nan,
               "y_first": float(y[0]), "hash": trace_hash(y / y[0]),
               "x": x, "y": y}
        nb = N_BASE[k]
        row["amp_noise"] = noise_amplitude(y, nb)
        row["amp_pre_minus_noise"] = amplitude(y, "pre", n_first=nb) - row["amp_noise"]
        for bm in ("first", "pre"):
            row[f"area_total_{bm}"] = total_area(x, y, bm, nb)
        # the authors' own Prism area-under-curve analysis of this sheet, where there is one
        au = [a for _, b in r["prism"] for a in parse_prism(b)[1]
              if s is not None and a["input"] and a["input"][0] == title and a["baseline"] < 200]
        row["authors_totalArea"] = au[0]["totalArea"] if au else np.nan
        row["authors_totalPeakArea"] = au[0]["totalPeakArea"] if au else np.nan
        for bm in ("first", "pre", "trace"):
            row[f"amp_{bm}"] = amplitude(y, bm, n_first=nb)
            for em in ("cross", "sd"):
                for u in ("pct_min", "pct_s", "pct_frame", "frac_s"):
                    row[f"area_{bm}_{em}_{u}"] = area(x, y, bm, em, u, n_first=nb)
        rows.append(row)
    return pd.DataFrame(rows)


def stim_table(recs: list[dict]) -> pd.DataFrame:
    """One row per stimulation file and frequency (10, 50, 100 Hz). Uses the authors'
    'Response Normalized <f> Hz' window when present (amplitude and area above its first
    value), and otherwise the full 'Normalized <f> Hz' trace (amplitude and area above
    its first frame, D1 reading a)."""
    rows = []
    for r in recs:
        if kind_of(r) != "stim":
            continue
        sheets = pick_stim_sheets(r)
        d = age_days(r)
        for f in (10, 50, 100):
            for kind in ("response", "full"):
                cands = [s for s in sheets.get((f, kind), []) if len(trace_of(s, FRAME_MIN_STIM)[1]) >= 5]
                if not cands:
                    continue
                s = max(cands, key=lambda s: len(trace_of(s, FRAME_MIN_STIM)[1]))
                x, y = trace_of(s, FRAME_MIN_STIM)
                if kind == "response":
                    amp, ar = response_window_measures(x, y)
                else:
                    amp, ar = amplitude(y, "first"), area(x, y, "first", "cross", "pct_min")
                rows.append({"path": r["path"], "subject_id": r["subject_id"], "age": d,
                             "group": AGE_GROUP.get(d), "freq": f, "source": kind,
                             "sheet": s["title"], "frames": len(y), "amp": amp, "area": ar,
                             "hash": trace_hash(y)})
                break
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- statistics
def omnibus(groups: list[np.ndarray]) -> dict:
    """Methods, Data Analyses: normality by Kolmogorov-Smirnov (Lilliefors form, mean and
    SD estimated, per group; D5), parametric one-way ANOVA when every group passes at
    0.05, otherwise Kruskal-Wallis. Both tests are returned."""
    from scipy import stats
    from statsmodels.stats.diagnostic import lilliefors
    groups = [np.asarray(g, float) for g in groups]
    ks = []
    for g in groups:
        if len(g) >= 4 and np.std(g) > 0:
            ks.append(float(lilliefors(g, dist="norm")[1]))
        else:
            ks.append(np.nan)
    normal = all((p > 0.05) for p in ks if not np.isnan(p))
    pa = float(stats.f_oneway(*groups).pvalue)
    pk = float(stats.kruskal(*groups).pvalue)
    return {"ks_p": ks, "normal": normal, "anova_p": pa, "kruskal_p": pk,
            "test": "ANOVA" if normal else "Kruskal-Wallis", "p": pa if normal else pk}


def dunn(groups: list[np.ndarray], i: int, j: int) -> float:
    """Dunn's test between groups i and j on the ranks of all groups, with the tie
    correction, Bonferroni-adjusted for all pairs (as GraphPad Prism reports it)."""
    from scipy import stats
    allv = np.concatenate(groups)
    ranks = stats.rankdata(allv)
    n = len(allv)
    idx = np.cumsum([0] + [len(g) for g in groups])
    rbar = [ranks[idx[k]:idx[k + 1]].mean() for k in range(len(groups))]
    _, counts = np.unique(allv, return_counts=True)
    tie = np.sum(counts ** 3 - counts) / (12 * (n - 1))
    se = np.sqrt((n * (n + 1) / 12 - tie) * (1 / len(groups[i]) + 1 / len(groups[j])))
    z = abs(rbar[i] - rbar[j]) / se
    k = len(groups) * (len(groups) - 1) / 2
    return float(min(1.0, 2 * stats.norm.sf(z) * k))


def tukey(groups: list[np.ndarray], i: int, j: int) -> float:
    from scipy import stats
    return float(stats.tukey_hsd(*groups).pvalue[i, j])


def summary(df: pd.DataFrame, col: str, order=("P7", "P14", "P21"), by: str = "group") -> pd.DataFrame:
    g = df.groupby(by)[col]
    out = pd.DataFrame({"mean": g.mean(), "sem": g.sem(), "n": g.count()})
    return out.reindex([o for o in order if o in out.index])


# ---------------------------------------------------------------- whole-cell recordings
AP_THRESHOLD_MV = -20.0   # Methods, Afferent Stimulation: "threshold at -20 mV"
ARTIFACT_DV_MV = 8.0      # standard choice: a jump of more than 8 mV in one 20-us sample marks a
                          # stimulus artifact
TRAIN_GAP_S = 0.5         # standard choice: pulses less than 0.5 s apart belong to one train
BLANK_MS = 0.5            # assumption: a crossing starting within 0.5 ms of a pulse's artifact onset
                          # may be the artifact (a square pulse of about 0.24 ms that itself crosses
                          # -20 mV); it counts as an AP only when it falls back smoothly (the main
                          # count, 'shape'). The Fig. 5A legend says "Stimulus artifacts were deleted
                          # for clarity"
BLANKS_MS = (0.3, 0.5, 1.0)   # variants: every crossing within this interval of the pulse dropped
AP_REFRACTORY_MS = 0.5    # standard choice: crossings closer than this are one AP


def _abrupt_fall(v: np.ndarray, u: int, max_samples: int = 200) -> bool:
    """Whether the voltage falls back below AP_THRESHOLD_MV after the crossing at sample u with a drop of more
    than ARTIFACT_DV_MV in one sample: the abrupt end of a stimulus artifact, which an AP's repolarization
    does not have."""
    seg = v[u:u + max_samples]
    below = np.where(seg <= AP_THRESHOLD_MV)[0]
    end = int(below[0]) if len(below) else len(seg) - 1
    return bool(end > 0 and np.max(-np.diff(seg[:end + 1])) > ARTIFACT_DV_MV)


def chart_events(v: np.ndarray, fs: float) -> dict:
    """Stimulus trains and APs in one continuous current-clamp chart (mV).

    Pulses are the stimulus artifacts alone (onsets of jumps above ARTIFACT_DV_MV, samples
    within 1 ms merged). Pulses less than TRAIN_GAP_S apart form a group; a group of at
    least 10 pulses lasting 4 to 6 s is a train, its frequency the pulse rate rounded to 10,
    50 or 100 Hz (kept when within a factor 1.3), and its pulse count 5 s times that
    frequency (Methods: 50, 250 and 500 pulses). Other groups of 10 or more pulses are
    returned as rejected. For every group the median interval between pulses, the fraction
    of intervals within 5% of it, and the intervals under half (an extra pulse) and over 1.5
    times it (a missed pulse) are returned. An AP is an upward crossing of AP_THRESHOLD_MV (Methods) that
    starts after a pulse onset and before the next pulse (the last pulse: one interval) and
    is not the artifact; crossings within AP_REFRACTORY_MS are one AP. AP
    probability is APs over pulses. The main count ('ap_prob_shape', 'ap_prob') also counts a
    crossing within BLANK_MS of the pulse when its fall back below threshold has no one-sample
    drop above ARTIFACT_DV_MV (an AP's smooth repolarization, not the artifact's abrupt end);
    the authors' own artifact-blanked copies of three charts agree with it (notebook). The
    variants drop every crossing within each interval of BLANKS_MS. The latency of every
    -20 mV crossing after its pulse onset is returned, to show where the artifact ends."""
    dv = np.abs(np.diff(v))
    art = np.where(dv > ARTIFACT_DV_MV)[0]
    out = {"trains": [], "rejected": [], "latency_ms": np.array([])}
    if len(art) < 3:
        return out
    art = art[np.r_[True, np.diff(art) > fs * 0.001]]
    up = np.where((v[1:] > AP_THRESHOLD_MV) & (v[:-1] <= AP_THRESHOLD_MV))[0] + 1
    if len(up):
        up = up[np.r_[True, np.diff(up) > fs * AP_REFRACTORY_MS / 1000]]
    j = np.searchsorted(art, up, side="right") - 1
    out["latency_ms"] = (up[j >= 0] - art[j[j >= 0]]) / fs * 1000
    gaps = np.where(np.diff(art) > TRAIN_GAP_S * fs)[0]
    for a, b in zip(np.r_[0, gaps + 1], np.r_[gaps, len(art) - 1]):
        n = b - a + 1
        if n < 10:
            continue
        dur = (art[b] - art[a]) / fs
        rate = (n - 1) / dur if dur > 0 else np.inf
        f = min((10, 50, 100), key=lambda c: abs(np.log(rate / c)))
        iv = np.diff(art[a:b + 1]) / fs * 1000
        ivm = float(np.median(iv))
        ivs = {"interval_ms_median": ivm,
               "intervals_regular": float(np.mean(np.abs(iv / ivm - 1) < 0.05)),
               "intervals_short": int((iv < 0.5 * ivm).sum()), "intervals_long": int((iv > 1.5 * ivm).sum())}
        if not 4.0 <= dur <= 6.0 or abs(np.log(rate / f)) > np.log(1.3):
            out["rejected"].append({"start_s": art[a] / fs, "duration_s": dur, "pulses_found": n,
                                    "rate": rate, **ivs})
            continue
        p = art[a:b + 1]
        ends = np.r_[p[1:], p[-1] + int(fs / f)]
        k = np.searchsorted(p, up, side="right") - 1
        kc = np.clip(k, 0, None)
        in_train = (k >= 0) & (up < ends[kc])
        row = {"freq": f, "rate": rate, "start_s": p[0] / fs, "duration_s": dur,
               "pulses_found": n, "pulses": 5 * f, **ivs,
               "artifact_crossings_per_pulse": int((in_train & (up - p[kc] < BLANKS_MS[0] * fs / 1000)).sum()) / n}
        for w in BLANKS_MS:
            row[f"ap_prob_b{w}"] = int((in_train & (up - p[kc] >= w * fs / 1000)).sum()) / (5 * f)
        early = in_train & (up - p[kc] < BLANK_MS * fs / 1000)
        row["ap_prob_shape"] = (int((in_train & ~early).sum())
                                + int(sum(not _abrupt_fall(v, u) for u in up[early]))) / (5 * f)
        row["ap_prob"] = row["ap_prob_shape"]
        out["trains"].append(row)
    return out


def ephys_cells(asset_id: str, path: str) -> pd.DataFrame:
    """Every stimulation train in the chart (continuous) recordings of one whole-cell
    file, with the cell taken from the AxoGraph file name prefix ('29Aug24-05'); also the
    rejected pulse groups and the latencies of all -20 mV crossings (chart_events)."""
    for attempt in range(4):
        try:
            f = h5py.File(remfile.File(_s3_url(asset_id)), "r")
            sf = json.loads(f["scratch/source_files"][()])
            age = f["general/subject/age"][()].decode()
            rows, rej, lat = [], [], []
            for s in sf:
                if "chart" not in s["original_name"]:
                    continue
                cell = s["original_name"].split(" ")[0]
                for obj in s["nwb_objects"].split("; "):
                    g = f[obj.strip()]
                    if "channel: V" not in g.attrs["description"]:
                        continue
                    d = g["data"]
                    fs = float(g["starting_time"].attrs["rate"])
                    v = d[:].astype(float) * float(d.attrs["conversion"]) * 1000
                    ev = chart_events(v, fs)
                    base = {"path": path, "age": age, "cell": cell, "chart": s["original_name"]}
                    rows += [{**base, **t} for t in ev["trains"]]
                    rej += [{**base, **t} for t in ev["rejected"]]
                    lat.append(ev["latency_ms"])
            f.close()
            return pd.DataFrame(rows), pd.DataFrame(rej), np.concatenate(lat) if lat else np.array([])
        except OSError as e:
            err = e
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"{path}: {err!r}")
