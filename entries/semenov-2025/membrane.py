"""Loading and measures for Semenov et al. (2025), DANDI:001030 to 001035, 001048 and 001271 to 001274.

Where each parameter comes from. "F1 to F9" and "O1 to O12" are the items of the header of
claims/semenov-2025.yaml, which cite the paper. Anything else is marked in the docstrings as taken
from a passage of the paper, as an assumption, or as a standard choice.

Files are streamed: the small ones (under 4 MB) are fetched whole into memory, the strobe movies
(about 50 to 180 MB) are read by remfile and h5py, one per process, and reduced to a small image
and a few traces before the next is read. Nothing is written to disk.
"""
import datetime
import hashlib
import io
import re
import time
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import remfile
import requests
from scipy import ndimage, optimize, signal, stats

API = "https://api.dandiarchive.org/api"
VERSIONS = {
    "001030": "0.240520.1924", "001031": "0.240520.1924", "001032": "0.240527.1432",
    "001033": "0.240527.1432", "001034": "0.240527.1431", "001035": "0.240527.1432",
    "001048": "0.250701.1624", "001271": "0.250805.1352", "001272": "0.250805.1358",
    "001273": "0.250805.1356", "001274": "0.250805.1401"}
SMALL = ["001030", "001031", "001032", "001033", "001034", "001035", "001271", "001272"]
V_PER_CM = 36.0        # V/cm per V of one polarity (O6; description of 001030)
STIM_MS = 250.0        # F3
PRE_MS = 50.0          # F3


def assets(dandiset):
    """Every asset of the pinned version, with its metadata."""
    out = []
    url = f"{API}/dandisets/{dandiset}/versions/{VERSIONS[dandiset]}/assets/?page_size=1000&metadata=true"
    while url:
        page = requests.get(url, timeout=60).json()
        out += page["results"]
        url = page["next"]
    return [dict(ds=dandiset, path=a["path"], size=a["size"],
                 url=[u for u in a["metadata"]["contentUrl"] if "s3" in u][0]) for a in out]


def _text(f, name):
    return f[name][()].decode() if name in f else ""


def _meta(f, item):
    group = f["acquisition"][list(f["acquisition"])[0]]
    return group, dict(
        ds=item["ds"], path=item["path"], url=item["url"], desc=_text(f, "session_description"),
        method=str(group.attrs.get("description", "")), session=_text(f, "general/session_id"),
        subject=_text(f, "general/subject/subject_id"), species=_text(f, "general/subject/species"),
        strain=_text(f, "general/subject/strain"), about=_text(f, "general/subject/description"),
        start=_text(f, "session_start_time"), shape=group["data"].shape,
        rate=float(group["starting_time"].attrs["rate"]))


def _retry(function, *args, tries=5):
    for k in range(tries):
        try:
            return function(*args)
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(1 + 2 * k)


# ---------------------------------------------------------------- fast imaging, 16 x 16 pixels

def parse(meta):
    """Stimulus of a fast-imaging session, from its description and session id."""
    d, s = meta["desc"], meta["session"]
    out = dict(sham=False, mod=0.0, ttx="in the presence of the sodium channel inhibitor" in d,
               solution="NaGlu" if "NaGluconate" in d else "NaCl",
               dye="Di-8-ANEPPS" if "Di-8-ANEPPS" in d else "FluoVolt")
    if "sham" in d:
        return dict(out, sham=True, carrier=0.0, volts=0.0)
    if meta["ds"] in ("001271", "001272"):
        f, unit = re.search(r"at ([\d.]+) ?(k?Hz)", d).groups()
        v = re.search(r"with ([\d.,]+) ?V amplitude", d).group(1)
    else:
        f, unit = re.match(r"([\d.]+)(k?Hz)", s).groups()
        v = re.search(r"([\d.,]+) ?V$", s).group(1)
        if "spindle" in s:
            out["mod"] = float(re.search(r"modulated at ([\d.]+) ?Hz", d).group(1))
    return dict(out, carrier=float(f) * (1000 if unit == "kHz" else 1), volts=float(v.replace(",", ".")))


def soma_masks(image):
    """O1. (a) Component nearest the image centre of an Otsu threshold, (b) the same eroded by 2 pixels."""
    counts, edges = np.histogram(image, 256)
    mid = (edges[1:] + edges[:-1]) / 2
    w0, w1 = np.cumsum(counts), counts.sum() - np.cumsum(counts)
    s = np.cumsum(counts * mid)
    with np.errstate(all="ignore"):
        between = w0 * w1 * (s / w0 - (s[-1] - s) / w1) ** 2
    level = mid[np.nanargmax(between[:-1])]
    labels, n = ndimage.label(image > level)
    centre = (np.array(image.shape) - 1) / 2
    yy, xx = np.indices(image.shape)
    distance = np.hypot(yy - centre[0], xx - centre[1])
    best = min(range(1, n + 1), key=lambda k: distance[labels == k].min())
    a = labels == best
    return a, ndimage.binary_erosion(a, iterations=2)


def _small(item):
    def get():
        return h5py.File(io.BytesIO(requests.get(item["url"], timeout=90).content), "r")
    with _retry(get) as f:
        group, meta = _meta(f, item)
        x = group["data"][:].astype(np.float32)
    meta.update(parse(meta))
    onset = 0.025 if meta["ds"] in ("001030", "001031") else PRE_MS / 1000
    meta["stim_ms"] = 2000.0 if meta["ds"] in ("001030", "001031") else STIM_MS
    meta["on"] = int(np.ceil(onset * meta["rate"]))
    image = x[:meta["on"]].mean(0)
    a, b = soma_masks(image)
    meta["pixels"] = (int(a.sum()), int(b.sum()))
    meta["emission"] = {"a": x[:, a].mean(1), "b": x[:, b].mean(1) if b.any() else None,
                        "w": x.mean((1, 2))}
    meta["image"] = image
    meta["checksum"] = hashlib.md5(x.tobytes()).hexdigest()
    meta["saturated"] = float((x >= 65535).mean())
    return meta


def load_fast(dandisets=SMALL, workers=12):
    """Every fast-imaging session, reduced to its two soma traces and mean pre-stimulus image."""
    items = [i for d in dandisets for i in assets(d)]
    with ProcessPoolExecutor(workers) as pool:
        out = list(pool.map(_small, items, chunksize=6))
    for s in out:
        s["when"] = datetime.datetime.fromisoformat(s["start"])
        # 001030 gives volts of one polarity; 001032 to 001035 say peak-to-peak; for 001271 and
        # 001272, which do not say, the fields printed in Figures S1 and S2 fit peak-to-peak only.
        peak = s["volts"] if s["ds"] in ("001030", "001031") else s["volts"] / 2
        s["field"] = peak * V_PER_CM
        # 001030 and 001031 name a "subject" per neuron and voltage: the neuron is the part before "_"
        s["neuron"] = s["subject"].split("_")[0] if s["ds"] in ("001030", "001031") else s["subject"]
        s["cell"] = true_cell(s)
        # Light off: F0 near the camera's dark level, or emission lost (over 50% down) before the end.
        frame = s["emission"]["w"]
        s["f0"] = float(frame[1:s["on"]].mean())
        s["dark"] = s["f0"] < 1000
        lost = np.flatnonzero(frame[s["on"]:] < 0.5 * s["f0"])
        s["valid"] = len(frame) if s["dark"] or not len(lost) else int(s["on"] + lost[0])
    return sorted(out, key=lambda s: (s["ds"], s["neuron"], s["when"]))


# Sessions whose image shows another cell than the rest of their subject (shown in the notebook, cell
# finding-neuron-labels): the later sessions of 13_1 and the first of 14_1 are one cell.
def true_cell(session):
    n, t = session["neuron"], session["start"][11:19]
    if session["ds"] in ("001032", "001034"):
        tail = n[-2:]
        if n[:-2] == "13" and t > "23:30" or n[:-2] == "14" and t < "23:40":
            return "13b" + tail
    return n


def dff(session, mask="w", base="a", sign=None):
    """F1, O1, O2. dF in percent. Di-8-ANEPPS traces are inverted unless `sign` is given.

    `mask` "w" is the whole 16 x 16 frame. This is a deviation from the claims file, which calls O1 (a),
    "a", the best supported soma outline and has "b" as its other reading. The movies are stored cropped to
    the soma, so the frame is the region over the "entire cell soma" that the dataset itself gives, and
    Otsu's threshold picks strips of membrane in it (shown in the notebook's data check).
    Frame 0 of every movie is an artefact (about three times the emission of the next) and is left out."""
    f = session["emission"][mask]
    if f is None:
        return None
    on = session["on"]
    first = 1 if base == "a" else on - int(round(0.020 * session["rate"]))
    f0 = f[first:on].mean()
    y = (sign or (-1 if session["dye"] == "Di-8-ANEPPS" else 1)) * 100 * (f - f0) / f0
    y[0] = y[1]
    return y


def find_aps(y, rate, on, off, rule="b", level=5.0, literal=False, low=1.0, high=20.0, apart=5.0):
    """O3. Action potentials whose peak lies between frames `on` and `off`.

    A local maximum, at least 5 ms from a larger one, with a width at half height of 1 to 20 ms and
    (a) a peak above `level` over F0, the half height taken from F0, or (b) a rise of at least
    `level` above the lowest point since the previous AP (or onset), the half height taken from it.

    The criterion does not say how a peak and a lowest point are read from a noisy trace. Taken as
    single frames (`literal`), reading (b) finds "APs" in a third of the sessions with tetrodotoxin.
    Assumption: both are read on the 1-ms (3-frame) running mean, as the criterion ignores anything
    narrower than 1 ms. Heights are then taken from the unfiltered trace (F2).

    Returns rows of peak frame, height over F0 (unfiltered), rise, width at half height (ms) and
    duration (ms) from the start of the rise to the first return to F0 (NaN when the trace does not
    return before the next AP or the end). The start of the rise is the last frame before the peak
    within a tenth of the rise of its foot, F0 or the trough if that is higher (standard choice)."""
    ms = 1000 / rate
    z = y if literal else np.convolve(np.pad(y, 1, mode="edge"), np.ones(3) / 3, "valid")
    seg = z[on:off]
    if len(seg) < 3:
        return np.zeros((0, 5))
    peaks, _ = signal.find_peaks(seg, distance=max(1, int(np.ceil(apart / ms))))
    out, start = [], 0
    for p in peaks:
        trough = start + int(np.argmin(seg[start:p + 1]))
        base = seg[trough] if rule == "b" else 0.0
        rise = seg[p] - base
        if rise < level:
            continue
        half = base + rise / 2
        left = p
        while left > 0 and seg[left] > half:
            left -= 1
        right = on + p
        while right < len(z) - 1 and z[right] > half:
            right += 1
        width = (right - (on + left)) * ms
        if low <= width <= high:
            out.append([on + p, y[max(0, on + p - 1):on + p + 2].max(), rise, width, on + trough])
            start = p
    for k, ap in enumerate(out):
        p, stop = int(ap[0]), int(out[k + 1][0]) if k + 1 < len(out) else len(z)
        foot = max(0.0, z[int(ap[4])]) + 0.1 * ap[2]
        before = np.flatnonzero(z[int(ap[4]):p] <= foot)
        begin = int(ap[4]) + (before[-1] if len(before) else 0)
        after = np.flatnonzero(z[p:stop] <= 0)
        ap[4] = (p + after[0] - begin) * ms if len(after) else np.nan
    return np.array(out).reshape(-1, 5)


class Features:
    """What the claims on fast imaging use of a session, under one reading of O1 to O4.

    mask: "w", "a", "b" (see `dff`). base: "a", "b" (O2). rule: "a", "b", "b0" for (b) taken literally, or
    "5sd" for a peak above 5 SD of the pre-stimulus trace (O3). plateau: "a", "b" (O4). `sign` and
    `dye_level` serve the test of the sign of the Di-8-ANEPPS response. `correct` is a function of
    (session, dF) that returns a corrected dF.

    O4 (b) needs at least 40 ms of recording after the stimulus. A session without them is judged by O4 (a),
    against F0 (assumption, as the criterion does not cover the case); `post` is then None."""

    def __init__(self, sessions, mask="w", base="a", rule="b", plateau="b", sign=None, dye_level=None, correct=None):
        self.key = (mask, base, rule, plateau)
        self.rows = []
        self.dye_level = {}
        self.given = dye_level or {}
        for s in sessions:
            if s["dark"] or s["sham"]:
                continue
            y = dff(s, mask, base, sign)
            if y is not None:
                y = y[:s["valid"]]
                y = correct(s, y) if correct else y
                self.rows.append(self.measure(s, y, rule, plateau, self.given.get(s["cell"])))
        if any(r["level"] is None for r in self.rows):
            self._second_pass(rule, plateau)

    def _aps(self, r, rule, level):
        return find_aps(r["y"], r["s"]["rate"], r["on"], r["off"], "a" if rule == "5sd" else rule[0], level, literal=rule == "b0")

    def measure(self, s, y, rule, plateau, dye_level):
        on, rate = s["on"], s["rate"]
        off = min(len(y), on + int(round(s["stim_ms"] / 1000 * rate)))
        r = dict(s=s, y=y, on=on, off=off, sd=float(y[1:on].std(ddof=1)), level=5.0)
        late = y[max(on, off - int(round(0.100 * rate))):off]
        r["late"] = float(late.mean())
        rest = y[off:]
        r["post"] = float(rest[-int(round(0.040 * rate)):].mean()) if len(rest) >= 0.040 * rate else None
        r["after"] = float(y[off + int(round(0.050 * rate)):].mean()) if len(rest) >= 0.060 * rate else None
        if s["dye"] == "Di-8-ANEPPS" and dye_level is None:
            if rule == "a" or rule == "5sd":
                r["level"] = 5 * r["sd"]
            else:                      # O3 for this dye, reading (b): needs the first APs by (a)
                r["level"] = None
                first = find_aps(y, rate, on, off, "a", 5 * r["sd"])
                r["first"] = first[0, 1] if len(first) else None
        elif dye_level is not None:
            r["level"] = dye_level
        elif rule == "5sd":
            r["level"] = 5 * r["sd"]
        if r["level"] is not None:
            self.finish(r, rule, plateau)
        return r

    def _second_pass(self, rule, plateau):
        for cell in {r["s"]["cell"] for r in self.rows}:
            mine = [r for r in self.rows if r["s"]["cell"] == cell]
            heights = [r["first"] for r in mine if r["first"] is not None]
            self.dye_level[cell] = level = float(np.median(heights)) / 2 if heights else 5.0
            for r in mine:
                r["level"] = level
                self.finish(r, rule, plateau)

    def finish(self, r, rule, plateau):
        s, ms = r["s"], 1000 / r["s"]["rate"]
        aps = r["aps"] = self._aps(r, rule, r["level"])
        r["t"] = (aps[:, 0] - r["on"]) * ms
        r["n"] = len(aps)
        r["latency"] = r["t"][0] if len(aps) else np.nan
        r["rate2"] = 1000 / (r["t"][1] - r["t"][0]) if len(aps) > 1 else np.nan        # F5
        r["field"], r["carrier"], r["mod"] = s["field"], s["carrier"], s["mod"]
        r["cell"] = (s["ds"], s["cell"])
        r["when"] = s["when"]
        end = (r["off"] - r["on"]) * ms
        r["sustained"] = len(aps) >= 3 and r["t"][-1] > end - 50                        # O5
        late_aps = self._aps(r, "b0" if rule == "b0" else "b", r["level"])
        quiet = not np.any((late_aps[:, 0] - r["on"]) * ms > end - 100)
        r["flat_a"] = bool(quiet and r["late"] > r["sd"])                               # O4 (a)
        r["flat_b"] = bool(quiet and r["late"] > r["sd"] + r["post"]) if r["post"] is not None else r["flat_a"]
        r["flat"] = r["flat_" + plateau]


def group(rows, key):
    out = {}
    for r in rows:
        out.setdefault(key(r), []).append(r)
    return out


def threshold(rows, count=1, bracketed=True):
    """F4, O7. Lowest field with at least `count` APs; with `bracketed`, only when a session at most
    10% lower has fewer."""
    hit = [r["field"] for r in rows if r["n"] >= count]
    if not hit:
        return None
    low = min(hit)
    if bracketed and not any(0.9 * low - 1e-6 <= r["field"] < low - 1e-6 for r in rows):
        return None
    return low


def spearman(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    if ok.sum() < 3 or len(set(x[ok])) < 3 or len(set(y[ok])) < 2:
        return np.nan
    return float(stats.spearmanr(x[ok], y[ok])[0])


# ---------------------------------------------------------------- strobe imaging, 512 x 512 pixels

STEP_US = 0.05          # pulse recordings: 50-ns steps (Methods; descriptions)
ON, OFF = 20, 60        # the 2-us pulse starts 1 us (20 frames) into a recording (descriptions)
SINE_STEP_MS = 0.02     # sine recordings: 20-us steps (Methods)
CYCLE = 25              # frames per 2-kHz cycle
FILTER = 12             # low-pass filter of the RATIO image, 12 x 12 pixels (Methods)
SINE_DAYS = ("20240522", "20240523")


def strobe_items():
    """Descriptions of the strobe recordings of 001273 and 001274, without their images."""
    items = assets("001273") + assets("001274")
    with ProcessPoolExecutor(16) as pool:
        out = list(pool.map(_strobe_meta, items, chunksize=4))
    return sorted(out, key=lambda m: (m["ds"], m["cell"], m["start"]))


def strobe_text(dandiset):
    """The session description of a dandiset's first strobe recording."""
    with h5py.File(remfile.File(assets(dandiset)[0]["url"]), "r") as f:
        return _text(f, "session_description")


def _strobe_meta(item):
    def get():
        with h5py.File(remfile.File(item["url"]), "r") as f:
            return _meta(f, item)[1]
    m = _retry(get)
    d = m["desc"]
    m["cell"] = m["subject"]
    m["volts"] = float(re.search(r"at ([\d,.]+) ?V amplitude", d).group(1).replace(",", "."))
    m["backward"] = "backward manner" in d
    m["kind"] = "pulse" if "rectangular pulse" in d else "sine"
    mod = re.search(r"modulated at (\d+) ?Hz", d)
    m["mod"] = int(mod.group(1)) if mod else 0
    m["ttx"] = "in the presence of the sodium channel inhibitor" in d
    m["direction"] = ("vertical" if "above (Up)" in d else "horizontal" if "Right and Left" in d else "not given")
    return m


def _movie(m):
    def get():
        with h5py.File(io.BytesIO(requests.get(m["url"], timeout=300).content), "r") as f:
            return f["acquisition/StrobeImaging/data"][:]
    x = _retry(get)
    return x[::-1] if m["backward"] else x      # backward files hold their frames in reverse order


def make_rois(control, polarized):
    """F7 and O9. ROIs from the RATIO image; the dataset holds none.

    RATIO is POLARIZED over CONTROL, both low-pass filtered (Methods). It is divided by its median
    over the field, as the flash intensity differs between the two means. The cell is the component
    nearest the image centre of an Otsu threshold of the filtered CONTROL, within 128 pixels
    of the centre: neurites join some cells to a second neuron, and the neuron studied was centred (Methods);
    256 pixels across is the field of the fast imaging (64 x 64 after 4 x 4 binning, Methods). (a) A 12 x 12 square on
    the extreme pixel of each sign in the cell, (b) the cell's pixels beyond half that extreme.

    The reference region stands for the paper's "debris ROI" ("away from the polarized cell
    (ideally, on cell debris stained with FluoVolt but not reacting to the electric field)", Methods).
    Assumption: of the 12 x 12 tiles over 24 pixels from the cell whose RATIO is within 1% of the
    field's median, the ten brightest. As this selection looks at the response, the notebook also checks
    a region chosen on other recordings and the whole background, every tile over 24 pixels from the cell."""
    low = lambda a: ndimage.uniform_filter(a, FILTER)
    c = low(control)
    ratio = low(polarized) / c
    ratio /= np.median(ratio)
    cell, _ = soma_masks(c)
    yy, xx = np.indices(cell.shape)
    centred = np.hypot(yy - 255.5, xx - 255.5) < 128
    change = np.where(cell & centred, ratio - 1, 0)
    rois = {}
    for name, sign in (("dep", 1), ("hyp", -1)):
        z = sign * change
        p = np.unravel_index(z.argmax(), z.shape)
        rois[name, "a"] = (np.abs(yy - p[0] + 0.5) < FILTER / 2) & (np.abs(xx - p[1] + 0.5) < FILTER / 2)
        rois[name, "b"] = z > z.max() / 2
        rois[name, "peak"] = p
    far = ~ndimage.binary_dilation(cell, iterations=24)
    tiles = [(slice(i, i + FILTER), slice(j, j + FILTER)) for i in range(0, 504, FILTER) for j in range(0, 504, FILTER)]
    tiles = [t for t in tiles if far[t].all()]
    bright = np.array([control[t].mean() for t in tiles])
    reacts = np.array([abs(ratio[t].mean() - 1) for t in tiles])
    order = np.argsort(np.where(reacts < 0.01, -bright, np.inf))
    reference = np.zeros(cell.shape, bool)
    for k in order[:10]:
        reference[tiles[k]] = True
    background = np.zeros(cell.shape, bool)
    for t in tiles:
        background[t] = True
    return rois, cell, reference, ratio, background


DARK = 210              # counts of an image without a laser flash (shown in the notebook, cell finding-images-without-flash)


def unlit(bright):
    """Images taken without a laser flash, from the mean of a recording's brightest pixels: those that
    keep less than 30% of the median light over the camera's level. They form a group of their own."""
    return bright - DARK < 0.3 * (np.median(bright) - DARK)


def _shift(image, reference):
    """Displacement (rows, columns) of an image against a reference, by cross-correlation."""
    a, b = (np.fft.rfft2(z - z.mean()) for z in (image, reference))
    c = np.fft.irfft2(a * b.conj(), image.shape)
    p = np.unravel_index(c.argmax(), c.shape)
    return tuple(int(q - n if q > n // 2 else q) for q, n in zip(p, c.shape))


def _experiment(task):
    """One experiment: ROIs from its pulse recordings, then the traces of all its recordings."""
    name, pulses, sines = task
    smooth = lambda a: ndimage.uniform_filter(a.astype(float), 4)

    def read(m):
        x = _movie(m)
        mean = x.mean(0)
        bright = x[:, mean > np.percentile(mean, 95)].mean(1).astype(float)
        return x, bright, ~unlit(bright), smooth(mean), hashlib.md5(x.tobytes()).hexdigest()

    movies = [read(m) for m in pulses]
    # Images without a flash hold no emission and are left out. The first image acquired mostly is one; it is
    # the first frame of a forward and, in time order, the last of a backward recording, and is never used.
    first = [len(m[0]) - 1 if p["backward"] else 0 for m, p in zip(movies, pulses)]
    for m, k in zip(movies, first):
        m[2][k] = False
    part = lambda m, a, b: m[0][a:b][m[2][a:b]].mean(0)
    def images(movies):
        control = np.mean([(part(m, 0, ON) + part(m, -20, None)) / 2 for m in movies], 0)
        return control, np.mean([part(m, OFF - 10, OFF) for m in movies], 0)          # last 0.5 us of the pulse

    control, polarized = images(movies)
    rois, cell, reference, ratio, background = make_rois(control, polarized)
    masks = {f"{s} {r}": rois[s, r] for s in ("dep", "hyp") for r in "ab"} | {"cell": cell, "reference": reference, "background": background}
    view = smooth(control)

    def take(m, k, move=(0, 0)):
        x, bright, lit, mean, _ = m
        out = {n: x[:, np.roll(v, move, (0, 1))].mean(1).astype(float) for n, v in masks.items()}
        out |= {"frame": x.mean((1, 2)), "first": k, "unlit": unlit(bright)}
        return out | {"use": ~out["unlit"] & (np.arange(len(x)) != k)}

    look = lambda m: dict(same=float(np.corrcoef(m[3][::4, ::4].ravel(), view[::4, ::4].ravel())[0, 1]), shift=_shift(m[3], view), md5=m[4])
    traces, seen = [take(m, k) for m, k in zip(movies, first)], [look(m) for m in movies]
    # A check of the reference region that is not circular: the region chosen on one half of the recordings,
    # read in the other half.
    if len(movies) >= 4:
        halves = [make_rois(*images(movies[k::2]))[2] for k in (0, 1)]
        for k, (m, t) in enumerate(zip(movies, traces)):
            t["held out"] = m[0][:, halves[1 - k % 2]].mean(1).astype(float)
    del movies
    waves, moved = [], []
    for p in sines:
        m = read(p)
        seen.append(look(m))
        waves.append(take(m, 0))
        moved.append(take(m, 0, seen[-1]["shift"]))          # ROIs that follow the cell, for a variant
    yy, xx = np.nonzero(cell)
    return dict(name=name, pulses=pulses, sines=sines, traces=traces, waves=waves, moved=moved, seen=seen,
                control=ndimage.zoom(control, 0.25, order=1), centre=control[96:416, 96:416].astype(np.float32), ratio=ratio[::4, ::4], cell=cell[::4, ::4],
                rois={k: v[::4, ::4] for k, v in masks.items()},
                centroid=(yy.mean(), xx.mean()), cell_pixels=int(cell.sum()),
                peaks={s: tuple(int(q) for q in rois[s, "peak"]) for s in ("dep", "hyp")},
                extremes={s: float(ratio[rois[s, "peak"]] - 1) for s in ("dep", "hyp")},
                sizes={k: int(v.sum()) for k, v in masks.items()})


def load_strobe(tasks, workers=4):
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(_experiment, tasks))


def optical(traces, region, scaled=True, sine=False, dark=False):
    """F7 and O8. dF (percent) per recording, one row each. `scaled` divides by the reference region.
    F0 is the mean before the pulse or, for sine waves, over the first and the last carrier cycle.
    Images without a flash and the first image acquired are left out (NaN). `dark` subtracts the
    camera's level first. The paper gives no such step and the claims file has no reading for it, so the
    level is left in; the notebook runs every reading both ways."""
    out = []
    for t in traces:
        f = t[region] - DARK * dark
        if scaled:
            f = f / (t["reference"] - DARK * dark)
        f[~t["use"]] = np.nan
        f0 = np.nanmean(np.r_[f[:CYCLE], f[-CYCLE:]]) if sine else np.nanmean(f[:ON])
        out.append(100 * (f - f0) / f0)
    return np.array(out)


def filled(y):
    """Missing points (no lit image in any repeat) by linear interpolation."""
    k = np.isfinite(y)
    return np.interp(np.arange(len(y)), np.flatnonzero(k), y[k])


def fit_kinetics(df, weighted=False, free=True):
    """F8 and O10. Charging and discharging fits on the mean of the replicates.
    Returns dFmax, tau of charging, amplitude and tau of discharging (us). Time constants are bounded to
    0.01 to 20 us, the author's choice: the recording spans 8 us, so a longer one is not determined by the
    data. Fits that end at the limit are counted in the notebook, which also gives the means without them."""
    y = filled(np.nanmean(df, 0))
    sem = np.nanstd(df, 0, ddof=1) / np.sqrt(np.isfinite(df).sum(0)) if weighted else np.ones(len(y))
    up, down = slice(ON, OFF + 1), slice(OFF, len(y))
    t1 = (np.arange(len(y))[up] - ON) * STEP_US
    t2 = (np.arange(len(y))[down] - OFF) * STEP_US
    limits = ([-np.inf, 0.01], [np.inf, 20])
    top = y[OFF - 10:OFF].mean()
    try:
        (peak, tc), _ = optimize.curve_fit(lambda t, a, tau: a * (1 - np.exp(-t / tau)), t1, y[up], (top, 0.7),
                                           sigma=sem[up], bounds=limits)
        if free:
            (amp, td), _ = optimize.curve_fit(lambda t, a, tau: a * np.exp(-t / tau), t2, y[down], (top, 0.9),
                                              sigma=sem[down], bounds=limits)
        else:
            amp = peak
            (td,), _ = optimize.curve_fit(lambda t, tau: peak * np.exp(-t / tau), t2, y[down], (0.9,),
                                          sigma=sem[down], bounds=(0.01, 20))
    except RuntimeError:
        return np.full(4, np.nan)
    return np.array([peak, tc, amp, td])


def loess(y, span=0.75):
    """O11. Local quadratic fit with tricube weights over the nearest `span` of the points, without
    robustness iterations (the default of R's loess)."""
    n = len(y)
    q = int(np.floor(n * span + 1e-9))
    x = np.arange(n, dtype=float)
    out = np.empty(n)
    for i in range(n):
        d = np.abs(x - i)
        h = np.partition(d, q - 1)[q - 1]
        w = np.sqrt(np.clip(1 - (d / h) ** 3, 0, None) ** 3)
        k = w > 0
        u = (x[k] - i) / h
        a = np.stack([np.ones(k.sum()), u, u * u], 1) * w[k, None]
        out[i] = np.linalg.lstsq(a, y[k] * w[k], rcond=None)[0][0]
    return out


def sine_field(n, mod, peak):
    """Field of a single beat, V/cm. The beat is the sum of two sine waves (Results), so the envelope
    is |sin(pi f t)|, and the wave starts at zero amplitude and zero phase; both are as drawn above the
    traces of Figures S3C and S3D."""
    t = np.arange(n) * SINE_STEP_MS / 1000
    return peak * np.abs(np.sin(np.pi * mod * t)) * np.sin(2 * np.pi * 2000 * t)


def per_cycle(y):
    """Half the peak-to-peak of each carrier cycle."""
    c = y[:len(y) // CYCLE * CYCLE].reshape(-1, CYCLE)
    return np.ptp(c, axis=1) / 2
