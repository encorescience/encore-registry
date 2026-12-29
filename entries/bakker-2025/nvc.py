"""Loading and measures for Bakker et al. (2025) on DANDI:001210.

The dandiset holds, per mouse, three raw image series of one acquisition (A1): GCaMP
fluorescence and green reflectance (camera 1) and red reflectance (camera 2), 512 x 512 pixels
at 15 Hz, stored as one contiguous float32 array (rows, columns, frames), and a binary movement
series from the treadmill. Everything else (coregistration of the cameras, hemodynamic
correction, filtering, HbO and HbR, the brain mask) is computed here from the raw frames.

Where each parameter comes from:

- Sampling rate 15 Hz and 512 x 512 pixels: the files, as the paper (Methods, Imaging) states.
- Coregistration of camera 2 (red) to camera 1: the paper (Methods, Imaging) "The two cameras had
  a slight offset, which was corrected through an automatic coregistration of the first frame
  captured by each camera". Here a translation found by phase correlation of the gradient
  magnitude of the mean images (an assumption: the paper does not give the method; the
  residual is checked in the notebook).
- Hemodynamic correction: the paper (Methods, Hemodynamic correction) "the same approach described
  by Valley et al., in which a linear regression of the reflectance is used to remove the bulk of
  the interference". Here, per pixel, the fluorescence (over its mean) is regressed on the green
  and red reflectance (over their means) with an intercept, and divided by the fit (an
  assumption on the exact form; the umIT code that does it is not public in the paper's repository).
- GCaMP dF/F: the paper (Methods, Normalization and filtering) "A lowpass filter (cutting frequency
  at 3 Hz) is first applied ... we then normalized it by its own low-frequency content (lowpass
  filter with cutting frequency at 0.08 Hz)". HbO and HbR: (Methods, Hemodynamic calculations) "A
  lowpass filter of 1 Hz was applied to the green and red channels, after which it was normalized
  by a lowpass filter at 0.08 Hz". The filters are 4th-order Butterworth, applied forwards and
  backwards (an assumption; the paper gives no order or type). Variants with 2nd- and 8th-order
  Butterworth applied forwards and backwards, and 4th-order applied forwards only, are computed
  for the event counts of Figure 8 in a block of the image at full resolution; the 4th-order
  filters applied forwards only are also run over the whole brain (signals _c), for the
  event-locked curves and the event counts.
- Modified Beer-Lambert law: the paper cites it (and Valley et al.) without coefficients.
  Extinction coefficients are Prahl's tabulation for haemoglobin at 535 and 620 nm, the LED
  wavelengths (single wavelengths, not the LED spectra: an assumption), and the differential
  pathlengths are assumed values (0.04 cm at 535 nm, 0.4 cm at 620 nm); the notebook shows a
  variant with equal pathlengths. Prahl's coefficients are decadic, so the absorbance is
  -log10(R/R0). Output in uM. The baselines of 60 and 40 uM that the paper
  gives do not enter the change in concentration computed this way.
- Spontaneous events, z >= 1.95, closing then opening of each frame's binary map, onset frames,
  the exclusion of onsets in moved or outlier frames and within 5 s of the start or 10 s of
  the end, the window of 5 s before to 10 s after an onset, outlier frames (> 3 SD of the
  brain mean) and outlier pixels (spatial outlier on 1000 frames or more): the claims file's
  common method (its opening comment, from the paper's Methods and code).
- Pixel grid: every second pixel in each dimension (256 x 256), a choice made here to fit the
  run's memory and time; each analysed pixel's time series is the file's own. The morphology
  then acts on this grid (a deviation, with a variant without it for the event counts).
- Brain mask: the dandiset holds none. Pixels whose mean GCaMP fluorescence is above 30% of the
  99th percentile of the image, never saturated in any channel, eroded by 5 grid pixels, and
  the largest connected component (an assumption; the paper's mask is not public).
"""
import numpy as np
import requests
import h5py
import remfile
from concurrent.futures import ThreadPoolExecutor
from scipy import ndimage, signal

DANDISET = "001210"
VERSION = "0.241111.1757"
API = "https://api.dandiarchive.org/api"
FS = 15.0
STEP = 2  # analyse every second pixel in each dimension
PRE, POST = 75, 150  # 5 s before, 10 s after (frames)
SATURATION = 65535

FILES = {
    "M32": {"gcamp": "sub-M32/sub-M32_behavior+ophys.nwb",
            "green": "sub-M32/sub-M32_obj-ur4tf4_ophys.nwb",
            "red": "sub-M32/sub-M32_obj-92ofwt_ophys.nwb"},
    "M34": {"gcamp": "sub-M34/sub-M34_behavior+ophys.nwb",
            "green": "sub-M34/sub-M34_obj-1ic7vxb_ophys.nwb",
            "red": "sub-M34/sub-M34_obj-1deugk4_ophys.nwb"},
}

# Prahl's tabulation (https://omlc.org/spectra/hemoglobin/summary.html), molar extinction in
# cm-1 M-1; 535 nm is the mean of the 534 and 536 nm rows.
EPS = {"HbO": {535: (46924 + 49752) / 2, 620: 942.0},
       "HbR": {535: (42088 + 43592) / 2, 620: 6509.6}}
# Differential pathlengths (cm): assumed values of the order of Monte Carlo estimates for
# rodent cortex, not taken from the paper, which gives none (variant: equal pathlengths).
PATHLENGTH_CM = {535: 0.04, 620: 0.4}
EQUAL_PATHLENGTH_CM = {535: 0.1, 620: 0.1}

_session = requests.Session()


def list_assets():
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=100"
    return requests.get(url, timeout=60).json()["results"]


def asset_url(path):
    """S3 URL of an asset of the pinned version."""
    r = requests.get(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/",
                     params={"path": path}, timeout=60).json()["results"]
    aid = [a for a in r if a["path"] == path][0]["asset_id"]
    return requests.get(f"{API}/assets/{aid}/download/", allow_redirects=False,
                        timeout=60).headers["Location"]


def open_nwb(path):
    return h5py.File(remfile.File(asset_url(path)), "r")


class Series:
    """The image series of one file, read by rows with parallel byte-range requests.

    The array is contiguous and uncompressed (checked in __init__), so row r of the
    (rows, columns, frames) array is one block of bytes.
    """

    def __init__(self, path):
        self.url = asset_url(path)
        f = h5py.File(remfile.File(self.url), "r")
        d = f["acquisition/1pInternal/data"]
        assert d.chunks is None and d.compression is None and d.dtype == np.float32
        self.offset = d.id.get_offset()
        self.shape = d.shape
        self.description = d.parent.attrs["description"]
        self._check = d[3, 100, :50]
        f.close()
        assert np.array_equal(self._check, self.rows([3])[0, 100, :50])

    def rows(self, idx):
        nb = self.shape[1] * self.shape[2] * 4

        def get(r):
            a = self.offset + int(r) * nb
            for _ in range(6):
                try:
                    b = _session.get(self.url, headers={"Range": f"bytes={a}-{a + nb - 1}"},
                                     timeout=120).content
                    if len(b) == nb:
                        return np.frombuffer(b, "<f4").reshape(self.shape[1], self.shape[2])
                except requests.RequestException:
                    pass
            raise IOError(f"row {r} of {self.url}")

        with ThreadPoolExecutor(16) as ex:
            return np.stack(list(ex.map(get, idx)))


def movement(mouse):
    """Treadmill series (1 = no movement, 0 = movement, as the file's description says)."""
    with open_nwb(FILES[mouse]["gcamp"]) as f:
        return f["processing/behavior/Position/SpatialSeries/data"][:]


def mean_images(series, rows=None, block=32):
    """Temporal mean and maximum of every pixel of the given rows (all rows by default)."""
    rows = np.arange(series.shape[0]) if rows is None else np.asarray(rows)
    mean = np.zeros((len(rows), series.shape[1]), "f4")
    mx = np.zeros_like(mean)
    for i in range(0, len(rows), block):
        x = series.rows(rows[i:i + block])
        mean[i:i + block] = x.mean(-1)
        mx[i:i + block] = x.max(-1)
    return mean, mx


def _edges(img):
    lg = np.log(np.maximum(img, 1))
    return np.hypot(ndimage.sobel(lg, 0), ndimage.sobel(lg, 1))


def find_shift(ref, mov):
    """Integer translation (rows, cols) that maps mov onto ref, by phase correlation of the
    gradient magnitude. Returns the shift and the peak height."""
    a, b = _edges(ref), _edges(mov)
    a, b = a - a.mean(), b - b.mean()
    F = np.fft.fft2(a) * np.conj(np.fft.fft2(b))
    c = np.fft.ifft2(F / (np.abs(F) + 1e-12)).real
    i = np.unravel_index(np.argmax(c), c.shape)
    return tuple(int(x if x < s // 2 else x - s) for x, s in zip(i, c.shape)), float(c.max())


def shifted(img, shift):
    """img moved by shift (rows, cols), as np.roll but with zeros where nothing moves in."""
    out = np.zeros_like(img)
    dy, dx = shift
    H, W = img.shape
    out[max(dy, 0):H + min(dy, 0), max(dx, 0):W + min(dx, 0)] = \
        img[max(-dy, 0):H + min(-dy, 0), max(-dx, 0):W + min(-dx, 0)]
    return out


def brain_mask(mean_gcamp, saturated, mean_red_shifted, frac=0.3, erode=5):
    """Brain mask on the analysis grid (assumption, see module docstring). Pixels must also be
    lit in the red image moved onto camera 1."""
    m = (mean_gcamp > frac * np.percentile(mean_gcamp, 99)) & ~saturated
    m &= mean_red_shifted > frac * np.percentile(mean_red_shifted, 99)
    m = ndimage.binary_fill_holes(m)
    m = ndimage.binary_erosion(m, iterations=erode)
    lab, n = ndimage.label(m)
    if n > 1:
        sizes = ndimage.sum(m, lab, range(1, n + 1))
        m = lab == (1 + int(np.argmax(sizes)))
    return m


def _lowpass(x, fc, order=4, zero_phase=True):
    sos = signal.butter(order, fc / (FS / 2), output="sos")
    if zero_phase:
        return signal.sosfiltfilt(sos, x, axis=-1)
    zi = signal.sosfilt_zi(sos)[:, None, :] * x[..., :1].reshape(1, -1, 1)  # start at steady state
    return signal.sosfilt(sos, x.reshape(-1, x.shape[-1]), axis=-1,
                          zi=zi)[0].reshape(x.shape)


# Filter variants for the event counts: (order, applied forwards and backwards)
FILTER_VARIANTS = {"o2": (2, True), "o8": (8, True), "causal": (4, False)}


def beer_lambert(dA_green, dA_red, pathlength=None):
    """Changes in HbO and HbR (uM) from changes in absorbance -log10(R/R0) at 535 and 620 nm
    (Prahl's coefficients are decadic)."""
    L = PATHLENGTH_CM if pathlength is None else pathlength
    E = np.array([[EPS["HbO"][535] * L[535], EPS["HbR"][535] * L[535]],
                  [EPS["HbO"][620] * L[620], EPS["HbR"][620] * L[620]]])
    inv = np.linalg.inv(E) * 1e6  # M -> uM
    hbo = inv[0, 0] * dA_green + inv[0, 1] * dA_red
    hbr = inv[1, 0] * dA_green + inv[1, 1] * dA_red
    return hbo, hbr


def signals(F, G, R, variants=False, filters=False):
    """Corrected GCaMP dF/F, HbO and HbR of the pixels in F, G, R (pixels x frames, float64);
    with variants, the variants of process_mouse; with filters, GCaMP without the hemodynamic
    correction and GCaMP and HbO under the filter variants of FILTER_VARIANTS."""
    out = {}
    # hemodynamic correction: regress F/mean on [1, G/mean, R/mean], divide by the fit
    f = F / F.mean(1, keepdims=True)
    g = G / G.mean(1, keepdims=True)
    r = R / R.mean(1, keepdims=True)
    X = np.stack([np.ones_like(g), g, r], -1)  # n, T, 3
    XtX = np.einsum("ntk,ntl->nkl", X, X)
    Xty = np.einsum("ntk,nt->nk", X, f)
    beta = np.linalg.solve(XtX + 1e-9 * np.eye(3), Xty[..., None])[..., 0]
    fit = np.einsum("ntk,nk->nt", X, beta)
    corr = f / fit
    slow = _lowpass(corr, 0.08)
    out["gcamp"] = _lowpass(corr, 3.0) / slow - 1
    gs, rs = _lowpass(G, 0.08), _lowpass(R, 0.08)
    dAg, dAr = -np.log10(_lowpass(G, 1.0) / gs), -np.log10(_lowpass(R, 1.0) / rs)
    out["hbo"], out["hbr"] = beer_lambert(dAg, dAr)
    if filters:
        out["gcamp_uc"] = _lowpass(f, 3.0) / _lowpass(f, 0.08) - 1
        for v, (order, zp) in FILTER_VARIANTS.items():
            sl = _lowpass(corr, 0.08, order, zp)
            out["gcamp_" + v] = _lowpass(corr, 3.0, order, zp) / sl - 1
            gs_, rs_ = _lowpass(G, 0.08, order, zp), _lowpass(R, 0.08, order, zp)
            out["hbo_" + v] = beer_lambert(-np.log10(_lowpass(G, 1.0, order, zp) / gs_),
                                           -np.log10(_lowpass(R, 1.0, order, zp) / rs_))[0]
    if not variants:
        return out
    out["gcamp_nf"] = corr / slow - 1
    out["hbo_nf"], out["hbr_nf"] = beer_lambert(-np.log10(G / gs), -np.log10(R / rs))
    out["gcamp_raw"] = corr / corr.mean(1, keepdims=True) - 1
    out["hbo_raw"], out["hbr_raw"] = beer_lambert(-np.log10(G / G.mean(1, keepdims=True)),
                                                  -np.log10(R / R.mean(1, keepdims=True)))
    out["gcamp_uc"] = _lowpass(f, 3.0) / _lowpass(f, 0.08) - 1
    out["hbo_L"], out["hbr_L"] = beer_lambert(dAg, dAr, EQUAL_PATHLENGTH_CM)
    # the same filters applied forwards only
    out["gcamp_c"] = _lowpass(corr, 3.0, zero_phase=False) / _lowpass(corr, 0.08, zero_phase=False) - 1
    out["hbo_c"], out["hbr_c"] = beer_lambert(
        -np.log10(_lowpass(G, 1.0, zero_phase=False) / _lowpass(G, 0.08, zero_phase=False)),
        -np.log10(_lowpass(R, 1.0, zero_phase=False) / _lowpass(R, 0.08, zero_phase=False)))
    return out


SIGNALS = ["gcamp", "hbo", "hbr", "gcamp_nf", "hbo_nf", "hbr_nf", "gcamp_raw", "hbo_raw",
           "hbr_raw", "gcamp_uc", "hbo_L", "hbr_L", "gcamp_c", "hbo_c", "hbr_c"]


def process_mouse(mouse, shift, mask, rows_grid, block=8):
    """Read the three series of a mouse and return, for the mask pixels of the analysis grid,
    the filtered GCaMP dF/F, HbO and HbR (float16, pixels x frames) and variants: without the 3 Hz
    and 1 Hz low-pass (_nf); without any filter or slow normalisation, divided by the mean only
    (_raw); GCaMP without the hemodynamic correction (gcamp_uc); HbO and HbR with equal
    pathlengths at both wavelengths (hbo_L, hbr_L); with the filters applied forwards only (_c).

    shift: (rows, cols) translation of the red image onto the green one.
    rows_grid: the image rows of the analysis grid; columns are every STEP-th column.
    """
    ser = {c: Series(p) for c, p in FILES[mouse].items()}
    T = ser["gcamp"].shape[2]
    npix = int(mask.sum())
    out = {k: np.zeros((npix, T), np.float16) for k in SIGNALS}
    k0 = 0
    dy, dx = shift
    ncol = ser["gcamp"].shape[1]
    cols = np.arange(0, ncol, STEP)
    cols_red = np.clip(cols - dx, 0, ncol - 1)
    for i in range(0, len(rows_grid), block):
        rr = rows_grid[i:i + block]
        mrows = mask[i:i + block]
        if not mrows.any():
            continue
        F = ser["gcamp"].rows(rr)[:, cols][mrows].astype(np.float64)
        G = ser["green"].rows(rr)[:, cols][mrows].astype(np.float64)
        rr_red = np.clip(rr - dy, 0, ser["red"].shape[0] - 1)
        R = ser["red"].rows(rr_red)[:, cols_red][mrows].astype(np.float64)
        n = F.shape[0]
        for k, v in signals(F, G, R, variants=True).items():
            out[k][k0:k0 + n] = v
        k0 += n
    return out


def full_resolution_block(mouse, shift, y0, x0, size=(64, 128)):
    """GCaMP dF/F and HbO (float16, pixels x frames) of every pixel of a block of the image at
    full resolution, rows y0 to y0 + size[0] and columns x0 to x0 + size[1] of camera 1, with
    GCaMP without the hemodynamic correction and GCaMP and HbO under the filter variants."""
    ser = {c: Series(p) for c, p in FILES[mouse].items()}
    dy, dx = shift
    H, W = size
    rr = np.arange(y0, y0 + H)
    cols = np.arange(x0, x0 + W)
    cols_red = np.clip(cols - dx, 0, ser["red"].shape[1] - 1)
    out = {}
    for i in range(0, H, 8):
        r8 = rr[i:i + 8]
        F = ser["gcamp"].rows(r8)[:, cols].reshape(-1, ser["gcamp"].shape[2]).astype(np.float64)
        G = ser["green"].rows(r8)[:, cols].reshape(-1, ser["gcamp"].shape[2]).astype(np.float64)
        R = ser["red"].rows(np.clip(r8 - dy, 0, ser["red"].shape[0] - 1))[:, cols_red]
        R = R.reshape(-1, ser["gcamp"].shape[2]).astype(np.float64)
        for k, v in signals(F, G, R, filters=True).items():
            if k != "hbr":
                out.setdefault(k, []).append(v.astype(np.float16))
    return {k: np.concatenate(v) for k, v in out.items()}


def outlier_frames(x_mean):
    """Frames where the brain mean departs more than 3 SD from its mean (isoutlier 'mean')."""
    return np.abs(x_mean - x_mean.mean()) > 3 * x_mean.std()


def outlier_pixels(x, chunk=500, limit=1000):
    """Pixels that are spatial outliers (scaled median rule, 3 scaled MAD) on `limit` frames or
    more. x: pixels x frames."""
    count = np.zeros(x.shape[0], int)
    for t0 in range(0, x.shape[1], chunk):
        v = x[:, t0:t0 + chunk].astype(np.float32)
        med = np.median(v, 0)
        mad = 1.4826 * np.median(np.abs(v - med), 0)
        count += (np.abs(v - med) > 3 * mad).sum(1)
    return count >= limit


def grid_maps(values, mask):
    """Scatter pixel x frame values back to (frames, rows, cols) maps of the grid."""
    T = values.shape[1]
    m = np.zeros((T,) + mask.shape, values.dtype)
    m[:, mask] = values.T
    return m


def detect_onsets(x, mask, keep_pixels, bad_frames, edge_ok, z_thr=1.95, morphology=True,
                  return_above=False):
    """Onsets of spontaneous events per pixel (common method).

    x: pixels x frames (mask pixels); keep_pixels: bool per pixel (not outlier); bad_frames:
    frames excluded from the z-score (outlier frames); edge_ok: frames where an onset may count
    (not moved, not outlier, >= 5 s from the start and 10 s from the end).
    Returns a bool array pixels x frames of onsets (False for dropped pixels), and with
    return_above also the map of frames above the threshold after the morphology.
    """
    good = ~bad_frames
    above = np.zeros(x.shape, bool)
    for p0 in range(0, x.shape[0], 2000):  # in chunks of pixels, to limit memory
        v = x[p0:p0 + 2000].astype(np.float32)
        mu = v[:, good].mean(1, keepdims=True)
        sd = v[:, good].std(1, keepdims=True)
        above[p0:p0 + 2000] = (v - mu) / sd >= z_thr
    above[:, bad_frames] = False
    above[~keep_pixels] = False
    if morphology:
        st = np.ones((3, 3), bool)
        grid = np.zeros(mask.shape, bool)
        for t in range(above.shape[1]):
            grid[:] = False
            grid[mask] = above[:, t]
            g = ndimage.binary_opening(ndimage.binary_closing(grid, st), st)
            above[:, t] = g[mask]
        above[~keep_pixels] = False
    on = above.copy()
    on[:, 1:] &= ~above[:, :-1]
    on[:, ~edge_ok] = False
    return (on, above) if return_above else on


def event_curves(onsets, signals, chunk=2000):
    """Per-pixel mean of each signal from PRE frames before to POST frames after each onset.

    Returns dict of arrays pixels x (PRE+POST+1) (NaN for pixels without onsets) and the
    number of onsets per pixel."""
    T = onsets.shape[1]
    L = int(2 ** np.ceil(np.log2(T + PRE + POST + 1)))
    n = onsets.sum(1)
    res = {k: np.full((onsets.shape[0], PRE + POST + 1), np.nan, np.float32) for k in signals}
    for p0 in range(0, onsets.shape[0], chunk):
        O = np.fft.rfft(onsets[p0:p0 + chunk].astype(np.float32), L, axis=1)
        nn = n[p0:p0 + chunk]
        for k, x in signals.items():
            X = np.fft.rfft(x[p0:p0 + chunk].astype(np.float32), L, axis=1)
            c = np.fft.irfft(np.conj(O) * X, L, axis=1)  # c[lag] = sum_t on[t] x[t+lag]
            lags = np.r_[np.arange(L - PRE, L), np.arange(0, POST + 1)]
            with np.errstate(invalid="ignore", divide="ignore"):
                res[k][p0:p0 + chunk] = c[:, lags] / nn[:, None]
    for k in res:
        res[k][n == 0] = np.nan
    return res, n


def local_maxima(x):
    """Indices i with x[i-1] < x[i] >= x[i+1] (a plateau counts at its first sample)."""
    i = np.arange(1, len(x) - 1)
    return i[(x[i] > x[i - 1]) & (x[i] >= x[i + 1])]


def local_minima(x):
    return local_maxima(-np.asarray(x))


def first_max_from(x, start):
    m = local_maxima(x)
    m = m[m >= start]
    return int(m[0]) if len(m) else None


def match_fraction(a, b, after=True, win=30):
    """Fraction of onsets in a (bool pixels x frames) with an onset of b in the same frame or
    the next `win` frames (after=True) or the `win` frames before (after=False). Onsets of a
    without a full window inside the recording are skipped (the claim's criterion). Per pixel;
    NaN for pixels without onsets in a or b."""
    T = a.shape[1]
    frac = np.full(a.shape[0], np.nan)
    for p in range(a.shape[0]):
        t = np.flatnonzero(a[p])
        t = t[t + win <= T - 1] if after else t[t - win >= 0]
        if len(t) == 0 or not b[p].any():
            continue
        if after:
            lo, hi = t, np.minimum(t + win, T - 1)
        else:
            lo, hi = np.maximum(t - win, 0), t
        cb = np.concatenate([[0], np.cumsum(b[p], dtype=np.int32)])
        frac[p] = np.mean(cb[hi + 1] - cb[lo] > 0)
    return frac


def chance_fraction(b, after=True, win=30):
    """Per pixel, the fraction of frames t with a full window whose window (t to t + win, or
    t - win to t) holds an onset of b: the expected value of match_fraction for one frame drawn
    uniformly. NaN for pixels without onsets in b."""
    T = b.shape[1]
    t = np.arange(win, T) if not after else np.arange(0, T - win)
    lo, hi = (t, t + win) if after else (t - win, t)
    out = np.empty(b.shape[0])
    for p0 in range(0, b.shape[0], 1000):  # in chunks of pixels, to limit memory
        bb = b[p0:p0 + 1000]
        cb = np.zeros((bb.shape[0], T + 1), np.int32)
        np.cumsum(bb, 1, out=cb[:, 1:])
        out[p0:p0 + 1000] = np.mean(cb[:, hi + 1] - cb[:, lo] > 0, 1)
    out[~b.any(1)] = np.nan
    return out


def residual_alignment(green, red_shifted, block=128, step=64, margin=32):
    """Residual translation (rows, cols) of the moved red image against the green one in blocks
    of `block` pixels every `step` pixels; returns the shifts and the block corners."""
    H, W = green.shape
    out = {}
    for y in range(margin, H - block - margin + 1, step):
        for x in range(margin, W - block - margin + 1, step):
            out[(y, x)] = find_shift(green[y:y + block, x:x + block],
                                     red_shifted[y:y + block, x:x + block])[0]
    return out


def random_onsets(counts, T, rng):
    """Per pixel, `count` frames drawn uniformly over the recording, duplicates collapsing
    (NumberOfActivations.m type 'random', round(rand*(N-1))+1)."""
    out = np.zeros((len(counts), T), bool)
    for p, c in enumerate(counts):
        if c:
            out[p, np.round(rng.random(c) * (T - 1)).astype(int)] = True
    return out


def brain_means(x, chunk=4000):
    """Mean over pixels of each frame (pixels x frames, in chunks to limit memory)."""
    acc = np.zeros(x.shape[1])
    for p0 in range(0, x.shape[0], chunk):
        acc += x[p0:p0 + chunk].astype(np.float64).sum(0)
    return acc / x.shape[0]


def aligned_pixels(alignment, mask, block=128, step=64, tol=2):
    """Mask pixels of the grid in the central step x step tile of a block whose residual
    translation is at most `tol` pixels in rows and columns (below the 3 pixels beyond which the
    paper redid a coregistration by hand; Methods, Regions of interest)."""
    full = np.zeros((mask.shape[0] * STEP, mask.shape[1] * STEP), bool)
    c0 = (block - step) // 2
    for (y, x), (dy, dx) in alignment.items():
        if max(abs(dy), abs(dx)) <= tol:
            full[y + c0:y + c0 + step, x + c0:x + c0 + step] = True
    return full[::STEP, ::STEP][mask]


def analyse_mouse(mouse):
    """The whole pipeline for one mouse: coregistration, mask, signals, frame and pixel
    exclusions, onsets of GCaMP and HbO events and the whole-brain event-locked curves.
    Returns a dict of compact results (curves are means over the pixels with events)."""
    ser = {c: Series(p) for c, p in FILES[mouse].items()}
    rows = np.arange(0, ser["gcamp"].shape[0], STEP)
    g, gmax = mean_images(ser["green"])
    r, rmax = mean_images(ser["red"])
    f, fmax = mean_images(ser["gcamp"], rows=rows)
    shift, peak = find_shift(g, r)
    rs, rsmax = shifted(r, shift), shifted(rmax, shift)
    sat = (gmax[::STEP, ::STEP] >= SATURATION) | (rsmax[::STEP, ::STEP] >= SATURATION) \
        | (fmax[:, ::STEP] >= SATURATION)
    mask = brain_mask(f[:, ::STEP], sat, rs[::STEP, ::STEP])
    alignment = residual_alignment(g, rs)
    X = process_mouse(mouse, shift, mask, rows)
    T = X["gcamp"].shape[1]
    mv = movement(mouse)
    moved = mv[:T] == 0
    means = {k: brain_means(X[k]) for k in ("gcamp", "hbo", "hbr")}
    of = {k: outlier_frames(v) for k, v in means.items()}
    bad = of["gcamp"] | of["hbo"] | of["hbr"]
    op = {k: outlier_pixels(X[k]) for k in ("gcamp", "hbo", "hbr")}
    keep = ~(op["gcamp"] | op["hbo"] | op["hbr"])
    edge = np.zeros(T, bool)
    edge[PRE:T - POST] = True
    ok = edge & ~moved & ~bad
    on, above = {}, {}
    on["gcamp"], above["gcamp"] = detect_onsets(X["gcamp"], mask, keep, bad, ok, return_above=True)
    on["hbo"], above["hbo"] = detect_onsets(X["hbo"], mask, keep, bad, ok, return_above=True)
    on["gcamp_nomorph"] = detect_onsets(X["gcamp"], mask, keep, bad, ok, morphology=False)
    on["hbo_nomorph"] = detect_onsets(X["hbo"], mask, keep, bad, ok, morphology=False)
    on["hbo_L"] = detect_onsets(X["hbo_L"], mask, keep, bad, ok)
    on["gcamp_uc"] = detect_onsets(X["gcamp_uc"], mask, keep, bad, ok)
    # filters applied forwards only, with the frame and pixel exclusions of the main signals
    on["gcamp_c"] = detect_onsets(X["gcamp_c"], mask, keep, bad, ok)
    on["hbo_c"] = detect_onsets(X["hbo_c"], mask, keep, bad, ok)
    # the reading "followed by the HbO timecourse reaching the detection threshold": any frame
    # above the threshold in the window, not only an onset (and the same for "preceded")
    threshold_reading = {
        "followed": match_fraction(on["gcamp"], above["hbo"], after=True),
        "preceded": match_fraction(on["hbo"], above["gcamp"], after=False),
        "chance_followed": chance_fraction(above["hbo"], after=True),
        "chance_preceded": chance_fraction(above["gcamp"], after=False)}
    del above
    curves = {}
    for lock, keys in (("gcamp", ["gcamp", "hbo", "hbr", "gcamp_nf", "hbo_nf", "hbr_nf",
                                  "gcamp_raw", "hbo_raw", "hbr_raw", "gcamp_uc", "hbo_L",
                                  "hbr_L"]),
                       ("hbo", ["gcamp", "hbo", "hbr"]),
                       ("hbo_L", ["gcamp", "hbo_L", "hbr_L"]),
                       ("gcamp_c", ["gcamp_c", "hbo_c", "hbr_c", "gcamp_nf", "hbo_nf", "hbr_nf",
                                    "gcamp_raw", "hbo_raw", "hbr_raw"]),
                       ("hbo_c", ["gcamp_c", "hbo_c", "hbr_c"])):
        res, n = event_curves(on[lock], {k: X[k] for k in keys})
        curves[lock] = {k: np.nanmean(v[n > 0], 0) for k, v in res.items()}
        c = curves[lock]
        if "hbo" in c:
            c["hbt"] = c["hbo"] + c["hbr"]  # HbT = HbO + HbR, so its mean curve is the sum
        for v in ("_nf", "_raw", "_c"):
            if "hbo" + v in c:
                c["hbt" + v] = c["hbo" + v] + c["hbr" + v]
        curves[lock + "_npix"] = int((n > 0).sum())
    stats = {k: (float(np.abs(X[k][keep].astype(np.float32)).max()),
                 float(X[k][keep].astype(np.float32).std())) for k in ("gcamp", "hbo", "hbr")}
    return dict(mouse=mouse, shift=shift, shift_peak=peak, mask=mask, T=T,
                n_pixels=int(mask.sum()), keep=keep, outlier_pixels={k: int(v.sum()) for k, v in op.items()},
                outlier_frames={k: int(v.sum()) for k, v in of.items()}, bad=bad, moved=moved,
                movement=mv, ok=ok, onsets=on, curves=curves, means=means, stats=stats,
                mean_green=g, mean_red_shifted=rs, mean_red=r, alignment=alignment,
                aligned=aligned_pixels(alignment, mask), threshold_reading=threshold_reading)


def block_events(sig, shape, bad, ok, step=1):
    """Onsets in a full-resolution block (signals of full_resolution_block, pixels in row-major
    order of `shape`), on every `step`-th pixel in each dimension; every pixel kept, the frame
    exclusions of the whole-brain run. Also returns which of these pixels lie 8 or more pixels
    from the block's edge, where the closing and opening are not cut by it."""
    H, W = shape
    sub = np.zeros(shape, bool)
    sub[::step, ::step] = True
    sub = sub.ravel()
    grid = np.ones((len(range(0, H, step)), len(range(0, W, step))), bool)
    keep = np.ones(int(sub.sum()), bool)
    yy, xx = np.divmod(np.flatnonzero(sub), W)
    interior = (yy >= 8) & (yy < H - 8) & (xx >= 8) & (xx < W - 8)  # away from the block edge
    return {k: detect_onsets(v[sub], grid, keep, bad, ok) for k, v in sig.items()}, interior
