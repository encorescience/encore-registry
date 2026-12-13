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
  backwards (a standard choice; the paper gives no order or type).
- Modified Beer-Lambert law: the paper cites it (and Valley et al.) without coefficients.
  Extinction coefficients are Prahl's tabulation for haemoglobin at 535 and 620 nm, the LED
  wavelengths (single wavelengths, not the LED spectra: an assumption), and the differential
  pathlengths are assumed values (0.04 cm at 535 nm, 0.4 cm at 620 nm); the notebook shows a
  variant with equal pathlengths. Output in uM. The baselines of 60 and 40 uM that the paper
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


def _lowpass(x, fc):
    sos = signal.butter(4, fc / (FS / 2), output="sos")
    return signal.sosfiltfilt(sos, x, axis=-1)


def beer_lambert(dA_green, dA_red, pathlength=None):
    """Changes in HbO and HbR (uM) from changes in absorbance -ln(R/R0) at 535 and 620 nm."""
    L = PATHLENGTH_CM if pathlength is None else pathlength
    E = np.array([[EPS["HbO"][535] * L[535], EPS["HbR"][535] * L[535]],
                  [EPS["HbO"][620] * L[620], EPS["HbR"][620] * L[620]]])
    inv = np.linalg.inv(E) * 1e6  # M -> uM
    hbo = inv[0, 0] * dA_green + inv[0, 1] * dA_red
    hbr = inv[1, 0] * dA_green + inv[1, 1] * dA_red
    return hbo, hbr


def process_mouse(mouse, shift, mask, rows_grid, block=16):
    """Read the three series of a mouse and return, for the mask pixels of the analysis grid,
    the filtered and unfiltered GCaMP dF/F, HbO and HbR (float16, pixels x frames), and two
    variants: GCaMP dF/F without the hemodynamic correction (gcamp_uc), and HbO and HbR with
    equal pathlengths at both wavelengths (hbo_L, hbr_L).

    shift: (rows, cols) translation of the red image onto the green one.
    rows_grid: the image rows of the analysis grid; columns are every STEP-th column.
    """
    ser = {c: Series(p) for c, p in FILES[mouse].items()}
    T = ser["gcamp"].shape[2]
    npix = int(mask.sum())
    names = ["gcamp", "hbo", "hbr", "gcamp_nf", "hbo_nf", "hbr_nf", "gcamp_uc", "hbo_L", "hbr_L"]
    out = {k: np.zeros((npix, T), np.float16) for k in names}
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
        out["gcamp"][k0:k0 + n] = _lowpass(corr, 3.0) / slow - 1
        out["gcamp_nf"][k0:k0 + n] = corr / slow - 1
        gs, rs = _lowpass(G, 0.08), _lowpass(R, 0.08)
        dAg, dAr = -np.log(_lowpass(G, 1.0) / gs), -np.log(_lowpass(R, 1.0) / rs)
        hbo, hbr = beer_lambert(dAg, dAr)
        out["hbo"][k0:k0 + n], out["hbr"][k0:k0 + n] = hbo, hbr
        hbo, hbr = beer_lambert(-np.log(G / gs), -np.log(R / rs))
        out["hbo_nf"][k0:k0 + n], out["hbr_nf"][k0:k0 + n] = hbo, hbr
        out["gcamp_uc"][k0:k0 + n] = _lowpass(f, 3.0) / _lowpass(f, 0.08) - 1
        hbo, hbr = beer_lambert(dAg, dAr, EQUAL_PATHLENGTH_CM)
        out["hbo_L"][k0:k0 + n], out["hbr_L"][k0:k0 + n] = hbo, hbr
        k0 += n
    return out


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


def detect_onsets(x, mask, keep_pixels, bad_frames, edge_ok, z_thr=1.95, morphology=True):
    """Onsets of spontaneous events per pixel (common method).

    x: pixels x frames (mask pixels); keep_pixels: bool per pixel (not outlier); bad_frames:
    frames excluded from the z-score (outlier frames); edge_ok: frames where an onset may count
    (not moved, not outlier, >= 5 s from the start and 10 s from the end).
    Returns a bool array pixels x frames of onsets (False for dropped pixels).
    """
    v = x.astype(np.float32)
    good = ~bad_frames
    mu = v[:, good].mean(1, keepdims=True)
    sd = v[:, good].std(1, keepdims=True)
    above = (v - mu) / sd >= z_thr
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
    return on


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
    the next `win` frames (after=True) or the `win` frames before (after=False). Per pixel; NaN
    for pixels without onsets in a or b."""
    T = a.shape[1]
    cb = np.concatenate([np.zeros((b.shape[0], 1)), np.cumsum(b, 1)], 1)
    frac = np.full(a.shape[0], np.nan)
    for p in range(a.shape[0]):
        t = np.flatnonzero(a[p])
        if len(t) == 0 or not b[p].any():
            continue
        if after:
            lo, hi = t, np.minimum(t + win, T - 1)
        else:
            lo, hi = np.maximum(t - win, 0), t
        frac[p] = np.mean(cb[p, hi + 1] - cb[p, lo] > 0)
    return frac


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
    X = process_mouse(mouse, shift, mask, rows)
    X["hbt"] = (X["hbo"].astype(np.float32) + X["hbr"]).astype(np.float16)
    X["hbt_nf"] = (X["hbo_nf"].astype(np.float32) + X["hbr_nf"]).astype(np.float16)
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
    on = {"gcamp": detect_onsets(X["gcamp"], mask, keep, bad, ok),
          "hbo": detect_onsets(X["hbo"], mask, keep, bad, ok),
          "gcamp_nomorph": detect_onsets(X["gcamp"], mask, keep, bad, ok, morphology=False),
          "hbo_nomorph": detect_onsets(X["hbo"], mask, keep, bad, ok, morphology=False),
          "hbo_L": detect_onsets(X["hbo_L"], mask, keep, bad, ok)}
    curves = {}
    for lock, keys in (("gcamp", ["gcamp", "hbo", "hbr", "hbt", "gcamp_nf", "hbo_nf", "hbr_nf",
                                  "hbt_nf", "gcamp_uc", "hbo_L", "hbr_L"]),
                       ("hbo", ["gcamp", "hbo", "hbr", "hbt"])):
        res, n = event_curves(on[lock], {k: X[k] for k in keys})
        curves[lock] = {k: np.nanmean(v[n > 0], 0) for k, v in res.items()}
        curves[lock + "_npix"] = int((n > 0).sum())
    stats = {k: (float(np.abs(X[k][keep].astype(np.float32)).max()),
                 float(X[k][keep].astype(np.float32).std())) for k in ("gcamp", "hbo", "hbr")}
    return dict(mouse=mouse, shift=shift, shift_peak=peak, mask=mask, T=T,
                n_pixels=int(mask.sum()), keep=keep, outlier_pixels={k: int(v.sum()) for k, v in op.items()},
                outlier_frames={k: int(v.sum()) for k, v in of.items()}, bad=bad, moved=moved,
                movement=mv, ok=ok, onsets=on, curves=curves, means=means, stats=stats,
                mean_green=g, mean_red_shifted=rs, mean_red=r)
