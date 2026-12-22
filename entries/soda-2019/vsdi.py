"""Load the MiCAM01 `.dml` recordings of EBRAINS 4B2J-MWG and make the maps of Soda et al. (2019).

The `.dml` layout is documented neither in the dataset nor in the paper. It was read off the bytes:
682 blocks of 64 x 96 little-endian 16-bit integers. Block 0 is a background image, stored with an
offset of -8188; blocks 1 to 681 are difference images. Row 0 of a block repeats the header, and the
first columns are not image: column 0 holds a trace with one brief excursion, column 2 the
block number. The scale between the difference images and the background is not known.

Where each parameter comes from:
- FRAME_MS: Methods, voltage-sensitive dye imaging, "Full-frame image acquisition was performed at 0.5 kHz".
- PIXEL_UM: same section, "The final pixel size was 4.5 x 4.5 um with a 20x objective".
- F0_MS: same section, background fluorescence "sampled for 50 ms before triggering electrical stimulation".
- 3 x 3 filters: Methods, VSDi data analysis, "a cubic filter (3 x 3) and a spatial filter (3 x 3)".
  Their kernels are not given; a 3 x 3 spatial mean and a 3-frame mean are assumed here.
- Depolarization is taken as a fall of fluorescence, as is usual for Di-4-ANEPPS above 580 nm.
- IMAGE rows and columns, and the limit on background brightness: choices made here, to leave out the
  header, the side columns and the shadow of the electrode. They decide no outcome.
"""
import io
import json
import re
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
from scipy.ndimage import gaussian_filter, uniform_filter

DATASET, VERSION, DOI = "4b2j-mwg", "v1", "10.25493/4B2J-MWG"
KG_ID = "071117f4-3d05-400b-8e2a-696adb93346f"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
SHAPE = (682, 64, 96)
IMAGE = (slice(5, 57), slice(14, 90))
OFFSET = 8188
FRAME_MS, PIXEL_UM, F0_MS = 2.0, 4.5, 50.0


def list_files():
    with urllib.request.urlopen(f"{BASE}?limit=500", timeout=60) as r:
        return json.load(r)["objects"]


def read(name):
    with fsspec.open(f"{BASE}/{urllib.parse.quote(name)}", "rb") as f:
        return f.read()


def descriptor_text():
    """Text of the dataset's data descriptor."""
    import pypdf
    return "\n".join(p.extract_text() for p in pypdf.PdfReader(io.BytesIO(read("HBP_DataDescriptor_VSD.pdf"))).pages)


def decode(path, raw):
    v = np.frombuffer(raw, "<i2").reshape(SHAPE)
    side = v[1:, 1:63, 0].astype(int)
    frames, _ = np.nonzero(np.abs(side) > 1000)
    label = re.search(r"Subject(\d+[ab]?)_(\d{6})(\d{3})", path.split("/")[-1])
    clock = re.search(rb"\d\d:\d\d:\d\d", raw[:192]).group().decode()
    h, m, s = map(int, clock.split(":"))
    return {"path": path, "name": f"S{label[1]}-{label[3]}", "slice": f"S{label[1]}", "date": label[2],
            "clock": clock, "minute": h * 60 + m + s / 60, "header": v[0, 0, :66].copy(),
            "background": v[0][IMAGE].astype(float) + OFFSET, "diff": v[1:][(slice(None), *IMAGE)].astype(np.float32),
            "marker_frames": sorted(set((frames + 1).tolist()))}


def load_all():
    """Every recording, in path order, streamed into memory (about 8 MB each)."""
    paths = sorted(o["name"] for o in list_files() if o["name"].endswith(".dml"))
    with ThreadPoolExecutor(4) as pool:
        return [decode(p, raw) for p, raw in zip(paths, pool.map(read, paths))]


def depolarization(rec, onset):
    """Fall of fluorescence over the background image, filtered, minus the 50 ms before `onset` (a frame)."""
    x = -rec["diff"] / rec["background"]
    n0 = int(F0_MS / FRAME_MS)
    x = x - x[onset - 1 - n0:onset - 1].mean(0)
    return uniform_filter(x, 3)


def mask(rec):
    return rec["background"] > 0.4 * np.percentile(rec["background"], 99)


def peak_map(rec, onset, last=None):
    """Largest depolarization per pixel from `onset` to `last` (default: the end of the sweep, the claims
    file's PEAK assumption)."""
    return depolarization(rec, onset)[onset - 1:last].max(0)


def balance(control, drug, ok):
    """(E - I)/E, cut at -1 and 1. E is the control peak map, I the drug map minus the control map, each
    over its maximum; where E is not positive the sign of E - I (criterion of fig3ab-wt-center-surround)."""
    e = control / control[ok].max()
    i = drug - control
    i = i / i[ok].max()
    b = np.where(e > 0, (e - i) / np.where(e > 0, e, 1), np.sign(e - i))
    return np.where(ok, np.clip(b, -1, 1), np.nan)


def centre(m, ok):
    return np.unravel_index(np.argmax(np.where(ok, m, -np.inf)), m.shape)


def radial(m, c, edges):
    """Mean of a map in rings around `c`; `edges` in um."""
    y, x = np.indices(m.shape)
    r = np.hypot(y - c[0], x - c[1]) * PIXEL_UM
    return np.array([np.nanmean(m[(r >= a) & (r < b)]) if np.isfinite(m[(r >= a) & (r < b)]).any() else np.nan
                     for a, b in zip(edges[:-1], edges[1:])])


def texture(rec, low=1.0, high=5.0):
    """Fine structure of the background image: log brightness, band-passed."""
    b = np.log(rec["background"] + 200)
    return gaussian_filter(b, low) - gaussian_filter(b, high)


def best_match(a, b, m=8):
    """Largest correlation of two images over shifts of up to `m` pixels, with the shift."""
    h, w = a.shape
    best = (-2.0, 0, 0)
    for dy in range(-m, m + 1):
        for dx in range(-m, m + 1):
            p = a[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)]
            q = b[max(0, -dy):h + min(0, -dy), max(0, -dx):w + min(0, -dx)]
            best = max(best, (float(np.corrcoef(p.ravel(), q.ravel())[0, 1]), dy, dx))
    return best
