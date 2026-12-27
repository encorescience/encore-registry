"""Loading and measures for Lecca et al. (2020) from Zenodo record 7735944.

Every file is streamed from the record into memory and its MD5 checked against the one Zenodo
lists. Nothing is written to disk.

Where the parameters come from
- Paper: "Methods" below is the STAR Methods of Lecca et al. (2020), doi:10.1016/j.celrep.2020.107752.
- Dataset code: `Analysis.ipynb` in the record, the authors' clustering and decoding notebook. The
  paper does not link it. Used for what the Methods leave open (see `clusters` and `epoch_features`).
- Dataset sheets: the formulas' results stored in `Ensemble analysis - Final last mouse.xlsx`
  (rows "Average 2 sec before", "SD 2 sec bef", "Duration, s"), used for the baseline of the
  single-cell classes (see `single_cell_z`).

Two more files of the record serve single readings of the claims file: `Decoding analysis raw data.xlsx`
has the calcium trials aligned to the looming (see `looming_baseline`), and `Behavior analysis.pzfx` has
continuous speed and photometry of seven mice without a looming (see `spontaneous`). The other files are
only searched for missing experiments (see `contents`).
"""

import base64
import hashlib
import io
import json
import re
import warnings
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from urllib.parse import quote

import fsspec
import numpy as np
import pandas as pd
from lxml import etree
from python_calamine import CalamineWorkbook
from scipy import stats
from scipy.optimize import linear_sum_assignment
from sklearn.cluster import SpectralClustering
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score

RECORD = "7735944"          # dataset and version: one version exists, so the record id is both
DOI = "10.5281/zenodo.7735944"

FINAL = "Final data.pzfx"
CELLS = "single cells analysis.pzfx"
BEHAVIOUR = "behavior analysis Leo.xlsx"
PHOTOMETRY = "Final analysis.xlsx"
GFP = "CTRL EGFP.xlsx"
ENSEMBLE = "Ensemble analysis - Final last mouse.xlsx"
DECODING = "Decoding analysis  - reaction time included.xlsx"
CODE = "Analysis.ipynb"
SCREE = "Fig3S2Adata.txt"
README = "ReadMeFile_Lecca et al_DefensiveLHb.docx"
RAW_DECODING = "Decoding analysis raw data.xlsx"
MORE_BEHAVIOUR = "Behavior analysis.pzfx"

MD5 = {
    FINAL: "2e733449d91528f0874db7fc11260126",
    CELLS: "c7d41812b68f698404e597f861e6e82b",
    BEHAVIOUR: "77b13e582578f8ef770765fae73437be",
    PHOTOMETRY: "29d8d6eebc0a70acf5ff8bf99b440dfe",
    GFP: "a12be378adf0ea1d31af80400a122d70",
    ENSEMBLE: "a16be6042150fd5571939ee048edffd2",
    DECODING: "b135abdc4ad71846e2a5e783b59fdfb4",
    CODE: "869512de42614b700f95d6088797eb93",
    SCREE: "a0739c8c57613c3c5894e9dd581be98a",
    README: "e08ec1bfba0fb3dfcd4f4902ec114d81",
}
MAIN_FILES = tuple(MD5)      # read by most claims; the rest are read where they are used
MD5 |= {
    RAW_DECODING: "a5578cbf6944ec5d4ae005391a06255c",
    MORE_BEHAVIOUR: "64102ed8d908050d6e5784fed0d2037f",
    "looming analysis.xlsx": "790aac24b8a3f18ea3df8315d1069624",
    "Analysis LHb Ensembles.pzfx": "6aad928aa8a5d491a84fa2c61466bba8",
    "GFP CTRL-Act locking and runaway .pzfx": "ad3619aa1168eacf26a79bf2295d8a80",
    "reaction time and cluster per mouse contt.pzfx": "45737ce56ba2c1910d2ca4b57b7d838f",
    "Fig 1 B single mouse example .pzfx": "4d14b5b231e21ece97f1e16232efa7eb",
    "behavior summary.pzfx": "a2fa53c0e1e46649f37f4584107299fb",
    "LHb activity-Act locking and runaway - Final.pzfx": "6e1b13031c21c1f723042dd9d8d067c7",
    "Fig3S2Bdata.txt": "05771d11e661c6af82a5d7965748ae25",
    "Fig4Cdata.txt": "bd2d39df60238f3bcbded6347b2fd6b7",
    "Fig4D-3to0data.txt": "dae289ae9754c77267da09e6b538fd6b",
    "Fig4D0to3data.txt": "e06071b0d4b720c88f78305f666bd0f7",
    "Fig4D3to6data.txt": "fa3fdf725d20b258a3b512997c2d4b16",
}


# --- reading -------------------------------------------------------------------

def url(key):
    return f"https://zenodo.org/api/records/{RECORD}/files/{quote(key)}/content"


def fetch(key):
    """The bytes of one file of the record, with its MD5 checked. Not kept in memory."""
    with fsspec.open(url(key), block_size=2**20) as f:
        data = f.read()
    found = hashlib.md5(data).hexdigest()
    if found != MD5[key]:
        raise ValueError(f"{key}: MD5 {found}, expected {MD5[key]}")
    return data


read = lru_cache(maxsize=None)(fetch)


def prefetch(keys=MAIN_FILES):
    with ThreadPoolExecutor(4) as pool:
        return dict(zip(keys, map(len, pool.map(read, keys))))


@lru_cache(maxsize=None)
def workbook(key):
    return CalamineWorkbook.from_filelike(io.BytesIO(read(key)))


@lru_cache(maxsize=None)
def sheet(key, name):
    """One sheet as a list of rows, empty cells kept as ''."""
    return workbook(key).get_sheet_by_name(name).to_python(skip_empty_area=False)


def number(v):
    if isinstance(v, bool) or v is None:
        return np.nan
    if isinstance(v, (int, float)):
        return float(v)
    try:
        return float(v)
    except ValueError:
        return np.nan


def block(rows, r0, r1, cols=None):
    return np.array([[number(v) for v in (row if cols is None else [row[c] for c in cols])] for row in rows[r0:r1]])


@lru_cache(maxsize=None)
def prism(key):
    """Tables of a GraphPad Prism XML file: title and columns. Excluded values keep a trailing '*'."""
    root = etree.fromstring(read(key), etree.XMLParser(huge_tree=True, recover=True))
    local = lambda e: etree.QName(e).localname
    tables = []
    for t in root.iter():
        if not isinstance(t.tag, str) or local(t) not in ("Table", "HugeTable"):
            continue
        title, columns = "", []
        for c in t:
            if not isinstance(c.tag, str):
                continue
            if local(c) == "Title":
                title = "".join(c.itertext()).strip()
            elif local(c) in ("XColumn", "YColumn", "RowTitlesColumn", "XAdvancedColumn"):
                name, subs = "", []
                for s in c:
                    if local(s) == "Title":
                        name = "".join(s.itertext()).strip()
                    elif local(s) == "Subcolumn":
                        subs.append(["".join(d.itertext()).strip() + ("*" if d.get("Excluded") else "") for d in s])
                columns.append({"kind": local(c)[0], "name": name, "sub": subs})
        tables.append({"title": title, "columns": columns})
    return tables


def prism_table(key, title):
    found = [t for t in prism(key) if t["title"] == title]
    if len(found) != 1:
        raise KeyError(f"{len(found)} tables named {title!r} in {key}")
    return found[0]


def prism_values(column, excluded=True):
    """Subcolumns with data as an array (series x rows). `excluded=False` drops series marked Excluded."""
    keep = [s for s in column["sub"] if any(s) and (excluded or not any(v.endswith("*") for v in s))]
    n = max(map(len, keep))
    return np.array([[number(v.rstrip("*")) for v in s] + [np.nan] * (n - len(s)) for s in keep])


def readable(data):
    """The readable strings in binary data, in one-byte and in two-byte characters."""
    one = {m.decode() for m in re.findall(rb"[\x20-\x7e]{4,}", data)}
    return one | {m.decode("utf-16le") for m in re.findall(rb"(?:[\x20-\x7e]\x00){4,}", data)}


def contents(key):
    """What a file holds, for the search of the whole record: (names of its sheets or tables, all its
    text). The two Prism files in the old binary format cannot be parsed; the readable strings in them
    stand in for their text, and they give no names. The XML ones embed such a file, searched the same way."""
    data = fetch(key)
    if key.endswith(".xlsx"):
        book = CalamineWorkbook.from_filelike(io.BytesIO(data))
        text = {v for n in book.sheet_names for row in book.get_sheet_by_name(n).to_python() for v in row if isinstance(v, str) and v}
        return book.sheet_names, sorted(text)
    if data[:8] == b"PCFFGRA4":
        return [], sorted(readable(data))
    if key.endswith(".pzfx"):
        root = etree.fromstring(data, etree.XMLParser(huge_tree=True, recover=True))
        titles = ["".join(e.itertext()).strip() for e in root.iter() if isinstance(e.tag, str) and etree.QName(e).localname == "Title"
                  and etree.QName(e.getparent()).localname in ("Table", "HugeTable")]
        text = {t.strip() for t in root.itertext() if re.search("[A-Za-z]", t)}
        for t in [t for t in text if re.fullmatch(r"[A-Za-z0-9+/=\s]{2000,}", t)]:     # an embedded, compressed Prism file
            text = text - {t} | readable(zlib.decompress(base64.b64decode(re.sub(r"\s", "", t))))
        return titles, sorted(text)
    if key.endswith(".docx"):
        return [], [re.sub("<[^>]+>", " ", zipfile.ZipFile(io.BytesIO(data)).read("word/document.xml").decode())]
    if key.endswith(".ipynb"):        # code, text and printed outputs; the images are left out
        cells = json.loads(data)["cells"]
        return [], ["".join(c["source"]) for c in cells] + ["".join(o.get("text", [])) for c in cells for o in c.get("outputs", [])]
    return [], data.decode().splitlines()


def code_outputs():
    """All printed text of the authors' notebook in the record."""
    nb = json.loads(read(CODE))
    return "\n".join("".join(o.get("text", []) or o.get("data", {}).get("text/plain", []))
                     for c in nb["cells"] for o in c.get("outputs", []))


def authors_cluster_table():
    """Cells per mouse (4) and cluster (8) as the authors' notebook printed them; the same counts as the
    legend of Figure S4F."""
    rows = re.findall(r"^Mouse (\d)((?:\s+\d+){8})\s*$", code_outputs(), flags=re.M)
    table = np.array([[int(v) for v in counts.split()] for _, counts in sorted(rows)])
    if table.shape != (4, 8):
        raise ValueError("the authors' table of cells per cluster and mouse was not found")
    return table


# --- behaviour -----------------------------------------------------------------

def trials():
    """The 11 photometry mice's trials: label, reaction time, duration, from the per-mouse blocks of
    the sheet 'Manual vs Automatized score' (rows 0 mouse, 2 trial, 3 type, 4 RT, 5 duration)."""
    rows = sheet(BEHAVIOUR, "Manual vs Automatized score")
    starts = [j for j, v in enumerate(rows[2]) if v == "trial" and j >= 13]
    out = []
    for j in starts:
        mouse = str(rows[0][j]).replace("NL ", "NL").replace("POD ", "POD").replace("POG ", "POG").strip()
        k = j + 1
        while k < len(rows[2]) and isinstance(rows[2][k], (int, float)):
            out.append({"mouse": mouse, "trial": int(rows[2][k]), "type": str(rows[3][k]).strip(),
                        "onset": number(rows[4][k]), "duration": number(rows[5][k])})
            k += 1
    return pd.DataFrame(out)


FRAME = 0.0333667      # s, the step of the time column in the tracking sheets
LOOM_AT = 10.0        # s into a tracking block; checked in the notebook against the reaction times

TRACK_SHEETS = {"NL198": "NL198", "NL221": "NL221", "NL222": "NL222", "POD2 221": "POD2 221", "POD2 222": "POD2 222",
                "POD198": "POD198", "POD221": "POD221", "POD165": "POD165", "POG221": "POG 221", "POG222": "POG 222"}


def tracks(limit=25):
    """{(mouse, trial): (label written above the block, array of x, y, speed)}. Pixels of a 256 x 144 frame.

    Frames in the corner x > 225, y < 30 are dropped: when a mouse is out of sight the tracker jumps
    there by up to 200 pixels in one frame (shown in the notebook). Speeds above `limit` pixels per frame
    are taken as such jumps and dropped too. The limit of 25 is a choice; the notebook shows others."""
    out = {}
    for mouse, name in TRACK_SHEETS.items():
        rows = sheet(BEHAVIOUR, name)
        head = next(i for i in range(1, 4) if "x" in rows[i] and "v" in rows[i])
        for j, v in enumerate(rows[head]):
            if v != "x" or j + 2 >= len(rows[head]) or rows[head][j + 2] != "v":
                continue
            labels = [str(rows[head - 1][k]) for k in range(j - 1, j + 4) if rows[head - 1][k] != ""]
            hit = re.search(r"tria\D*(\d+)", labels[0]) if labels else None
            if not hit:
                continue
            a = block(rows, head + 1, len(rows), [j, j + 1, j + 2])
            n = np.where(np.isfinite(a).any(1))[0]
            a = a[: n.max() + 1] if len(n) else a[:0]
            lost = (a[:, 0] > 225) & (a[:, 1] < 30)
            a[lost] = np.nan
            a[:, 2] = np.where(a[:, 2] <= limit, a[:, 2], np.nan)
            out[mouse, int(hit.group(1))] = (" ".join(labels[1:]).strip(), a)
    return out


def spontaneous():
    """Photons and speed outside looming, at 30 frames/s, for the 7 mice that have such a recording ("... bas
    loc and Df" in 'Behavior analysis.pzfx'; NL198 has two): {name: (speed, photons)}."""
    out = {}
    for t in prism(MORE_BEHAVIOUR):
        if "bas loc" not in t["title"]:
            continue
        mouse = t["title"].split("bas")[0].strip().replace("NL ", "NL").replace("POD ", "POD")
        c = {c["name"].lower(): prism_values(c)[0] for c in t["columns"] if c["kind"] == "Y" and any(map(any, c["sub"]))}
        for day in ("", " d3"):
            if "speed" + day in c:
                n = min(len(c["speed" + day]), len(c["photons" + day]))
                out[mouse + day] = (c["speed" + day][:n], c["photons" + day][:n])
    return out


def position(track, t):
    """Median position over 7 frames around t seconds into the block."""
    i = int(round(t / FRAME))
    w = track[max(0, i - 3): i + 4, :2]
    w = w[np.isfinite(w).all(1)]
    return np.median(w, 0) if len(w) else np.full(2, np.nan)


def speed_photon_table():
    """The authors' table for Figures S2G and S2H ('Peak dip Phot vs speed'): one looming and one
    off-looming episode per mouse and behaviour, baseline and peak or dip."""
    rows = sheet(BEHAVIOUR, "Peak dip Phot vs speed")
    out, mouse = [], None
    for r in rows[3:36]:
        mouse = r[0] or mouse
        if r[1] in ("R", "AL") and np.isfinite(number(r[2])):
            v = [number(r[k]) for k in (2, 3, 4, 5, 7, 8, 9, 10)]
            out.append(dict(zip(("mouse", "behaviour", "v0_on", "v1_on", "v0_off", "v1_off", "f0_on", "f1_on", "f0_off", "f1_off"),
                                [str(mouse), r[1], *v])))
    d = pd.DataFrame(out)
    for c in ("on", "off"):
        d[f"speed_{c}"] = d[f"v1_{c}"] - d[f"v0_{c}"]
        d[f"photon_{c}"] = d[f"f1_{c}"] / d[f"f0_{c}"]
    return d


# --- photometry ----------------------------------------------------------------

T = np.arange(-300, 700) / 100      # s from the behavioural onset, 100 Hz


def _columns(a):
    return [j for j in range(1, a.shape[1]) if np.isfinite(a[:, j]).sum() > 50]


def _onset(key, name, first):
    a = block(sheet(key, name), first, first + 1000)
    cols = _columns(a)
    return cols, a[:, cols].T


def photometry():
    """Raw photon counts of the GCaMP mice: onset-aligned runaway and action-locking trials, and
    looming-aligned trials (-1.5 to 1.5 s) with the behaviour that `Final data.pzfx` gives them.

    The looming sheet has no labels. The table 'Stim onset all in 0.5 vs 0.5' has the same traces
    from -0.5 to 0.5 s, scaled, under 'RUNAWAY' and 'ACTION LOCKING'; each is matched to its column."""
    rc, runaway = _onset(PHOTOMETRY, "Onset Runaway", 1)
    ac, locking = _onset(PHOTOMETRY, "Onset AL", 1)
    a = block(sheet(PHOTOMETRY, "looming onset 1.5 vs 1.5s"), 2, 303)
    lc = _columns(a)
    loom = a[:, lc].T
    middle = loom[:, 100:201] / loom[:, 100:201].mean(1)[:, None]
    label, error = {}, []
    for column in prism_table(FINAL, "Stim onset all in 0.5 vs 0.5")["columns"]:
        if column["kind"] != "Y":
            continue
        for s in prism_values(column)[:, :101]:
            d = np.abs(middle - s / s.mean()).mean(1)
            label[lc[int(d.argmin())]] = "R" if column["name"] == "RUNAWAY" else "AL"
            error.append(d.min())
    return {"R": runaway, "R_col": rc, "AL": locking, "AL_col": ac, "loom": loom, "loom_col": lc,
            "loom_label": label, "label_error": max(error)}


def closest(trace, looms, loom_zero, max_onset=4.2):
    """Find the looming-aligned trace that is the same recording as an onset-aligned one.

    Slides each looming trace along the onset trace and takes the smallest mean absolute difference,
    relative to the mean count, over at least 0.3 s of overlap, so reaction times above 4.2 s cannot be
    found. Returns (index, reaction time, error) of the closest one."""
    n = looms.shape[1]
    pad = np.concatenate([np.full(420, np.nan), trace])
    windows = np.lib.stride_tricks.sliding_window_view(pad, n)[: int(max_onset * 100) + 340]
    overlap = np.isfinite(windows).sum(1)
    best = (np.inf, None, None)
    for i, l in enumerate(looms):
        with np.errstate(all="ignore"):
            d = np.nanmean(np.abs(windows - l), 1) / np.nanmean(l)
        d[overlap < 30] = np.inf
        s = int(np.nanargmin(d))
        if d[s] < best[0]:
            best = (d[s], i, 3 - (s - 420 + loom_zero) / 100)
    return best[1], best[2], best[0]


def match(trace, looms, loom_zero, tolerance=0.0013):
    """The closest looming-aligned trace, or None when its error is above `tolerance` (matches of the same
    recording differ by rounding)."""
    found = closest(trace, looms, loom_zero)
    return found if found[2] < tolerance else None


def z(trace, baseline):
    """z-score of a trace to the mean and SD of its baseline samples."""
    return (trace - np.mean(baseline)) / np.std(baseline, ddof=1)


def before_looming(trace, loom, reaction):
    """The longest stretch of counts before the looming that the files hold for one onset-aligned trace.

    The Methods take the 3 s before the looming. The looming-aligned trace has 1.5 s of it. The onset-aligned
    one starts 3 s before the behaviour, so it has 3 s less the reaction time, which is longer when the
    mouse reacts within 1.5 s."""
    n = int(round((3 - reaction) * 100))
    return trace[:n] if n > 150 else loom[:150]


def auc(traces, t, start, stop):
    k = (t >= start - 1e-9) & (t <= stop + 1e-9)
    return np.trapezoid(traces[:, k], t[k], axis=1)


def rm_anova(x):
    """One-way repeated measures ANOVA over the columns of x (trials x time), Greenhouse-Geisser corrected."""
    n, k = x.shape
    grand = x.mean()
    ss_time = n * ((x.mean(0) - grand) ** 2).sum()
    ss_error = ((x - grand) ** 2).sum() - ss_time - k * ((x.mean(1) - grand) ** 2).sum()
    df1, df2 = k - 1, (n - 1) * (k - 1)
    f = (ss_time / df1) / (ss_error / df2)
    s = np.cov(x.T)
    d = s - s.mean(0) - s.mean(1)[:, None] + s.mean()
    eps = np.trace(d) ** 2 / ((k - 1) * (d ** 2).sum())
    return {"F": f, "df": (df1, df2), "eps": eps, "p": stats.f.sf(f, eps * df1, eps * df2)}


def bins(traces, t, start, stop, width):
    """Mean over consecutive bins from start to stop."""
    n = int(round((stop - start) / width))
    i = np.floor((t - start) / width + 1e-6).astype(int)
    return np.stack([traces[:, i == b].mean(1) for b in range(n)], 1)


def points(traces, t, start, stop, n=71):
    """Traces at n equally spaced time points from start to stop, each the mean of the samples within half
    a step. 71 points is the number that the printed error degrees of freedom of Figures 2B and S2L give
    (claims file, shared methods); the trace ends at 6.99 s, so the last point uses the samples before 7 s."""
    at = np.linspace(start, stop, n)
    half = (at[1] - at[0]) / 2 + 1e-9
    return np.stack([traces[:, np.abs(t - a) <= half].mean(1) for a in at], 1)


# --- miniscope -----------------------------------------------------------------

MICE = {"POD238": (1, 52), "PODOG361": (53, 126), "POG238": (127, 153), "POD521": (154, 248)}
TC = np.arange(201) * 0.05 - 3      # s from the behavioural onset, 20 frames/s


def decoding_trials():
    """Single-trial z-scores per cell, samples before the looming blank: {'R', 'AL'} arrays with
    columns trial, cell (1 to 248) and 201 samples from -3 to 7 s. From the per-mouse sheets."""
    names = workbook(DECODING).sheet_names
    out = {}
    for key, end in (("R", "runaway"), ("AL", "al")):
        parts = []
        for mouse in MICE:
            name = next(s for s in names if s.lower() == f"{mouse.lower()} {end}")
            a = block(sheet(DECODING, name), 2, None)
            parts.append(a[np.isfinite(a[:, 1])])
        out[key] = np.concatenate(parts)
    return out


def cell_means(rows):
    """Average over trials per cell, 248 x 201, blank samples left out."""
    ids = rows[:, 1].astype(int)
    with np.errstate(all="ignore"):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return np.array([np.nanmean(rows[ids == c, 2:], 0) for c in range(1, 249)])


AVERAGED = {"R": " Runaway onset", "AL": "AL onset"}


def averaged_columns(rows):
    """The columns of the paper's 248 cells in an averaged sheet.

    The sheet also holds other mice and stimuli (NL521, NL586, white and black loom, air puff); the
    blocks of the paper's four mice are the 1st, 3rd, 2nd and 5th runs of cell columns."""
    cols = [j for j, v in enumerate(rows[2]) if isinstance(v, str) and " C" in v]
    runs = [[cols[0]]]
    for a, b in zip(cols, cols[1:]):
        runs.append([]) if b - a > 1 else None
        runs[-1].append(b)
    use = [runs[0], runs[2], runs[1], runs[4]]
    if [len(u) for u in use] != [b - a + 1 for a, b in MICE.values()]:
        raise ValueError("cell columns do not match the mice")
    return [j for u in use for j in u]


def averaged_traces(kind):
    """Trial-averaged fluorescence of the 248 cells (201 x 248), rows 3 to 203 of the sheet, and their names."""
    rows = sheet(ENSEMBLE, AVERAGED[kind])
    keep = averaged_columns(rows)
    return block(rows, 3, 204, keep), [str(rows[2][j]).strip() for j in keep]


def averaged_notes(kind):
    """What the averaged sheet writes under each of the 248 cells: the mean and SD of its baseline, and the
    authors' flags for an excited and an inhibited cell (rows 'ENSEMBLE excited' and 'ENSEMBLE inhibited').
    Action-locking has four rows of each flag, one per 2 s epoch and then one for any of them, which is used."""
    rows = sheet(ENSEMBLE, AVERAGED[kind])
    keep = averaged_columns(rows)
    out = {}
    for name in ("Average Baseline", "SD baseline", "ENSEMBLE excited", "ENSEMBLE inhibited"):
        i = next(i for i in range(204, 222) if str(rows[i][0]).strip() == name)
        i += 3 if kind == "AL" and name.startswith("ENSEMBLE") else 0
        out[name] = np.array([number(rows[i][j]) for j in keep])
    return out


SINGLE = {"R": {"POD238": "Single trial Runaway POD238", "PODOG361": "singke trial Runaway PODOG 361",
                "POG238": "single trial Runaway POG238", "POD521": "Single trial R POD 521"},
          "AL": {"POD238": "single trial AL POD238", "PODOG361": "single trial AL PODOG361",
                 "POG238": "single trial AL POG238", "POD521": "Single trial AL POD521"}}


def single_trials(kind, mouse):
    """Fluorescence of each cell in each trial: a list of dicts with the cells' names, the traces
    (201 x cells), the action-locking duration where the sheet gives it, and the authors' flags for
    runaway (row 'Cells activated'). Cells not recorded in a trial are all zero and are dropped."""
    rows = sheet(ENSEMBLE, SINGLE[kind][mouse])
    names = [str(v).strip() for v in rows[2]]
    cols = [j for j, v in enumerate(names) if j and " C" in v]
    groups, current = [], []
    for j in cols:
        if names[j] in [names[k] for k in current]:
            groups.append(current)
            current = []
        current.append(j)
    groups.append(current)
    out = []
    for g in groups:
        x = block(rows, 3, 204, g)
        ok = np.isfinite(x).all(0) & (x.std(0) > 0)
        g_ok = [j for j, k in zip(g, ok) if k]
        d = [number(rows[205][j]) for j in range(g[0] - 1, g[-1] + 1)] if kind == "AL" else []
        d = [v for v in d if np.isfinite(v)]
        out.append({"cells": [names[j] for j in g_ok], "x": x[:, ok], "duration": d[0] if d else np.nan,
                    "flag": np.array([number(rows[210][j]) for j in g_ok]) if kind == "R" else None})
    return out


def looming_baseline():
    """Onset-aligned averages of the 248 cells and the 3 s before the looming, for the reading of the claims
    file that takes "the SD of the averaged trace over the 3 s before looming".

    'Decoding analysis raw data.xlsx' has each trial aligned to the looming, from -3 s, in the sheets
    '... norm prior looming'. Returns {kind: (onset average 201 x 248, baseline average 60 x 248)}, both
    averaged over the trials in which a cell was recorded, in the cell numbering of `decoding_trials`,
    and checks that the two alignments have the same number of trials for every cell."""
    book = CalamineWorkbook.from_filelike(io.BytesIO(fetch(RAW_DECODING)))
    clean = lambda v: re.sub(r"\s+", " ", str(v)).strip()
    out = {k: (np.full((201, 248), np.nan), np.full((60, 248), np.nan)) for k in ("R", "AL")}
    for mouse in MICE:
        numbers = None
        for kind in ("R", "AL"):
            rows = book.get_sheet_by_name(f"{mouse} {kind} norm prior looming").to_python(skip_empty_area=False)
            names = [clean(v) for v in rows[1]]
            if numbers is None:                      # the runaway sheets give each cell's number (1 to 248)
                numbers = {n: int(i) for i, n in zip(rows[0], names) if " C" in n}
            raw = block(rows, 2, 62)
            trials_ = [(dict(zip(map(clean, t["cells"]), range(len(t["cells"])))), t["x"]) for t in single_trials(kind, mouse)]
            for n, c in numbers.items():
                before = [j for j, v in enumerate(names) if v == n and raw[:, j].std() > 0]
                after = [x[:, at[n]] for at, x in trials_ if n in at]
                if len(before) != len(after):
                    raise ValueError(f"{mouse} {kind} {n}: {len(before)} looming-aligned and {len(after)} onset-aligned trials")
                out[kind][0][:, c - 1] = np.mean(after, 0)
                out[kind][1][:, c - 1] = raw[:, before].mean(1)
    return out


def single_cell_z(x, base=(20, 61)):
    """z-score of traces (201 x cells) to the 2 s before the behaviour (-2 to 0 s, 41 samples).

    The Methods class cells "by comparing the fluorescence Ca2+ signals of individual cells before and after a
    given event, using 2 s time span" (Analysis, paragraph 3), which this baseline follows, and the dataset's
    sheets use the same rows ("Average 2 sec before"), checked in the notebook. An assumption all the same:
    paragraph 1 z-scores all recordings to the 3 s before the looming, the baseline the claims file names."""
    b = x[base[0]: base[1]]
    return (x - b.mean(0)) / b.std(0, ddof=1)


EPOCHS_2S = ((60, 101), (101, 141), (141, 181))     # 0 to 2, 2.05 to 4 and 4.05 to 6 s, as in the sheets


def epoch_values(zs, windows, how):
    """Mean (reading c) or extreme value (reading d) of z (201 x cells) in each window: windows x cells."""
    if how == "mean":
        return np.array([zs[a:b].mean(0) for a, b in windows])
    return np.array([zs[a:b][np.abs(zs[a:b]).argmax(0), np.arange(zs.shape[1])] for a, b in windows])


def classify(values, threshold=2.0):
    """1 excited, -1 inhibited, 0 neither, in any epoch. A cell above in one and below in another
    takes the class of the larger absolute deviation. Returns classes and a mask of such cells."""
    x = values[np.abs(values).argmax(0), np.arange(values.shape[1])]
    both = (values > threshold).any(0) & (values < -threshold).any(0)
    return np.where(x > threshold, 1, np.where(x < -threshold, -1, 0)), both


# --- clusters and decoding -----------------------------------------------------

N_COMPONENTS = 7          # Figure S4E shows seven; the authors' code gives seven too
NEIGHBOURS = (10, 30, 50, 100, 200)    # the authors' code
CLUSTER_RANGE = range(2, 13)           # the claim's criterion: 2 to at least 12 (the code: 2 to 11)


def scores(mean_r, mean_al):
    """Whitened scores of the first seven components, and the variance explained.

    Features are the trial-averaged responses from -0.5 s up to, not including, 7 s for runaway and
    action-locking joined (Methods, Clustering and decoding, paragraph 1; 2 x 150 samples as in the
    authors' code). Whitening is the authors' code's; the paper does not mention it."""
    x = np.hstack([mean_r[:, 50:200], mean_al[:, 50:200]])
    p = PCA(whiten=True).fit(x)
    return p.transform(x)[:, :N_COMPONENTS], p.explained_variance_ratio_


def spectral(y, k, seed, neighbours=None, gamma=None):
    how = dict(affinity="nearest_neighbors", n_neighbors=neighbours) if neighbours else dict(affinity="rbf", gamma=gamma)
    return SpectralClustering(k, random_state=int(seed), **how).fit_predict(y)


def silhouettes(y, seed, metric="cosine", gammas=None):
    """{(clusters, parameter): silhouette}, NaN where fewer clusters than asked for came out. The cosine
    metric is the authors' code's."""
    out = {}
    for k in CLUSTER_RANGE:
        for q in (gammas or NEIGHBOURS):
            l = spectral(y, k, seed, **({"gamma": q} if gammas else {"neighbours": q}))
            out[k, q] = silhouette_score(y, l, metric=metric) if len(set(l)) == k else np.nan
    return out


def clusters(y, seed):
    """The 8-cluster solution (50 neighbours, the authors' chosen value), numbered 1 to 8 as in the paper.

    The dataset has no cluster label per cell. The numbers come from a one-to-one assignment to the
    authors' printed table of cells per mouse and cluster, the one with the smallest total difference
    in counts. An assumption: the claim's criterion matches by average trace and size, and the average
    traces exist only as images. `number_by_response` is the other way, by the size of the response."""
    l = spectral(y, 8, seed, neighbours=50)
    mouse = np.repeat(np.arange(4), [b - a + 1 for a, b in MICE.values()])
    here = np.array([np.bincount(mouse[l == c], minlength=4) for c in range(8)])
    printed = authors_cluster_table().T
    ours, theirs = linear_sum_assignment(np.abs(here[:, None] - printed[None]).sum(2))
    return theirs[np.argsort(ours)][l] + 1


def number_by_response(l, mean_r):
    """The same clusters numbered by the rule of the authors' notebook (`reorder_clusters`): from the largest
    to the smallest mean runaway response over 0 to 3 s. The printed table numbers clusters this way."""
    order = np.argsort([-np.nanmean(mean_r[l == c][:, 60:120]) for c in range(1, 9)])
    return np.argsort(order)[l - 1] + 1


EPOCHS_3S = ((0, 60), (60, 120), (120, 180))        # -3 to 0, 0 to 3, 3 to 6 s, end excluded


def epoch_features(rows, epoch, intercept="start", partial="fit"):
    """Slope, intercept and SD of each trial in one epoch, with the cell of each trial.

    intercept: "start", at the first sample used (the authors' code), or "action", at the action onset.
    partial: "fit" uses the samples left when some precede the looming (the authors' code); "drop"
    excludes those trials. Trials with fewer than three samples are always excluded."""
    y = rows[:, 2:][:, epoch[0]: epoch[1]]
    t = np.broadcast_to(TC[epoch[0]: epoch[1]], y.shape)
    ok = np.isfinite(y)
    n = ok.sum(1)
    keep = (n >= 3) if partial == "fit" else ok.all(1)
    y0 = np.where(ok, y, 0)
    with np.errstate(all="ignore"):
        mt, my = (t * ok).sum(1) / n, y0.sum(1) / n
        dt = (t - mt[:, None]) * ok
        slope = (dt * (y0 - my[:, None])).sum(1) / (dt ** 2).sum(1)
        at = t[np.arange(len(t)), ok.argmax(1)] if intercept == "start" else 0.0
        level = my + slope * (at - mt)
        sd = np.sqrt((ok * (y0 - my[:, None]) ** 2).sum(1) / n)
    return np.stack([slope, level, sd], 1)[keep], rows[keep, 1].astype(int)


def naive_bayes_loo(x, labels):
    """Leave-one-out accuracy of a Gaussian naive Bayes classifier with priors from the training
    trials, for each row of `labels` (permutations x trials, 0 or 1). Same result as scikit-learn's
    GaussianNB with its default variance smoothing (checked in the notebook)."""
    n = len(x)
    s, q = x.sum(0) - x, (x ** 2).sum(0) - x ** 2
    eps = 1e-9 * (q / (n - 1) - (s / (n - 1)) ** 2).max(1)
    score = []
    for c in (0, 1):
        m = (labels == c).astype(float)
        count = m.sum(1)[:, None] - m
        with np.errstate(all="ignore"):
            mu = ((m @ x)[:, None] - m[:, :, None] * x) / count[..., None]
            var = ((m @ x ** 2)[:, None] - m[:, :, None] * x ** 2) / count[..., None] - mu ** 2
            var = np.maximum(var, 0) + eps[None, :, None]
            score.append(np.nan_to_num(np.log(count / (n - 1)) - 0.5 * (np.log(2 * np.pi * var) + (x - mu) ** 2 / var).sum(-1),
                                       nan=-np.inf))
    return ((score[1] > score[0]) == (labels == 1)).mean(1)


def decode_shuffled_trials(data, seed, shuffles=1000):
    """Mean accuracy over cells in each epoch with the true labels and with labels shuffled over the trials of
    each mouse, all its cells together. Cells of a mouse share their trials, so this null keeps their
    dependence, which shuffling each cell on its own does not. Not the paper's test. Returns 3 x (1 + shuffles)."""
    rng = np.random.default_rng(seed)
    out = []
    for epoch in EPOCHS_3S:
        part = []
        for kind in ("R", "AL"):
            f, c = epoch_features(data[kind], epoch)
            kept = np.isfinite(data[kind][:, 2:][:, epoch[0]: epoch[1]]).sum(1) >= 3
            part.append((f, c, data[kind][kept, 0]))
        acc = np.full((shuffles + 1, 248), np.nan)
        for a, b in MICE.values():
            ids = [np.unique(n[(c >= a) & (c <= b)]) for _, c, n in part]
            base = np.r_[np.ones(len(ids[0]), int), np.zeros(len(ids[1]), int)]
            labels = np.array([base] + [rng.permutation(base) for _ in range(shuffles)])
            for cell in range(a, b + 1):
                x = np.concatenate([f[c == cell] for f, c, _ in part])
                at = np.r_[np.searchsorted(ids[0], part[0][2][part[0][1] == cell]), len(ids[0]) + np.searchsorted(ids[1], part[1][2][part[1][1] == cell])]
                l = labels[:, at]
                enough = (l.sum(1) >= 2) & ((1 - l).sum(1) >= 2)
                acc[enough, cell - 1] = naive_bayes_loo(x, l[enough])
        out.append(np.nanmean(acc, 1))
    return np.array(out)


def decode(data, seed, intercept="start", partial="fit", shuffles=10):
    """True and mean shuffled accuracy per cell and epoch (248 x 3 each). Cells with fewer than two
    trials of either behaviour in an epoch are left out (NaN), as in the authors' code."""
    rng = np.random.default_rng(seed)
    true, chance = np.full((248, 3), np.nan), np.full((248, 3), np.nan)
    for e, epoch in enumerate(EPOCHS_3S):
        fr, cr = epoch_features(data["R"], epoch, intercept, partial)
        fa, ca = epoch_features(data["AL"], epoch, intercept, partial)
        for c in range(1, 249):
            r, a = fr[cr == c], fa[ca == c]
            if len(r) < 2 or len(a) < 2:
                continue
            y = np.r_[np.ones(len(r), int), np.zeros(len(a), int)]
            acc = naive_bayes_loo(np.concatenate([r, a]), np.array([y] + [rng.permutation(y) for _ in range(shuffles)]))
            true[c - 1, e], chance[c - 1, e] = acc[0], acc[1:].mean()
    return true, chance
