"""Loading and measures for the calcium imaging workbook of EBRAINS 9V51-TJT.

Riefolo et al. (2019), J. Am. Chem. Soc., doi:10.1021/jacs.9b03505. The dataset (DOI
10.25493/9V51-TJT) is one Excel workbook with the source data of Fig. 3a to 3d. EBRAINS gives the
version no name; it is the only one, and is called v1 here (ebrains:9V51-TJT/v1). The workbook is
streamed into memory from the EBRAINS data proxy and nothing is written to disk.

Where the parameters come from:

- FRAME_S, one image every 4 s: SI 4.1 ("an imaging interval of 4 seconds"), and the interval cell
  of each sheet.
- PERIODS, in minutes: the claims file's header, which reads them from the axes and bars of Fig. 3a
  and 3b, as the paper prints no times. Fig. 3c has a 2 min scale bar in place of an axis. Measured
  on it, the drug bar starts 3.0 min, the 365 nm bar 10.0 min and the 460 nm bar 15.0 min after the
  start of the traces, and the traces last 25 min, so the same periods are used for it.
- IPX_1_PERIODS, for the first IPX recording only: no cell of the workbook gives a time, but a chart on
  the Fig. 3A sheet, drawn over cell70 of that recording, has an orange bar, a purple block and a blue
  block (`chart_marks`). The claims file's header says that times marked in the dataset are used. The
  blocks have no label. They are read by the colours of the paper's Fig. 3 legend ("Purple bars indicate
  illumination at 365 nm, blue bars indicate illumination at 460 nm"), and each is taken as the 5 min of
  SI 4.1 ("Light intervals lasted a total of 5 minutes"). This reading is an assumption.
- F0 (open in the paper; the claims file's two readings): `f_over_f0` uses the mean of the cell over
  the 3 min before the drug, and `Recording.supplied` holds F/F0 as the workbook supplies it, where
  F0 is the mean of the first 31 frames.
- Response sizes P, M and T, and the rule for a response on an average trace: the claims file's
  header. The paper gives neither.
- `classify`: an assumption, described there.
"""

from __future__ import annotations

import hashlib
import io
import xml.etree.ElementTree as ET
import zipfile
from dataclasses import dataclass
from functools import lru_cache

import fsspec
import numpy as np
import openpyxl
from openpyxl.utils import column_index_from_string
from pypdf import PdfReader
from scipy.signal import find_peaks

DATASET = "ebrains:9V51-TJT/v1"
KG_ID = "d1a381b3-fa2f-4801-89ca-7cacf61ec2b3"
URL = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}/"
WORKBOOK = "Characterization-of-PAI.xlsx"

FRAME_S = 4.0
PERIODS = {"baseline": (0, 3), "drug": (3, 10), "365 nm": (10, 15), "460 nm": (15, 20), "after": (20, 25)}
IPX_1_PERIODS = {"365 nm": (5, 10), "460 nm": (10, 15)}
DESCRIPTOR = "DataDescriptor.pdf"


@lru_cache(maxsize=None)
def workbook_bytes() -> bytes:
    with fsspec.open(URL + WORKBOOK) as f:
        return f.read()


def workbook_md5() -> str:
    return hashlib.md5(workbook_bytes()).hexdigest()


@lru_cache(maxsize=None)
def workbook(formulas: bool = False):
    """The workbook with its stored values, or with its formulas."""
    return openpyxl.load_workbook(io.BytesIO(workbook_bytes()), data_only=not formulas)


def block(sheet: str, first: str, last: str, row0: int, row1: int) -> np.ndarray:
    """A rectangle of numbers, rows by columns; anything that is not a number is NaN."""
    rows = workbook()[sheet].iter_rows(min_row=row0, max_row=row1, min_col=column_index_from_string(first),
                                       max_col=column_index_from_string(last), values_only=True)
    return np.array([[v if isinstance(v, (int, float)) else np.nan for v in r] for r in rows], float)


def descriptor_text() -> str:
    """The text of the data descriptor deposited beside the workbook."""
    with fsspec.open(URL + DESCRIPTOR) as f:
        return "\n".join(p.extract_text() for p in PdfReader(io.BytesIO(f.read())).pages)


def chart_marks() -> list:
    """Shapes drawn on the charts of the workbook, which openpyxl does not read: the chart, the ranges it
    plots, and each shape's text, colour, and left and right edge as fractions of the chart's width. A colour
    of the workbook's theme is given with its RGB value."""
    z = zipfile.ZipFile(io.BytesIO(workbook_bytes()))
    local = lambda e: e.tag.split("}")[1]
    theme = {local(e): e[0].get("val") for p in ET.fromstring(z.read("xl/theme/theme1.xml")).iter() if local(p) == "clrScheme" for e in p}
    out = []
    for name in sorted(n for n in z.namelist() if n.startswith("xl/charts/chart")):
        rels = f"xl/charts/_rels/{name.split('/')[-1]}.rels"
        ranges = sorted({e.text for e in ET.fromstring(z.read(name)).iter() if local(e) == "f"})
        for rel in ET.fromstring(z.read(rels)):
            if "drawings" not in rel.get("Target"):
                continue
            for anchor in ET.fromstring(z.read("xl/drawings/" + rel.get("Target").split("/")[-1])):
                edges = [float(e.text) for e in anchor.iter() if local(e) == "x"]
                colour = [e.get("val") for p in anchor.iter() if local(p) == "spPr" for e in p.iter() if local(e) in ("srgbClr", "schemeClr")]
                colour = [f"{c} ({theme[c]})" if c in theme else c for c in colour]
                out.append({"chart": name.split("/")[-1], "plots": ranges, "text": "".join(e.text or "" for e in anchor.iter() if local(e) == "t"),
                            "colour": colour[0] if colour else None, "left": edges[0], "right": edges[1]})
    return out


@dataclass
class Recording:
    name: str
    raw: np.ndarray       # fluorescence, frames by cells
    supplied: np.ndarray  # F/F0 as the workbook gives it
    cells: list

    @property
    def minutes(self):
        return np.arange(len(self.raw)) * FRAME_S / 60


def load() -> dict:
    """The recordings, each with the frames and cells of one block of the workbook."""
    names3c = [c.value for c in workbook()["Fig. 3C"][3][1:8]]
    names3b = [f"{e} {c.value}" for e, c in zip(["exp_2"] * 3 + ["exp_5"] * 5, workbook()["Fig. 3B"][4][1:9])]
    n1 = [f"cell{i}" for i in range(1, 71)]
    n2 = [f"cell{i}" for i in range(1, 61)]
    pai10 = block("Fig. 3C", "B", "H", 4, 699), block("Fig. 3C", "Q", "W", 4, 699)
    return {
        "ipx_1": Recording("30 pM IPX, first recording", block("Fig. 3A", "B", "BS", 5, 304),
                           block("Fig. 3A", "BT", "EK", 5, 304), n1),
        "ipx_2": Recording("30 pM IPX, second recording", block("Fig. 3A", "EQ", "GX", 5, 154),
                           block("Fig. 3A", "GY", "JF", 5, 154), n2),
        "pai_30": Recording("30 pM trans-PAI", block("Fig. 3B", "B", "I", 5, 379),
                            block("Fig. 3B", "K", "R", 5, 379), names3b),
        # The published panel shows the first 25 min (375 frames). The rest of the sheet is the
        # recording of the Fig. 3A sheet (see the notebook), so it is kept apart.
        "pai_10": Recording("10 pM trans-PAI", pai10[0][:375], pai10[1][:375], names3c),
        "pai_10_tail": Recording("rest of the Fig. 3C sheet", pai10[0][375:], pai10[1][375:], names3c),
    }


def frames(period, n: int) -> slice:
    """Frames of a period, given by name or as (start, end) in minutes, end excluded."""
    a, b = PERIODS[period] if isinstance(period, str) else period
    return slice(int(round(a * 60 / FRAME_S)), min(int(round(b * 60 / FRAME_S)), n))


def f_over_f0(rec: Recording, reading: str = "a") -> np.ndarray:
    """F/F0 per cell. Reading a: F0 is the mean over the 3 min before the drug. Reading b: as supplied."""
    if reading == "b":
        return rec.supplied
    return rec.raw / rec.raw[frames("baseline", len(rec.raw))].mean(axis=0)


def mean_sem(f: np.ndarray):
    return f.mean(axis=1), f.std(axis=1, ddof=1) / np.sqrt(f.shape[1])


def sizes(f: np.ndarray, period) -> dict:
    """Response size of a period under the claims file's readings P, M and T."""
    part = f[frames(period, len(f))]
    return {"P": float((part.max(axis=0) - 1).mean()), "M": float(part.mean() - 1),
            "T": float(part.mean(axis=1).max() - 1)}


def response(f: np.ndarray, period) -> dict:
    """The claims file's rule: the peak of the average trace minus its SEM is above the highest value of
    average plus SEM in the baseline."""
    mean, sem = mean_sem(f)
    s, base = frames(period, len(f)), frames("baseline", len(f))
    k = s.start + int(np.argmax(mean[s]))
    bound = float((mean[base] + sem[base]).max())
    return {"cells": f.shape[1], "peak": float(mean[k]), "peak_sem": float(sem[k]), "peak_min": k * FRAME_S / 60,
            "peak_minus_sem": float(mean[k] - sem[k]), "baseline_bound": bound,
            "holds": bool(mean[k] - sem[k] > bound)}


def classify(trace: np.ndarray, period, reference="baseline", k_sd: float = 3.0, prominence: float = 0.08,
             sharp: float = 0.5) -> dict:
    """The time course of one cell in a period, after the three types of the claim's criterion.

    The paper defines no type and gives no threshold, so everything here is an assumption. The trace is
    smoothed over 3 frames. The level to compare with is the mean of the reference window, by default the 3
    min before the drug as the criterion compares with baseline, plus `k_sd` of its standard deviations (3, a
    common choice). A peak has a prominence of at least `prominence` in F/F0. Oscillatory: two or more
    peaks. Transient: one peak, with the last minute of the period back below the level. Step: at least 90%
    of the frames from the first crossing of the level to the end of the period above it, no two separate
    peaks, and a sharp rise, at least `sharp` of the height above the reference gained within one minute, so
    that a slow drift is not a step. Anything else is given as none.
    """
    smooth = np.convolve(np.pad(trace, 1, mode="edge"), np.ones(3) / 3, mode="valid")
    ref, s = frames(reference, len(trace)), frames(period, len(trace))
    level = smooth[ref].mean() + k_sd * smooth[ref].std(ddof=1)
    part = smooth[s]
    # The minute before the period is included, so that a rise at its start counts.
    pad = 15
    extended = smooth[s.start - pad:s.stop]
    peaks, _ = find_peaks(extended, prominence=prominence)
    n_peaks = int((peaks >= pad).sum())
    above = part > level
    first = int(np.argmax(above)) if above.any() else None
    stays = float(above[first:].mean()) if first is not None else 0.0
    end_above = bool(part[-15:].mean() > level)
    rise = float((extended[pad:] - extended[:-pad]).max() / (part.max() - smooth[ref].mean()))
    if n_peaks >= 2:
        kind = "oscillatory"
    elif n_peaks == 1 and not end_above:
        kind = "transient"
    elif first is not None and stays >= 0.9 and end_above and rise >= sharp:
        kind = "step"
    else:
        kind = "none"
    return {"type": kind, "peaks": n_peaks, "fraction_above": round(stays, 2), "end_above": end_above, "rise_in_1_min": round(rise, 2)}
