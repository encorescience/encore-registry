"""Loading and measures for the laser speckle data of dandiset 001541.

Liu et al. (2025), "Mapping of blood flow and slow speckle tissue dynamics using laser speckle
contrast imaging", Biomedical Optics Express, doi:10.1364/boe.570754.

The dandiset holds, per mouse and per kind of recording (FSD, 4.4 ms frames; SSD, 100 ms
frames), two NWB files written by matnwb: a `Contrast` file with the spatial contrast K at each
synthetic exposure time (`processing/contrast/K`, time point x exposure x 1440 x 1080, and
`Texp` in ms) and a `Fitting` file with the fitted maps (`processing/fitting_results/Beta`,
`Rho`, `Tau`, `R`, time point x 1440 x 1080). The time points are stored as `timestamps` that
say "seconds" and hold hours after the occlusion (0 is the pre-stroke baseline). Files are
streamed from the archive at the pinned version; nothing is written to disk.

Where the parameters come from:

- The models are Eqs. 2 and 3 of the paper (Materials and methods, "Theory and model fitting
  for fast and slow dynamics"), as transcribed in the claims file's header. FSD is fit over
  T from 4.4 to 440 ms with beta fixed, SSD over T from 1 to 40 s with beta' fixed to K^2 at
  the first fitting time point, rho in [0, 1] (same passage, paragraph 5). `fit_pixel` is used
  only to check the deposited maps against the deposited contrast; the claims use the
  deposited maps. Its start values (rho 0.5; tau 0.1, 0.3, 1 and 3 ms for FSD, 0.3, 1, 3 and
  10 s for SSD, keeping the best) and its least squares on K are a standard choice, as the
  paper gives none (claims file header, "Fit details").
- rho2 = rho' (1 - rho1) (Eq. 3 and the claims file header). The SSD `Rho` map is taken to
  be rho' and the FSD `Rho` map rho1; the files do not say so (an assumption, checked in the
  notebook by refitting: the SSD `Beta` equals K^2 at 1 s, which is beta' of Eq. 3).
- `register` aligns each time point to the baseline by an integer shift. The paper does not
  say whether maps were registered; the deposited maps are not (shifts of up to about 50
  pixels), so per-pixel comparisons need it. Shifts are estimated from the band-passed
  log 1/tau_c1 map and the band-passed -log beta' map together (sigma 3 and 30 pixels, search
  +/-60 pixels at half resolution). This is an assumption. The notebook prints the estimate
  from each map alone, the correlation before and after the shift, and the ROI means and region
  areas with and without registration.
- `vessel_masks`: the paper's Figure 2(c) masks were drawn by hand and are not in the
  dandiset. Reading (a) is the claims file's fallback (fig1b-oblique-vessel-contamination):
  vessels are pixels with 1/tau_c1 above the 90th percentile of the baseline map, parenchyma
  the rest. Reading (b), an assumption made here, removes the large-scale gradient first:
  vessels are pixels whose band-passed log 1/tau_c1 (sigma 2 minus sigma 25 pixels) is above
  its 90th percentile, parenchyma those below its median. The vessel percentile (`pct`, 90 by
  default) is varied in the notebook (85 and 95). Called with the map 1/beta' (SSD `Beta`) and
  reading (b), it gives a mask that does not select on 1/tau_c1. Pixels outside the cranial
  window (`window_mask`) are left out of both.
- `window_mask`: pixels inside the cranial window, those whose baseline FSD fit has R of at
  least 0.9 and whose 1/tau_c1, smoothed over 51 pixels, is above the 2nd percentile; a
  standard choice that only drops the dark corners outside the window.
- `core_box`: the stroke-core ROI of Figures 3 and 4 is a box on the 48-h images whose
  position and size the paper does not give, and the OCT maps that defined the core are not in
  the dandiset. It is placed here as an assumption, at the minimum of a smoothed (sigma 50
  pixels) ratio to baseline averaged over the occlusion measurements (0.5 and 1 h, and 1.5 h
  before release in the transient mouse), under three readings of where the core is: (a) where
  blood flow fell most (1/tau_c1); (b) where slow dynamics fell most (1/tau_c2); (c) where both
  fell most (the geometric mean of the two ratios), the main reading, because the paper averages
  both rates over one box per mouse (Figures 3(d) and 4(d) legends) and a centre placed on one
  rate favours the claims on that rate. Box sides of 75, 150 (main) and 300 pixels are run. The
  centre is only kept far enough from the image edges for the box to fit (`edge`, half the
  side); the cranial window fills the image.
"""

from __future__ import annotations

import warnings
from functools import lru_cache

import h5py
import numpy as np
import remfile
from dandi.dandiapi import DandiAPIClient
from scipy import ndimage, signal
from scipy.optimize import least_squares

DANDISET_ID = "001541"
DANDISET_VERSION = "0.260921.1805"

SUBJECTS = ["001", "002", "003"]
FSD_BETA_PAPER = 0.72          # Methods, paragraph 5: beta' set to 0.72 for FSD
FSD_RANGE_MS = (4.4, 440.0)    # Methods, paragraph 5
SSD_RANGE_MS = (1000.0, 40000.0)
BOX_SIDES = (75, 150, 300)
BOX_MAIN = 150


@lru_cache(maxsize=1)
def asset_urls() -> dict:
    """Map each file's NWB identifier (e.g. Mouse001_07_09_BL13_FSD_Fitting) to its S3 URL."""
    client = DandiAPIClient()
    ds = client.get_dandiset(DANDISET_ID, DANDISET_VERSION)
    out = {}
    for asset in ds.get_assets():
        url = asset.get_content_url(follow_redirects=1, strip_query=True)
        with h5py.File(remfile.File(url), "r") as f:
            out[f["identifier"][()].decode()] = (asset.path, url)
    return out


def file_for(subject: str, kind: str, what: str) -> tuple[str, str]:
    """(path, url) of the file of a subject ('001'), kind ('FSD'/'SSD'), what ('Fitting'/'Contrast')."""
    for ident, v in asset_urls().items():
        if ident.startswith(f"Mouse{subject}_") and ident.endswith(f"_{kind}_{what}"):
            return v
    raise KeyError((subject, kind, what))


def open_nwb(subject: str, kind: str, what: str) -> h5py.File:
    return h5py.File(remfile.File(file_for(subject, kind, what)[1]), "r")


def load_fits(subject: str, kind: str, names=("Beta", "Rho", "Tau", "R")) -> dict:
    """All time points of the fitted maps, as float32, with the stored time stamps."""
    with open_nwb(subject, kind, "Fitting") as f:
        g = f["processing/fitting_results"]
        out = {"times": g["Tau/timestamps"][()], "time_unit": g["Tau/timestamps"].attrs["unit"]}
        for n in names:
            out[n] = g[n]["data"][()].astype(np.float32)
    return out


def load_contrast(subject: str, kind: str, index: int) -> tuple[np.ndarray, np.ndarray]:
    """Exposure times (ms) and K (exposure x 1440 x 1080, float32) at one time point."""
    with open_nwb(subject, kind, "Contrast") as f:
        T = f["processing/contrast/Texp/data"][()]
        K = f["processing/contrast/K/data"][index].astype(np.float32)
    return T, K


def contrast_times(subject: str, kind: str) -> np.ndarray:
    with open_nwb(subject, kind, "Contrast") as f:
        return f["processing/contrast/K/timestamps"][()]


# ---- models (Eqs. 2 and 3) ----

def k_fsd(T, beta, rho, tau):
    """Eq. 2: multiple scattering, unordered motion. T and tau in the same unit."""
    x = np.asarray(T, float) / tau
    s = np.sqrt(x)
    e2 = (np.exp(-2 * s) * (4 * x + 6 * s + 3) - 3 + 2 * x) / (2 * x**2)
    e1 = (np.exp(-s) * (2 * x + 6 * s + 6) - 6 + x) / x**2
    return np.sqrt(beta * (rho**2 * e2 + 8 * rho * (1 - rho) * e1 + (1 - rho) ** 2))


def k_ssd(T, beta, rho, tau):
    """Eq. 3: single exponential decorrelation of the slow component."""
    x = np.asarray(T, float) / tau
    return np.sqrt(beta * (rho**2 * (np.exp(-2 * x) - 1 + 2 * x) / (2 * x**2)
                           + 4 * rho * (1 - rho) * (np.exp(-x) - 1 + x) / x**2 + (1 - rho) ** 2))


def fit_pixel(T, K, kind: str, beta: float) -> tuple[float, float]:
    """Least-squares fit of rho in [0, 1] and tau (same unit as T); see the module docstring."""
    model = k_fsd if kind == "FSD" else k_ssd
    starts = [0.1, 0.3, 1.0, 3.0] if kind == "FSD" else [300.0, 1000.0, 3000.0, 10000.0]
    best = None
    for t0 in starts:
        res = least_squares(lambda p: model(T, beta, p[0], np.exp(p[1])) - K,
                            [0.5, np.log(t0)], bounds=([0, -20], [1, 20]))
        if best is None or res.cost < best.cost:
            best = res
    return float(best.x[0]), float(np.exp(best.x[1]))


# ---- registration ----

def _band(m):
    m = ndimage.gaussian_filter(m, 3) - ndimage.gaussian_filter(m, 30)
    return ((m - m.mean()) / m.std())[::2, ::2]


def _surface(maps, refs):
    """Mean cross-correlation surface of band-passed maps and references, at half resolution."""
    total = None
    for m, r in zip(maps, refs):
        a, b = _band(m), _band(r)
        c = signal.fftconvolve(a, b[::-1, ::-1], mode="same") / a.size
        total = c if total is None else total + c
    return total / len(maps)


def shift_corr(maps, refs, dy: int, dx: int) -> float:
    """Value of the correlation surface at the shift (dy, dx), e.g. (0, 0) before registration."""
    total = _surface(maps, refs)
    cy, cx = np.array(total.shape) // 2
    return float(total[cy + dy // 2, cx + dx // 2])


def estimate_shift(maps, refs, search: int = 60) -> tuple[int, int, float]:
    """Integer (dy, dx) that best aligns `maps` to `refs` (lists of 2-D maps, summed surfaces)."""
    total = _surface(maps, refs)
    cy, cx = np.array(total.shape) // 2
    w = search // 2
    sub = total[cy - w:cy + w, cx - w:cx + w]
    iy, ix = np.unravel_index(np.argmax(sub), sub.shape)
    return 2 * (iy - w), 2 * (ix - w), float(sub.max())


def shift_map(m, dy: int, dx: int):
    """Move a map by (-dy, -dx) so that it lies on the baseline; uncovered pixels are NaN."""
    out = np.full_like(m, np.nan, dtype=np.float32)
    H, W = m.shape
    ys, yd = (slice(dy, H), slice(0, H - dy)) if dy >= 0 else (slice(0, H + dy), slice(-dy, H))
    xs, xd = (slice(dx, W), slice(0, W - dx)) if dx >= 0 else (slice(0, W + dx), slice(-dx, W))
    out[yd, xd] = m[ys, xs]
    return out


def register(fsd: dict, ssd: dict) -> list[tuple[int, int, float]]:
    """Estimate each time point's shift to the baseline and apply it to every FSD and SSD map."""
    ref = [np.log(1 / fsd["Tau"][0]), -np.log(ssd["Beta"][0])]
    shifts = []
    for i in range(len(fsd["times"])):
        if i == 0:
            shifts.append((0, 0, 1.0))
            continue
        dy, dx, pk = estimate_shift([np.log(1 / fsd["Tau"][i]), -np.log(ssd["Beta"][i])], ref)
        shifts.append((dy, dx, pk))
        for d in (fsd, ssd):
            for n in ("Beta", "Rho", "Tau", "R"):
                if n in d:
                    d[n][i] = shift_map(d[n][i], dy, dx)
    return shifts


# ---- masks and ROIs ----

def window_mask(fsd: dict) -> np.ndarray:
    rate = 1 / fsd["Tau"][0]
    sm = ndimage.uniform_filter(rate, 51)
    return (fsd["R"][0] >= 0.9) & (sm > np.percentile(sm, 2))


def vessel_masks(rate1, window, reading: str, pct: float = 90):
    """Vessel and parenchyma masks from a baseline 1/tau_c1 map (module docstring)."""
    if reading == "a":
        thr = np.percentile(rate1[window], pct)
        ves = (rate1 > thr) & window
        par = (rate1 <= thr) & window
    else:
        lr = np.log(rate1)
        bp = ndimage.gaussian_filter(lr, 2) - ndimage.gaussian_filter(lr, 25)
        ves = (bp > np.percentile(bp[window], pct)) & window
        par = (bp < np.percentile(bp[window], 50)) & window
    return ves, par


def smoothed_ratio(maps, base, idx, sigma=50):
    """Smoothed ratio of the mean over time points `idx` to the baseline (NaN-aware)."""
    with np.errstate(invalid="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)   # edge pixels left NaN by registration
        num = np.nanmean(np.stack([maps[i] for i in idx]), axis=0)
    def sm(m):
        ok = np.isfinite(m)
        a = ndimage.gaussian_filter(np.where(ok, m, 0), sigma)
        w = ndimage.gaussian_filter(ok.astype(float), sigma)
        return a / np.maximum(w, 1e-6)
    return sm(num) / sm(base)


def core_center(ratio, window, edge: int) -> tuple[int, int]:
    r = np.where(window, ratio, np.inf)
    r[:edge] = np.inf
    r[-edge:] = np.inf
    r[:, :edge] = np.inf
    r[:, -edge:] = np.inf
    iy, ix = np.unravel_index(np.argmin(r), r.shape)
    return int(iy), int(ix)


def core_box(center, side: int = BOX_MAIN, shape=(1440, 1080)) -> np.ndarray:
    m = np.zeros(shape, bool)
    cy, cx = center
    h = side // 2
    m[max(cy - h, 0):cy + h, max(cx - h, 0):cx + h] = True
    return m


def roi_mean(m, box) -> float:
    return float(np.nanmean(m[box]))
