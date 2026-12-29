"""Loading and shared measures for van Beest, Mukherjee, Kirchberger et al. (2021) on EBRAINS
dataset VKV1-X9C (v1, Knowledge Graph id 1e311509-1dba-437b-b9bf-396ab6ccb553).

Every file is streamed into memory from the EBRAINS data proxy with fsspec; nothing is written to
disk. Where a parameter comes from is said beside it: the claims file (claims/beest-2019.yaml),
the paper (doi:10.1038/s41467-021-24311-5, cited by section), the authors' code deposited with
the data (Code/FoceaPaper_Figure<n>_Createfigure.m, Code/pRF_examplecode.m, Code/resslidefit.m),
an assumption, or a standard choice that cannot change a result.
"""
import builtins
import io
import time

import fsspec
import numpy as np
import scipy.io as sio

DATASET = "vkv1-x9c"  # the registry's identifier (EBRAINS:VKV1-X9C)
KG_ID = "1e311509-1dba-437b-b9bf-396ab6ccb553"
DOI = "10.25493/VKV1-X9C"
VERSION = "v1"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"

FWHM = 2 * np.sqrt(2 * np.log(2))  # sigma to FWHM, Methods equation 3 and every script of the code
FOCEA = (0.0, 20.0)  # [azimuth, elevation] of the focea, Methods equation 7


def list_files():
    """The dataset's file list from the data proxy (name, bytes)."""
    import requests
    for attempt in range(6):  # the proxy sometimes answers 500 ("Error accessing KG") for a while
        r = requests.get(BASE, params={"limit": 500}, timeout=120)
        if r.ok:
            break
        time.sleep(20 * (attempt + 1))
    r.raise_for_status()
    objs = r.json()["objects"]
    return [(o["name"], o["bytes"]) for o in objs]


def read_bytes(name):
    """Stream one file of the dataset into memory."""
    from urllib.parse import quote
    for attempt in range(4):
        try:
            with fsspec.open(f"{BASE}/{quote(name)}", "rb") as f:
                return f.read()
        except Exception:
            if attempt == 3:
                raise
            time.sleep(10 * (attempt + 1))


def loadmat(name, **kw):
    """Load a MATLAB v5 file of the dataset from memory with scipy."""
    return sio.loadmat(io.BytesIO(read_bytes(name)), squeeze_me=True, struct_as_record=False, **kw)


class _Mem(bytes):
    pass


def load_table_mat(name):
    """Load a MAT file holding a MATLAB table (an MCOS object scipy cannot read) with mat-io.

    mat-io opens a path; its two readers are given an `open` that serves the in-memory bytes, so
    the file is still not written to disk.
    """
    import matio
    import matio.utils.matheaders as mh
    import matio.v5.matreader5 as mr

    def _open(p, mode="rb", *a, **k):
        return io.BytesIO(p) if isinstance(p, _Mem) else builtins.open(p, mode, *a, **k)

    mh.open = _open
    mr.open = _open
    return matio.load_from_mat(_Mem(read_bytes(name)))


def r_ecc(azi, ele, centre=FOCEA):
    """r-eccentricity (deg), Methods equation 7, in the form the deposited code computes it:
    atand(sqrt(tand(da)^2 + tand(de)^2 / cosd(da)^2)), da = azi - centre azimuth,
    de = ele - centre elevation."""
    da = np.radians(np.asarray(azi, float) - centre[0])
    de = np.radians(np.asarray(ele, float) - centre[1])
    return np.degrees(np.arctan(np.sqrt(np.tan(da) ** 2 + np.tan(de) ** 2 / np.cos(da) ** 2)))


def ols(y, X):
    """Ordinary least squares with a constant, as MATLAB regstats: returns the statsmodels fit."""
    import statsmodels.api as sm
    return sm.OLS(np.asarray(y, float), sm.add_constant(np.asarray(X, float))).fit()


# ---------------------------------------------------------------- electrophysiology (Fig. 2)

def ephys_sites(rthresh=0.33, bthresh=1.0, layer=None):
    """Recording sites of RF_analysis_everything.mat kept as in FoceaPaper_Figure2_Createfigure.m:
    r2 > rthresh (0.33, Methods, Electrophysiology; the code's layer analysis, and the amended
    criterion of fig2d-layers-similar-slopes, use 0.3) and BVI < 1
    (Methods), then sites with eccentricity from [0, 0] above 50 deg removed (code). RF size is
    the fitted sigma times FWHM (code). layer: None for all channels; 'superficial', 'L4', 'deep'
    use the code's compartments around the CSD reversal channel r: 1..r-1, r..r+4, r+5..32.
    Returns a dict of arrays: azi, ele, size, recc, pen, mouse, layer."""
    d = loadmat("RF_analysis_everything.mat")
    params, rsq, brat, tank = d["params"], d["RSQ"], d["BRAT"], d["RFTank"]
    out = {k: [] for k in ["azi", "ele", "size", "pen", "mouse", "layer"]}
    for t in range(params.shape[2]):
        r = float(tank[t].Reversal)
        chans = np.arange(1, 33)
        # The code's channel ranges, with MATLAB colon steps from a possibly fractional reversal r
        # and ceil(): superficial 1:(r-1), layer 4 ceil(r:(r+4)), deep ceil((r+5):32). With r = 11.5
        # this gives 1..10, 12..16 and 17..32: channel 11 belongs to no compartment.
        sup = np.arange(1, r - 1 + 1e-9)
        l4 = np.ceil(np.arange(r, r + 4 + 1e-9))
        deep = np.ceil(np.arange(r + 5, 32 + 1e-9))
        comp = np.full(32, -1)
        comp[np.isin(chans, sup)] = 0
        comp[np.isin(chans, l4)] = 1
        comp[np.isin(chans, deep)] = 2
        keep = (rsq[:, t] > rthresh) & (brat[:, t] < bthresh)
        if layer is not None:
            keep &= comp == {"superficial": 0, "L4": 1, "deep": 2}[layer]
        n = int(keep.sum())
        out["azi"].append(params[keep, 0, t])
        out["ele"].append(params[keep, 1, t])
        out["size"].append(params[keep, 2, t] * FWHM)
        out["pen"].append(np.full(n, t))
        out["mouse"].append(np.full(n, int(tank[t].MouseID)))
        out["layer"].append(comp[keep])
    out = {k: np.concatenate(v) for k, v in out.items()}
    ecc0 = r_ecc(out["azi"], out["ele"], centre=(0.0, 0.0))
    keep = ecc0 <= 50
    out = {k: v[keep] for k, v in out.items()}
    out["recc"] = r_ecc(out["azi"], out["ele"])
    out["n_removed_ecc50"] = int((~keep).sum())
    return out


# ---------------------------------------------------------------- two-photon V1 (Figs. 4 and 5)

PX_PER_MM = 764.0  # two-photon pixels per mm, FoceaPaper_Figure4/5_Createfigure.m ("764 pixels per mm")
WINDOWS_UM = (50, 100, 200, 400)  # analysis window radii, Methods, Two-photon pRF analysis


def cells():
    """The V1 cells of Focea_cellData.mat, one dict per mouse (M1 to M3 in file order). RF size
    is the stored sigma (RFsz) times FWHM, as FoceaPaper_Figure4_Createfigure.m does; x, y are
    the ROI positions in image pixels; nx, ny the positions (mm) along the azimuth- and
    elevation-encoding directions, as stored (the rotation and the foceal origin are the
    authors' and are not recomputed here)."""
    d = loadmat("Focea_cellData.mat")
    out = []
    for m in d["Mouse"]:
        out.append(dict(name=str(m.name), date=str(m.date), azi=np.ravel(m.Azi).astype(float),
                        ele=np.ravel(m.Ele).astype(float), x=np.ravel(m.x).astype(float),
                        y=np.ravel(m.y).astype(float), size=np.ravel(m.RFsz) * FWHM,
                        nx=np.ravel(m.nx).astype(float), ny=np.ravel(m.ny).astype(float)))
    return out


def expfun(v, a, b):
    """Methods equation 13 in the form of the deposited code (FoceaPaper_Figure4_Createfigure.m):
    x = exp(log(|v| / a) / b) * sign(v)."""
    v = np.asarray(v, float)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.sign(v) * np.exp(np.log(np.abs(v) / a) / b)


def fit_expfun(v, x, robust=True):
    """Fit equation 13. robust=True: least absolute residuals (Methods, "robust nonlinear
    least-absolute residual regression"; the code's 'robust','LAR'), by Nelder-Mead from the
    least-squares solution. robust=False: least squares (the code's choice for elevation and
    eccentricity). Start point [30, 1] as in the code. Returns (a, b), residuals x - fit
    (MATLAB's J.residuals has the same sign convention: data minus fit)."""
    from scipy.optimize import curve_fit, minimize
    v = np.asarray(v, float)
    x = np.asarray(x, float)
    p, _ = curve_fit(expfun, v, x, p0=[30.0, 1.0], maxfev=20000)
    if robust:
        r = minimize(lambda q: np.nansum(np.abs(x - expfun(v, *q))), p, method="Nelder-Mead",
                     options=dict(xatol=1e-9, fatol=1e-12, maxiter=40000, maxfev=40000))
        p = r.x
    return p, x - expfun(v, *p)


def iqr(a, axis=-1):
    """Interquartile range with MATLAB's prctile convention (midpoint, numpy 'hazen')."""
    q = np.percentile(a, [25, 75], axis=axis, method="hazen")
    return q[1] - q[0]


def resslide_bins(x, n):
    """The bins of Code/resslidefit.m: cells sorted by x, consecutive groups of n (the last
    group may be shorter). Returns the sort order and the list of index slices."""
    order = np.argsort(x, kind="stable")
    edges = list(range(0, len(x), n))
    return order, [slice(s, min(s + n, len(x))) for s in edges]


def iqr_slope_bins(x, res, rl, n=None):
    """Reading (a) of fig4e: ten non-overlapping bins of 10% of the cells each (Methods;
    resslidefit.m with n = round(0.1 * N)), IQR of residuals per bin, bin centre = mean x,
    linear regression of IQR on |centre| over bins with rl[0] < centre < rl[1] (resslidefit.m).
    Returns slope, intercept, centres, iqrs."""
    x = np.asarray(x, float)
    res = np.asarray(res, float)
    n = n or int(np.round(0.1 * len(x)))
    order, bins = resslide_bins(x, n)
    xs, rs = x[order], res[order]
    xc = np.array([xs[b].mean() for b in bins])
    yr = np.array([iqr(rs[b]) for b in bins])
    k = (xc > rl[0]) & (xc < rl[1])
    A = np.c_[np.abs(xc[k]), np.ones(k.sum())]
    beta = np.linalg.lstsq(A, yr[k], rcond=None)[0]
    return beta[0], beta[1], xc, yr


def iqr_slope_sliding(x, res, lo=0.0, hi=50.0, width=10.0, step=1.0):
    """Reading (b) of fig4e: 10 deg sliding windows from 0 to 50 deg (Results; Fig. 4d legend),
    step 1 deg (the claims file's choice; not given by the paper). IQR per window, regressed on
    the window centre. Windows with fewer than 4 cells are skipped (a standard choice)."""
    x = np.asarray(x, float)
    res = np.asarray(res, float)
    cs, ys = [], []
    for s in np.arange(lo, hi - width + 1e-9, step):
        k = (x >= s) & (x < s + width)
        if k.sum() >= 4:
            cs.append(s + width / 2)
            ys.append(iqr(res[k]))
    cs, ys = np.array(cs), np.array(ys)
    beta = np.polyfit(cs, ys, 1)
    return beta[0], beta[1], cs, ys


def hull_prf(azi, ele, diam, n_angles=72, grid=np.arange(-100, 101)):
    """pRF of a set of RFs (Methods, Two-photon pRF analysis; FoceaPaper_Figure4/5): circles of
    diameter `diam` at each RF centre (n_angles points; 72 for cells, rad = 0:5:355, and 36 for
    raw-image pixels, rad = 0:10:350, as in the code), the convex hull of all circle points, its
    area counted on the code's 1 deg grid from -100 to 100 deg (inpolygon, boundary included),
    pRF diameter = 2 sqrt(area / pi), and the centroid of the grid points inside the hull
    (regionprops Centroid, rounded to the grid, as the code). Returns (diameter, centroid azimuth,
    centroid elevation)."""
    from matplotlib.path import Path
    from scipy.spatial import ConvexHull, QhullError
    ang = np.radians(np.arange(n_angles) * (360.0 / n_angles))
    r = np.asarray(diam, float)[:, None] / 2
    px = (np.cos(ang)[None, :] * r + np.asarray(azi, float)[:, None]).ravel()
    py = (np.sin(ang)[None, :] * r + np.asarray(ele, float)[:, None]).ravel()
    ok = np.isfinite(px) & np.isfinite(py)
    pts = np.c_[px[ok], py[ok]]
    if len(pts) < 3:
        return np.nan, np.nan, np.nan
    try:
        h = ConvexHull(pts)
    except QhullError:
        return np.nan, np.nan, np.nan
    poly = pts[h.vertices]
    lo = max(grid[0], int(np.floor(poly[:, 0].min()))), max(grid[0], int(np.floor(poly[:, 1].min())))
    hi = min(grid[-1], int(np.ceil(poly[:, 0].max()))), min(grid[-1], int(np.ceil(poly[:, 1].max())))
    if hi[0] < lo[0] or hi[1] < lo[1]:
        return 0.0, np.nan, np.nan
    gx, gy = np.meshgrid(np.arange(lo[0], hi[0] + 1), np.arange(lo[1], hi[1] + 1))
    g = np.c_[gx.ravel(), gy.ravel()]
    inside = Path(poly).contains_points(g, radius=1e-9) | Path(poly).contains_points(g, radius=-1e-9)
    n = inside.sum()
    if n == 0:
        return 0.0, np.nan, np.nan
    ca = np.round(g[inside, 0].mean())
    ce = np.round(g[inside, 1].mean())
    return 2 * np.sqrt(n / np.pi), ca, ce


def cell_windows(m, radius_um):
    """Windows of radius `radius_um` centred on each cell ROI (Methods; FoceaPaper_Figure4).
    For each window: number of cells, pRF from the convex hull, hull centroid, mean RF centre,
    the centre cell's RF centre, and the mean Euclidean distance of the cells' RF centres from
    their mean (the scatter measure of Supplementary Fig. 6a, applied to cells)."""
    rad_px = radius_um * 1e-3 * PX_PER_MM
    rows = []
    for c in range(len(m["azi"])):
        z = np.hypot(m["x"] - m["x"][c], m["y"] - m["y"][c])
        f = np.flatnonzero(z < rad_px)
        d, ca, ce = hull_prf(m["azi"][f], m["ele"][f], m["size"][f])
        ma, me = m["azi"][f].mean(), m["ele"][f].mean()
        rows.append(dict(cell=c, n=len(f), prf=d, hull_azi=ca, hull_ele=ce, mean_azi=ma,
                         mean_ele=me, cell_azi=m["azi"][c], cell_ele=m["ele"][c],
                         scatter=np.mean(np.hypot(m["azi"][f] - ma, m["ele"][f] - me))))
    return rows


def neuropil():
    """Raw-image (cells plus neuropil) maps of Focea_neuropilData.mat, one dict per mouse, with
    the V1 border. Prf is used as a diameter (FWHM), as FoceaPaper_Figure5_Createfigure.m does
    (circle radius Prf / 2)."""
    d = loadmat("Focea_neuropilData.mat")
    out = []
    for m, v in zip(d["Mouse"], d["V1"]):
        out.append(dict(name=str(m.name), date=str(m.date), azi=m.Azi, ele=m.Ele, prf=m.Prf,
                        v1x=np.ravel(v.x), v1y=np.ravel(v.y)))
    return out


def neuropil_windows(m, radius_um, ds=10, step=50, max_nan=0.25):
    """Windows on the raw-image maps as in FoceaPaper_Figure5_Createfigure.m: centres on a grid
    every 50 pixels (MATLAB 1:50:3056 by 1:50:1920), maps downsampled by 10 (1:10:end), a window
    kept when its centre pixel has data and less than 25% of its downsampled pixels are NaN
    (Methods: "at least 75% of pixels hold data"). Per window: NaN fraction, mean RF centre,
    mean Euclidean distance of pixel RF centres from it (Supplementary Fig. 6a), and the hull pRF
    with 36 points per circle (code). Returns a list of dicts."""
    A, E, S = m["azi"], m["ele"], m["prf"]
    ny_, nx_ = A.shape
    Kad, Ked, Ksd = A[::ds, ::ds], E[::ds, ::ds], S[::ds, ::ds]
    fy, fx = np.meshgrid(np.arange(0, ny_, ds), np.arange(0, nx_, ds), indexing="ij")
    rad_px = radius_um * 1e-3 * PX_PER_MM
    rows = []
    for cy in range(0, ny_, step):
        for cx in range(0, nx_, step):
            if np.isnan(A[cy, cx]):
                continue
            k = np.hypot(fx - cx, fy - cy) < rad_px
            a, e, s = Kad[k], Ked[k], Ksd[k]
            nanfact = np.mean(np.isnan(a) | np.isnan(e))
            if nanfact >= max_nan:
                continue
            ma, me = np.nanmean(a), np.nanmean(e)
            d, ca, ce = hull_prf(a, e, s, n_angles=36)
            rows.append(dict(cx=cx, cy=cy, nanfact=nanfact, n=int(k.sum()), mean_azi=ma, mean_ele=me,
                             scatter=np.nanmean(np.hypot(a - ma, e - me)), prf=d, hull_azi=ca,
                             hull_ele=ce))
    return rows


# ---------------------------------------------------------------- wide-field pRF fit (Fig. 1b)

def fit_prf_example(n_px=400, gauss_chunk=4000, pix_chunk=20000, nconds=31):
    """The pRF fit of Code/pRF_examplecode.m on the deposited example session
    (Focea_ExampleWFData.mat, `evoked`, 800 x 800 x 32) with the deposited predicted responses
    (Focea_PredictedResponses.mat: TC, 31 x 112,744 Gaussians, gdets = azimuth, elevation, sigma).
    Pixels: round(linspace(1, 800, 400)) in x and y (code). Conditions 1 to 31 (code: the 31 bar
    stimuli; the 32nd plane of `evoked` is not used by the code). For each pixel and Gaussian the
    gain is the regression without constant (lscov), Gaussians with negative gain excluded (code),
    and the Gaussian of least squared error kept. With b = tc'y / tc'tc >= 0 the squared error is
    y'y - (tc'y)^2 / tc'tc, so the best Gaussian maximises (tc'y)^2 / tc'tc over tc'y >= 0.
    Fit quality is Pearson's r between the prediction (b * tc) and the 31 responses (code), which
    for b > 0 is the correlation of tc with y. Returns dict of 400 x 400 maps: azi, ele, fwhm, r,
    beta, and the response matrix used."""
    ev = loadmat("Focea_ExampleWFData.mat")["evoked"]
    pr = loadmat("Focea_PredictedResponses.mat")
    TC, gd = pr["TC"].astype(np.float64), pr["gdets"]
    sel = np.round(np.linspace(1, ev.shape[0], n_px)).astype(int) - 1
    Y = ev[np.ix_(sel, sel, np.arange(nconds))]  # rows = y index, cols = x index
    del ev
    Y = Y.reshape(-1, nconds).T.astype(np.float64)  # conds x pixels, row-major over (y, x)
    P = Y.shape[1]
    tn = (TC ** 2).sum(0)
    best = np.full(P, -np.inf)
    ind = np.zeros(P, dtype=np.int64)
    num = np.zeros(P)
    for p0 in range(0, P, pix_chunk):
        Yc = Y[:, p0:p0 + pix_chunk]
        for g0 in range(0, TC.shape[1], gauss_chunk):
            C = TC[:, g0:g0 + gauss_chunk].T @ Yc  # gauss x pixels
            score = np.where(C >= 0, C * C / tn[g0:g0 + gauss_chunk, None], -np.inf)
            j = np.argmax(score, axis=0)
            s = score[j, np.arange(score.shape[1])]
            better = s > best[p0:p0 + pix_chunk]
            idx = np.arange(p0, p0 + Yc.shape[1])[better]
            best[idx] = s[better]
            ind[idx] = g0 + j[better]
            num[idx] = C[j[better], np.flatnonzero(better)]
    beta = np.where(np.isfinite(best), num / tn[ind], np.nan)
    tc = TC[:, ind]
    tcc = tc - tc.mean(0)
    yc = Y - Y.mean(0)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = (tcc * yc).sum(0) / np.sqrt((tcc ** 2).sum(0) * (yc ** 2).sum(0))
    r[~np.isfinite(best) | (beta <= 0)] = np.nan
    shp = (n_px, n_px)
    return dict(azi=gd[ind, 0].reshape(shp), ele=gd[ind, 1].reshape(shp),
                fwhm=(gd[ind, 2] * FWHM).reshape(shp), r=r.reshape(shp), beta=beta.reshape(shp),
                Y=Y, pred=(tc * beta).T.reshape(shp + (nconds,)), n_gauss=TC.shape[1])
