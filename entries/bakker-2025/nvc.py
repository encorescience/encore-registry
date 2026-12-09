"""Loading and measures for the widefield GCaMP and intrinsic optical imaging of dandiset 001210.

Bakker, Lesage, Vanni et al. (2025), Neurophotonics 12(S1), S14606,
doi:10.1117/1.nph.12.s1.s14606.

The dandiset holds, for two mice (M32, Sham; M34, CaCl) and the first acquisition (A1) only,
three NWB files each: the raw GCaMP fluorescence (`fluo_567`), the green (535 nm) and the red
(620 nm) reflectance, 512 x 512 pixels at 15 Hz, stored as one contiguous float32 array of shape
(512, 512, frames) with time last. The GCaMP file also holds the treadmill movement mask (1 = no
movement). Nothing processed is deposited (no HbO, HbR, corrected GCaMP, brain mask, atlas or
outlier masks), so every step from the raw frames is computed here. Files are streamed from the
archive at the pinned version with HTTP range requests on the contiguous array (one image row of
all frames, about 18 MB, per request); nothing is written to disk.

Array layout. The paper's code (DANDI_NWB_conversion.m, `permute(dat, [2, 3, 1])` after matnwb's
reversed read) gives MATLAB image(y, x, t) = file[x, y, t]. So axis 0 of the file is MATLAB's
second dimension (image columns) and axis 1 is MATLAB's first (image rows). "Strips" here are
blocks of axis 0.

Where the parameters come from (paper = the version of record; code = github.com/marl1bakker/
CaCl_P2 at commit ebeb6fe, the code the Methods link; umIT = github.com/LabeoTech/Umit at commit
a63c336, the package the code calls, the last commit before the paper's code commit):

- Hemodynamic correction (paper, Methods, "Hemodynamic correction": linear regression of the
  reflectance as in Valley et al.): umIT HemoCorrection.m as called in Umit_Pipeline_CaCl_GCaMP.m
  with {'Red','Green'} and no temporal filter: green and red smoothed per frame with a Gaussian
  of sigma 1 pixel (symmetric padding), each channel as (x - mean) / mean over time, and per pixel
  the regression of the fluorescence on [1, linear trend, red, green]; the residual is scaled
  back by the fluorescence mean.
- GCaMP normalisation and filtering (paper, Methods, "Normalization and filtering": low pass at
  3 Hz, normalised by its own low pass at 0.08 Hz). The code calls NormalisationFiltering with
  0.3 Hz in place of 0.08 Hz (Umit_Pipeline_CaCl_GCaMP.m, line 213). The Methods are followed for
  the main result (`LOW_METHODS`) and the code's value is a variant (`LOW_CODE_GCAMP`).
  Butterworth order 4, zero phase, as in umIT.
- HbO and HbR (paper, Methods, "Hemodynamic calculations": low pass 1 Hz, normalised by a low
  pass at 0.08 Hz, modified Beer-Lambert, baselines HbO 60 and HbR 40 uM): umIT HemoCompute.m and
  ioi_epsilon_pathlength.m ('Hillman' pathlength, HbT 100 uM, GCaMP filter set, camera CS2100M as
  the file's device says). HemoCompute normalises by a 1/120 Hz low pass in place of 0.08 Hz; the
  Methods are followed and the code's value is a variant (`LOW_CODE_HEMO`). The LED, filter and
  camera spectra (SysSpect.mat), the extinction coefficients and the pathlength table are read
  from umIT at the pinned commit when the module is used.
- Unfiltered signals (Figure 10; code fluo_nofilt in Umit_Pipeline_CaCl_GCaMP.m and
  HemoCompute_nofilt.m): corrected fluorescence over its time mean; reflectance over its time
  mean, then Beer-Lambert as above.
- Camera coregistration (paper, Methods, "Imaging": automatic coregistration of the first frames
  of the two cameras, checked by hand; code CorrectDichroic.m, a similarity transform of camera 2
  (red) onto camera 1 (green plus fluorescence), nearest-neighbour). Here: an integer translation
  from phase correlation of the means of the first 10 frames, as in CorrectDichroic.m. Taking a
  translation only is an assumption (the transform and the manual check are not deposited); the
  notebook prints the residual misfit.
- Brain mask. The code uses a mask drawn by hand in ROImanager (ROImasks_data.mat), which is not
  deposited. Assumption: the time-mean GCaMP fluorescence image thresholded at Otsu's level,
  largest connected component, holes filled (`brain_mask`). The notebook shows an eroded mask as a
  variant.
- Outlier frames (paper, Methods, "Movement and outlier removal"; code MakeOutlierMask.m): the
  brain-mean of GCaMP, HbO and HbR per frame more than 3 SD from its mean, in any of the three.
  The brain mean is taken over every 16th axis-0 line of the brain (`SUBSAMPLE_STEP`; about 5000
  pixels), not over every brain pixel, so that the frames are known before the full pass; this is
  a choice made here for memory and time.
- Outlier pixels (same passage; MakeOutlierMask.m): per frame (moved and outlier frames left out),
  `isoutlier(dat, 'median')` along each image dimension (more than 3 scaled MAD from the median
  of that image row or column); a pixel is dropped for a signal if flagged on 1000 frames or more,
  and from the curves unless it passes for all three. Along file axis 1 this is computed exactly;
  along file axis 0 the median and MAD per (axis-1 position, frame) are estimated from the same
  sampled lines, since the frames cannot be held whole in memory. The code variant uses the main
  reading's outlier pixels.
- Spontaneous activations (paper, Methods, "Neurovascular coupling"; code GetAverageCurves.m and
  NumberOfActivations.m): per pixel z-score over time (outlier frames, outlier pixels and pixels
  outside the brain set missing), z >= 1.95; each frame's binary map closed then opened with a
  3 x 3 neighbourhood (bwmorph 'close' then 'open'); onsets are frames above threshold and not in
  the previous frame; onsets in moved or outlier frames are dropped.
- Event-locked curves (GetAverageCurves.m): per pixel, the mean over its onsets of each signal from
  75 frames before to 150 after the onset (226 frames), onsets within 75 frames of the start or
  150 of the end left out; then the mean over pixels. The GCaMP curve of GCaMP-locked events uses
  the GCaMP with outlier frames missing (mean omitting them); other curves use the signals as they
  are. HbT = HbO + HbR.
- NVC parameters (GetSpecs in GetAverageCurves.m) on the whole-brain curves: `get_specs`.
- Matches (NumberOfActivations.m): per pixel with both kinds of onset, the fraction of GCaMP onsets
  with an HbO onset in the same or the next 30 frames (onsets with fewer than 30 frames left are
  skipped), and of HbO onsets with a GCaMP onset in the 30 frames before or the same frame
  (onsets in the first 30 frames skipped); the mean over pixels. Random onsets: per pixel the same
  number of frames drawn as round(rand * (N - 1)) + 1, duplicates collapsing, matched against the
  real onsets of the other signal.
"""

from __future__ import annotations

import io
import re
from concurrent.futures import ThreadPoolExecutor

import bottleneck as bn
import h5py
import numpy as np
import remfile
import requests
import scipy.fft
import scipy.io
from dandi.dandiapi import DandiAPIClient
from scipy import ndimage, signal
from skimage.filters import threshold_otsu

DANDISET_ID = "001210"
DANDISET_VERSION = "0.241111.1757"
CODE_URL = "https://github.com/marl1bakker/CaCl_P2"
CODE_COMMIT = "ebeb6fe0711dab42bd3fccc4dfdd55e50273c4e1"
UMIT_URL = "https://raw.githubusercontent.com/LabeoTech/Umit"
UMIT_COMMIT = "a63c336daacd5a92959aee65c5f837f025cc2d5d"

FS = 15.0                 # paper, Methods, "Imaging": 15 Hz per colour
HIGH_GCAMP = 3.0          # paper, "Normalization and filtering"
HIGH_HEMO = 1.0           # paper, "Hemodynamic calculations"
LOW_METHODS = 0.08        # paper, both passages
LOW_CODE_GCAMP = 0.3      # code, Umit_Pipeline_CaCl_GCaMP.m line 213 (variant)
LOW_CODE_HEMO = 1 / 120   # umIT HemoCompute.m (variant)
BASE_HBT, BASE_HBO, BASE_HBR = 100, 60, 40   # uM; paper and HemoCompute.m
Z_THRESHOLD = 1.95        # paper, "Neurovascular coupling"
OUTLIER_SD = 3            # MakeOutlierMask.m, isoutlier "mean" (3 SD)
PIXEL_OUTLIER_FRAMES = 1000   # paper and MakeOutlierMask.m
BEFORE, AFTER = 75, 150   # GetAverageCurves.m: 5 s before, 10 s after, at 15 Hz
WINDOW = BEFORE + AFTER + 1
MATCH_FRAMES = 30         # NumberOfActivations.m: imfreq * 2
SUBSAMPLE_STEP = 16       # lines for the outlier frames and the axis-0 median (see docstring)
STRIP = 16                # rows of axis 0 per block; a standard choice for memory and time
HALO = 4                  # rows added on each side for the spatial steps

SETTINGS = {
    "methods": dict(low_gcamp=LOW_METHODS, low_hemo=LOW_METHODS),
    "code": dict(low_gcamp=LOW_CODE_GCAMP, low_hemo=LOW_CODE_HEMO),
}


# ----------------------------------------------------------------------------- loading

def assets():
    """Per mouse: group, the three channels' URLs and array offsets, and the movement mask."""
    client = DandiAPIClient()
    ds = client.get_dandiset(DANDISET_ID, DANDISET_VERSION)
    mice = {}
    for a in sorted(ds.get_assets(), key=lambda a: a.path):
        url = a.get_content_url(follow_redirects=1, strip_query=True)
        with h5py.File(remfile.File(url), "r") as f:
            d = f["acquisition/1pInternal/data"]
            channel = f["general/optophysiology/imaging_plane/indicator"][0].decode()
            mouse = f["general/subject/subject_id"][()].decode()
            m = mice.setdefault(mouse, {"group": f["general/subject/description"][()].decode(),
                                        "sex": f["general/subject/sex"][()].decode(),
                                        "session_start": f["session_start_time"][0].decode()})
            m[channel] = {"url": url, "path": a.path, "offset": d.id.get_offset(), "shape": d.shape,
                          "dtype": d.dtype.str, "chunks": d.chunks, "compression": d.compression,
                          "identifier": f["identifier"][()].decode(),
                          "description": f["acquisition/1pInternal"].attrs["description"],
                          "rate": float(f["acquisition/1pInternal/starting_time"].attrs["rate"]),
                          "unit": f["acquisition/1pInternal/data"].attrs["unit"]}
            if "processing/behavior" in f:
                m["movmask"] = f["processing/behavior/Position/SpatialSeries/data"][:]
                m["movmask_unit"] = f["processing/behavior/Position/SpatialSeries/data"].attrs["unit"]
                m["movmask_description"] = f["processing/behavior"].attrs["description"]
    return mice


_session = requests.Session()
_session.mount("https://", requests.adapters.HTTPAdapter(pool_connections=16, pool_maxsize=16))


def read_rows(info, r0, r1, threads=12):
    """Rows r0..r1-1 of axis 0 of a contiguous (512, 512, T) float32 array, by range requests."""
    nx, ny, nt = info["shape"]
    row_bytes = ny * nt * 4
    out = np.empty((r1 - r0, ny, nt), dtype=np.float32)

    def get(i):
        start = info["offset"] + (r0 + i) * row_bytes
        for attempt in range(5):
            try:
                r = _session.get(info["url"], headers={"Range": f"bytes={start}-{start + row_bytes - 1}"},
                                 timeout=120)
                r.raise_for_status()
                if len(r.content) == row_bytes:
                    out[i] = np.frombuffer(r.content, dtype=info["dtype"]).reshape(ny, nt)
                    return
            except requests.RequestException:
                if attempt == 4:
                    raise
        raise IOError(f"short read at row {r0 + i}")

    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(get, range(r1 - r0)))
    return out


def strips(n, step=STRIP, halo=HALO):
    """(core start, core end, read start, read end) blocks of axis 0."""
    for s in range(0, n, step):
        e = min(n, s + step)
        yield s, e, max(0, s - halo), min(n, e + halo)


# ----------------------------------------------------------------------------- pass 1: images

def mean_images(mouse):
    """Time-mean and first-10-frame mean images of each channel (file layout, axis 0 first)."""
    out = {}
    for ch in ("GCaMP", "Green", "Red"):
        info = mouse[ch]
        nx, ny, nt = info["shape"]
        full, first = np.empty((nx, ny)), np.empty((nx, ny))
        for s, e, _, _ in strips(nx, step=32, halo=0):
            block = read_rows(info, s, e)
            full[s:e] = block.mean(axis=2, dtype=np.float64)
            first[s:e] = block[:, :, :10].mean(axis=2)
            del block
        out[ch] = {"mean": full, "first10": first}
    return out


def _highpass_log(a, sigma=8):
    a = np.log(a)
    return a - ndimage.gaussian_filter(a, sigma)


def camera_shift(images, search=64):
    """Integer translation of camera 2 (red) onto camera 1 (green), from the means of the first 10
    frames (CorrectDichroic.m registers these), on log images high-passed with a Gaussian of 8
    pixels so that the vessels, not the illumination profiles, are matched: the translation with
    the highest correlation over the central 256 x 256 pixels, within +-`search` pixels.

    Returns (shift, correlation at the shift, correlation without a shift), with
    red_registered[x, y] = red[x - shift[0], y - shift[1]].
    """
    c1 = _highpass_log(images["Green"]["first10"])
    c2 = _highpass_log(images["Red"]["first10"])
    lo, hi = 128, 384
    a = c1[lo:hi, lo:hi].ravel()
    a = (a - a.mean()) / a.std()

    def corr(dx, dy):
        b = c2[lo - dx:hi - dx, lo - dy:hi - dy].ravel()
        return float(np.dot(a, b - b.mean()) / (b.std() * a.size))
    best = max((corr(dx, dy), dx, dy) for dx in range(-search, search + 1)
               for dy in range(-search, search + 1))
    return (best[1], best[2]), best[0], corr(0, 0)


def brain_mask(mean_gcamp, valid):
    """Assumed brain mask (main reading): Otsu threshold of the time-mean GCaMP image, largest
    connected component, holes filled. It keeps the bright centre of the window."""
    m = (mean_gcamp > threshold_otsu(mean_gcamp[valid])) & valid
    lab, n = ndimage.label(m)
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    m = lab == (1 + int(np.argmax(sizes)))
    return ndimage.binary_fill_holes(m) & valid


def brain_mask_expanded(mean_gcamp, valid, grow=20):
    """Variant: the main mask grown by `grow` pixels, within the Otsu threshold of the log image."""
    img = np.log(mean_gcamp)
    wide = img > threshold_otsu(img[valid])
    return ndimage.binary_dilation(brain_mask(mean_gcamp, valid), iterations=grow) & wide & valid


def shift_valid(shape, shift):
    """Pixels whose shifted red source lies inside the image."""
    nx, ny = shape
    dx, dy = int(shift[0]), int(shift[1])
    v = np.zeros(shape, bool)
    v[max(0, dx):nx + min(0, dx), max(0, dy):ny + min(0, dy)] = True
    return v


def read_red(info, s, e, shift):
    """Rows s..e-1 of the red channel after the integer camera shift (edges repeat)."""
    nx = info["shape"][0]
    dx, dy = int(shift[0]), int(shift[1])
    src = np.clip(np.arange(s, e) - dx, 0, nx - 1)
    lo, hi = src.min(), src.max() + 1
    block = read_rows(info, lo, hi)[src - lo]
    if dy:
        block = np.roll(block, dy, axis=1)
        if dy > 0:
            block[:, :dy] = block[:, dy:dy + 1]
        else:
            block[:, dy:] = block[:, dy - 1:dy]
    return block


# ----------------------------------------------------------------------------- optics (umIT)

def _umit_file(path):
    r = requests.get(f"{UMIT_URL}/{UMIT_COMMIT}/{path}", timeout=60)
    r.raise_for_status()
    return r.content


def _matlab_table(text, start_pattern, ncol):
    block = text[re.search(start_pattern, text).end():]
    block = block[:block.index("]")]
    block = re.sub(r"%[^\n]*", "", block).replace("...", " ")
    nums = np.array([float(v) for v in re.findall(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", block)])
    return nums.reshape(-1, ncol)


def epsilon_pathlength():
    """umIT ioi_epsilon_pathlength('Hillman', 100, 60, 40, GCaMP filters, camera CS2100M).

    Rows red, green (yellow unused); columns HbO, HbR; in 1/M (epsilon times pathlength).
    """
    spect = scipy.io.loadmat(io.BytesIO(_umit_file("IOIAnalysis/SystemOpticalParams/SysSpect.mat")))
    ext_text = _umit_file("IOIAnalysis/SubScripts/ioi_get_extinctions.m").decode("latin-1")
    path_text = _umit_file("IOIAnalysis/SubScripts/ioi_path_length_factor.m").decode("latin-1")
    lam = np.linspace(400, 700, 301)
    ext = _matlab_table(ext_text, r"\nE\s*=\s*\[", 3)
    ext_hbo = np.interp(lam, ext[:, 0], ext[:, 1] * 2.303)
    ext_hbr = np.interp(lam, ext[:, 0], ext[:, 2] * 2.303)
    hill = _matlab_table(path_text, r"Ext\.Hillman\s*=\s*\[", 2)
    pathlength = np.interp(lam, hill[:, 0], hill[:, 1] / 10)
    lp = spect["FF01496LP"].ravel()
    camera = spect["ThorQLux"].ravel()
    c_tot = BASE_HBT * 1e-6
    chbo = BASE_HBO / BASE_HBT * c_tot * np.arange(0.85, 1.151, 0.1)
    chbr = BASE_HBR / BASE_HBT * c_tot * np.arange(0.85, 1.151, 0.1)
    A = np.zeros((2, 2))
    for i, led in enumerate(("Red", "Green")):
        c_led = spect[led].ravel() * lp * lp   # excitation and emission both 'GCaMP' in umIT
        ihbo = np.array([np.sum(camera * c_led * np.exp(-pathlength * c * ext_hbo)) for c in chbo])
        ihbr = np.array([np.sum(camera * c_led * np.exp(-pathlength * c * ext_hbr)) for c in chbr])
        A[i, 0] = np.polyfit(chbo, -np.log(ihbo / np.median(ihbo)), 1)[0]
        A[i, 1] = np.polyfit(chbr, -np.log(ihbr / np.median(ihbr)), 1)[0]
    return A


# ----------------------------------------------------------------------------- processing

THREADS = 4   # the runner's CPUs; filtering and the regression release the GIL


def _sos(cut):
    return signal.butter(4, cut, btype="low", fs=FS, output="sos")


def _chunked(fn, x, chunk=1024):
    """Apply `fn` to (pixels, T) chunks of x (..., T) in threads; float32 output of x's shape."""
    x2 = x.reshape(-1, x.shape[-1])
    out = np.empty(x2.shape, np.float32)

    def run(a):
        out[a:a + chunk] = fn(x2[a:a + chunk])
    with ThreadPoolExecutor(THREADS) as ex:
        list(ex.map(run, range(0, x2.shape[0], chunk)))
    return out.reshape(x.shape)


def lowpass(x, cut):
    """Zero-phase Butterworth low pass of order 4 (umIT: fdesign.lowpass('N,F3dB', 4, ...) and
    filtfilt), along time."""
    sos = _sos(cut)
    return _chunked(lambda c: signal.sosfiltfilt(sos, c, axis=-1), x)


def hemo_correct(F, G, R):
    """umIT HemoCorrection with red and green, no temporal filter. Arrays (rows, 512, T)."""
    def prep(x):
        x = ndimage.gaussian_filter(x, sigma=(1, 1, 0), mode="reflect", truncate=2.0)
        m = x.mean(axis=2, keepdims=True)
        x -= m
        x /= m
        return x
    g, r = prep(G), prep(R)
    mF = F.mean(axis=2, keepdims=True)
    nt = F.shape[2]
    trend = np.linspace(0, 1, nt, dtype=np.float32)
    f2 = ((F - mF) / mF).reshape(-1, nt)
    g2, r2 = g.reshape(-1, nt), r.reshape(-1, nt)
    out = np.empty_like(f2)

    def run(a):
        b = slice(a, a + 512)
        n = f2[b].shape[0]
        X = np.stack([np.ones((n, nt), np.float32), np.broadcast_to(trend, (n, nt)), r2[b], g2[b]], axis=1)
        XtX = np.matmul(X, X.transpose(0, 2, 1)).astype(np.float64)
        Xty = np.matmul(X, f2[b][..., None]).astype(np.float64)
        beta = np.linalg.solve(XtX, Xty).astype(np.float32)
        out[b] = f2[b] - np.matmul(beta.transpose(0, 2, 1), X)[:, 0]
    with ThreadPoolExecutor(THREADS) as ex:
        list(ex.map(run, range(0, f2.shape[0], 512)))
    return (out.reshape(F.shape) * mF + mF).astype(np.float32)


def beer_lambert(od_red, od_green, A):
    """HbO, HbR (uM) from the optical densities, pinv of epsilon-pathlength (HemoCompute.m)."""
    Ainv = np.linalg.pinv(A)
    hbo = (Ainv[0, 0] * od_red + Ainv[0, 1] * od_green) * 1e6
    hbr = (Ainv[1, 0] * od_red + Ainv[1, 1] * od_green) * 1e6
    return hbo.astype(np.float32), hbr.astype(np.float32)


class Block:
    """The raw channels of a block of rows and the signals derived from them.

    `base()` gives the corrected fluorescence and the 3 Hz (GCaMP) and 1 Hz (green, red) low
    passes, shared by both settings; `setting(name)` the GCaMP dF/F, HbO and HbR of a setting;
    `nofilt()` the unfiltered ones.
    """

    def __init__(self, F, G, R, A):
        self.A = A
        self.Fc = hemo_correct(F, G, R)
        del F
        self.G, self.R = G, R
        self.lpF = lowpass(self.Fc, HIGH_GCAMP)
        self.lpG = lowpass(G, HIGH_HEMO)
        self.lpR = lowpass(R, HIGH_HEMO)

    def setting(self, name):
        p = SETTINGS[name]
        gcamp = self.lpF / lowpass(self.Fc, p["low_gcamp"])

        def od(x):
            tmp = lowpass(x, p["low_hemo"])
            np.maximum(tmp, x.min(), out=tmp)   # HemoCompute.m: tmp(tmp < min(Red(:))) = min(Red(:))
            return -np.log(x / tmp)
        hbo, hbr = beer_lambert(od(self.lpR), od(self.lpG), A=self.A)
        return {"gcamp": gcamp.astype(np.float32), "hbo": hbo, "hbr": hbr}

    def nofilt(self):
        gcamp = self.Fc / self.Fc.mean(axis=2, keepdims=True)
        od_r = -np.log(self.R / self.R.mean(axis=2, keepdims=True))
        od_g = -np.log(self.G / self.G.mean(axis=2, keepdims=True))
        hbo, hbr = beer_lambert(od_r, od_g, A=self.A)
        return {"gcamp": gcamp.astype(np.float32), "hbo": hbo, "hbr": hbr}


def read_block(mouse, s, e):
    """Rows s..e-1 of the three channels, red shifted, cropped to the brain's columns."""
    c = slice(*mouse["cols"])
    F = np.ascontiguousarray(read_rows(mouse["GCaMP"], s, e)[:, c])
    G = np.ascontiguousarray(read_rows(mouse["Green"], s, e)[:, c])
    R = np.ascontiguousarray(read_red(mouse["Red"], s, e, mouse["shift"])[:, c])
    return F, G, R


def prefetched(mouse, blocks):
    """Yield (block, raw channels), reading the next block while the current one is processed."""
    with ThreadPoolExecutor(1) as ex:
        fut = None
        for k, b in enumerate(blocks):
            raw = fut.result() if fut is not None else read_block(mouse, b[2], b[3])
            fut = ex.submit(read_block, mouse, blocks[k + 1][2], blocks[k + 1][3]) if k + 1 < len(blocks) else None
            yield b, raw
            del raw


# ----------------------------------------------------------------------------- outliers

def isoutlier_mean(x, nsd=OUTLIER_SD):
    return np.abs(x - np.nanmean(x)) > nsd * np.nanstd(x, ddof=1)


def _median_mad0(a):
    med = bn.nanmedian(a, axis=0)[None]
    return med, 1.4826 * bn.nanmedian(np.abs(a - med), axis=0)[None]


def median_mad(x, axis):
    """Median and scaled MAD (MATLAB isoutlier 'median') along axis 0 or 1 of (rows, cols, T),
    ignoring NaN; the reduced axis is kept with length 1."""
    if axis == 0:
        return _median_mad0(x)
    with ThreadPoolExecutor(THREADS) as ex:
        parts = list(ex.map(_median_mad0, list(x)))
    return np.stack([p[0] for p in parts]), np.stack([p[1] for p in parts])


# ----------------------------------------------------------------------------- events

def _shift_or(a, axis, fill):
    """3-wide OR (dilation) or AND (erosion, fill=True) along `axis`, by shifted copies."""
    out = a.copy()
    op = np.logical_and if fill else np.logical_or
    lo = [slice(None)] * a.ndim
    hi = [slice(None)] * a.ndim
    lo[axis], hi[axis] = slice(0, -1), slice(1, None)
    op(out[tuple(lo)], a[tuple(hi)], out=out[tuple(lo)])
    op(out[tuple(hi)], a[tuple(lo)], out=out[tuple(hi)])
    return out   # at the array edge each pixel keeps its own value (MATLAB pads erosion with 1)


def dilate3(a):
    return _shift_or(_shift_or(a, 0, False), 1, False)


def erode3(a):
    return _shift_or(_shift_or(a, 0, True), 1, True)


def close_open(a):
    """bwmorph(bwmorph(a, 'close', inf), 'open', inf) on each frame of (rows, cols, T): closing
    and opening are idempotent, so one 3 x 3 closing and one 3 x 3 opening."""
    a = erode3(dilate3(a))
    return dilate3(erode3(a))


def detect_onsets(x, valid_pixels, outlier_frames):
    """Onset frames of z >= 1.95 per pixel (GetAverageCurves.m), before the movement mask.

    `x` (rows, 512, T); `valid_pixels` (rows, 512) brain and not an outlier pixel for this signal;
    `outlier_frames` (T,) True for outlier frames (set missing before the z-score).
    """
    d = x.copy()
    d[:, :, outlier_frames] = np.nan
    d[~valid_pixels] = np.nan
    with np.errstate(invalid="ignore", divide="ignore"):
        mu = np.nanmean(d, axis=2, keepdims=True)
        sd = np.nanstd(d, axis=2, ddof=1, keepdims=True)
        above = (d - mu) / sd >= Z_THRESHOLD
    del d
    above = close_open(above)
    onset = np.zeros_like(above)
    onset[:, :, 1:] = above[:, :, 1:] & ~above[:, :, :-1]
    return onset


def locked_curves(onsets, sig, nfft):
    """Per pixel mean of `sig` (pixels, T) from -75 to +150 frames around each onset (omit NaN).

    Onsets (pixels, T) within 75 frames of the start or 150 of the end are left out first.
    Returns (pixels, 226) with NaN for pixels without onsets.
    """
    nt = onsets.shape[1]
    E = onsets.copy()
    E[:, :BEFORE] = False
    E[:, nt - AFTER - 1:] = False
    keep = E.any(axis=1)
    out = np.full((onsets.shape[0], WINDOW), np.nan, np.float32)
    if not keep.any():
        return out
    idx = np.flatnonzero(keep)
    for a in range(0, len(idx), 2048):
        rows = idx[a:a + 2048]
        e = E[rows].astype(np.float32)
        s = sig[rows]
        v = np.isfinite(s).astype(np.float32)
        s = np.where(np.isfinite(s), s, 0).astype(np.float32)
        fe = np.conj(scipy.fft.rfft(e, nfft, axis=1))
        num = scipy.fft.irfft(fe * scipy.fft.rfft(s, nfft, axis=1), nfft, axis=1)
        cnt = scipy.fft.irfft(fe * scipy.fft.rfft(v, nfft, axis=1), nfft, axis=1)
        lags = np.r_[np.arange(nfft - BEFORE, nfft), np.arange(0, AFTER + 1)]
        num, cnt = num[:, lags], np.rint(cnt[:, lags])
        with np.errstate(invalid="ignore", divide="ignore"):
            out[rows] = np.where(cnt > 0, num / cnt, np.nan)
    return out


def _cumsum0(on):
    c = np.zeros((on.shape[0], on.shape[1] + 1), np.int32)
    np.cumsum(on, axis=1, dtype=np.int32, out=c[:, 1:])
    return c


def _fractions(rows, cols, nt, other_cum, follow, n_pix, both):
    """Fraction per pixel of tested onsets (rows, cols; 0-based frames) that have an onset of the
    other signal in the 30 frames after (follow=True) or before (follow=False), the onset frame
    included. Onsets without a full 2 s window are not tested (NumberOfActivations.m)."""
    if follow:
        ok = cols + 1 + MATCH_FRAMES <= nt
        hit = other_cum[rows, np.minimum(cols + MATCH_FRAMES + 1, nt)] - other_cum[rows, cols] > 0
    else:
        ok = cols - MATCH_FRAMES >= 0
        hit = other_cum[rows, cols + 1] - other_cum[rows, np.maximum(cols - MATCH_FRAMES, 0)] > 0
    n = np.bincount(rows[ok], minlength=n_pix)
    m = np.bincount(rows[ok & hit], minlength=n_pix)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(both & (n > 0), m / n, np.nan)


def match_fractions(g_on, h_on):
    """NumberOfActivations.m: per pixel with both kinds of onset, the fraction of GCaMP onsets
    followed by an HbO onset, and of HbO onsets preceded by a GCaMP onset (NaN where undefined)."""
    nt = g_on.shape[1]
    both = g_on.any(axis=1) & h_on.any(axis=1)
    rg, cg_ = np.nonzero(g_on)
    rh, chh = np.nonzero(h_on)
    fg = _fractions(rg, cg_, nt, _cumsum0(h_on), True, g_on.shape[0], both)
    fh = _fractions(rh, chh, nt, _cumsum0(g_on), False, g_on.shape[0], both)
    return fg, fh


def random_times(on, rng):
    """NumberOfActivations.m type 'random': per pixel as many frames as it has onsets, drawn as
    round(rand * (N - 1)) + 1 (1-based), duplicates collapsing. Returns (rows, 0-based frames)."""
    nt = on.shape[1]
    rows = np.repeat(np.arange(on.shape[0]), on.sum(axis=1))
    cols = np.rint(rng.random(rows.size) * (nt - 1)).astype(np.int64)
    hit = np.zeros(on.shape[0] * nt, bool)
    hit[rows.astype(np.int64) * nt + cols] = True
    key = np.flatnonzero(hit)
    return key // nt, key % nt


# ----------------------------------------------------------------------------- parameters

def _first_peak(x, start):
    """findpeaks(x(start:end)) first peak index (0-based in x), as MATLAB findpeaks."""
    p, _ = signal.find_peaks(x[start:])
    return start + p[0] if len(p) else None


def _islocalmin(x):
    m = np.zeros(len(x), bool)
    m[1:-1] = (x[1:-1] < x[:-2]) & (x[1:-1] <= x[2:]) | (x[1:-1] <= x[:-2]) & (x[1:-1] < x[2:])
    return m


def get_specs(fluo, hbo, hbr, hbo_locked=False):
    """GetSpecs of GetAverageCurves.m on 226-frame curves (0-based; detection frame at 75).

    MATLAB's `timebefore` (75, 1-based) is index 74 here.
    """
    tb = BEFORE - 1
    if hbo_locked:
        ih = _first_peak(hbo, tb)
        pf, _ = signal.find_peaks(fluo[:ih + 1])
        iF = pf[-1]
    else:
        iF = _first_peak(fluo, tb)
        ih = _first_peak(hbo, iF)
    out = {"gcamp_peak_frame": iF, "hbo_peak_frame": ih,
           "gcamp_peak": fluo[iF], "hbo_peak": hbo[ih]}

    def dips(x, ipk):
        d = _islocalmin(x)
        before = np.flatnonzero(d[:ipk + 1])
        ib = before[-1] if len(before) else 0
        after = np.flatnonzero(d[ib + 1:])
        ia = ib + 1 + after[0] if len(after) else len(x) - 1
        return ib, ia
    ib, ia = dips(fluo, iF)
    out.update(gcamp_dip_before=fluo[ib], gcamp_dip_after=fluo[ia], gcamp_dip_before_frame=ib,
               gcamp_dip_after_frame=ia)
    ib, ia = dips(hbo, ih)
    out.update(hbo_dip_before=hbo[ib], hbo_dip_after=hbo[ia])
    ir = _first_peak(hbr, iF)
    ib, ia = dips(hbr, ir)
    out.update(hbr_peak=hbr[ir], hbr_peak_frame=ir, hbr_dip_before=hbr[ib], hbr_dip_after=hbr[ia])
    out["delay_s"] = (ih - iF) / FS
    out["response_strength"] = hbo[ih] / ((fluo[iF] - 1) * 100)
    out["gcamp_increase"] = fluo[iF] - out["gcamp_dip_before"]
    out["hbo_increase"] = hbo[ih] - out["hbo_dip_before"]
    out["hbr_decrease"] = out["hbr_peak"] - out["hbr_dip_after"]
    out["strength_increase"] = out["hbo_increase"] / out["gcamp_increase"]
    return out


# ----------------------------------------------------------------------------- the passes

def prepare(mouse):
    """Pass 1: mean images, camera shift, masks. Adds them to `mouse`."""
    images = mean_images(mouse)
    shift, r_shift, r_none = camera_shift(images)
    nx, ny, _ = mouse["GCaMP"]["shape"]
    valid = shift_valid((nx, ny), shift)
    mouse.update(images=images, shift=shift, shift_r=r_shift, shift_r_none=r_none, valid=valid,
                 mask=brain_mask(images["GCaMP"]["mean"], valid),
                 mask_wide=brain_mask_expanded(images["GCaMP"]["mean"], valid))
    cols = np.flatnonzero(mouse["mask_wide"].any(axis=0))
    mouse["cols"] = (max(0, cols[0] - HALO), min(ny, cols[-1] + 1 + HALO))
    return mouse


def frame_pass(mouse, A, lines=None):
    """Pass 2, on every SUBSAMPLE_STEP-th axis-0 line inside the wide mask (each read with 2 rows
    on either side for the spatial smoothing): per frame the mean over those lines' brain pixels
    of GCaMP, HbO and HbR under both settings (for the outlier frames), and the methods-setting
    signals of the lines (for the axis-0 median of the pixel-outlier rule)."""
    nx, _, nt = mouse["GCaMP"]["shape"]
    c = slice(*mouse["cols"])
    mask, wide = mouse["mask"][:, c], mouse["mask_wide"][:, c]
    ny = mask.shape[1]
    if lines is None:
        lines = [l for l in range(SUBSAMPLE_STEP // 2, nx, SUBSAMPLE_STEP) if wide[l].any()]
    sums = {(s, k): np.zeros(nt) for s in SETTINGS for k in ("gcamp", "hbo", "hbr")}
    count = 0
    sub = {k: np.full((len(lines), ny, nt), np.nan, np.float32) for k in ("gcamp", "hbo", "hbr")}
    blocks = [(l, l + 1, max(0, l - 2), min(nx, l + 3)) for l in lines]
    for i, ((l, _, rs, re_), raw) in enumerate(prefetched(mouse, blocks)):
        blk = Block(*raw, A)
        del raw
        count += mask[l].sum()
        for name in SETTINGS:
            sig = blk.setting(name)
            for k in ("gcamp", "hbo", "hbr"):
                x = sig[k][l - rs]
                sums[(name, k)] += x[mask[l]].sum(axis=0, dtype=np.float64)
                if name == "methods":
                    v = x.copy()
                    v[~wide[l]] = np.nan
                    sub[k][i] = v
        del blk, sig
    means = {key: v / count for key, v in sums.items()}
    outlier = {name: isoutlier_mean(means[(name, "gcamp")]) | isoutlier_mean(means[(name, "hbo")])
               | isoutlier_mean(means[(name, "hbr")]) for name in SETTINGS}
    return {"lines": lines, "pixels": int(count), "brain_means": means, "outlier_frames": outlier,
            "line_signals": sub}


def axis0_median(frames, moving):
    """Median and scaled MAD over the sampled lines, per axis-1 position and frame, with moved
    and outlier frames left out (they are not counted)."""
    out = {}
    for k, x in frames["line_signals"].items():
        out[k] = median_mad(x, axis=0)
        out[k] = (out[k][0][0], out[k][1][0])
    return out


def event_pass(mouse, A, frames, seeds, n_random=10, strip_rows=None):
    """Pass 3: outlier pixels, onsets, event-locked curves, counts and matches.

    `frames` is the result of `frame_pass`; `seeds` the random seeds for the random matches.
    Returns sums over the pixels of each mask, so that whole-brain means can be formed, and the
    per-pixel maps of outlier counts and onsets.
    """
    nx, ny_full, nt = mouse["GCaMP"]["shape"]
    c = slice(*mouse["cols"])
    mask, wide = mouse["mask"][:, c], mouse["mask_wide"][:, c]
    ny = mask.shape[1]
    moving = mouse["movmask"][:nt] == 0
    med0 = axis0_median(frames, moving)
    nfft = scipy.fft.next_fast_len(nt + WINDOW)
    rngs = {sd: np.random.default_rng(sd) for sd in seeds}
    res = {"pixel_outlier_count": {k: np.zeros((nx, ny), np.int32) for k in ("gcamp", "hbo", "hbr")},
           "onset_map": {}, "curves": {}, "match": {}, "random_match": {}, "pixels_kept": {}}
    for name in SETTINGS:
        for k in ("gcamp", "hbo"):
            res["onset_map"][(name, k)] = np.zeros((nx, ny), np.int32)
    blocks = [b for b in strips(nx) if wide[b[0]:b[1]].any()]
    if strip_rows is not None:
        blocks = [b for b in blocks if b[0] in strip_rows]

    def add_curves(set_name, on, sigs, pix, sel):
        for k, x in sigs.items():
            c = locked_curves(on, x, nfft)
            for m in ("mask", "wide"):
                cm = c[pix[m][sel]]
                acc = res["curves"].setdefault((set_name, k, m), [np.zeros(WINDOW), np.zeros(WINDOW)])
                acc[0] += np.nansum(cm, axis=0)
                acc[1] += np.isfinite(cm).sum(axis=0)

    def add_match(key, f, pix, sel, store):
        for m in ("mask", "wide"):
            fm = f[pix[m][sel]]
            acc = store.setdefault(key + (m,), [0.0, 0])
            acc[0] += np.nansum(fm)
            acc[1] += int(np.isfinite(fm).sum())

    for (s, e, rs, re_), raw in prefetched(mouse, blocks):
        blk = Block(*raw, A)
        del raw
        w = wide[rs:re_]
        core = slice(s - rs, e - rs)
        flat = lambda x: x[core].reshape(-1, nt)[sel]
        onsets = {}
        for name in ("methods", "code", "nofilt"):
            sig = blk.nofilt() if name == "nofilt" else blk.setting(name)
            if name == "methods":
                # outlier pixels (MakeOutlierMask.m), with moved and outlier frames left out
                drop = moving | frames["outlier_frames"]["methods"]
                ok = {}
                for k in ("gcamp", "hbo", "hbr"):
                    x = sig[k].copy()
                    x[~w] = np.nan
                    x[:, :, drop] = np.nan
                    m1, d1 = median_mad(x, axis=1)
                    flag = np.abs(x - m1) > 3 * d1
                    m0, d0 = med0[k]
                    flag |= np.abs(x - m0[None]) > 3 * d0[None]
                    cnt = flag.sum(axis=2, dtype=np.int32)
                    del x, flag, m1, d1
                    res["pixel_outlier_count"][k][s:e] = cnt[core]
                    ok[k] = cnt < PIXEL_OUTLIER_FRAMES
                all_ok = ok["gcamp"] & ok["hbo"] & ok["hbr"]
                pix = {"mask": (mask[s:e] & all_ok[core]).ravel(), "wide": (wide[s:e] & all_ok[core]).ravel()}
                sel = pix["wide"]
                for m in ("mask", "wide"):
                    res["pixels_kept"][m] = res["pixels_kept"].get(m, 0) + int(pix[m].sum())
            if name in SETTINGS:
                of = frames["outlier_frames"][name]
                keep = ~(moving | of)
                for k in ("gcamp", "hbo"):
                    on = detect_onsets(sig[k], w & ok[k], of)[core]
                    on = on.reshape(-1, nt)[sel] & keep
                    onsets[(name, k)] = on
                    tmp = np.zeros(pix["wide"].size, np.int32)
                    tmp[sel] = on.sum(axis=1)
                    res["onset_map"][(name, k)][s:e] = tmp.reshape(e - s, ny)
            if name == "methods":
                add_curves("gcamp_locked", onsets[("methods", "gcamp")],
                           {"gcamp": _nan_frames(flat(sig["gcamp"]), frames["outlier_frames"]["methods"]),
                            "hbo": flat(sig["hbo"]), "hbr": flat(sig["hbr"])}, pix, sel)
                add_curves("hbo_locked", onsets[("methods", "hbo")],
                           {"gcamp": flat(sig["gcamp"]), "hbo": flat(sig["hbo"]), "hbr": flat(sig["hbr"])}, pix, sel)
            elif name == "code":
                add_curves("code_gcamp_locked", onsets[("code", "gcamp")],
                           {"gcamp": _nan_frames(flat(sig["gcamp"]), frames["outlier_frames"]["code"]),
                            "hbo": flat(sig["hbo"]), "hbr": flat(sig["hbr"])}, pix, sel)
            else:
                add_curves("nofilt_gcamp_locked", onsets[("methods", "gcamp")],
                           {"gcamp": flat(sig["gcamp"]), "hbo": flat(sig["hbo"]), "hbr": flat(sig["hbr"])}, pix, sel)
            del sig
        del blk
        # matches, real and random (NumberOfActivations.m)
        for name in SETTINGS:
            g, h = onsets[(name, "gcamp")], onsets[(name, "hbo")]
            fg, fh = match_fractions(g, h)
            add_match((name, "gcamp_followed"), fg, pix, sel, res["match"])
            add_match((name, "hbo_preceded"), fh, pix, sel, res["match"])
            both = g.any(axis=1) & h.any(axis=1)
            ch_, cg_ = _cumsum0(h), _cumsum0(g)
            for sd in seeds:
                for draw in range(n_random):
                    r_, c_ = random_times(g, rngs[sd])
                    fg = _fractions(r_, c_, nt, ch_, True, g.shape[0], both)
                    r_, c_ = random_times(h, rngs[sd])
                    fh = _fractions(r_, c_, nt, cg_, False, g.shape[0], both)
                    add_match((name, sd, draw, "gcamp_followed"), fg, pix, sel, res["random_match"])
                    add_match((name, sd, draw, "hbo_preceded"), fh, pix, sel, res["random_match"])
            del ch_, cg_
        del onsets
    for maps in (res["pixel_outlier_count"], res["onset_map"]):
        for k, v in maps.items():
            full = np.zeros((nx, ny_full), np.int32)
            full[:, c] = v
            maps[k] = full
    res["curves"] = {k: v[0] / v[1] for k, v in res["curves"].items()}
    res["match"] = {k: v[0] / v[1] for k, v in res["match"].items()}
    res["random_match"] = {k: v[0] / v[1] for k, v in res["random_match"].items()}
    return res


def _nan_frames(x, frames_mask):
    x = x.copy()
    x[:, frames_mask] = np.nan
    return x


def run_mouse(mouse, A, seeds, n_random=10):
    """All three passes for one mouse; returns the mouse (with masks) and the results, with timings."""
    import resource
    import time
    t0 = time.time()
    prepare(mouse)
    t1 = time.time()
    frames = frame_pass(mouse, A)
    t2 = time.time()
    res = event_pass(mouse, A, frames, seeds, n_random=n_random)
    t3 = time.time()
    frames.pop("line_signals")
    res["frames"] = frames
    res["timing_s"] = {"images": t1 - t0, "frames": t2 - t1, "events": t3 - t2}
    res["peak_memory_gb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6
    return res
