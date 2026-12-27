"""Loading and measures for the FRET recordings of SPARC dataset 159, version 1 (sparc:159/1).

Agarwal, Gratwohl, Cozad, Yang, Clancy & Harvey (2018), Frontiers in Pharmacology,
doi:10.3389/fphar.2018.00332.

Each recording is one HCImage file (.cxd), an OLE compound file. It holds, for every time point, a
two-channel image (eCFP and eYFP), the elapsed time, an event marker typed by the experimenter when
the solution was changed, and the means HCImage measured over the region drawn for the cell. Files
are read into memory from the public S3 bucket at the object versions of the pinned manifest, and
checked against the manifest's SHA-256. Whole files are read, because the small streams the analysis
needs are scattered through each file and thousands of ranged reads take several times longer.
Nothing is written to disk.

Where the parameters come from:

- The response is dR/R0 in percent, with R the background and bleed-through corrected eCFP/eYFP ratio
  (Methods, Fluorescence Resonance Energy Transfer; claims file, M1). `FRET_Corr` as stored is that
  ratio. The notebook shows that it is the quantity the paper plots.
- `BASELINE_FRAMES` = 10. The paper does not state the baseline window (claims file, O1). The scale of
  the traces in Supplementary Figure 3A and 3B gives R0, and the means of the last 3, 5 and 10 frames
  before the drug all fit it within 0.003. 10 is chosen because both published traces start 10 frames
  before the drug. No outcome depends on it.
- `BLEED_THROUGH` = 0.25 is not stated in the paper or the dataset. It is the constant that relates the
  stored `FRET` and `FRET_Corr` values, as the notebook shows. It is used only for the image check.
- The two readings of a response are those of the claims file, O1. (a) is the peak during the exposure
  and (b) is the level at its end. For (b) the mean of the last `END_FRAMES` = 5 frames (50 s) is used,
  a choice made here. The notebook also shows 3 and 10 frames.
- The outline of each measured region is stored in the file (`MeasBlobs`), in a format that is not documented.
  `regions` reads it as rows of runs. The notebook shows that the regions read this way give back the stored
  intensities, which is the evidence that they are read correctly.
- The bars of Supplementary Figure 3C and 3D are vector drawings too. The scale comes from the printed axis labels
  and zero from the axis line under each pair of bars. In panel D the lines of two pairs lie about 0.2 percent from the
  zero of the axis labels, so `figure_bars` can also take zero from the labels.
- The supplement (Data_Sheet_1.pdf) is read from the PMC open access bucket and checked by SHA-256. The
  axis calibration of each trace panel is taken from the axis labels in the PDF itself.
"""

from __future__ import annotations

import base64
import hashlib
import io
import json
import re
import struct
from concurrent.futures import ProcessPoolExecutor
from urllib.parse import quote

import fsspec
import numpy as np
import olefile
import openpyxl
import pymupdf

DATASET = "sparc:159/1"
DATASET_DOI = "10.26275/ek1m-xqw1"
BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/159/"
MANIFEST_VERSION = "j0Q28bCGH_rut6uqIXWQrqwvoTD0NQw6"
SUPPLEMENT_URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC5925456.1/Data_Sheet_1.pdf"
SUPPLEMENT_SHA256 = "db7d4552e091855297e464a427d2b239967405d2a22bf73114ab53fbf1f9c693"
BASELINE_FRAMES = 10
END_FRAMES = 5
BLEED_THROUGH = 0.25
PROBES = ["Epac2", "CAAX", "MyrPalm"]


def read_url(url):
    with fsspec.open(url, block_size=2**20) as f:
        return f.read()


def manifest():
    files = json.loads(read_url(f"{BUCKET}manifest.json?versionId={MANIFEST_VERSION}"))["files"]
    return {f["path"]: f for f in files if "s3VersionId" in f}


def read_file(item):
    """One file of the pinned version, checked against the manifest's SHA-256."""
    data = read_url(f"{BUCKET}{quote(item['path'])}?versionId={item['s3VersionId']}")
    if base64.b64encode(hashlib.sha256(data).digest()).decode() != item["sha256"]:
        raise ValueError(f"checksum differs for {item['path']}")
    return data


def sheet(item):
    """The first sheet of an .xlsx file as a list of row tuples, without empty rows."""
    book = openpyxl.load_workbook(io.BytesIO(read_file(item)), data_only=True)
    return [r for r in book.worksheets[0].iter_rows(values_only=True) if any(v is not None for v in r)]


def deposits():
    """The published versions of the dataset, and the datasets that SPARC and DataCite link to the paper, as of today."""
    paper, base = "10.3389/fphar.2018.00332", "https://api.pennsieve.io/discover"
    versions = [(v["version"], v["doi"]) for v in json.loads(read_url(f"{base}/datasets/159/versions"))]
    found = {}
    for term in ("Agarwal", "Harvey", "cAMP"):
        page = json.loads(read_url(f"{base}/search/datasets?query={term}&limit=100"))
        if page["totalCount"] > len(page["datasets"]):
            raise ValueError(f"more than one page of results for {term}")
        linked = [d["id"] for d in page["datasets"] if any(e["doi"].lower() == paper for e in d["externalPublications"])]
        found[term] = page["totalCount"], linked
    forms = quote(" OR ".join(f'"{prefix}{paper}"' for prefix in ("", "https://doi.org/", "doi:")))
    page = json.loads(read_url(f"https://api.datacite.org/dois?query=relatedIdentifiers.relatedIdentifier:({forms})"))
    return versions, found, [d["id"] for d in page["data"]]


def _number(raw):
    return struct.unpack("<d", raw)[0]


def regions(raw):
    """The regions of a MeasBlobs stream as masks of 512 rows, largest first, or [] if it cannot be read.

    After a header of varying length come 512 rows, each a count of runs and then, per run, two identifiers and
    the first and last column. Two integers end the stream. The start is the one place where this fits."""
    for start in range(20, min(len(raw), 3000)):
        a = np.frombuffer(raw[start:start + 4 * ((len(raw) - start) // 4)], "<u4")
        i, rows = 0, []
        while i < len(a) and len(rows) < 512 and a[i] <= 64:
            n = int(a[i])
            rows.append(a[i + 1:i + 1 + 4 * n])
            i += 1 + 4 * n
        if len(rows) != 512 or len(a) - i != 2:
            continue
        runs = [(y, *run) for y, row in enumerate(rows) for run in row.reshape(-1, 4).tolist()]
        if not runs or any(first > last or last >= 672 for *_, first, last in runs):
            continue
        masks = {}
        for y, a_id, b_id, first, last in runs:
            masks.setdefault((a_id, b_id), np.zeros((512, 672), bool))[y, first:last + 1] = True
        return sorted(masks.values(), key=lambda m: -m.sum())
    return []


WORDS = ("cyclodextrin", "mbcd", "mβcd", "cholesterol", "deplet", "treated", "control")


def mentions(data, words=WORDS):
    """How often each word occurs in raw bytes, as 8-bit or 16-bit text, in either case for ASCII letters."""
    low = data.lower()
    return {w: low.count(w.encode()) + low.count(w.encode("utf-16-le")) for w in words}


# Streams of pixels, outlines and numbers, which are not listed as text.
NOT_TEXT = r"/Bitmap |/Data$|/Stats/|MeasBlobs|Time_From|Image_|Binning|Depth|Components| Count$"


def mcd_streams(ole):
    """Streams other than the images that hold "MCD", the label of Supplementary Figure 3, in either case, with the count.

    Three letters occur by chance in gigabytes of pixels, so the images are left out."""
    counts = {"/".join(n): mentions(ole.openstream(n).read(), ("mcd",))["mcd"] for n in ole.listdir()
              if not n[-1].startswith("Bitmap ")}
    return {path: k for path, k in counts.items() if k}


def stream_text(ole):
    """Printable text (4 characters or more, 8-bit or 16-bit) by stream, without pixels, outlines and numbers."""
    out = {}
    for name in ole.listdir():
        path = "/".join(name)
        if re.search(NOT_TEXT, path):
            continue
        found = re.findall(rb"(?:[ -~]\x00){4,}|[ -~]{4,}", ole.openstream(name).read())
        if found:
            out[path] = [f.replace(b"\0", b"").decode("ascii").strip() for f in found]
    return out


def load_recording(item):
    """Time, event markers and stored measures of one recording, with a check against its images."""
    data = read_file(item)
    ole = olefile.OleFileIO(io.BytesIO(data))
    names = ole.listdir()
    fields = sorted({int(n[1].split()[1]) for n in names if n[0] == "Field Data"})
    measures = sorted({n[3].strip() for n in names if n[0] == "Field Data" and n[1] == f"Field {fields[0]}"
                       and len(n) == 5 and n[3].startswith("m_")})
    raw_name = {n[3].strip(): n[3] for n in names if n[0] == "Field Data" and len(n) == 5}

    def get(k, *rest):
        path = ["Field Data", f"Field {k}", *rest]
        return ole.openstream(path).read() if ole.exists(path) else b""

    time = np.array([_number(get(k, "Details", "Time_From_Start")) for k in fields])
    events = []
    for i, k in enumerate(fields):
        text = get(k, "Details", "Event_Marker").split(b"\0")[0].decode("latin1").strip()
        if text:
            events.append((i, text))
    stored = {m.split("_", 3)[3]: np.array([_number(get(k, "Class 1", raw_name[m], "Data")) for k in fields])
              for m in measures}

    # Images, eCFP then eYFP, each 512 x 336. Some files hold them as two planes, others side by side in one
    # plane of 512 x 672. The stored measures are the mean of the cell's region less that of the background's.
    two_planes = _number(get(fields[0], "Details", "Image_Width")) == 336
    outline = next((n for n in names if n[-1].startswith("MeasBlobs")), None)
    # Outlines are read for files with two planes only, which include every 3 nM Iso recording.
    masks = [m[:, :336] for m in regions(ole.openstream(outline).read())] if outline and two_planes else []
    hashes, measured = [], []
    for i, k in enumerate(fields):
        raw = get(k, "i_Image1", "Bitmap 1")
        if i in (0, 1, len(fields) // 3):
            hashes.append(hashlib.md5(raw).hexdigest())
        if len(masks) == 2:
            pixels = np.frombuffer(raw, "<u2").astype(float)
            pair = pixels.reshape(2, 512, 336) if two_planes else np.split(pixels.reshape(512, 672), 2, axis=1)
            measured.append([x[masks[0]].mean() - x[masks[1]].mean() for x in pair])
    parts = item["path"].split("/")
    return {"file": parts[-1][:-4], "subject": parts[2], "sample": parts[3], "time": time, "events": events,
            "stored": stored, "hashes": hashes, "masks": masks, "from_images": np.array(measured), "two_planes": two_planes,
            "mentions": mentions(data), "text": stream_text(ole),
            "mcd": mcd_streams(ole), "streams": {re.sub(r"\d+", "n", "/".join(n)) for n in names},
            "comments": ole.openstream("Comments").read().decode("latin1")}


def load_all(items, workers=4):
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(load_recording, items))


# Ways to read one response from an exposure. The first is reading (a) of the claims file's O1 and the last three are
# reading (b). The others smooth the peak, and are tried only against the bars of the figure.
MEASURES = {"peak": lambda y: y.max(),
            "mean of 3 around peak": lambda y: y[max(y.argmax() - 1, 0):y.argmax() + 2].mean(),
            "mean of 5 around peak": lambda y: y[max(y.argmax() - 2, 0):y.argmax() + 3].mean(),
            "highest mean of 3": lambda y: np.convolve(y, np.ones(3) / 3, "valid").max(),
            "highest mean of 5": lambda y: np.convolve(y, np.ones(5) / 5, "valid").max(),
            "last 3": lambda y: y[-3:].mean(), "last 5": lambda y: y[-5:].mean(), "last 10": lambda y: y[-10:].mean()}


def response(rec, event=0, baseline=BASELINE_FRAMES):
    """dR/R0 in percent during the exposure that starts at the given event, relative to the baseline
    just before the first drug."""
    r = rec["stored"]["FRET_Corr"]
    marks = [i for i, _ in rec["events"]] + [len(r)]
    r0 = r[marks[0] - baseline:marks[0]].mean()
    return 100 * (r[marks[event]:marks[event + 1]] / r0 - 1)


def supplement():
    data = read_url(SUPPLEMENT_URL)
    if hashlib.sha256(data).hexdigest() != SUPPLEMENT_SHA256:
        raise ValueError("the supplement's checksum differs")
    return pymupdf.open(stream=data, filetype="pdf")


def pdf_text(data):
    """The text of a PDF, page after page."""
    return "\n".join(page.get_text() for page in pymupdf.open(stream=data, filetype="pdf"))


def figure_traces(doc):
    """The points of the two example traces of Supplementary Figure 3 (page 3), in percent.

    The markers are vector drawings. The y axis is calibrated by a line through the centres of the
    printed axis labels 0, 4, 8, 12 and 16 of each panel. Repeated drawings of one marker are merged."""
    page = doc[2]
    words = [(w[4], (w[0] + w[2]) / 2, (w[1] + w[3]) / 2) for w in page.get_text("words")]
    marks = [((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2) for d in page.get_drawings()
             if d["type"] == "fs" and d["fill"] == (1.0, 0.0, 0.0)
             for r in [d["rect"]] if 8 < r.width < 9 and 8 < r.height < 9 and r.y0 < 300]
    middle = page.rect.width / 2
    out = {}
    for name, left in (("control (panel A)", True), ("MbCD (panel B)", False)):
        labels = [(y, float(t)) for t, x, y in words if t in ("0", "4", "8", "12", "16") and 150 < y < 250
                  and (100 < x < 120 if left else 330 < x < 350)]
        slope, offset = np.polyfit(*zip(*labels), 1)
        points = sorted({(round(x, 1), round(y, 1)) for x, y in marks if (x < middle) == left})
        out[name] = slope * np.array([y for _, y in points]) + offset
    return out


def figure_bars(doc, zero_from="line"):
    """Mean and SEM of the bars of Supplementary Figure 3C (3 nM Iso) and 3D (Iso + IBMX), in percent.

    Returns {probe: array of (mean, SEM) indexed by [exposure, group]}, group 0 control and 1 MbCD. The bars are
    drawn left to right as Epac2, CAAX, MyrPalm, control before MbCD (legend). Zero is
    the axis line under each pair ("line") or the zero of the printed axis labels ("labels")."""
    page = doc[2]
    drawings = [(d["type"], d["fill"], d["rect"]) for d in page.get_drawings() if d["rect"].y0 > 350]
    words = [(w[4], (w[0] + w[2]) / 2, (w[1] + w[3]) / 2) for w in page.get_text("words") if 350 < w[1] < 460]
    bars = sorted({tuple(r) for kind, _, r in drawings if kind == "fs" and 12.5 < r.width < 13.1 and r.y1 > 458})
    lines = [r for kind, _, r in drawings if kind == "s"]
    out = {p: np.zeros((2, 2, 2)) for p in PROBES}
    for i, (x0, top, x1, _) in enumerate(bars):
        panel, probe, group = i // 6, PROBES[i % 6 // 2], i % 2
        labels = [(y, float(t)) for t, x, y in words if t.isdigit() and (100 < x < 115 if panel == 0 else 335 < x < 350)]
        slope, offset = np.polyfit(*zip(*labels), 1)
        points_per_percent = -1 / slope
        zero = -offset / slope if zero_from == "labels" else next(r.y0 for r in lines if r.width > 40 and r.height < 0.1 and r.x0 < x0 and r.x1 > x1)
        whisker = next(r for r in lines if r.width < 0.1 and abs(r.y1 - top) < 0.1 and x0 < r.x0 < x1)
        out[probe][panel, group] = (zero - top) / points_per_percent, whisker.height / points_per_percent
    return out


def match_trace(trace, recordings):
    """Slide a published trace along each recording's stored ratio and fit a line at every offset.

    Returns, per recording, the best offset, the correlation, the residual SD in percent dR/R0, and R0
    as the fitted scale implies it (the plotted value is 100 * (R / R0 - 1), so the slope is 100 / R0)."""
    rows = []
    for rec in recordings:
        r, n, best = rec["stored"]["FRET_Corr"], len(trace), None
        for i in range(len(r) - n + 1):
            slope, offset = np.polyfit(r[i:i + n], trace, 1)
            if slope <= 0:
                continue
            sd = np.std(trace - slope * r[i:i + n] - offset)
            if best is None or sd < best["residual_sd"]:
                best = {"file": rec["file"], "subject": rec["subject"], "start_frame": i, "n": n,
                        "r": np.corrcoef(r[i:i + n], trace)[0, 1], "residual_sd": sd, "R0_from_scale": 100 / slope}
        if best:
            rows.append(best)
    return sorted(rows, key=lambda b: b["residual_sd"])
