"""Loading and measures for the source data of Horiuchi, Agetsuma et al. (2020), FIGSHARE:11378433.

Nature Communications, doi:10.1038/s41467-020-14571-y. The dataset, version 1
(doi:10.6084/m9.figshare.11378433.v1), is one workbook with five sheets and one TIFF image. Both are
read into memory from Figshare; nothing is written to disk.

Where the parameters come from:

- Thresholds from saline: the "95% confidence interval" of the saline values (Methods, Data analysis
  for pH changes; legends of Figs. 3 and 4). How it is computed is open; `saline_interval` has the
  readings (a), (b) and (c) of the claims file (fig4-more-pixels-beyond-threshold).
- STIM_S = 2 s of grating, with 2 s before and 4 s after it in the time courses (legend of
  Supplementary Fig. 4a; Methods, Visual stimulation).
- Pixels in the brain: the files do not give the border. `BRAIN_ROWS` holds two stand-ins, both
  assumptions: the last 85 rows (2.0 mm of insertion, Results, "Visualized pH changes", paragraph 2,
  over the 23.55 um pitch) and the last 70 rows (about 2240 pixels, read by eye from the pixel axis of
  Supplementary Fig. 4a, which shows the brain pixels of the Fig. 2c mouse). Row 128 is taken as the
  tip, since the defective rows are at the end of the maps, as in Supplementary Fig. 1b.
- The two-component exponential: "a sum of two rising exponentials starting from zero" or the same
  with a free constant (claims file, suppfig4b-time-constants). Rising is taken as both amplitudes
  having the sign of the response. `fit_free` (amplitudes of any sign) and `fit_exp2`
  (a exp(bt) + c exp(dt), MATLAB's two-term exponential model) are variants. The search range for the time
  constants, 5 ms to 100 s, is a standard choice that brackets the printed values.
- `selection_trace` is a check of this attempt and not a method of the paper: the trace that the
  paper's sorting of pixels (stimulus against pre-stimulus over the same trials, Methods, Data analysis,
  last paragraph) gives for noise without any response. Its noise model is an assumption. `selection_pass_rate` is the
  share of such noise that would pass the sorting test.
"""

from __future__ import annotations

import hashlib
import io
import itertools

import fsspec
import numpy as np
import openpyxl
import requests
import tifffile
from scipy import stats
from scipy.optimize import least_squares, lsq_linear

ARTICLE, VERSION = 11378433, 1
API = f"https://api.figshare.com/v2/articles/{ARTICLE}/versions/{VERSION}"
FILE_URL = "https://ndownloader.figshare.com/files/{}"
WORKBOOK_ID, IMAGE_ID = 20222829, 20222835

ANGLES = [0, 45, 90, 135, 180, 225, 270, 315]
PITCH_UM = 23.55
STIM_S, TRACE_S = 2.0, 8.0
BRAIN_ROWS = {"all pixels": slice(0, 128), "last 85 rows": slice(43, 128), "last 70 rows": slice(58, 128)}


def metadata() -> dict:
    """The archive's record of the pinned version, with its file list."""
    r = requests.get(API, timeout=60)
    r.raise_for_status()
    return r.json()


def read_bytes(file_id: int) -> tuple[bytes, str]:
    """A file's bytes, in memory, and their MD5."""
    with fsspec.open(FILE_URL.format(file_id), block_size=2**22) as f:
        b = f.read()
    return b, hashlib.md5(b).hexdigest()


def workbook(b: bytes) -> dict[str, np.ndarray]:
    """Every sheet as an array of cell values (objects), top left cell first."""
    wb = openpyxl.load_workbook(io.BytesIO(b), data_only=True)
    return {ws.title: np.array(list(ws.iter_rows(values_only=True)), dtype=object) for ws in wb}


def image(b: bytes) -> tuple[np.ndarray, float]:
    """The histology image and its pixel size in micrometers (ImageJ resolution tag)."""
    with tifffile.TiffFile(io.BytesIO(b)) as t:
        page = t.pages[0]
        num, den = page.tags["XResolution"].value
        return page.asarray(), den / num


def _maps(sheet, first_row, n) -> np.ndarray:
    return np.stack([sheet[first_row:first_row + 128, 33 * k:33 * k + 32] for k in range(n)]).astype(float)


def load(sheets) -> dict[str, np.ndarray]:
    """The blocks of the workbook as numeric arrays."""
    f2, f4, f5 = sheets["Fig. 2"], sheets["Fig. 4"], sheets["Fig. 5"]
    s1, s4 = sheets["Supplementary Figure 1"], sheets["Supplementary Figure 4"]
    num = lambda a: a.astype(float)
    return dict(
        mouse=_maps(f2, 2, 8), saline=_maps(f2, 133, 8),                 # direction x row x column
        pct_mouse=np.stack([num(f4[3:12, 1:9]), num(f4[3:12, 11:19])]),  # acid/alkali x exp. x direction
        pct_saline=np.stack([num(f4[17:20, 1:9]), num(f4[17:20, 11:19])]),
        n_saline=num(f5[2:5, 1:9]), n_mouse=num(f5[6:15, 1:9]),          # experiment x direction
        n5c=num(f5[19:21, 1:9]),                                         # HEPES, mouse
        volts=_maps(s1, 2, 3), sd=num(s1[133:145, 1:4]),                 # pH 9.18, 6.86, 4.01
        alkaline=num(s4[3:12, 1:349]), acidic=num(s4[15:24, 1:349]), neutral=num(s4[27:36, 1:349]))


def saline_interval(saline, reading):
    """Lower and upper threshold per direction from a saline map (direction x row x column)."""
    v = saline.reshape(8, -1)
    if reading == "a":                       # central 95% of the pixel values
        return np.percentile(v, [2.5, 97.5], axis=1)
    m, s = v.mean(1), v.std(1, ddof=1)
    if reading == "b":                       # mean +- 1.96 SD
        return np.stack([m - 1.96 * s, m + 1.96 * s])
    if reading == "c":                       # confidence interval of the mean over pixels
        h = stats.t.ppf(0.975, v.shape[1] - 1) * s / np.sqrt(v.shape[1])
        return np.stack([m - h, m + h])
    raise ValueError(reading)


def outside(maps, interval, rows=slice(None)):
    """Percent of pixels below and above the thresholds, per direction."""
    v = maps[:, rows].reshape(8, -1)
    lo, hi = interval
    return 100 * (v < lo[:, None]).mean(1), 100 * (v > hi[:, None]).mean(1)


def two_way(saline, mouse):
    """Two-way ANOVA (group, direction) by comparing least-squares models.

    Returns {effect: (F, df1, df2, p)}: the group effect in the model without an interaction, the group
    effect in the model with it, and the interaction. With every direction in every experiment
    (proportional cells) the group effect is the same for type I, II and III sums of squares.
    """
    y = np.concatenate([saline, mouse]).ravel()
    g = np.repeat(np.r_[np.zeros(len(saline)), np.ones(len(mouse))], 8)[:, None]
    d = np.tile(np.eye(8), (len(saline) + len(mouse), 1))
    rss = lambda x: (((y - x @ np.linalg.lstsq(x, y, rcond=None)[0]) ** 2).sum(), np.linalg.matrix_rank(x))
    (r_d, k_d), (r_dg, k_dg), (r_f, k_f) = rss(d), rss(np.c_[d, g]), rss(np.c_[d, d * g])

    def f(r0, k0, r1, k1, re, ke):
        a, b = int(k1 - k0), int(len(y) - ke)
        v = (r0 - r1) / a / (re / b)
        return float(v), a, b, float(stats.f.sf(v, a, b))
    return {"group, additive model": f(r_d, k_d, r_dg, k_dg, r_dg, k_dg),
            "group, model with interaction": f(r_d, k_d, r_dg, k_dg, r_f, k_f),
            "interaction": f(r_dg, k_dg, r_f, k_f, r_f, k_f)}


def step_frame(trace, lo, hi, w=5):
    """Index of the first frame after the largest step (means of w frames either side) in [lo, hi)."""
    s = [abs(trace[i:i + w].mean() - trace[i - w:i].mean()) for i in range(lo, hi)]
    return lo + int(np.argmax(s))


def fit_rising(t, y, constant, n=400):
    """y = [c +] a1 (1 - exp(-t/T1)) + a2 (1 - exp(-t/T2)), a1, a2 >= 0. y positive in the response.

    Exhaustive over a log grid of (T1, T2) with the amplitudes solved exactly. Returns fast, slow, a1,
    a2, c, residual sum of squares, and the ranges of fast and slow whose fit is within 2% of the best.
    """
    tau = np.exp(np.linspace(np.log(0.005), np.log(100), n))
    e = 1 - np.exp(-t[:, None] / tau[None])
    e0, y0 = (e - e.mean(0), y - y.mean()) if constant else (e, y)
    G, b, yy = e0.T @ e0, e0.T @ y0, y0 @ y0
    dg = np.diag(G)
    single = yy - np.clip(b, 0, None) ** 2 / dg                      # one component only
    det = dg[:, None] * dg[None] - G ** 2
    with np.errstate(divide="ignore", invalid="ignore"):
        a1 = (b[:, None] * dg[None] - b[None] * G) / det
        a2 = (b[None] * dg[:, None] - b[:, None] * G) / det
        both = yy - a1 * b[:, None] - a2 * b[None]
    ok = (a1 >= 0) & (a2 >= 0) & (det > 1e-9 * dg[:, None] * dg[None])
    rss = np.where(ok, both, np.minimum(single[:, None], single[None]))
    rss[np.tril_indices(n)] = np.inf
    i, j = np.unravel_index(np.argmin(rss), rss.shape)
    if ok[i, j]:
        a, c2 = a1[i, j], a2[i, j]
    else:
        a, c2 = (max(b[i], 0) / dg[i], 0.0) if single[i] < single[j] else (0.0, max(b[j], 0) / dg[j])
    c = y.mean() - a * e[:, i].mean() - c2 * e[:, j].mean() if constant else 0.0
    near = np.argwhere(rss <= 1.02 * rss[i, j])
    return dict(fast=tau[i], slow=tau[j], a1=a, a2=c2, c=c, rss=rss[i, j],
                fast_range=(tau[near[:, 0].min()], tau[near[:, 0].max()]),
                slow_range=(tau[near[:, 1].min()], tau[near[:, 1].max()]))


def rss_at(t, y, fast, slow, constant):
    """Residual sum of squares of the model of `fit_rising` with the two time constants held fixed."""
    x = 1 - np.exp(-t[:, None] / np.array([[fast, slow]]))
    if constant:
        x = np.c_[x, np.ones(len(t))]
    return 2 * lsq_linear(x, y, bounds=([0, 0] + [-np.inf] * constant, np.inf)).cost


def selection_trace(n, on, off, rate, white, tau):
    """Expected trace of noise chosen for a higher mean in frames [on, off) than in [0, on).

    Gaussian noise without a response, a share `white` of its variance independent between frames and the
    rest with an autocorrelation exp(-lag / tau) (tau in s). The expected value at a frame is
    proportional to its covariance with (stimulus mean - pre-stimulus mean), so no random draws are
    needed. The pre-stimulus mean is subtracted, and the mean over the stimulus is scaled to 1.
    """
    i = np.arange(n)
    c = (1 - white) * np.exp(-abs(i[:, None] - i[None]) / rate / tau) + white * np.eye(n)
    s = c[:, on:off].mean(1) - c[:, :on].mean(1)
    s = s - s[:on].mean()
    return s / s[on:off].mean()


def selection_pass_rate(on, off, rate, white, tau, trials=30, alpha=0.05, n=400):
    """Share of pixels of the noise of `selection_trace` that a two-sample t-test would call changed.

    The test is the paper's sorting test: pre-stimulus against stimulus means over the trials, p < alpha.
    Pixels and trials are taken as independent. The two means of a trial correlate by r, so with u and v
    their scaled sum and difference (variances 1 + r and 1 - r, independent), t^2 is
    trials * 2 * mean(v)^2 / (var(u) + var(v)). Integrated over n quantiles of each variance.
    """
    i = np.arange(off)
    c = (1 - white) * np.exp(-abs(i[:, None] - i[None]) / rate / tau) + white * np.eye(off)
    a, b = slice(0, on), slice(on, off)
    r = c[a, b].mean() / np.sqrt(c[a, a].mean() * c[b, b].mean())
    q = stats.chi2.ppf((np.arange(n) + 0.5) / n, trials - 1) / (trials - 1)
    pooled = (1 + r) * q[:, None] + (1 - r) * q[None]
    crit = stats.t.ppf(1 - alpha / 2, 2 * trials - 2)
    return float(2 * stats.norm.sf(crit * np.sqrt(pooled / (2 * (1 - r)))).mean())


def _varpro(design, y, starts):
    res = lambda p: y - design(p) @ np.linalg.lstsq(design(p), y, rcond=None)[0]
    return min((least_squares(res, s) for s in starts), key=lambda r: r.cost)


def fit_free(t, y, constant):
    """The same sum with amplitudes of any sign; best of 12 starts. Returns fast, slow."""
    def design(p):
        c = [1 - np.exp(-t / np.exp(np.clip(q, -7, 10))) for q in p]
        return np.stack(c + ([np.ones_like(t)] if constant else []), 1)
    r = _varpro(design, y, itertools.product(np.log([.03, .1, .25, .6]), np.log([1.5, 6, 20])))
    return tuple(np.sort(np.exp(np.clip(r.x, -7, 10))))


def fit_exp2(t, y):
    """y = a exp(b t) + c exp(d t); best of 9 starts. Returns -1/b and -1/d, the more negative rate first."""
    r = _varpro(lambda p: np.exp(t[:, None] * np.clip(p, -500, 20)[None]), y,
                itertools.product([-20, -4, -1.5], [-.4, -.05, .1]))
    return tuple(-1 / np.sort(r.x))


def rss_exp2_at(t, y, t1, t2):
    """Residual sum of squares of the model of `fit_exp2` with its two constants held fixed."""
    x = np.exp(-t[:, None] / np.array([[t1, t2]]))
    return float(((y - x @ np.linalg.lstsq(x, y, rcond=None)[0]) ** 2).sum())
