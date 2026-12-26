"""Table S1 of the paper's supplement, for the claim tables1-previous-studies.

The table is that claim's data (its `where` in claims/fontenele-2024.yaml) and exists only as a picture on
page 11 of sciadv.adj9303_sm.pdf. It is read here by character recognition (rapidocr, whose models come
with the package), and the shading from the picture's colours, so no value is typed in. References 30 to 35
come from the article's XML. Both files are in the PubMed Central open access bucket.
"""

import difflib
import hashlib
import re
import urllib.request
import xml.etree.ElementTree as ET

import numpy as np

BUCKET = "https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1/"
SUPPLEMENT_MD5 = "a9918d40131da1dea2396a4248d808bb"      # as in the header of the claims file
PAGE = 11


def fetch(name):
    with urllib.request.urlopen(BUCKET + name) as r:
        return r.read()


def picture():
    """The table's picture as an array, from the supplement's PDF."""
    import pypdfium2
    data = fetch("sciadv.adj9303_sm.pdf")
    if hashlib.md5(data).hexdigest() != SUPPLEMENT_MD5:
        raise OSError("the supplement is not the file the claims were read from")
    page = pypdfium2.PdfDocument(data)[PAGE - 1]
    pictures = [o for o in page.get_objects() if o.type == pypdfium2.raw.FPDF_PAGEOBJ_IMAGE]
    if len(pictures) != 1:
        raise ValueError(f"{len(pictures)} pictures on page {PAGE}, one expected")
    return pictures[0].get_bitmap().to_numpy()[:, :, :3]          # blue, green, red, as RapidOCR expects


def read_table():
    """One dict per row: authors, year, the bin as printed, its smallest value in ms (nan where the table
    has no number), the colour of the row, and the lowest confidence of the three texts."""
    import onnxruntime
    onnxruntime.set_default_logger_severity(3)
    from rapidocr import RapidOCR
    im = picture()
    r = RapidOCR(params={"Global.log_level": "error"})(im)
    t = [dict(x0=b[:, 0].min(), x1=b[:, 0].max(), y=b[:, 1].mean(), text=s, p=float(p)) for b, s, p in zip(r.boxes, r.txts, r.scores)]
    head = {k: next(q for q in t if q["text"] == k) for k in ("Authors", "Journal", "Year", "Time bin")}
    top = head["Authors"]["y"] + 30

    def column(k):
        a, b = head[k]["x0"], head[k]["x1"]
        return sorted((q for q in t if q["y"] > top and a <= (q["x0"] + q["x1"]) / 2 <= b), key=lambda q: q["y"])

    authors = sorted((q for q in t if q["y"] > top and q["x0"] < head["Authors"]["x1"]), key=lambda q: q["y"])
    # The lines between studies, in the empty strip left of the Journal column: some studies span several rows.
    x = int(head["Journal"]["x0"])
    strip = im[:, x - 18:x - 12].astype(float).mean((1, 2))
    around = np.array([np.median(strip[max(0, i - 15):i + 16]) for i in range(len(strip))])
    dark = np.nonzero(strip < around - 6)[0]
    lines = np.array([g.mean() for g in np.split(dark, np.nonzero(np.diff(dark) > 5)[0] + 1)])
    band = lambda y: int(np.searchsorted(lines, y))
    rows = []
    for q in column("Time bin"):
        a, y = ([z for z in c if band(z["y"]) == band(q["y"])] for c in (authors, column("Year")))
        if len(a) != 1 or len(y) != 1:
            raise ValueError(f"row at {q['y']:.0f}: {len(a)} authors and {len(y)} years")
        rgb = np.median(im[int(q["y"]) - 15:int(q["y"]) + 15, x - 18:x - 12].reshape(-1, 3), axis=0).astype(int)[::-1]
        v = [float(z) for z in re.findall(r"\d+\.?\d*", q["text"])]
        rows.append(dict(authors=a[0]["text"], year=int(y[0]["text"]), bin=q["text"], smallest=min(v) if v else np.nan,
                         colour="/".join(map(str, rgb)), shaded=bool(rgb.max() - rgb.min() > 10), confidence=min(q["p"], a[0]["p"], y[0]["p"])))
    return rows


def references(first, last):
    """(number, first author's surname, year) of the article's references first..last."""
    root = ET.fromstring(fetch("PMC11051676.1.xml"))
    out = []
    for ref in root.iter("ref"):
        n = re.sub(r"\D", "", ref.findtext("label") or "")
        if n and first <= int(n) <= last:
            out.append((int(n), ref.findtext(".//surname"), int(re.search(r"\d{4}", ref.findtext(".//year")).group())))
    return out


def same_study(row, ref):
    """The same year and the same first author, allowing the table's misspelling Ribiero for Ribeiro."""
    name = re.split(r" et al| & ", row["authors"])[0]
    return row["year"] == ref[2] and difflib.SequenceMatcher(None, name.lower(), ref[1].lower()).ratio() > 0.8
