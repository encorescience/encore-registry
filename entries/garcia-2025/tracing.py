"""Loading and cell detection for the tracing dandisets of Garcia et al. (2025).

Garcia, Kline, Onodera, Tsukano, Dandu, Acosta, Kasten, Manis & Kato (2025), "Noncanonical
short-latency auditory pathway directly activates deep cortical layers", Nature Communications,
doi:10.1038/s41467-025-61020-9.

The four tracing dandisets (001344, 001345, 001346, 001353) are BIDS microscopy folders: one
ImageJ TIFF per section and magnification, with a JSON sidecar, `participants.tsv`,
`samples.tsv` and a README that lists the injection groups. Files are streamed from the S3 blob
of each asset at the pinned version, and only the channel needed is read; nothing is written to
disk. The electrophysiology dandisets the paper also lists (001419, 001420, 001421) are read only
for their electrode tables (`electrode_locations`).

Where the parameters come from:

- Versions. The paper's Data availability cites 0.250521.2349 for 001344 and 0.250521.2344 for
  001345, 001346 and 001353 (0.250521.2343 for 001419 to 001421). These are also the only
  published versions.
- Channels. The channel holding each dye is read from the Zeiss metadata each file carries
  (`Information|Image|Channel|Fluor`), not from the order of the dyes in the file name.
- Input neurons of the TRIO experiment are EGFP+ (Methods, Anatomical tracing: "Starter cells
  (EGFP + /mKate + ) and input neurons (EGFP + ) were counted"), imaged through the Alexa Fluor
  488 channel. One mouse received the Salk viruses with rabies-mCherry (Methods, same paragraph);
  its inputs are read in the Alexa Fluor 594 channel (`input_channel`), as the claims file says.
  That this mouse is HK210102 is read from the data: its IC images hold only the 594 channel.
- The detector is not the paper's. The paper counted cells semi-automatically in QuPath
  (Methods) and gives no parameters. The detector here is a standard choice for nuclear
  (H2B-EGFP) labels at 5x: a difference of Gaussians (1.5 and 8 um, about the radius of a
  nucleus and of its surround), local maxima at least 5 um apart, a peak above `K_SNR` times the
  robust noise (MAD) of the filtered image within the tissue, a blob shape (ratio of the two
  Hessian eigenvalues at 3 um above `MIN_ROUND`, which rejects vessel walls and section edges),
  and a peak at least `MIN_CONTRAST` times the local background (10 um Gaussian). These are
  assumptions; the notebook shows the counts over a grid of them (`GRID`).
- Tissue is where the image smoothed at 20 um is above 30% of the way from the 1st percentile
  (the camera offset) to the 90th percentile: a standard choice that only removes empty slide.
"""

from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import remfile
import tifffile
from scipy import ndimage as ndi
from skimage.feature import peak_local_max

API = "https://api.dandiarchive.org/api"
VERSIONS = {
    "001344": "0.250521.2349",
    "001345": "0.250521.2344",
    "001346": "0.250521.2344",
    "001353": "0.250521.2344",
}
EPHYS_VERSIONS = {"001419": "0.250521.2343", "001420": "0.250521.2343", "001421": "0.250521.2343"}

# Detector (see the module docstring: standard choices, not the paper's).
DOG_SMALL_UM, DOG_LARGE_UM = 1.5, 8.0
MIN_DISTANCE_UM = 5.0
HESSIAN_UM = 3.0
BACKGROUND_UM = 10.0
TISSUE_UM = 20.0
K_SNR = 20.0
MIN_ROUND = 0.5
MIN_CONTRAST = 3.0
GRID = {"k_snr": [10.0, 20.0, 40.0], "min_round": [0.3, 0.5], "min_contrast": [2.0, 3.0, 5.0]}
PATCH_UM = 12.0

# Groups as each dandiset's README.txt gives them (checked against the README in the notebook).
TRIO_GROUPS = {
    "MG240607": "A1 L6", "MG240609": "A1 L6", "MG240903": "A1 L6",
    "HK210102": "A2 L6", "MG240214": "A2 L6", "MG240920": "A2 L6",
    "MG240910": "no-Cre control", "MG240913": "no-Cre control",
}


def _get_json(url):
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.load(r)


def list_assets(dandiset, version=None):
    """All assets of a dandiset version: path, size, asset id and blob id."""
    version = version or VERSIONS.get(dandiset) or EPHYS_VERSIONS[dandiset]
    url = f"{API}/dandisets/{dandiset}/versions/{version}/assets/?page_size=1000"
    out = []
    while url:
        page = _get_json(url)
        out += page["results"]
        url = page["next"]
    return out


def blob_url(asset):
    b = asset["blob"]
    return f"https://dandiarchive.s3.amazonaws.com/blobs/{b[:3]}/{b[3:6]}/{b}"


def read_text(asset, tries=5):
    """A small asset (README, TSV, JSON sidecar) as text, from its S3 blob."""
    for i in range(tries):
        try:
            with urllib.request.urlopen(blob_url(asset), timeout=120) as r:
                return r.read().decode()
        except OSError:
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))


def parse_name(path):
    """Fields of a BIDS microscopy file name: subject, slide, section, region, side, acq, stain."""
    name = path.split("/")[-1]
    m = re.match(r"sub-(?P<subject>[^_]+)_sample-(?P<sample>[^_]+)(?:_acq-(?P<acq>[^_]+))?"
                 r"(?:_stain-(?P<stain>[^_]+))?_(?P<mod>[A-Z]+)\.(?P<ext>\w+)$", name)
    d = m.groupdict()
    s = re.match(r"(?:slide(?P<slide>\d+))?(?:section(?P<section>\d+))?(?P<side>ipsi|contra)?(?P<region>.*)$",
                 d["sample"])
    d.update(s.groupdict())
    d["path"] = path
    return d


def inventory(dandiset):
    """One row per TIFF, with the fields of its name and its size."""
    rows = []
    for a in list_assets(dandiset):
        if a["path"].endswith(".tif"):
            d = parse_name(a["path"])
            d.update(size_mb=a["size"] / 1e6, blob=a["blob"], asset_id=a["asset_id"])
            rows.append(d)
    return pd.DataFrame(rows)


def sidecars(dandiset, workers=8):
    """The JSON sidecar of every TIFF, keyed by the TIFF's path."""
    assets = [a for a in list_assets(dandiset) if a["path"].endswith(".json") and "/" in a["path"]]
    with ThreadPoolExecutor(workers) as ex:
        texts = list(ex.map(read_text, assets))
    return {a["path"][:-5] + ".tif": json.loads(t) for a, t in zip(assets, texts)}


def headers(rows, workers=8):
    """`tiff_header` of each row (dicts with a blob id), a table in the same order."""
    with ThreadPoolExecutor(workers) as ex:
        out = list(ex.map(tiff_header, rows))
    return pd.DataFrame(out)


def channel_names(info):
    """Dye of each channel, in channel order, from the Zeiss metadata in the ImageJ Info."""
    ms = list(re.finditer(r"Information\|Image\|Channel\|Fluor(?: #(\d+))? = (.*)", info))
    return [m.group(2).strip() for m in sorted(ms, key=lambda m: int(m.group(1) or 0))]


def tiff_header(row):
    """Shape, pixel size (um, from the TIFF resolution) and channel dyes, without reading pixels."""
    with tifffile.TiffFile(remfile.File(blob_url(row))) as t:
        p = t.pages[0]
        res = p.tags.get("XResolution")
        num, den = res.value if res is not None else (np.nan, 1)
        ij = t.imagej_metadata or {}
        return {"shape": t.series[0].shape, "um_per_px": den / num, "imagej": t.is_imagej,
                "channels": channel_names(ij.get("Info", "")), "unit": ij.get("unit")}


def read_channel(row, dye):
    """One channel of a TIFF as float32, the pixel size in um, and the file's channel dyes."""
    with tifffile.TiffFile(remfile.File(blob_url(row))) as t:
        ch = channel_names((t.imagej_metadata or {}).get("Info", ""))
        num, den = t.pages[0].tags["XResolution"].value
        idx = [i for i, c in enumerate(ch) if dye in c]
        x = t.pages[idx[0]].asarray().astype(np.float32) if idx else None
    return x, den / num, ch


def input_channel(subject):
    """The channel of the input neurons: mCherry (594) for the Salk-virus mouse, EGFP (488) otherwise."""
    return "Alexa Fluor 594" if subject == "HK210102" else "Alexa Fluor 488"


def tissue_mask(x, px):
    sm = ndi.gaussian_filter(x[::4, ::4], TISSUE_UM / px / 4)
    off = np.percentile(x[::4, ::4], 1)
    small = sm > off + 0.3 * (np.percentile(sm, 90) - off)
    full = np.repeat(np.repeat(small, 4, axis=0), 4, axis=1)[: x.shape[0], : x.shape[1]]
    return full


def detect(x, px, other=None):
    """Candidate nuclei in one image, with the features the thresholds act on.

    Returns a table with position (pixels), `snr` (DoG peak over the MAD of the DoG in tissue),
    `round` (Hessian eigenvalue ratio, 1 for an isotropic blob, 0 for a line), `contrast` (peak
    over local background) and, when `other` (another channel of the same image) is given,
    `other_contrast`, the same contrast in that channel, to show broad-spectrum autofluorescence;
    and a dict with the noise (MAD), the tissue area (mm2) and the tissue's mean column (`mid_x`,
    used to split a whole coronal section into its two sides). Candidates are kept from SNR 10 up,
    the lowest value of the grid.
    """
    d = ndi.gaussian_filter(x, DOG_SMALL_UM / px) - ndi.gaussian_filter(x, DOG_LARGE_UM / px)
    tissue = tissue_mask(x, px)
    v = d[tissue]
    cols = np.nonzero(tissue.any(axis=0))[0]
    stats = {"tissue_mm2": float(tissue.sum() * px * px / 1e6),
             "mid_x": float(np.average(np.arange(x.shape[1]), weights=tissue.sum(axis=0))) if tissue.any() else np.nan,
             "tissue_x0": int(cols.min()) if cols.size else 0, "tissue_x1": int(cols.max()) if cols.size else 0}
    empty = pd.DataFrame(columns=["y", "x", "snr", "round", "contrast"])
    if v.size == 0:
        stats["mad"] = np.nan
        return empty, stats
    mad = float(np.median(np.abs(v - np.median(v))) * 1.4826)
    stats["mad"] = mad
    pk = peak_local_max(d, min_distance=max(1, int(round(MIN_DISTANCE_UM / px))),
                        threshold_abs=min(GRID["k_snr"]) * mad, exclude_border=False)
    pk = pk[tissue[pk[:, 0], pk[:, 1]]]
    if len(pk) == 0:
        return empty, stats
    r = int(round(PATCH_UM / px))
    s = HESSIAN_UM / px
    feats = []
    for y0, x0 in pk:
        ya, yb, xa, xb = max(0, y0 - r), min(x.shape[0], y0 + r + 1), max(0, x0 - r), min(x.shape[1], x0 + r + 1)
        patch = x[ya:yb, xa:xb]
        cy, cx = y0 - ya, x0 - xa
        hxx = ndi.gaussian_filter(patch, s, order=(0, 2))[cy, cx]
        hyy = ndi.gaussian_filter(patch, s, order=(2, 0))[cy, cx]
        hxy = ndi.gaussian_filter(patch, s, order=(1, 1))[cy, cx]
        tr, dd = hxx + hyy, np.sqrt(((hxx - hyy) / 2) ** 2 + hxy ** 2)
        l1, l2 = tr / 2 - dd, tr / 2 + dd
        rnd = float(-l2 / -l1) if l1 < 0 else -1.0
        bg = ndi.gaussian_filter(patch, BACKGROUND_UM / px)[cy, cx]
        row = {"y": int(y0), "x": int(x0), "snr": float(d[y0, x0] / mad), "round": rnd,
               "contrast": float(x[y0, x0] / max(bg, 1.0))}
        if other is not None:
            op = other[ya:yb, xa:xb]
            row["other_contrast"] = float(ndi.gaussian_filter(op, DOG_SMALL_UM / px)[cy, cx]
                                          / max(ndi.gaussian_filter(op, BACKGROUND_UM / px)[cy, cx], 1.0))
        feats.append(row)
    return pd.DataFrame(feats), stats


def passes(df, k_snr=K_SNR, min_round=MIN_ROUND, min_contrast=MIN_CONTRAST):
    if len(df) == 0:
        return np.zeros(0, bool)
    return ((df["snr"] > k_snr) & (df["round"] > min_round) & (df["contrast"] > min_contrast)).to_numpy()


def detect_file(row, with_other=None):
    """Detect candidates in the input channel of one file; returns (file info, candidates)."""
    dye = input_channel(row["subject"])
    x, px, ch = read_channel(row, dye)
    if x is None:
        return {"path": row["path"], "channels": ch, "missing_channel": dye}, pd.DataFrame()
    other = None
    if with_other and any(with_other in c for c in ch):
        other, _, _ = read_channel(row, with_other)
    df, stats = detect(x, px, other)
    info = {"path": row["path"], "channels": ch, "dye": dye, "um_per_px": px, "height": x.shape[0],
            "width": x.shape[1], "max": float(x.max()), **stats}
    if len(df):
        df["path"] = row["path"]
    return info, df


def detect_many(rows, workers=3, with_other=None):
    """Run `detect_file` over rows (dicts), a few at a time; returns (file table, candidate table)."""
    with ThreadPoolExecutor(workers) as ex:
        res = list(ex.map(lambda r: detect_file(r, with_other), rows))
    files = pd.DataFrame([r[0] for r in res])
    cands = pd.concat([r[1] for r in res if len(r[1])], ignore_index=True) if any(len(r[1]) for r in res) else pd.DataFrame()
    return files, cands


def electrode_locations(dandiset, path):
    """Distinct values of the electrodes table's `location` column of one NWB file (streamed)."""
    import h5py
    a = [a for a in list_assets(dandiset) if a["path"] == path][0]
    with h5py.File(remfile.File(blob_url(a)), "r") as f:
        loc = f["general/extracellular_ephys/electrodes/location"][:]
        groups = [f[f"general/extracellular_ephys/{g}"].attrs.get("location", "")
                  for g in f["general/extracellular_ephys"] if g != "electrodes"]
        subj = f["general/subject/description"][()] if "general/subject/description" in f else b""
    vals = sorted({v.decode() if isinstance(v, bytes) else str(v) for v in loc})
    gl = [g.decode() if isinstance(g, bytes) else str(g) for g in groups]
    return {"path": path, "n_electrodes": len(loc), "location_values": vals, "group_locations": gl,
            "subject_description": subj.decode() if isinstance(subj, bytes) else str(subj)}
