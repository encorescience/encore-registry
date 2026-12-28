"""Load the MiCAM01 `.dml` recordings of EBRAINS 4B2J-MWG and make the maps of Soda et al. (2019).

The `.dml` layout is documented neither in the dataset nor in the paper. It was read off the bytes:
682 blocks of 64 x 96 little-endian 16-bit integers. Block 0 is a background image, stored with an
offset of -8188; blocks 1 to 681 are difference images. Words 0 to 65 of row 0 repeat the header in every
block; words 66 to 95 hold numbers in the range of the image. The first columns are not image: column 0
holds a trace with one brief excursion; columns 1 to 3 hold constants and counters, and in block 0 one
undocumented number per recording (column 2). The scale between the difference images and the background is not known.

Where each parameter comes from:
- FRAME_MS: Methods, voltage-sensitive dye imaging, "Full-frame image acquisition was performed at 0.5 kHz".
- PIXEL_UM: same section, "The final pixel size was 4.5 x 4.5 um with a 20x objective".
- F0_MS: same section, background fluorescence "sampled for 50 ms before triggering electrical stimulation". The files do not give the stimulus time, so the 50 ms before the detected
  response are used in its place, which departs from the Methods.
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
from scipy.ndimage import gaussian_filter, map_coordinates, uniform_filter, uniform_filter1d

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


def printable(raw):
    """Text anywhere in the bytes of a file, image included: runs of 4 or more printable characters, and runs of 8 or
    more stored as 16-bit characters (shorter ones turn up by chance in the noise of the images)."""
    runs = re.findall(rb"[ -~]{4,}", raw) + re.findall(rb"(?:[ -~]\x00){8,}|(?:\x00[ -~]){8,}", raw)
    return sorted({t.replace(b"\0", b"").decode() for t in runs})


def decode(path, raw):
    v = np.frombuffer(raw, "<i2").reshape(SHAPE)
    side = v[1:, 1:63, 0].astype(int)
    frames, _ = np.nonzero(np.abs(side) > 1000)
    label = re.search(r"Subject(\d+[ab]?)_(\d{6})(\d{3})", path.split("/")[-1])
    clock = re.search(rb"\d\d:\d\d:\d\d", raw[:192]).group().decode()
    h, m, s = map(int, clock.split(":"))
    return {"path": path, "name": f"S{label[1]}-{label[3]}", "slice": f"S{label[1]}", "date": label[2],
            "clock": clock, "minute": h * 60 + m + s / 60, "header": v[0, 0].copy(),
            "side": {"block 0, columns 0 to 3": v[0, 1:, :4].copy(), "blocks 1 to 681, columns 1 to 3": v[1:, 1:, 1:4].copy(),
                     "blocks 1 to 681, row 0, words 1 to 65": v[1:, 0, 1:66].copy()},
            "background": v[0][IMAGE].astype(float) + OFFSET, "diff": v[1:][(slice(None), *IMAGE)].astype(np.float32),
            "marker_frames": sorted(set((frames + 1).tolist())), "text": printable(raw)}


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


def window_map(rec, onset, frames=20):
    """Mean depolarization per pixel over `frames` frames from `onset` (40 ms by default, a choice made here for the
    exploration). Averaging over time leaves far less noise than the largest single frame."""
    return depolarization(rec, onset)[onset - 1:onset - 1 + frames].mean(0)


def synthetic_truth(shape, centre, surround=True):
    """Noise-free response maps of an invented slice, before and after gabazine, as shares of the peak response.
    Control: a core (Gaussian, SD 6 um) on a uniform 0.3. The drug adds a response that is zero at the center and grows
    to 1 around it (one minus a Gaussian of SD 9 um), so the balance is positive in the core and negative around it.
    With `surround=False` the drug changes nothing. All shapes and sizes are choices made here."""
    y, x = np.indices(shape)
    r = np.hypot(y - centre[0], x - centre[1]) * PIXEL_UM
    control = 0.3 + 0.7 * np.exp(-r ** 2 / (2 * 6.0 ** 2))
    return control, control + (1 - np.exp(-r ** 2 / (2 * 9.0 ** 2)) if surround else 0)


def synthetic_recording(like, truth, amplitude, onset, rng, noise_sd=500.0):
    """An invented recording: `truth` times `amplitude` (share of the background) from `onset` to the end of the sweep,
    plus Gaussian noise with the SD of the stored values and their 3-pixel correlation across columns."""
    background = np.full(truth.shape, np.median(like["background"]))
    diff = uniform_filter1d(rng.standard_normal((SHAPE[0] - 1, *truth.shape), dtype=np.float32), 3, axis=2)
    diff *= noise_sd / diff.std()
    diff[onset - 1:] -= (amplitude * truth * background).astype(np.float32)
    return {"diff": diff, "background": background}


def balance(control, drug, ok, scale="cut"):
    """(E - I)/E, cut at -1 and 1 (reading a), or with scale="divide" over its largest absolute value (reading b). E is the control peak map, I the drug map minus the control map, each
    over its maximum (I over its largest absolute value where the drug raised no pixel, so that its sign is kept); where E is not positive the sign of E - I (criterion of fig3ab-wt-center-surround)."""
    e = control / control[ok].max()
    i = drug - control
    top = i[ok].max()
    i = i / (top if top > 0 else max(np.abs(i[ok]).max(), 1e-12))
    b = np.where(e > 0, (e - i) / np.where(e > 0, e, 1), np.sign(e - i))
    b = np.clip(b, -1, 1) if scale == "cut" else b / np.abs(b[ok]).max()
    return np.where(ok, b, np.nan)


def centre(m, ok):
    return np.unravel_index(np.argmax(np.where(ok, m, -np.inf)), m.shape)


def radial(m, c, edges):
    """Mean of a map in rings around `c`; `edges` in um."""
    y, x = np.indices(m.shape)
    r = np.hypot(y - c[0], x - c[1]) * PIXEL_UM
    return np.array([np.nanmean(m[(r >= a) & (r < b)]) if np.isfinite(m[(r >= a) & (r < b)]).any() else np.nan
                     for a, b in zip(edges[:-1], edges[1:])])


def hat_directions(m, c, angles=np.arange(0, 180, 15), reach=30.0):
    """The directions (degrees) in which the profile through `c` is positive at the center and falls below zero on
    both sides within `reach` um: readings c and d of fig3ab-wt-center-surround, for a bundle in any direction."""
    r = np.arange(PIXEL_UM, reach + 0.1, PIXEL_UM) / PIXEL_UM
    found = []
    for a in angles:
        u = np.array([np.sin(np.radians(a)), np.cos(np.radians(a))])
        sides = [map_coordinates(m, (c[0] + s * r * u[0], c[1] + s * r * u[1]), order=1, cval=np.nan) for s in (1, -1)]
        if m[c] > 0 and all(np.isfinite(s).any() and np.nanmin(s) < 0 for s in sides):
            found.append(int(a))
    return found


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
