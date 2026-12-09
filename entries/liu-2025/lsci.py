"""Loading and measures for the laser speckle maps of dandiset 001541.

Liu et al. (2025), "Mapping of blood flow and slow speckle tissue dynamics using laser speckle
contrast imaging", Biomedical Optics Express, doi:10.1364/boe.570754.

The dandiset holds three mice. For each there are four files: the spatial contrast K(T) of the
fast (FSD) and slow (SSD) recordings at 20 and 35 synthetic exposure times, and the per-pixel
fit results of each (`Beta`, `Rho`, `Tau`, `R`), one 1440 x 1080 map per time point. There are
no raw frames, no oblique-illumination recordings, no phantom, no OCT, no masks or ROIs and no
code. Files are streamed from the archive at the pinned version; nothing is written to disk.

What the files hold, as checked in the notebook (the files give every unit as "a.u." and every
time stamp in "seconds"):

- FSD `Tau` is tau_c1 in ms, `Rho` is rho1, `Beta` is the fixed beta (0.6992 in every pixel).
- SSD `Tau` is tau_c2 in ms, `Rho` is rho' and `Beta` is beta', equal to each pixel's own K^2 at
  T = 1 s (reading (a) of the claims file's header).
- `R` is the coefficient of determination R^2 of the fit over the fitting range; the claims
  file's R, the correlation of measured and fitted K(T), is its square root (claims file
  header, "Fitting accuracy").
- Time stamps are hours after occlusion (0 is the baseline).

Where the parameters come from:

- Eqs. 2 and 3 (`k_fsd`, `k_ssd`) as transcribed in the claims file's header; rho2 = rho'
  (1 - rho1) (Methods, "Theory and model fitting", paragraph 4, and the claims file header).
- Fitting ranges, 4.4 to 440 ms (FSD) and 1 to 40 s (SSD): Methods, "Theory and model
  fitting", paragraph 5.
- `VESSEL_PERCENTILE`: vessels are pixels with 1/tau_c1 above the 90th percentile of the
  baseline FSD map. Taken from the criterion of fig1b-oblique-vessel-contamination, where the
  claims file fixes it as an assumption; the paper drew its masks by hand (Results, "Fast and
  slow dynamics in parenchyma and pial vessels") and they are not in the dandiset.
- `OCCLUSION_FRACTION`: the ischemic territory is where 1/tau_c1 falls below one half of
  baseline, from the Methods' definition of a successful occlusion, "a larger than 50%
  reduction in CBF" ("Animal measurements", paragraph 2).
- `core_box`: the stroke-core ROI. The paper's boxes (Figures 3 and 4) have no stated
  coordinates or size, and the OCT that located the core is not in the dandiset. The box is
  centred, as an assumption, on the lowest flow during occlusion (the smoothed mean of the
  1/tau_c1 fraction of baseline over the occlusion measurements); `BOX_SIZES` are 100 and 200
  pixels, both run. A second centre, on the lowest SSD fraction at the time the paper ties the
  SSD region to the stroke core, is shown as a variant.
- `CENTRE_SMOOTH`, the Gaussian width used only to find a box centre, `BORDER`, the margin
  left out of every map (half the 7 x 7 contrast window plus a margin), and `REGION_SMOOTH`,
  the Gaussian width of the smoothed variant of region areas, are standard choices.
- Registration (`estimate_shift`, `shift_map`): the paper does not say whether the maps of
  different sessions were registered. The deposited maps are not (the notebook shows shifts of
  tens of pixels), so per-pixel results are given both as deposited and after a translation
  that best aligns each map's vessel pattern with the baseline map, an added choice.
"""

from __future__ import annotations

import h5py
import numpy as np
import remfile
from dandi.dandiapi import DandiAPIClient
from scipy import ndimage

DANDISET_ID = "001541"
DANDISET_VERSION = "0.260921.1805"

FILES = {
    "001": {"fsd_contrast": "sub-001/sub-001_ses-20240709_obj-1wcj2w_image.nwb",
            "fsd_fit": "sub-001/sub-001_ses-20240709_obj-z6i7uy_image.nwb",
            "ssd_contrast": "sub-001/sub-001_ses-20240709_obj-1rul5j5_image.nwb",
            "ssd_fit": "sub-001/sub-001_ses-20240709_obj-139yriy_image.nwb"},
    "002": {"fsd_contrast": "sub-002/sub-002_ses-20240722_obj-1okhdic_image.nwb",
            "fsd_fit": "sub-002/sub-002_ses-20240722_obj-2cjgio_image.nwb",
            "ssd_contrast": "sub-002/sub-002_ses-20240722_obj-10006a5_image.nwb",
            "ssd_fit": "sub-002/sub-002_ses-20240722_obj-4w5fzm_image.nwb"},
    "003": {"fsd_contrast": "sub-003/sub-003_ses-20240822_obj-pqixor_image.nwb",
            "fsd_fit": "sub-003/sub-003_ses-20240822_obj-mu4xn2_image.nwb",
            "ssd_contrast": "sub-003/sub-003_ses-20240822_obj-16qo78x_image.nwb",
            "ssd_fit": "sub-003/sub-003_ses-20240822_obj-1bninui_image.nwb"},
}

FSD_RANGE_MS = (4.4, 440.0)
SSD_RANGE_MS = (1000.0, 40000.0)
VESSEL_PERCENTILE = 90
OCCLUSION_FRACTION = 0.5
BOX_SIZES = (100, 200)
CENTRE_SMOOTH = 25.0
REGION_SMOOTH = 5.0
BORDER = 10
SHIFT_RANGE = 60

_urls: dict[str, str] = {}


def asset_url(path: str) -> str:
    if not _urls:
        with DandiAPIClient() as client:
            dandiset = client.get_dandiset(DANDISET_ID, DANDISET_VERSION)
            for asset in dandiset.get_assets():
                _urls[asset.path] = asset.get_content_url(follow_redirects=1, strip_query=True)
    return _urls[path]


def open_file(path: str) -> h5py.File:
    return h5py.File(remfile.File(asset_url(path)), "r")


def load_fits(subject: str) -> dict:
    """Every fit map of one mouse as float32, with the time stamps and file metadata."""
    out = {}
    for kind in ("fsd", "ssd"):
        with open_file(FILES[subject][f"{kind}_fit"]) as f:
            g = f["processing/fitting_results"]
            for name in ("Beta", "Rho", "Tau", "R"):
                out[f"{kind}_{name.lower()}"] = g[name]["data"][:].astype(np.float32)
                out[f"{kind}_{name.lower()}_unit"] = g[name]["data"].attrs["unit"]
            out[f"{kind}_t"] = g["Tau"]["timestamps"][:]
            out[f"{kind}_t_unit"] = g["Tau"]["timestamps"].attrs["unit"]
            if kind == "fsd":
                s = f["general/subject"]
                out["meta"] = {k: s[k][()].decode() for k in ("age", "sex", "description", "subject_id")}
                out["meta"]["identifier"] = f["identifier"][()].decode()
                out["meta"]["session_start_time"] = f["session_start_time"][()].decode() \
                    if not hasattr(f["session_start_time"][()], "shape") else f["session_start_time"][0].decode()
    return out


def contrast_info(subject: str, kind: str) -> dict:
    with open_file(FILES[subject][f"{kind}_contrast"]) as f:
        g = f["processing/contrast"]
        return {"texp_ms": g["Texp/data"][:], "texp_unit": g["Texp/data"].attrs["unit"],
                "t": g["K/timestamps"][:], "shape": g["K/data"].shape}


def contrast_pixels(subject: str, kind: str, index: int, rows: np.ndarray, cols: np.ndarray) -> np.ndarray:
    """K(T) at the given pixels for one time point (exposures x pixels). Reads one chunk."""
    with open_file(FILES[subject][f"{kind}_contrast"]) as f:
        k = f["processing/contrast/K/data"][index]
    return k[:, rows, cols]


def k_fsd(T, tau, rho, beta):
    """Eq. 2: multiple scattering, unordered motion; x1 = T / tau_c1."""
    x = T / tau
    sx = np.sqrt(x)
    a = (np.exp(-2 * sx) * (4 * x + 6 * sx + 3) - 3 + 2 * x) / (2 * x ** 2)
    b = (np.exp(-sx) * (2 * x + 6 * sx + 6) - 6 + x) / x ** 2
    return np.sqrt(beta * (rho ** 2 * a + 8 * rho * (1 - rho) * b + (1 - rho) ** 2))


def k_ssd(T, tau, rho, beta):
    """Eq. 3; x2 = T / tau_c2, rho is rho', beta is beta'."""
    x = T / tau
    a = (np.exp(-2 * x) - 1 + 2 * x) / (2 * x ** 2)
    b = (np.exp(-x) - 1 + x) / x ** 2
    return np.sqrt(beta * (rho ** 2 * a + 4 * rho * (1 - rho) * b + (1 - rho) ** 2))


def inner(a: np.ndarray) -> np.ndarray:
    """The map without its border (`BORDER` pixels)."""
    return a[..., BORDER:-BORDER, BORDER:-BORDER]


def vessel_masks(rate1_base: np.ndarray) -> dict:
    """Vessel and parenchyma masks on the baseline 1/tau_c1 map (inner pixels).

    Vessels: above the 90th percentile. Parenchyma, two readings: (i) every other pixel,
    (ii) pixels below the median.
    """
    v = inner(rate1_base)
    hi = np.percentile(v, VESSEL_PERCENTILE)
    med = np.median(v)
    return {"vessel": v > hi, "parenchyma_rest": v <= hi, "parenchyma_below_median": v < med}


def _highpass(a: np.ndarray) -> np.ndarray:
    a = np.log(a)
    a = ndimage.gaussian_filter(a, 2) - ndimage.gaussian_filter(a, 25)
    return (a - a.mean()) / a.std()


def estimate_shift(moving: np.ndarray, reference: np.ndarray) -> tuple[int, int, float, float]:
    """Translation (rows, cols) that best aligns `moving` with `reference`.

    Both are 1/tau_c1 maps; their vessel pattern (log, band-passed) is correlated over shifts
    up to `SHIFT_RANGE` pixels in steps of 2. Returns the shift, the correlation there, and the
    correlation at zero shift.
    """
    a = _highpass(reference)[::2, ::2]
    b = _highpass(moving)[::2, ::2]
    r = SHIFT_RANGE // 2
    core = a[r:-r, r:-r].ravel()

    def corr(dy, dx):
        d = b[r + dy:b.shape[0] - r + dy, r + dx:b.shape[1] - r + dx].ravel()
        return np.corrcoef(core, d)[0, 1]

    # a grid in steps of 2 (4 pixels of the full map), then the neighbours of its best point
    best = max((corr(dy, dx), dy, dx) for dy in range(-r, r + 1, 2) for dx in range(-r, r + 1, 2))
    _, y0, x0 = best
    best = max((corr(dy, dx), dy, dx) for dy in range(max(-r, y0 - 1), min(r, y0 + 1) + 1)
               for dx in range(max(-r, x0 - 1), min(r, x0 + 1) + 1))
    return 2 * best[1], 2 * best[2], best[0], corr(0, 0)


def shift_map(a: np.ndarray, dy: int, dx: int) -> np.ndarray:
    """Move `a` so that its pixel (y + dy, x + dx) lands on (y, x); new pixels are NaN."""
    out = np.full_like(a, np.nan)
    h, w = a.shape
    ys, yd = (slice(dy, h), slice(0, h - dy)) if dy >= 0 else (slice(0, h + dy), slice(-dy, h))
    xs, xd = (slice(dx, w), slice(0, w - dx)) if dx >= 0 else (slice(0, w + dx), slice(-dx, w))
    out[yd, xd] = a[ys, xs]
    return out


def box_centre(fraction_map: np.ndarray) -> tuple[int, int]:
    """Centre of the box: the minimum of the smoothed fraction map, away from the border."""
    f = np.where(np.isfinite(fraction_map), fraction_map, np.nanmedian(fraction_map))
    s = ndimage.gaussian_filter(f, CENTRE_SMOOTH)
    m = max(BOX_SIZES) // 2 + BORDER
    s[:m, :] = np.inf
    s[-m:, :] = np.inf
    s[:, :m] = np.inf
    s[:, -m:] = np.inf
    return np.unravel_index(np.argmin(s), s.shape)


def box_mean(a: np.ndarray, centre: tuple[int, int], size: int) -> float:
    y, x = centre
    h = size // 2
    return float(np.nanmean(a[y - h:y + h, x - h:x + h]))


def box_mask(shape, centre, size) -> np.ndarray:
    m = np.zeros(shape, bool)
    y, x = centre
    h = size // 2
    m[y - h:y + h, x - h:x + h] = True
    return m


# Which measurement is which. The files label time points only by hours after occlusion; the
# stroke model of each mouse and the order of sub-003's three 1.5 h entries are inferred in the
# notebook from the data (the paper's transient stroke has occlusion measurements at 30, 60 and
# 90 minutes and a measurement at 1.5 h after reperfusion; Methods, "Animal measurements").
TIME_LABELS = {
    "001": ["0 h", "0.5 h", "1 h", "3 h", "5 h", "7 h", "24 h", "48 h"],
    "002": ["0 h", "0.5 h", "1 h", "3 h", "5 h", "7 h", "24 h", "48 h"],
    "003": ["0 h", "0.5 h", "1 h", "1.5 h (a)", "1.5 h (b)", "1.5 h (c)", "3 h", "5 h", "7 h",
            "24 h", "48 h"],
}
PERMANENT_CANDIDATES = ("001", "002")
TRANSIENT = "003"
OCCLUSION_INDEX = {"001": [1, 2], "002": [1, 2], "003": [1, 2, 3]}


def rates(fits: dict, shifts=None) -> tuple[np.ndarray, np.ndarray]:
    """1/tau_c1 (1/ms) and 1/tau_c2 (1/s) stacks, moved by `shifts` when given."""
    r1 = 1.0 / fits["fsd_tau"]
    r2 = 1000.0 / fits["ssd_tau"]
    if shifts is not None:
        r1 = np.stack([shift_map(r1[i], dy, dx) for i, (dy, dx) in enumerate(shifts)])
        r2 = np.stack([shift_map(r2[i], dy, dx) for i, (dy, dx) in enumerate(shifts)])
    return r1, r2


def box_fractions(stack: np.ndarray, centre, size) -> np.ndarray:
    """Box mean at each time point over the box mean at baseline (index 0)."""
    base = box_mean(stack[0], centre, size)
    return np.array([box_mean(stack[i], centre, size) / base for i in range(len(stack))])


def region_areas(r2: np.ndarray, threshold: float, smooth: bool = False) -> np.ndarray:
    """Fraction of inner pixels whose 1/tau_c2 is below `threshold` times their own baseline."""
    out = []
    for i in range(len(r2)):
        f = r2[i] / r2[0]
        if smooth:
            f = ndimage.gaussian_filter(np.where(np.isfinite(f), f, 1.0), REGION_SMOOTH)
        f = inner(f)
        ok = np.isfinite(f)
        out.append(float(np.mean(f[ok] < threshold)))
    return np.array(out)
