"""Loading and measures for dandiset 001414 (Vittani, Herlo, Wang et al. 2025, PNAS 122, e2422069122).

The dandiset holds one-photon macroscope movies (512 x 512 pixels, 5 Hz, 1600 frames for the LED
experiments), stored as raw uint16. It holds no traces, stimulus times or results. Arteriole files add
rectangular ROIs (`image_mask`) and "rotated" copies of the movie, cast to integers.

Streaming. Each movie is gzip-compressed in chunks of 10 whole frames. `read_movie` asks HDF5 for the
byte range of every chunk and fetches the chunks over HTTP range requests in parallel from the
dandiset's S3 blob, decompressing each in memory and reducing it at once (to ROI means, or to the
profiles across arterioles), so a movie is never held whole and nothing is written to disk.

Where the parameters come from:

- Frame rate 5 Hz, 65 s baseline (LED at frame 325), LED durations: SI Appendix, In Vivo One-Photon
  Macroscopic Imaging; checked against the data in the notebook (`led_frames`).
- Astrocyte signal pipeline: SI Appendix, Image Data Analysis (claims header): mean ROI intensity,
  Blood Offset from the darkest vessel in the first frame, Adjusted Offset, two-term exponential
  photobleaching fit on the baseline and the last 2 min (cAMP only), dF/F0, median filters of 20
  (anesthetized) and 50 (awake) frames, peak, rise time, 80% decay time, duration = rise + decay.
- The ROI "covering the thinned skull area with good signal quality" and the "small ROI over the darkest
  vessel" are not in the files. ASSUMPTION: a central disc of radius 160 pixels (about 1.6 mm of the
  5.3 mm field), and the mean of the darkest 0.5% of its pixels in the first frame (smoothed over 5 x 5
  pixels). Peaks scale with both, so the notebook also shows discs of 100 and 220 pixels, the whole frame, and
  Blood Offsets of the darkest 0.1, 2 and 5% and of the darkest 9 x 9 pixel square.
- The across-recording "Corrected dF/F0" (SI Image Data Analysis: "fitting an exponential decay model to the
  first and fourth recordings and subtracting it from the normalized signal") does not say what is fitted
  against what. It is not in the main pipeline; the notebook shows it under a stated assumption.
- No motion correction of the astrocyte movies (SI: TurboReg "when needed"). The displacement of every frame is
  measured and reported. Arteriole rectangles follow the displacement (translation, not rotation).
- Open readings named in the claims file's header (time origin, meaning of 80% decay, baseline F0,
  filtered or unfiltered trace) and the peak window, which the paper does not state, are all computed by
  `params`; none is chosen here.
- Arterioles (SI Image Data Analysis): movie divided by its Gaussian blur (SD 50 pixels, 3D), kymograph
  rectangles, full width at half maximum, mean filter 20 (5 mW) or 5 (1 mW), median filter 100 before the
  differential, windows of 38.6 and 14 s. How each rectangle is placed on the raw movie is described above
  `to_raw`. ASSUMPTION: the half maximum lies midway between the profile's lowest and highest value.
"""

from __future__ import annotations

import re
import threading
import time
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from matplotlib.path import Path as Outline
from scipy import fft as sfft
from scipy import ndimage, optimize, signal, sparse, stats
from urllib3.util.retry import Retry

DANDISET_ID = "001414"
DANDISET_VERSION = "0.250603.1324"
API = "https://api.dandiarchive.org/api"

FPS = 5.0
LED_FRAME = 325                     # 65 s baseline at 5 Hz
ROI_RADIUS = 160                    # pixels; assumption, see the docstring
BLOOD_PERCENTILE = 0.5              # percent of ROI pixels; standard choice
THREADS = 12
PROCESSES = 6

_local = threading.local()


def _session():
    if not hasattr(_local, "s"):
        s = requests.Session()
        retry = Retry(total=8, backoff_factor=0.5, status_forcelist=(500, 502, 503, 504),
                      allowed_methods=None)
        s.mount("https://", requests.adapters.HTTPAdapter(pool_connections=4, pool_maxsize=THREADS,
                                                          max_retries=retry))
        _local.s = s
    return _local.s


# --------------------------------------------------------------------------------------------- assets

def list_assets() -> pd.DataFrame:
    """Every asset of the pinned version, with the experiment it belongs to, read from its path."""
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000"
    rows = []
    while url:
        page = requests.get(url, timeout=60).json()
        rows += [{"path": a["path"], "asset_id": a["asset_id"], "size": a["size"]} for a in page["results"]]
        url = page["next"]
    df = pd.DataFrame(rows)
    parsed = df.path.map(parse_path).apply(pd.Series)
    return pd.concat([df, parsed], axis=1).sort_values("path").reset_index(drop=True)


KX_RECORDING = {"LED1s": 1, "LED200ms": 2, "LED3s": 3, "LED1s-2": 4}   # order of SI, 1 s, 0.2 s, 3 s, 1 s
LED_SECONDS = {1: 1.0, 2: 0.2, 3: 3.0, 4: 1.0}


def parse_path(path: str) -> dict:
    sub, ses = path.split("/")[0][4:], path.split("/")[1]
    out = {"subject": sub, "experiment": "other", "group": None, "genotype": None, "recording": None,
           "led_s": None}
    m = re.search(r"-(bPAC|ctrl)-", ses)
    if m:
        out["group"] = m.group(1)
    m = re.search(r"IP3R2-(KO|WT)", sub)
    if m:
        out["genotype"] = m.group(1)
    rec = re.search(r"-rec(\d+)_ophys", ses)
    if re.fullmatch(r"(PF|Ca)\d+", sub) and "-KX-LED" in ses and "25ms" not in ses:
        key = re.search(r"-KX-(LED[0-9a-z]+(?:-2)?)_ophys", ses).group(1)
        out.update(experiment=("camp" if sub.startswith("PF") else "ca") + "_kx", recording=KX_RECORDING[key],
                   led_s=LED_SECONDS[KX_RECORDING[key]])
    elif re.fullmatch(r"(PF|Ca)\d+", sub) and "-awake-rec" in ses:
        out.update(experiment=("camp" if sub.startswith("PF") else "ca") + "_awake", recording=int(rec.group(1)),
                   led_s=1.0)
    elif re.fullmatch(r"(PF|Ca)\d+-IP3R2-(KO|WT)", sub) and "-awake-rec" in ses:
        out.update(experiment=("camp" if sub.startswith("PF") else "ca") + "_ip3r2", recording=int(rec.group(1)),
                   led_s=1.0)
    elif sub.startswith("25ms-PF"):
        out.update(experiment="camp_mild", recording=int(rec.group(1)), led_s=0.025)
    elif re.fullmatch(r"Ca\d+", sub) and "LED25ms" in ses:
        out.update(experiment="ca_mild", recording=int(rec.group(1)), led_s=0.025)
    elif "startle" in ses:
        out.update(experiment="startle_ca" if sub.startswith("Ca") else
                   ("startle_camp_awake" if "awake" in ses else "startle_camp_kx"))
    elif sub.startswith("whisk-PF"):
        out.update(experiment="whisker_camp", led_s=None,
                   recording={"30sec": 0.5, "1min": 1.0, "2min": 2.0}[re.search(r"whisker(\w+?)_ophys", ses).group(1)])
    elif "alb" in sub:
        exp = ("alb_whisker" if sub.startswith("whisk") else "alb_mild" if sub.startswith("25ms")
               else "alb_kx" if sub.startswith("KX") else "alb_ip3r2" if "IP3R2" in sub else "alb_awake")
        out["experiment"] = exp if "fig" not in ses else "other"
        led = re.search(r"-LED(1s|200ms|3s)", ses)
        out["led_s"] = {"1s": 1.0, "200ms": 0.2, "3s": 3.0}[led.group(1)] if led else (0.025 if exp == "alb_mild" else 1.0)
        roi = re.search(r"-(ROI\w+?)-", ses + "-")
        out["recording"] = roi.group(1) if roi else None
    elif sub.startswith("PF-GCaMP"):
        out["experiment"] = "twophoton_gcamp"
    return out


def s3_url(asset_id: str) -> str:
    meta = requests.get(f"{API}/assets/{asset_id}/", timeout=60).json()
    return next(u for u in meta["contentUrl"] if "s3" in u)


def open_file(asset_id: str):
    url = s3_url(asset_id)
    return url, h5py.File(remfile.File(url), "r")


def file_info(f) -> dict:
    g = f["general"]
    return {"identifier": f["identifier"][()].decode(), "session_id": g["session_id"][()].decode(),
            "subject_id": g["subject/subject_id"][()].decode(), "strain": g["subject/strain"][()].decode(),
            "indicator": g["optophysiology/ImagingPlane/indicator"][()].decode(),
            "imaging_rate": float(g["optophysiology/ImagingPlane/imaging_rate"][()]),
            "series": {k: f["acquisition"][k]["data"].shape for k in f["acquisition"]}}


def read_movie(url: str, dset, reduce, first=None):
    """Fetch every chunk of a movie in parallel and apply `reduce` to each block of frames (frames, y, x).
    `first`, if given, is called on the first block before the others are read, and its result is
    passed to `reduce`. Returns the reduced blocks concatenated in frame order.

    Movies are stored (frames, 512, 512), except one file whose movie is stored (512, 512, frames)
    (`time_last`); its chunks are moved to (frames, 512, 512) as they are read."""
    time_last = dset.shape[0] == dset.shape[1] and dset.shape[2] > dset.shape[0] and dset.chunks[2] < dset.shape[2]
    axis = 2 if time_last else 0
    n_frames = dset.shape[axis]
    n = dset.id.get_num_chunks()
    info = sorted((dset.id.get_chunk_info(i) for i in range(n)), key=lambda c: c.chunk_offset[axis])
    chunk = dset.chunks

    def fetch(ci):
        for attempt in range(6):
            try:
                r = _session().get(url, timeout=120,
                                   headers={"Range": f"bytes={ci.byte_offset}-{ci.byte_offset + ci.size - 1}"})
                r.raise_for_status()
                break
            except requests.RequestException:
                if attempt == 5:
                    raise
                time.sleep(2 ** attempt)
        x = np.frombuffer(zlib.decompress(r.content), dtype="<u2").reshape(chunk)
        return np.moveaxis(x, 2, 0) if time_last else x

    block0 = fetch(info[0])
    ctx = first(block0) if first else None
    with ThreadPoolExecutor(THREADS) as ex:
        rest = list(ex.map(lambda ci: reduce(fetch(ci), ctx), info[1:]))
    out = np.concatenate([reduce(block0, ctx)] + rest)
    return out[:n_frames], ctx


# ------------------------------------------------------------------------------------ astrocyte traces

ROIS = {"disc100": 100, "disc160": 160, "disc220": 220, "whole": None}     # radius in pixels; None = whole frame
MAIN_ROI = "disc160"
BLOODS = ("p0.1", "p0.5", "p2", "p5", "min9")     # percentiles of the ROI, or the darkest 9 x 9 pixel square
MAIN_BLOOD = "p0.5"


def _disc(shape, radius):
    if radius is None:
        return np.ones(shape, bool)
    yy, xx = np.mgrid[: shape[0], : shape[1]]
    return (yy - shape[0] / 2 + 0.5) ** 2 + (xx - shape[1] / 2 + 0.5) ** 2 <= radius ** 2


def _bin(block, k):
    """Mean of k x k pixels, frame by frame."""
    n, h, w = block.shape
    y = block.reshape(n, h // k, k, w)
    rows = sum((y[:, :, i] for i in range(1, k)), y[:, :, 0].astype(np.float32))
    z = rows.reshape(n, h // k, w // k, k)
    return sum((z[..., i] for i in range(1, k)), z[..., 0].copy()) / np.float32(k * k)


def _whiten(img):
    """Spectrum of an image with its slow background removed, for phase correlation."""
    x = img / ndimage.uniform_filter(img, 31) - 1
    f = sfft.rfft2(x * np.outer(np.hanning(x.shape[0]), np.hanning(x.shape[1])).astype(np.float32))
    return f / (np.abs(f) + 1e-6)


def _shift(ref_f, img, pixels):
    """Displacement (dy, dx) of `img` from the reference, in raw pixels, by phase correlation with a
    parabola through the peak. `pixels` is the binning of `img`. Rotation is not measured."""
    f = _whiten(img)
    ky = np.fft.fftfreq(img.shape[0])[:, None]; kx = np.fft.rfftfreq(img.shape[1])[None]
    c = sfft.irfft2(f * np.conj(ref_f) * np.exp(-(ky ** 2 + kx ** 2) / (2 * 0.12 ** 2)), s=img.shape)
    m = 16                                                     # largest shift searched, in binned pixels
    win = np.roll(c, (m, m), (0, 1))[: 2 * m + 1, : 2 * m + 1]
    i, j = np.unravel_index(int(np.argmax(win)), win.shape)
    out = []
    for q, line in ((i, win[:, j]), (j, win[i, :])):
        d = 0.0
        if 0 < q < 2 * m:
            l, o, r = line[q - 1: q + 2]
            d = 0.5 * (l - r) / (l - 2 * o + r) if (l - 2 * o + r) != 0 else 0.0
        out.append((q - m + d) * pixels)
    return out


def astro_trace(asset_id: str, series: str | None = None) -> dict:
    """Mean intensity per frame over each ROI of `ROIS`, the Blood Offset of each ROI by each rule of
    `BLOODS`, the displacement of each frame from the first, and the first frame binned 4 x 4."""
    url, f = open_file(asset_id)
    info = file_info(f)
    name = series or next(iter(f["acquisition"]))
    dset = f["acquisition"][name]["data"]
    masks = {k: _disc((512, 512), r).ravel() for k, r in ROIS.items()}
    weights = np.stack([m / m.sum() for m in masks.values()]).astype(np.float32)

    def first(block):
        frame0 = ndimage.uniform_filter(block[0].astype(float), 5)
        square = ndimage.uniform_filter(block[0].astype(float), 9)
        blood = {}
        for k, m in masks.items():
            vals = frame0.ravel()[m]
            for b in BLOODS:
                blood[(k, b)] = (float(square.ravel()[m].min()) if b == "min9" else
                                 float(vals[vals <= np.percentile(vals, float(b[1:]))].mean()))
        thumb = _bin(block[:1], 4)[0]
        return {"blood": blood, "frame0": thumb, "ref": _whiten(thumb)}

    def reduce(block, ctx):
        b = block.astype(np.float32)
        tr = b.reshape(len(b), -1) @ weights.T
        sh = [_shift(ctx["ref"], x, 4) for x in _bin(b, 4)]
        return np.concatenate([tr, sh], axis=1)

    tr, ctx = read_movie(url, dset, reduce, first)
    n = len(ROIS)
    return {"traces": {k: tr[:, i].astype(float) for i, k in enumerate(ROIS)}, "shift": tr[:, n:n + 2],
            "blood": ctx["blood"], "frame0": ctx["frame0"], "series": name, **info}


def led_frames(trace: np.ndarray, led_s: float = 1.0, z=8.0):
    """Frames lit by the LED: the light shows as a step in the recorded intensity. Returns (first, last,
    how) or None when no upward step is seen between frames 320 and 332 (for 1 s and 3 s pulses, between frames
    250 and 400, as one recording was lit from frame 304).

    A step is a first difference above `z` times the robust spread of the baseline differences. The light
    lasts led_s, so the number of lit frames can only be the nominal n = led_s x 5 or up to 2 more (the
    pulse need not start on a frame). The last downward step inside that range ends the light ("step"); when
    none is there, because the response rises under the light, n frames are taken ("nominal"). A downward step
    after that range is the response falling and is never taken for the light."""
    d = np.diff(trace)
    base = d[:315]
    spread = 1.4826 * np.median(np.abs(base - np.median(base))) + 1e-9
    for a, b in ((319, 332), (250, 400)) if led_s >= 1 else ((319, 332),):
        up = np.flatnonzero(d[a:b] > z * spread)
        if up.size:
            break
    else:
        return None
    on = a + 1 + int(up[0])
    n = max(1, int(round(led_s * FPS)))
    down = [k for k in range(max(1, n - 1), n + 3) if d[on + k - 1] < -z * spread]
    partial = d[on] > z * spread and d[on] > d[on - 1]        # a dim first frame: the light began inside it
    return (on, on + down[-1] - 1, "step") if down else (on, on + n - 1 + int(partial), "nominal")


def lit_frames(trace, led_s):
    """(first, last, how) frames to remove. Without a visible step, the light may have begun at frame 325 or
    326 (the two onsets seen elsewhere), so the frames of both are removed ("not seen")."""
    led = led_frames(trace, led_s)
    n = max(1, int(round(led_s * FPS)))
    return led or (LED_FRAME, LED_FRAME + n, "not seen")


def exp2(t, a, b, c, d):
    return a * np.exp(b * t) + c * np.exp(d * t)


def dff(trace, blood_offset, led, bleach=True, baseline="a", info=None, fps=FPS):
    """dF/F0 in percent, with the LED frames removed (SI Image Data Analysis).

    led: (first, last) frames removed; last = first - 1 removes none (sensory stimulation).
    Returns (t, y): t in seconds from the first frame after the LED (time-origin reading a), y the dF/F0.
    bleach: two-term exponential fitted to the baseline and the last 2 min and subtracted (cAMP only).
    Without it (Ca2+), the baseline mean is subtracted. Both are divided by the Adjusted Offset (mean of
    the first 10 frames minus the Blood Offset), the background-corrected baseline of the SI passage.
    baseline: "a" the whole pre-LED baseline, "b" the last 30 s before the LED (claims header).
    info: a dict that receives the fitted curve and whether the fit fell back to a quadratic.
    """
    on, off = led[0], led[1]
    keep = np.r_[0:on, off + 1:len(trace)]
    y = trace[keep].astype(float)
    t = (np.arange(len(trace))[keep] - (off + 1)) / fps
    adjusted = trace[:10].mean() - blood_offset
    pre = t < 0 if baseline == "a" else (t < 0) & (t >= -30)
    if bleach:
        sel = (t < 0) | (t >= t[-1] - 120)
        tt = (t - t[0]) / 100.0
        fallback = False
        try:
            p, _ = optimize.curve_fit(exp2, tt[sel], y[sel], p0=(y[0] - y[-1], -0.5, y[-1], -0.01), maxfev=20000)
            fit = exp2(tt, *p)
        except RuntimeError:
            fallback = True
            fit = np.polyval(np.polyfit(tt[sel], y[sel], 2), tt)
        if info is not None:
            info.update(fit=fit, raw=y, t=t, fallback=fallback, drop=100 * (fit[0] - fit[-1]) / adjusted,
                        rms=100 * np.std(y[sel] - fit[sel]) / adjusted)
        y = (y - fit) / adjusted * 100
    else:
        y = (y - y[pre].mean()) / adjusted * 100
    return t, y - y[pre].mean()


WINDOWS = (("all", None), ("60", 60.0))   # where the peak is looked for: (label, s); None = the whole recording


def params(t, y, led_s, filt, windows=WINDOWS):
    """Peak, rise time, 80% decay time and duration of a transient, under each open reading.

    filt: median filter length in frames (20 anesthetized, 50 awake; SI Image Data Analysis).
    Everything is read on the filtered trace ("f") or everything on the unfiltered one ("u").
    Decay "a" is the time from the peak until the signal falls below 80% of the peak, "b" below 20%.
    Time origin "a" is the first frame after the LED, "b" the LED onset (adds the LED duration).
    windows: the paper does not say where the peak is looked for. "all" is the whole recording after the
    stimulus, "60" the first 60 s (over 7 times the longest rise time of Tables S1 and S4)."""
    ys = signal.medfilt(y, filt + 1 - filt % 2)
    out = {}
    for win, seconds in windows:
        post = np.flatnonzero((t >= 0) & (t <= (seconds or t[-1])))
        for which, yy in (("f", ys), ("u", y)):
            i = post[np.argmax(yy[post])]
            peak, rise = yy[i], t[i]
            for dec, frac in (("a", 0.8), ("b", 0.2)):
                after = np.flatnonzero((t > t[i]) & (yy < frac * peak))
                decay = t[after[0]] - t[i] if after.size else np.nan
                for org, shift in (("a", 0.0), ("b", led_s)):
                    out[(which, dec, org, win)] = {"peak": peak, "rise": rise + shift, "decay": decay,
                                                   "duration": rise + shift + decay}
    return out


def reading_name(base, key) -> str:
    pk, dec, org, win = key
    return f"F0{base}-peak{pk}-decay{dec}-t0{org}-w{win}"


def astro_params(traces: dict, assets: pd.DataFrame, filt: int, bleach: bool, led: bool = True, roi=MAIN_ROI,
                 blood=MAIN_BLOOD, windows=WINDOWS) -> pd.DataFrame:
    """Peak, rise, decay and duration for every recording under every reading (claims header, and the peak
    window). One row per file and reading. `led` False for sensory stimulation (onset at frame 325).
    windows: a tuple as in `params`, or a function of the asset's row that returns one."""
    rows = []
    meta = assets.set_index("path")
    for path, r in traces.items():
        if r.get("empty"):
            continue
        a = meta.loc[path]
        led_s = a.led_s if led else 0.0
        steps = lit_frames(r["traces"]["whole"], led_s) if led else (LED_FRAME, LED_FRAME - 1)
        for base in "ab":
            info = {}
            t, y = dff(r["traces"][roi], r["blood"][(roi, blood)], steps, bleach=bleach, baseline=base, info=info)
            for key, v in params(t, y, led_s, filt, windows(a) if callable(windows) else windows).items():
                rows.append({"path": path, "subject": a.subject, "group": a.group, "genotype": a.genotype,
                             "recording": a.recording, "led_s": a.led_s, "fallback": info.get("fallback", False),
                             "reading": reading_name(base, key), **v})
    return pd.DataFrame(rows)


def mean_trace(traces: dict, paths, bleach: bool, baseline: str = "a", led_s: float | None = 1.0, grid=None):
    """Mean dF/F0 over recordings on a common time base (s from the first frame after the LED; from frame 325
    when led_s is None, for sensory stimulation)."""
    grid = np.arange(-60, 225, 1 / FPS) if grid is None else grid
    ys = []
    for p in paths:
        r = traces[p]
        steps = (LED_FRAME, LED_FRAME - 1) if led_s is None else lit_frames(r["traces"]["whole"], led_s)
        t, y = dff(r["traces"][MAIN_ROI], r["blood"][(MAIN_ROI, MAIN_BLOOD)], steps, bleach=bleach, baseline=baseline)
        ys.append(np.interp(grid, t, y))
    return grid, np.mean(ys, axis=0)


def _astro_job(job):
    path, asset_id = job
    url, f = open_file(asset_id)
    info = file_info(f)
    own = [k for k, s in info["series"].items() if len(s) == 3 and max(s) >= 1000]
    named = [k for k in own if k.endswith(info["session_id"])]
    if not own:
        return path, {"empty": True, **info}
    return path, astro_trace(asset_id, (named or own)[0])


def load_traces(assets: pd.DataFrame) -> dict:
    """astro_trace for every row of `assets`, `PROCESSES` files at a time. Keyed by path. Files whose
    movie holds fewer than 1000 frames are returned with their shape only. A file holding the series of
    another recording (25ms-PF5) is read for the series named after its own session."""
    with ProcessPoolExecutor(PROCESSES) as ex:
        return dict(ex.map(_astro_job, zip(assets.path, assets.asset_id)))


# ------------------------------------------------------------------------------------ arteriole movies
#
# Each file holds the raw movie, one or more "rotated" copies whose pixel values were cast to integers
# (0, 1, 2 or 3), and the kymograph rectangles, drawn on the rotated copies. The copies keep two things:
# the empty corners of the turned frame, which give the angle up to a multiple of 90 degrees, and the
# pixels above 1.5 times the background. `recover_rotation` reads the angle from the corners; the
# multiple of 90 degrees is the one for which the vessel lies across the rectangles (`assign_rectangles`),
# and the bright pixels, where there are any, check it. The rectangles are then read from the raw movie.

CENTER = 255.5
PAD = 12                            # rows added above and below each rectangle, to follow motion


def to_raw(y, x, theta):
    """Position in the raw frame of a pixel of the frame rotated by theta degrees about its centre."""
    c, s = np.cos(np.deg2rad(theta)), np.sin(np.deg2rad(theta))
    dy, dx = np.asarray(y) - CENTER, np.asarray(x) - CENTER
    return CENTER + c * dy - s * dx, CENTER + s * dy + c * dx


def _inside(theta, step=1):
    yy, xx = np.mgrid[:512:step, :512:step]
    ry, rx = to_raw(yy, xx, theta)
    return (ry >= -0.5) & (ry <= 511.5) & (rx >= -0.5) & (rx <= 511.5)


def recover_rotation(rotated: np.ndarray):
    """(angle in 0 to 90 degrees, fraction of pixels explained) from the empty corners of a rotated frame."""
    m = rotated > 0
    if m.all():
        return 0.0, 1.0
    coarse = np.arange(0, 90, 1.0)
    t0 = coarse[int(np.argmax([(_inside(t, 4) == m[::4, ::4]).mean() for t in coarse]))]
    fine = np.arange(t0 - 1.5, t0 + 1.51, 0.1)
    fit = [(_inside(t) == m).mean() for t in fine]
    return float(fine[int(np.argmax(fit))]), float(max(fit))


def _rect(img, box, theta, pad=0):
    y, x = np.mgrid[box[0] - pad: box[1] + 1 + pad, box[2]: box[3] + 1]
    return ndimage.map_coordinates(img, to_raw(y, x, theta), order=1, mode="nearest")


def across_score(patch):
    """How well a vessel lies across a rectangle: the share of the variance that lies between its rows,
    less 1 when the profile over rows does not fall below half height at both ends."""
    p = patch.mean(1)
    half = (p.max() + p.min()) / 2
    return p.var() / (patch.var() + 1e-12) - (0 if p[0] < half and p[-1] < half else 1)


def _version(name):
    m = re.search(r"rotated_*(.*)$", name)
    return [int(x) for x in re.findall(r"\d+", m.group(1))] if m else []


def arteriole_label(name):
    """Arteriole of a rotated copy, from its name: "v2_1" and "v2_2" are two segments of arteriole 2;
    "rotated1" and "rotated2" without a "v" are two segments of the one arteriole of the file."""
    m = re.search(r"v(\d+)", name[name.find("rotated"):]) if "rotated" in name else None
    return f"v{m.group(1)}" if m else "v1"


def assign_rectangles(ratio, rotated: dict, boxes):
    """For each rectangle, the rotated copy it was drawn on, the full angle and its score.

    Rectangles are stored in drawing order, so each copy (in the order of its version number) holds a run
    of consecutive rectangles; the runs and one multiple of 90 degrees per copy are those with the
    highest summed score. `rotated` maps names to (angle, fit). A file without a rotated copy is read
    unrotated if vessels lie across at least half of its rectangles; otherwise every angle is tried."""
    if rotated:
        cands = {n: [a + 90 * k for k in range(4)] for n, (a, _) in rotated.items()}
    elif np.median([across_score(_rect(ratio, b, 0.0)) for b in boxes]) > 0.6:
        cands = {"none": [0.0]}
    else:
        cands = {"none": [float(t) for t in range(0, 360, 2)]}
    names = sorted(cands, key=_version)
    score = {(n, th): np.array([across_score(_rect(ratio, b, th)) for b in boxes]) for n in names for th in cands[n]}
    best = {0: (0.0, [])}
    for n in names:
        new = {}
        for a, (s, runs) in best.items():
            for b in range(a, len(boxes) + 1):
                gain, th = (-0.2, None) if a == b else max((score[(n, t)][a:b].sum(), t) for t in cands[n])
                if b not in new or s + gain > new[b][0]:
                    new[b] = (s + gain, runs + ([(n, th, a, b)] if b > a else []))
        best = new
    return [(n, th, float(score[(n, th)][i])) for n, th, a, b in best[len(boxes)][1] for i in range(a, b)]


def arteriole_trace(asset_id: str, led_s: float, whisker: bool = False) -> dict:
    """The profile across the vessel in every kymograph rectangle, per frame, divided by the
    background (Gaussian blur of SD 50 pixels in x, y and time, SI Image Data Analysis)."""
    url, f = open_file(asset_id)
    names = list(f["acquisition"])
    raw = [n for n in names if "rotated" not in n]
    assert len(raw) == 1, raw
    dset = f["acquisition"][raw[0]]["data"]
    copies = {n: f["acquisition"][n]["data"] for n in names if n not in raw}
    probe = {n: np.concatenate([d[0:1], d[d.shape[0] // 2: d.shape[0] // 2 + 1]]) for n, d in copies.items()}
    rot = {n: recover_rotation(x[0]) for n, x in probe.items()}
    masks = f["processing/ophys/ImageSegmentation/PlaneSegmentation/image_mask"][:]
    boxes = []
    for m in masks:
        y, x = np.nonzero(m)
        boxes.append((int(y.min()), int(y.max()), int(x.min()), int(x.max())))

    def first(block):
        mean = block.astype(np.float32).mean(0)
        ratio = mean / ndimage.gaussian_filter(mean, 50)
        rects = []
        for i, (n, th, sc) in enumerate(assign_rectangles(ratio, rot, boxes)):
            bright, best = np.nan, None
            if n in probe and (probe[n][0] >= 2).sum() > 20:
                yy, xx = np.mgrid[:512, :512]
                overlap = []
                for k in range(4):                            # the chosen angle and the three other multiples of 90 degrees
                    turned = ndimage.map_coordinates(ratio, to_raw(yy, xx, th + 90 * k), order=1, mode="constant") > 1.5
                    overlap.append(float((turned & (probe[n][0] >= 2)).sum() / (turned | (probe[n][0] >= 2)).sum()))
                bright, best = overlap[0], int(np.argmax(overlap)) == 0
            rects.append({"rect": i, "copy": n, "arteriole": arteriole_label(n), "theta": th, "score": sc,
                          "corner_fit": rot[n][1] if n in rot else np.nan, "bright_overlap": bright, "bright_best": best})
        rows, slices, at = [], [], 0
        for r, b in zip(rects, boxes):
            y, x = np.mgrid[b[0] - PAD: b[1] + 1 + PAD, b[2]: b[3] + 1]
            ry, rx = to_raw(y, x, r["theta"])
            rows.append((ry, rx)); slices.append((at, at + len(y))); at += len(y)
        return {"rects": rects, "slices": slices, "W": _weights(rows, 512, 1), "Wb": _weights(rows, 64, 8),
                "ref": _whiten(_bin(mean[None], 4)[0]), "ratio0": _bin(ratio[None], 4)[0]}

    def reduce(block, ctx):
        b = block.astype(np.float32)
        prof = (ctx["W"] @ b.reshape(len(b), -1).T).T
        sh = np.array([_shift(ctx["ref"], x, 4) for x in _bin(b, 4)], dtype=np.float32)
        return np.concatenate([prof, sh, b.mean((1, 2))[:, None], _bin(b, 8).reshape(len(b), -1)], axis=1)

    out, ctx = read_movie(url, dset, reduce, first)
    k = ctx["W"].shape[0]
    prof, shift, mean, low = out[:, :k], out[:, k:k + 2], out[:, k + 2].astype(float), out[:, k + 3:]
    led = None if whisker else led_frames(mean, led_s)
    keep = np.ones(len(mean), bool)
    if led:
        keep[led[0]: led[1] + 1] = False
    blur = ndimage.gaussian_filter(low[keep].reshape(-1, 64, 64), (50, 50 / 8, 50 / 8))
    bg = np.empty_like(prof); bg[keep] = (ctx["Wb"] @ blur.reshape(len(blur), -1).T).T
    bg[~keep] = np.nan
    with np.errstate(invalid="ignore"):
        prof = np.where(prof > 0, prof / bg, np.nan)
    return {"rects": ctx["rects"], "boxes": boxes, "profiles": [prof[:, a:b] for a, b in ctx["slices"]],
            "shift": shift, "mean": mean, "led": led, "ratio0": ctx["ratio0"],
            "copies": {n: {"angle": rot[n][0], "fit": rot[n][1], "max": int(probe[n].max())} for n in copies},
            "session_id": f["general/session_id"][()].decode(), "frames": len(mean), "raw_name": raw[0],
            "first_chunk": float(out[:10, k + 2].sum())}


def _weights(rows, n, scale):
    """Sparse matrix that averages an n x n image, by bilinear interpolation, over the columns of each row."""
    data, ij, at = [], [], 0
    for ry, rx in rows:
        y, x = (ry + 0.5) / scale - 0.5, (rx + 0.5) / scale - 0.5
        ok = (ry >= 0) & (ry <= 511) & (rx >= 0) & (rx <= 511)
        y, x = np.clip(y, 0, n - 1.001), np.clip(x, 0, n - 1.001)
        count = np.maximum(ok.sum(1), 1)
        r = np.broadcast_to(np.arange(len(ry))[:, None], ry.shape)
        for oy in (0, 1):
            for ox in (0, 1):
                iy, ix = np.floor(y).astype(int), np.floor(x).astype(int)
                w = np.where(oy, y - iy, 1 - y + iy) * np.where(ox, x - ix, 1 - x + ix)
                full = ok.mean(1)[:, None] > 0.8
                data.append((w * ok * full / count[:, None]).ravel()); ij.append(((at + r).ravel(), ((iy + oy) * n + ix + ox).ravel()))
        at += len(ry)
    i, j = np.concatenate([a for a, _ in ij]), np.concatenate([b for _, b in ij])
    return sparse.csr_matrix((np.concatenate(data).astype(np.float32), (i, j)), shape=(at, n * n))


def _arteriole_job(job):
    path, asset_id, led_s, experiment = job
    return path, arteriole_trace(asset_id, led_s, experiment == "alb_whisker")


def load_arterioles(assets: pd.DataFrame) -> dict:
    """`arteriole_trace` for every row of `assets`, keyed by path, `PROCESSES` files at a time."""
    with ProcessPoolExecutor(PROCESSES) as ex:
        return dict(ex.map(_arteriole_job, zip(assets.path, assets.asset_id, assets.led_s, assets.experiment)))


def diameters(rec: dict, rect: int, level: str = "minmax") -> np.ndarray:
    """Diameter (pixels) per frame in one rectangle: the full width at half maximum of the profile across the
    vessel, read outward from the vessel's position in the mean profile, with linear interpolation.

    The window follows the frame's displacement along the profile, so a vessel that moves stays inside it.
    level: half maximum between the profile's minimum and maximum in the rectangle ("minmax"; the vessel sits
    on a bright background, so half of the maximum itself is never crossed)."""
    prof, r = rec["profiles"][rect], rec["rects"][rect]
    c, s = np.cos(np.deg2rad(r["theta"])), np.sin(np.deg2rad(r["theta"]))
    move = c * rec["shift"][:, 0] + s * rec["shift"][:, 1]
    move = np.clip(move - np.median(move[:10]), -PAD, PAD)
    n = prof.shape[1] - 2 * PAD
    rows = np.arange(PAD, PAD + n)
    pos = rows[None] + move[:, None]
    lo = np.clip(np.floor(pos).astype(int), 0, prof.shape[1] - 2)
    w = pos - lo
    i = np.arange(len(prof))[:, None]
    p = prof[i, lo] * (1 - w) + prof[i, lo + 1] * w
    if not np.isfinite(np.nanmean(p)):
        return np.full(len(p), np.nan)
    mean = np.nanmean(p, 0)
    peak = int(np.nanargmax(ndimage.uniform_filter1d(np.nan_to_num(mean, nan=np.nanmin(mean)), 5)))
    half = ((np.nanmax(p, 1) + np.nanmin(p, 1)) / 2)[:, None]
    below = p < half
    out = np.zeros(len(p))
    for side in (-1, 1):
        q = (p[:, peak::-1] if side < 0 else p[:, peak:])
        b = (below[:, peak::-1] if side < 0 else below[:, peak:])
        j = np.where(b.any(1), b.argmax(1), 0)
        k = np.arange(len(p))
        a1, a0 = q[k, j], q[k, np.maximum(j - 1, 0)]
        with np.errstate(invalid="ignore", divide="ignore"):
            e = j - (half[:, 0] - a1) / (a0 - a1)
        out += np.where(j > 0, e, np.nan)
    return out


def arteriole_table(recs: dict, assets: pd.DataFrame, min_valid=0.9, baseline="a", min_share=0.6):
    """One relative-diameter trace per arteriole and recording, and what was dropped (table, list).

    A rectangle is dropped when no vessel lies across it (the share of variance between its rows is below
    `min_share`; its rotated copy is missing or it was drawn on another), or when the vessel does not fall
    below half height on both sides in `min_valid` of the frames. Each rectangle's diameter is taken relative to its baseline (percent), smoothed with
    the paper's mean filter (20 frames at 5 mW, 5 at 1 mW; SI Image Data Analysis) and averaged over the
    rectangles of the arteriole."""
    meta = assets.set_index("path")
    rows, dropped = [], []
    for path, rec in recs.items():
        a = meta.loc[path]
        led = rec["led"]
        if a.experiment == "alb_whisker":
            on, off = LED_FRAME, LED_FRAME - 1
        else:
            on, off = led[:2] if led else (LED_FRAME, LED_FRAME + max(1, int(round(a.led_s * FPS))))
        keep = np.r_[0:on, off + 1:rec["frames"]]
        t = (keep - (off + 1)) / FPS
        filt = 5 if a.experiment == "alb_mild" else 20
        groups = {}
        for i, r in enumerate(rec["rects"]):
            d = diameters(rec, i)[keep]
            ok = np.isfinite(d).mean()
            share = r["score"] + (r["score"] <= 0)            # across_score takes 1 off when an end stays high
            if ok < min_valid or share < min_share:
                dropped.append({"path": path, "experiment": a.experiment, "rect": i, "arteriole": r["arteriole"],
                                "valid": ok, "share": share})
                continue
            d = pd.Series(d).interpolate(limit_direction="both").to_numpy()
            pre = t < 0 if baseline == "a" else (t < 0) & (t >= -30)
            y = (d / d[pre].mean() - 1) * 100
            groups.setdefault(r["arteriole"], []).append((ndimage.uniform_filter1d(y, filt, mode="nearest"), d[pre].mean()))
        for art, ys in groups.items():
            rows.append({"path": path, "experiment": a.experiment, "subject": a.subject, "group": a.group, "genotype": a.genotype,
                         "led_s": a.led_s, "field": a.recording, "arteriole": art, "n_rect": len(ys),
                         "width_px": np.mean([w for _, w in ys]), "t": t, "y": np.mean([y for y, _ in ys], 0)})
    return pd.DataFrame(rows), dropped


def art_measures(t, y, window: float) -> dict:
    """AUC, first dilation and maximum dilation rate of a relative-diameter trace (percent), in the first
    `window` s after the LED (38.6 s at 5 mW, 14 s at 1 mW; SI Image Data Analysis, Figure 2E).

    auc: sum over frames (unit reading a). The differential is that of the trace after a median filter of
    100 frames, per frame (unit reading a). The first dilation runs from the first positive differential
    to the first negative one ("duration"); frames where the median filter leaves the trace flat do not end it.
    "duration_strict" ends it at the first differential that is not positive. "rate_smooth" is the maximum
    after a median filter of 20 frames on the differential, as the SI applies to awake cAMP differentials."""
    w = (t >= 0) & (t < window)
    d = np.gradient(signal.medfilt(y, 101))
    dw = d[w]
    out = {"auc": y[w].sum(), "rate": dw.max(), "rate_smooth": signal.medfilt(d, 21)[w].max(), "peak": y[w].max(), "ttp": t[w][np.argmax(y[w])]}
    pos = np.flatnonzero(dw > 1e-9)
    if pos.size == 0:
        return {**out, "duration": 0.0, "duration_strict": 0.0}
    neg = np.flatnonzero(dw[pos[0]:] < -1e-9)
    flat = np.flatnonzero(dw[pos[0]:] <= 1e-9)
    n = len(dw) - pos[0]
    return {**out, "duration": (neg[0] if neg.size else n) / FPS, "duration_strict": (flat[0] if flat.size else n) / FPS}


# --------------------------------------------------------------------------------------- tests and checks

def vessel_similarity(a, b) -> float:
    """Highest cross-correlation, over shifts, of the vessel patterns of two first frames (binned 4 x 4):
    near 1 for two recordings of one mouse, about 0.1 to 0.2 for two mice."""
    def pattern(im):
        x = im / ndimage.gaussian_filter(im, 6) - 1
        x = x * np.outer(np.hanning(x.shape[0]), np.hanning(x.shape[1]))
        x = x - x.mean()
        return np.fft.rfft2(x / np.sqrt((x ** 2).sum()))
    return float(np.fft.irfft2(pattern(a) * np.conj(pattern(b)), s=a.shape).max())


def rm_mixed(d: pd.DataFrame, dv: str) -> dict:
    """Effect of recording with mouse as a random factor, for data that may miss recordings.

    F is that of the linear model with mouse and recording (the within-mouse F, equal to the
    repeated-measures ANOVA when nothing is missing, and to the REML mixed model with a random intercept
    up to the recovery of between-mouse information). Degrees of freedom are 3 and N - mice - 3, both
    multiplied by the Geisser-Greenhouse epsilon: the paper's printed df (1.823, 6.685; 1.012, 3.712) have the
    ratio 11/3 of N = 19 recordings of 5 mice. With missing recordings epsilon comes from the covariance of
    the recordings estimated by expectation-maximisation, limited to 1/3 to 1; p is also given for both limits."""
    w = d.pivot_table(index="subject", columns="recording", values=dv)
    x = w.to_numpy(float); ok = np.isfinite(x); n, k = x.shape
    m, r = np.nonzero(ok); y = x[ok]; N = len(y)
    M = (m[:, None] == np.arange(n)).astype(float); R = (r[:, None] == np.arange(1, k)).astype(float)
    rss = lambda X: ((y - X @ np.linalg.lstsq(X, y, rcond=None)[0]) ** 2).sum()
    full, null = rss(np.hstack([M, R])), rss(M)
    df1, df2 = k - 1, N - n - (k - 1)
    F = ((null - full) / df1) / (full / df2)
    mu, S = np.nanmean(x, 0), np.diag(np.nanvar(x, 0) + 1e-9)
    if ok.all():
        S = np.cov(x.T)
    else:
        for _ in range(500):
            fill, C = np.array(x), np.zeros((k, k))
            for i in range(n):
                o, u = ok[i], ~ok[i]
                if u.any():
                    B = S[np.ix_(u, o)] @ np.linalg.pinv(S[np.ix_(o, o)])
                    fill[i, u] = mu[u] + B @ (x[i, o] - mu[o])
                    C[np.ix_(u, u)] += S[np.ix_(u, u)] - B @ S[np.ix_(o, u)]
            mu, last = fill.mean(0), S
            S = ((fill - mu).T @ (fill - mu) + C) / n
            if np.abs(S - last).max() < 1e-9 * np.trace(S):
                break
    c = np.eye(k) - 1 / k
    A = c @ S @ c
    eps = float(np.clip(np.trace(A) ** 2 / ((k - 1) * (A ** 2).sum()), 1 / (k - 1), 1))
    p = lambda e: float(stats.f.sf(F, df1 * e, df2 * e))
    return {"F": float(F), "eps": eps, "df1": df1 * eps, "df2": df2 * eps, "p_GG": p(eps), "p_eps1": p(1.0),
            "p_eps_min": p(1 / (k - 1)), "N": N, "mice": n, "complete mice": int(ok.all(1).sum()),
            "rec means": " / ".join(f"{q:.1f}" for q in np.nanmean(x, 0))}


# --------------------------------------------------------------------------------------------- timing

def differential(y, awake: bool, arteriole: bool = False):
    """Differential of a mean trace (SI Image Data Analysis): median filter of 100 frames for arterioles, 20 for
    anesthetized cAMP and Ca2+, 50 on the trace and 20 on the differential for awake cAMP and Ca2+."""
    d = np.gradient(signal.medfilt(y, 101 if arteriole else 51 if awake else 21))
    return signal.medfilt(d, 21) if awake and not arteriole else d


def timing(t, signal_y, arteriole_y, awake: bool, window: float) -> dict:
    """Arteriole time-to-peak, signal time-to-peak and the delay between them, on normalized mean traces
    (s from the first frame after the LED). Delay readings of the claims header: a, between the peaks of the
    two differentials; b, between their onsets (first rise above zero after the LED); c, from the peak of
    the signal's differential to the onset of the arteriole's."""
    w = np.flatnonzero((t >= 0) & (t < window))
    ds, da = differential(signal_y, awake), differential(arteriole_y, awake, arteriole=True)
    first = lambda d: t[w[np.flatnonzero(d[w] > 1e-9)[0]]] if (d[w] > 1e-9).any() else np.nan
    ps, pa = t[w[np.argmax(ds[w])]], t[w[np.argmax(da[w])]]
    return {"ttp_art": t[w[np.argmax(arteriole_y[w])]], "ttp_signal": t[w[np.argmax(signal_y[w])]],
            "delay_a": pa - ps, "delay_b": first(da) - first(ds), "delay_c": first(da) - ps,
            "onset_art": first(da), "peak_dsignal": ps}


# -------------------------------------------------------------------------------------------- startle

SHOCKS = 36.0 + 60.0 * np.arange(6)      # s; read from the movement of the awake mice (notebook, startle section)


def startle_params(rec: dict, bleach: bool, filtered: bool, filt: int, fps: float) -> list[dict]:
    """Peak of dF/F0 (percent) after each of the six shocks, over the mean of the 30 s before it (SI: "after a
    30 s baseline"), and the time to fall to 20% of the peak. The peak is looked for until 5 s before the next
    shock. With `bleach`, a two-term exponential fitted to the time before the first shock and the last 2 min."""
    y = rec["traces"][MAIN_ROI].copy()
    t = np.arange(len(y)) / fps
    adjusted = y[:10].mean() - rec["blood"][(MAIN_ROI, MAIN_BLOOD)]
    if bleach:
        sel = (t < SHOCKS[0]) | (t >= t[-1] - 120)
        p, _ = optimize.curve_fit(exp2, t[sel] / 100, y[sel], p0=(y[0] - y[-1], -0.5, y[-1], -0.01), maxfev=20000)
        y = y - exp2(t / 100, *p)
    if filtered:
        y = signal.medfilt(y, filt + 1 - filt % 2)
    out = []
    for s in SHOCKS:
        pre, post = (t >= s - 30) & (t < s), np.flatnonzero((t >= s) & (t < s + 55))
        z = (y - y[pre].mean()) / adjusted * 100
        i = post[np.argmax(z[post])]
        low = np.flatnonzero((t > t[i]) & (t < s + 55) & (z < 0.2 * z[i]))
        out.append({"peak": z[i], "duration": (t[low[0]] if low.size else s + 55) - s})
    return out


# --------------------------------------------------------------------------- two-photon stacks and images

def load_images(assets: pd.DataFrame) -> dict:
    """The whole of the small files (two-photon stacks, single images), with their ROI outlines."""
    def one(row):
        _, f = open_file(row.asset_id)
        out = {"series": {k: f["acquisition"][k]["data"][:] for k in f["acquisition"]},
               "channels": f["general/optophysiology/ImagingPlane/optical_channel/description"][()].decode(),
               "rate": float(f["general/optophysiology/ImagingPlane/imaging_rate"][()]), "outlines": []}
        g = "processing/ophys/ImageSegmentation/PlaneSegmentation"
        if g in f and "pixel_mask" in f[g]:
            m, ix = f[g]["pixel_mask"][:], np.r_[0, f[g]["pixel_mask_index"][:]].astype(int)
            out["outlines"] = [np.c_[m["x"][a:b], m["y"][a:b]].astype(float) for a, b in zip(ix[:-1], ix[1:])]
        return row.path, out
    with ThreadPoolExecutor(6) as ex:
        return dict(ex.map(one, assets.itertuples()))


def twophoton_traces(rec: dict):
    """Per ROI, dF/F0 (percent) of channel A (607/70 nm, Pink Flamindo) and B (525/50 nm, GCaMP6f), on frames
    counted from the LED, and the dark frames. The ROI `pixel_mask` holds the corners of an outline, which is filled
    here. Both channels go dark while the LED is on, which marks it; F0 is the mean of the frames before it."""
    a, b = (rec["series"][k].reshape(len(rec["series"][k]), -1).astype(np.float32) for k in sorted(rec["series"]))
    dark = np.zeros(len(a), bool)
    for c in (a, b):
        m = c.mean(1)
        dark[25:50] |= m[25:50] < 0.985 * np.median(m[:25])
    k = np.flatnonzero(dark)
    on = k[-1]
    while dark[on - 1]:
        on -= 1
    off = k[-1]
    yy, xx = np.mgrid[:512, :512]
    pts = np.c_[xx.ravel(), yy.ravel()]
    out = []
    for poly in rec["outlines"]:
        m = Outline(poly).contains_points(pts)
        tr = []
        for c in (a, b):
            y = c[:, m].mean(1)
            f0 = y[:on][~dark[:on]].mean()
            d = (y / f0 - 1) * 100
            d[dark] = np.nan
            tr.append(np.r_[pd.Series(d[on - 30: on]).interpolate(limit_direction="both"), d[off + 1: off + 131]])
        out.append(np.array(tr))
    return np.array(out), k
