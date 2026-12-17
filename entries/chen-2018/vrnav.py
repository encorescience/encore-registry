"""Loading and spatial measures for EBRAINS dataset 10.25493/R6ZZ-400 (Chen et al. 2018, eLife).

The dataset is one MATLAB file, ``all11generalshuffle.mat``, holding ``Res_out``: one session for
each of 11 mice, each with a real-world trial (R, ``trialData{1}``) and a virtual one (VR,
``trialData{2}``). The file is streamed from the EBRAINS data proxy into memory; nothing is
written to disk.

Where each parameter comes from:

- Rate maps: 1.5 x 1.5 cm bins, spike and dwell maps each smoothed with a 5 x 5 boxcar, then
  divided (paper, Methods, "Firing rate map construction and spatial cell classification").
  Bins never visited are left out (claims file, opening comment; a standard choice).
- Spatial information: Skaggs bits/spike (claims file, opening comment; the paper does not define
  it).
- Shuffles: spike train offset circularly by at least 4 s relative to position, 1000 times
  (Methods, same section, for place cells; the claims file's reading (a) for grid, speed and
  head-direction cells, upper bound the trial length minus 4 s).
- Classification thresholds: 99th percentile of the shuffle, peak rate above 2 Hz for place and
  grid cells (Methods, same section).
- Grid shuffles (``grid_shuffle=True``): the dmec-cell-counts generator's offsets; seeds after the
  first recompute only cells within ``GRID_NEAR`` of their first threshold (a standard choice to
  save time; thresholds move by less than that between seeds, as the notebook prints).
- Gridness: Burgess et al. 2005 / Sargolini et al. 2006 as read in the claims file, reading (a)
  the ring holding the six central peaks, reading (b) the maximum over expanding rings. The
  autocorrelogram is the standard Pearson autocorrelogram over overlapping visited bins
  (a standard choice, the paper does not define it).
- Grid scale: median distance from the centre to the six nearest autocorrelogram peaks (claims
  file reading).
- Direction: 6 degree bins (claims file, a standard choice), head direction from the LEDs
  (``posData.dir``; Methods, "Behavioral analyses": in VR "head orientation was tracked as in R").
  Directional information is Skaggs information over direction bins; Rayleigh vector length of the
  rate-weighted polar plot; tuning width is the width of the polar plot at half its peak (claims
  file readings).
- pxd model: Burgess et al. 2005, rate(x, d) = P(x) D(d), fitted by the alternating maximum
  likelihood updates of that paper, iterated until the largest relative change is below 1e-6 or
  200 iterations (the stopping rule is not stated; a standard choice that does not change the
  fitted factors once converged).
- Speed: ``posData.speed``, the file's post-processed speed (it equals the displacement of
  ``posData.xy`` per 0.02 s sample, and ``xy`` is the LED positions smoothed with a boxcar of
  about 400 ms, as the Methods' "Behavioral analyses" say; checked in the notebook). Speed cells:
  Pearson r of speed and spikes per 0.02 s position sample (Methods, McNaughton et al. 1983).
- Units of position: R positions are taken as cm. VR positions span 0 to 67.33 units in both the
  60 cm and the 90 cm virtual squares; the file does not state their unit. Two readings are kept:
  ``vr_scale='size'`` (units converted to virtual cm so that 67.33 units is the arena width) and
  ``vr_scale='raw'`` (units used as cm). This is an assumption (see the notebook).
"""
import io
import zlib

import fsspec
import numpy as np
import scipy.io as sio
from scipy import ndimage, stats

KG_ID = "e675d539-6932-415c-8ece-f9017fb30893"
URL = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}/all11generalshuffle.mat"
OSF_URL = "https://osf.io/download/aje9v/"  # 2dVR_data.mat, OSF:yvmf4, file version 1
PAPER = "chen-2018"
VR_EXTENT = 67.333  # observed bounds of VR positions, file units (see the notebook's data check)
POS_RATE = 50.0
BIN = 1.5
SHUF_MIN = 4.0  # s


def seed(claim):
    return zlib.crc32(f"{PAPER}/{claim}".encode())


def load_raw(url=URL):
    with fsspec.open(url, "rb", block_size=2**24) as f:
        b = f.read()
    d = sio.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)
    del b
    return d


def vr_size(trialtype):
    return 90.0 if "90" in trialtype else 60.0


def reduce(res_out):
    """Reduce Res_out to what the analyses use: per animal and trial, positions, speed, head
    direction, and per cell the 0-based position sample of each spike."""
    animals = []
    for a in res_out:
        an = dict(animal=int(a.AnimalN), day=int(a.Day), implant=str(a.ImplantType),
                  trialname=[str(x) for x in a.trialname], trialtype=[str(x).upper() for x in a.trialtype],
                  trials=[])
        for j, t in enumerate(a.trialData):
            p = t.posData
            n = len(p.times)
            spikes = {}
            tet_counts = {}
            clipped = 0
            for s in np.atleast_1d(t.spikeData):
                tet_counts[int(s.trode_id)] = int(np.size(s.cut))
                if not np.size(s.cut):
                    continue
                cut = np.asarray(s.cut).astype(int)
                ps = np.asarray(s.pos_sample).astype(np.int64) - 1  # 1-based in the file
                clipped += int(((ps < 0) | (ps > n - 1)).sum())
                ps = np.clip(ps, 0, n - 1)
                for c in np.unique(cut):
                    if c == 0:
                        continue
                    spikes[(int(s.trode_id), int(c))] = ps[cut == c]
            ci = np.atleast_2d(t.cellidx).astype(int)
            sh = np.atleast_1d(t.shuffle)
            stored = {(int(r[0]), int(r[1])): dict(flag=int(r[2]), value=float(s.value),
                                                  threshold=float(s.threshold), isspatial=int(s.isspatial),
                                                  n_shuffle=int(np.size(s.vshuffle)),
                                                  pct_below_thr=float(np.mean(np.asarray(s.vshuffle, float) < float(s.threshold)) * 100),
                                                  shuffle_median=float(np.median(s.vshuffle)))
                      for r, s in zip(ci, sh)}
            an["trials"].append(dict(
                kind="R" if j == 0 else "VR", trialtype=an["trialtype"][j],
                tlength=float(t.tlength), n=n,
                xy=np.asarray(p.xy, float), speed=np.asarray(p.speed, float),
                hd=np.asarray(p.dir, float), dir_disp=np.asarray(p.dir_disp, float),
                eeg_exists=int(t.eegData.exists) if hasattr(t.eegData, "exists") else -1,
                led=np.asarray(p.led_pos, float), spikes_clipped=clipped,
                spikes=spikes, tet_counts=tet_counts, cells=[(int(r[0]), int(r[1])) for r in ci], stored=stored))
        animals.append(an)
    return animals


def positions_cm(trial, vr_scale="size"):
    """Positions in cm under the chosen reading of VR units, and the environment width in cm."""
    xy = trial["xy"].copy()
    if trial["kind"] == "R":
        return xy, 60.0, 1.0
    if vr_scale == "size":
        f = vr_size(trial["trialtype"]) / VR_EXTENT
        return xy * f, vr_size(trial["trialtype"]), f
    return xy, VR_EXTENT, 1.0


# ---------------------------------------------------------------- rate maps
class Binner:
    """Bins positions once per trial; rate maps for any spike-count vector over samples."""

    def __init__(self, xy, width, binsize=BIN, mask=None):
        nb = int(np.ceil(width / binsize))
        self.nb = nb
        ij = np.floor(xy / binsize).astype(int)
        ij = np.clip(ij, 0, nb - 1)
        self.idx = ij[:, 1] * nb + ij[:, 0]  # row = y, col = x
        if mask is not None:
            self.idx = np.where(mask, self.idx, -1)
        ok = self.idx >= 0
        dwell = np.bincount(self.idx[ok], minlength=nb * nb).reshape(nb, nb) / POS_RATE
        self.dwell_raw = dwell
        self.visited = dwell > 0
        self.dwell_s = ndimage.uniform_filter(dwell, 5, mode="constant") * 25

    def ratemap(self, counts):
        """counts: spikes per position sample (length n) or an index array of samples."""
        ok = self.idx >= 0
        if counts.ndim == 1 and counts.dtype.kind == "i" and len(counts) != len(self.idx):
            sp = np.bincount(self.idx[counts][self.idx[counts] >= 0], minlength=self.nb ** 2)
        else:
            sp = np.bincount(self.idx[ok], weights=counts[ok], minlength=self.nb ** 2)
        sp = ndimage.uniform_filter(sp.reshape(self.nb, self.nb).astype(float), 5, mode="constant") * 25
        with np.errstate(invalid="ignore", divide="ignore"):
            rm = sp / self.dwell_s
        rm[~self.visited] = np.nan
        return rm

    def ratemaps_shuffled(self, ps, shifts, n):
        """Rate maps for spikes at samples ps shifted circularly by each of shifts (samples)."""
        nb2 = self.nb ** 2
        out = np.empty((len(shifts), self.nb, self.nb))
        for k0 in range(0, len(shifts), 100):
            sh = shifts[k0:k0 + 100]
            idx = self.idx[(ps[None, :] + sh[:, None]) % n]
            off = np.arange(len(sh))[:, None] * nb2
            good = idx >= 0
            cnt = np.bincount((idx + off)[good], minlength=len(sh) * nb2).reshape(len(sh), self.nb, self.nb)
            out[k0:k0 + len(sh)] = ndimage.uniform_filter(cnt.astype(float), (1, 5, 5), mode="constant") * 25
        with np.errstate(invalid="ignore", divide="ignore"):
            out = out / self.dwell_s[None]
        out[:, ~self.visited] = np.nan
        return out


def spatial_info(rm, dwell):
    """Skaggs information (bits/spike); rm may be (..., nb, nb); dwell is the raw dwell map."""
    v = dwell > 0
    p = dwell[v] / dwell[v].sum()
    r = rm[..., v]
    mr = np.nansum(r * p, axis=-1)
    with np.errstate(invalid="ignore", divide="ignore"):
        q = r / mr[..., None]
        t = np.where(q > 0, p * q * np.log2(q), 0.0)
    return np.nansum(t, axis=-1)


def field_size(rm, contiguous=False):
    """Bins above 50% of peak as a proportion of visited bins (Figure 3F legend); reading (b)
    keeps only the contiguous field holding the peak."""
    v = ~np.isnan(rm)
    pk = np.nanmax(rm)
    above = np.where(v, rm, 0) > 0.5 * pk
    if contiguous:
        lab, _ = ndimage.label(above)
        i = np.unravel_index(np.nanargmax(rm), rm.shape)
        above = lab == lab[i]
    return above.sum() / v.sum()


# ---------------------------------------------------------------- autocorrelogram and gridness
def autocorr(rm):
    """Pearson spatial autocorrelogram over overlapping visited bins, via FFT; lags with fewer
    than 20 overlapping bins are NaN."""
    rms = rm if rm.ndim == 3 else rm[None]
    v = (~np.isnan(rms)).astype(float)
    x = np.nan_to_num(rms)
    nb = rms.shape[-1]
    sz = 2 * nb - 1
    from scipy import fft as sfft
    F = lambda a: sfft.rfft2(a, s=(sz, sz), workers=-1)
    I = lambda a: np.fft.fftshift(sfft.irfft2(a, s=(sz, sz), workers=-1), axes=(-2, -1))
    Fv, Fx, Fx2 = F(v), F(x), F(x * x)
    n = np.round(I(Fv * np.conj(Fv)))
    sx = I(Fx * np.conj(Fv)); sy = I(Fv * np.conj(Fx))
    sxy = I(Fx * np.conj(Fx))
    sx2 = I(Fx2 * np.conj(Fv)); sy2 = I(Fv * np.conj(Fx2))
    with np.errstate(invalid="ignore", divide="ignore"):
        num = n * sxy - sx * sy
        den = np.sqrt(np.clip(n * sx2 - sx ** 2, 0, None)) * np.sqrt(np.clip(n * sy2 - sy ** 2, 0, None))
        ac = num / den
    ac[n < 20] = np.nan
    return ac if rm.ndim == 3 else ac[0]


_rot_cache = {}


def _rot_index(sz, ang):
    key = (sz, ang)
    if key not in _rot_cache:
        c = (sz - 1) / 2
        yy, xx = np.mgrid[0:sz, 0:sz] - c
        a = np.deg2rad(ang)
        xr = np.cos(a) * xx - np.sin(a) * yy + c
        yr = np.sin(a) * xx + np.cos(a) * yy + c
        xi = np.round(xr).astype(int); yi = np.round(yr).astype(int)
        ok = (xi >= 0) & (xi < sz) & (yi >= 0) & (yi < sz)
        _rot_cache[key] = (np.where(ok, yi, 0), np.where(ok, xi, 0), ok)
    return _rot_cache[key]


def _ring_corr(acs, ringmask, ang):
    """Pearson correlation between each autocorrelogram and its rotation by ang within ringmask."""
    sz = acs.shape[-1]
    yi, xi, ok = _rot_index(sz, ang)
    rot = acs[:, yi, xi]
    m = ringmask & ok
    a = acs[:, m]; b = rot[:, m]
    good = ~np.isnan(a) & ~np.isnan(b)
    a = np.where(good, a, 0); b = np.where(good, b, 0); k = good.sum(1)
    with np.errstate(invalid="ignore", divide="ignore"):
        ma = a.sum(1) / k; mb = b.sum(1) / k
        cov = (a * b).sum(1) / k - ma * mb
        va = (a * a).sum(1) / k - ma ** 2; vb = (b * b).sum(1) / k - mb ** 2
        return cov / np.sqrt(va * vb)


def _ring_corrs(acs, masks):
    """Pearson correlation of each autocorrelogram with its rotations by 30 to 150 degrees within
    each of several ring masks at once (sums over the masks as one matrix product); returns
    {angle: (n, nmasks)}. Gives the same values as _ring_corr mask by mask."""
    sz = acs.shape[-1]
    M = np.stack([m.ravel() for m in masks], 1).astype(float)
    sel = M.any(1)
    M = M[sel]
    a0 = acs.reshape(len(acs), -1)[:, sel]
    out = {}
    for ang in (30, 60, 90, 120, 150):
        yi, xi, ok = _rot_index(sz, ang)
        b0 = acs[:, yi, xi].reshape(len(acs), -1)[:, sel]
        inb = ok.ravel()[sel][None]
        good = ~np.isnan(a0) & ~np.isnan(b0) & inb
        # an infinite autocorrelation (zero variance in the overlap) makes its ring's correlation
        # undefined, as in _ring_corr; it is zeroed here so that it does not reach other rings
        bad = ((np.isinf(a0) | np.isinf(b0)) & good).astype(float) @ M > 0
        good &= np.isfinite(a0) & np.isfinite(b0)
        a = np.where(good, a0, 0); b = np.where(good, b0, 0)
        k = good.astype(float) @ M
        with np.errstate(invalid="ignore", divide="ignore"):
            ma = (a @ M) / k; mb = (b @ M) / k
            cov = ((a * b) @ M) / k - ma * mb
            va = ((a * a) @ M) / k - ma ** 2; vb = ((b * b) @ M) / k - mb ** 2
            r = cov / np.sqrt(va * vb)
        r[bad] = np.nan
        out[ang] = r
    return out


def _gridness_from_rings(acs, rings):
    """Gridness for each autocorrelogram (n, sz, sz) under per-map ring masks (n, sz, sz) or a
    list of shared masks (maximum taken)."""
    sz = acs.shape[-1]
    if isinstance(rings, list):
        c = _ring_corrs(acs, rings)
        g = np.fmin(c[60], c[120]) - np.fmax(np.fmax(c[30], c[90]), c[150])
        return np.where(np.isnan(g), -np.inf, g).max(1)
    out = np.full(len(acs), np.nan)
    for i in range(len(acs)):
        if rings[i] is not None:
            out[i] = _gridness_one(acs[i:i + 1], rings[i])[0]
    return out


def _gridness_one(acs, mask):
    c = {a: _ring_corr(acs, mask, a) for a in (30, 60, 90, 120, 150)}
    return np.fmin(c[60], c[120]) - np.fmax(np.fmax(c[30], c[90]), c[150])


def central_peaks(ac, min_dist=2):
    """Peaks of the autocorrelogram (local maxima above 0 in a 5 x 5 neighbourhood), sorted by
    distance from the centre, centre excluded; returns (distances, coordinates)."""
    sz = ac.shape[-1]
    c = (sz - 1) / 2
    a = np.nan_to_num(ac, nan=-1)
    mx = ndimage.maximum_filter(a, size=5)
    pk = (a == mx) & (a > 0)
    yy, xx = np.nonzero(pk)
    d = np.hypot(yy - c, xx - c)
    keep = d > min_dist
    yy, xx, d = yy[keep], xx[keep], d[keep]
    o = np.argsort(d)
    return d[o], np.c_[yy[o], xx[o]]


def ring_six_peaks(ac):
    """Reading (a): ring mask from the six central peaks (inner radius half the nearest peak
    distance, outer radius the sixth peak distance plus the mean peak radius), as in Sargolini et
    al. 2006, following Burgess et al. 2005."""
    sz = ac.shape[-1]
    c = (sz - 1) / 2
    d, _ = central_peaks(ac)
    if len(d) < 3:
        return None
    d6 = d[:6]
    yy, xx = np.mgrid[0:sz, 0:sz]
    r = np.hypot(yy - c, xx - c)
    inner = d6[0] / 2
    outer = d6[-1] + d6[0] / 2
    return (r >= inner) & (r <= outer)


def gridness(rm, reading="a"):
    ac = autocorr(rm)
    return gridness_ac(ac[None], reading)[0], ac


def gridness_ac(acs, reading="a"):
    sz = acs.shape[-1]
    c = (sz - 1) / 2
    yy, xx = np.mgrid[0:sz, 0:sz]
    r = np.hypot(yy - c, xx - c)
    if reading == "a":
        # ring per map from its six central peaks; maps sharing a ring (radii rounded to half a
        # bin) are computed together
        a = np.nan_to_num(acs, nan=-1)
        mx = ndimage.maximum_filter(a, size=(1, 5, 5))
        pk = (a == mx) & (a > 0) & (r[None] > 2)
        out = np.full(len(acs), np.nan)
        keys = {}
        for i in range(len(acs)):
            d = np.sort(r[pk[i]])[:6]
            if len(d) < 3:
                continue
            key = (round(d[0] / 2 * 2) / 2, round((d[-1] + d[0] / 2) * 2) / 2)
            keys.setdefault(key, []).append(i)
        for (inner, outer), ii in keys.items():
            out[ii] = _gridness_one(acs[ii], (r >= inner) & (r <= outer))
        return out
    rings = [(r >= 4) & (r <= R) for R in range(10, int(sz / 2) - 2, 3)]
    return _gridness_from_rings(acs, rings)


def grid_scale(ac, binsize):
    d, _ = central_peaks(ac)
    if len(d) < 3:
        return np.nan
    return float(np.median(d[:6]) * binsize)


# ---------------------------------------------------------------- direction
NDIR = 60  # 6 degree bins


def dir_bins(hd):
    return np.clip((np.mod(hd, 360) / (360 / NDIR)).astype(int), 0, NDIR - 1)


def polar(dbin, counts, mask=None):
    """Directional rate (Hz) per 6 degree bin, dwell (s) per bin."""
    m = np.ones(len(dbin), bool) if mask is None else mask
    dw = np.bincount(dbin[m], minlength=NDIR) / POS_RATE
    sp = np.bincount(dbin[m], weights=counts[m], minlength=NDIR)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = sp / dw
    r[dw == 0] = np.nan
    return r, dw


def dir_info(rate, dwell):
    v = (dwell > 0) & ~np.isnan(rate)
    p = dwell[v] / dwell[v].sum()
    r = rate[v]
    mr = (r * p).sum()
    if mr <= 0:
        return np.nan
    q = r / mr
    return float(np.sum(np.where(q > 0, p * q * np.log2(np.where(q > 0, q, 1)), 0)))


ANG = np.deg2rad((np.arange(NDIR) + 0.5) * 360 / NDIR)


def rayleigh(rate):
    r = np.nan_to_num(rate)
    s = r.sum()
    if s <= 0:
        return np.nan, np.nan
    z = (r * np.exp(1j * ANG)).sum() / s
    return float(np.abs(z)), float(np.rad2deg(np.angle(z)) % 360)


def rayleigh_many(rates):
    r = np.nan_to_num(rates)
    s = r.sum(-1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.abs((r * np.exp(1j * ANG)).sum(-1)) / s


def tuning_width(rate):
    """Width (degrees) of the contiguous run of bins at or above half the peak, around the peak."""
    r = np.nan_to_num(rate)
    if r.max() <= 0:
        return np.nan
    i = int(np.argmax(r))
    half = r.max() / 2
    w = 1
    for step in (1, -1):
        k = i
        for _ in range(NDIR - 1):
            k = (k + step) % NDIR
            if r[k] >= half and w < NDIR:
                w += 1
            else:
                break
    return w * 360 / NDIR


def pxd(pos_idx, dbin, counts, mask=None, npos=None, tol=1e-6, maxit=200):
    """Joint place x direction model (Burgess et al. 2005): rate = P[x] * D[d], maximum likelihood
    by alternating updates. Returns D (direction factor, Hz-scaled with P normalised) and the
    directional dwell."""
    m = (pos_idx >= 0) if mask is None else (mask & (pos_idx >= 0))
    xi = pos_idx[m]; di = dbin[m]; c = counts[m]
    ux, xinv = np.unique(xi, return_inverse=True)
    nx = len(ux)
    T = np.bincount(xinv * NDIR + di, minlength=nx * NDIR).reshape(nx, NDIR) / POS_RATE
    Nx = np.bincount(xinv, weights=c, minlength=nx)
    Nd = np.bincount(di, weights=c, minlength=NDIR)
    P = np.full(nx, max(c.sum(), 1) / max(T.sum(), 1e-9))
    D = np.ones(NDIR)
    for _ in range(maxit):
        with np.errstate(invalid="ignore", divide="ignore"):
            Pn = Nx / (T @ D)
            Pn[~np.isfinite(Pn)] = 0
            Dn = Nd / (T.T @ Pn)
            Dn[~np.isfinite(Dn)] = 0
        ch = np.nanmax(np.abs(Dn - D) / np.maximum(D, 1e-12))
        P, D = Pn, Dn
        if ch < tol:
            break
    # scale so that D is a rate in Hz: mean of P weighted by dwell = 1
    w = (T.sum(1) * P).sum() / T.sum()
    D = D * w
    dw = T.sum(0)
    D = np.where(dw > 0, D, np.nan)
    return D, dw


# ---------------------------------------------------------------- shuffles
def shifts(rng, n, k=1000):
    lo = int(SHUF_MIN * POS_RATE)
    return rng.integers(lo, n - lo, size=k)


def speed_r_all_shifts(speed, cnt):
    """Pearson r between speed and the spike count circularly shifted by every lag (FFT)."""
    n = len(speed)
    s = speed - speed.mean(); c = cnt - cnt.mean()
    cc = np.fft.irfft(np.conj(np.fft.rfft(s)) * np.fft.rfft(c), n)
    return cc / (np.sqrt((s * s).sum() * (c * c).sum()) + 1e-12)


def paired(a, b):
    a = np.asarray(a, float); b = np.asarray(b, float)
    ok = ~np.isnan(a) & ~np.isnan(b)
    t, p = stats.ttest_rel(a[ok], b[ok])
    return dict(n=int(ok.sum()), mean_a=float(a[ok].mean()), mean_b=float(b[ok].mean()), t=float(t), p=float(p))


# ---------------------------------------------------------------- per-cell table
GRID_NEAR = 0.2  # thresholds move by up to about 0.1 between seeds (see the notebook)
R_WIDTH = 67.5  # R positions span about 2 to 66 file units; bins cover all of them


def trial_geometry(trial, vr_scale="size"):
    xy, env, f = positions_cm(trial, vr_scale)
    if trial["kind"] == "R":
        width = R_WIDTH
    else:
        width = env if vr_scale == "size" else R_WIDTH
    return xy, width, f


def region_of(stored_flag):
    """The third column of cellidx: 0 for cells tested for place fields (CA1), 1 for cells
    tested for grid fields (dmEC); see the notebook's data check."""
    return "CA1" if stored_flag == 0 else "dmEC"


def cell_table(animals, vr_scale="size", seeds=(0,), grid_readings=("a", "b"), nshuf=1000,
               grid_shuffle=False, cells=None):
    """One row per animal, cell and trial, with every measure the claims use and the 99th
    percentile thresholds of the shuffles under each seed. Grid shuffles only for dmEC cells."""
    import pandas as pd
    rows = []
    shuffled_rv = {}
    for an in animals:
        regions = {}
        for tr in an["trials"]:
            for k, v in tr["stored"].items():
                regions.setdefault(k, region_of(v["flag"]))
        for tr in an["trials"]:
            xy, width, f = trial_geometry(tr, vr_scale)
            b = Binner(xy, width)
            n = tr["n"]
            dbin = dir_bins(tr["hd"])
            spd = tr["speed"] * f
            shuf = {(kind, k): shifts(np.random.default_rng(sd + 7919 * an["animal"] + (tr["kind"] == "VR")), n, nshuf)
                    for kind in seeds for k, sd in enumerate(seeds[kind])}
            for cell in tr["cells"]:
                ps = tr["spikes"].get(cell, np.array([], int))
                cnt = np.bincount(ps, minlength=n).astype(float)
                rm = b.ratemap(cnt)
                si = spatial_info(rm, b.dwell_raw)
                pr, dw = polar(dbin, cnt)
                rv, pdir = rayleigh(pr)
                D, ddw = pxd(b.idx, dbin, cnt)
                row = dict(animal=an["animal"], tetrode=cell[0], cell=cell[1], region=regions[cell],
                           env=tr["kind"], trialtype=tr["trialtype"], vr_size=vr_size(an["trialtype"][1]),
                           nspk=len(ps), mean_rate=len(ps) / tr["tlength"], peak_rate=float(np.nanmax(rm)),
                           si=float(si), field_all=field_size(rm), field_contig=field_size(rm, True),
                           di=dir_info(pr, dw), di_pxd=dir_info(D, ddw), rv=rv, pref_dir=pdir,
                           tw=tuning_width(pr), hd_peak=float(np.nanmax(pr)),
                           stored_value=tr["stored"][cell]["value"], stored_thr=tr["stored"][cell]["threshold"],
                           stored_isspatial=tr["stored"][cell]["isspatial"])
                pk = np.unravel_index(np.nanargmax(rm), rm.shape)
                row["peak_y"], row["peak_x"] = pk
                row["nb"] = b.nb
                row["binsize_env"] = BIN
                # speed correlation, all lags at once
                rs = speed_r_all_shifts(spd, cnt)
                row["speed_r"] = float(rs[0])
                if regions[cell] == "dmEC":
                    ac = autocorr(rm)
                    for rd in grid_readings:
                        row[f"grid_{rd}"] = float(gridness_ac(ac[None], rd)[0])
                    row["grid_scale"] = grid_scale(ac, BIN)
                for si_ in range(len(seeds["si"])):
                    # each shuffle has its own generator, seeded from its claim (seeds[kind][k]);
                    # one generator per trial, so a cell's offsets depend on the trial only
                    sh = shuf[("speed", si_)]
                    row[f"speed_thr_{si_}"] = float(np.percentile(rs[sh], 99))
                    if regions[cell] == "CA1":
                        sh = shuf[("si", si_)]
                        rms = b.ratemaps_shuffled(ps, sh, n)
                        row[f"si_thr_{si_}"] = float(np.percentile(spatial_info(rms, b.dwell_raw), 99))
                    if regions[cell] != "dmEC":
                        continue
                    # head direction shuffle (Rayleigh vector), kept for the pooled reading
                    sh = shuf[("rv", si_)]
                    idx = (ps[None, :] + sh[:, None]) % n
                    db = dbin[idx]
                    spc = np.bincount((db + np.arange(len(sh))[:, None] * NDIR).ravel(),
                                      minlength=len(sh) * NDIR).reshape(len(sh), NDIR).astype(float)
                    with np.errstate(invalid="ignore", divide="ignore"):
                        rr = rayleigh_many(spc / np.where(dw > 0, dw, np.nan))
                    row[f"rv_thr_{si_}"] = float(np.nanpercentile(rr, 99))
                    shuffled_rv[(an["animal"], cell, tr["kind"], si_)] = rr
                    if regions[cell] == "dmEC" and grid_shuffle and len(ps) > 0:
                        sh = shuf[("rv", si_)]  # the dmec-cell-counts generator
                        # seeds after the first: only cells within GRID_NEAR of the first seed's
                        # threshold are recomputed; the others cannot change class
                        need = [rd for rd in grid_readings if si_ == 0 or
                                abs(row[f"grid_{rd}"] - row[f"grid_{rd}_thr_0"]) < GRID_NEAR]
                        if need:
                            rms = b.ratemaps_shuffled(ps, sh, n)
                            acs = autocorr(rms)
                        for rd in grid_readings:
                            row[f"grid_{rd}_thr_{si_}"] = (float(np.nanpercentile(gridness_ac(acs, rd), 99))
                                                           if rd in need else row[f"grid_{rd}_thr_0"])
                rows.append(row)
    return pd.DataFrame(rows), shuffled_rv


# ---------------------------------------------------------------- per-cell analyses on chosen cells
def _trial_of(animals, animal, env):
    an = next(a for a in animals if a["animal"] == animal)
    return an["trials"][0 if env == "R" else 1]


def fields(rm, reading):
    """Firing fields of a rate map. Reading (a): regions around the peaks of the smoothed rate map
    (Figure 8B legend): bins above 20% of the peak assigned to the nearest local maximum that
    exceeds 50% of the peak (a standard choice for the cut-offs). Reading (b): contiguous bins above
    50% of the peak."""
    v = ~np.isnan(rm)
    r = np.where(v, rm, 0)
    pk = r.max()
    if reading == "b":
        lab, nl = ndimage.label(r > 0.5 * pk)
        return [lab == i for i in range(1, nl + 1)]
    mx = (r == ndimage.maximum_filter(r, size=5)) & (r > 0.5 * pk)
    py, px = np.nonzero(mx)
    yy, xx = np.nonzero(r > 0.2 * pk)
    if len(py) == 0:
        return []
    d = (yy[:, None] - py[None]) ** 2 + (xx[:, None] - px[None]) ** 2
    near = np.argmin(d, 1)
    out = []
    for i in range(len(py)):
        m = np.zeros_like(v)
        m[yy[near == i], xx[near == i]] = True
        out.append(m)
    return out


def field_pxd_di(animals, keys, env, reading, vr_scale="size"):
    """Per cell, mean over its fields of the directional information of the pxd direction factor
    fitted to the samples inside the field (Figure 4H)."""
    out = {}
    cache = {}
    for (animal, tet, c) in keys:
        tr = _trial_of(animals, animal, env)
        if (animal, env) not in cache:
            xy, width, f = trial_geometry(tr, vr_scale)
            cache[(animal, env)] = (Binner(xy, width), dir_bins(tr["hd"]))
        b, dbin = cache[(animal, env)]
        ps = tr["spikes"].get((tet, c), np.array([], int))
        cnt = np.bincount(ps, minlength=tr["n"]).astype(float)
        rm = b.ratemap(cnt)
        vals = []
        for fm in fields(rm, reading):
            inside = np.zeros(len(b.idx), bool)
            ok = b.idx >= 0
            inside[ok] = fm.ravel()[b.idx[ok]]
            if cnt[inside].sum() < 10:
                continue
            D, dw = pxd(b.idx, dbin, cnt, mask=inside)
            vals.append(dir_info(D, dw))
        out[(animal, tet, c)] = float(np.nanmean(vals)) if vals else np.nan
    return out


SPEED_EDGES = np.arange(2.5, 30.01, 2.5)  # Figure 7 legend: 2.5 to 30 cm/s; 2.5 cm/s bins


def rate_speed_slope(animals, keys, env, vr_scale="size"):
    """Per cell, firing rate in each 2.5 cm/s speed bin from 2.5 to 30 cm/s and the slope of a
    linear fit of rate on bin centre (Hz per cm/s)."""
    out = {}
    cen = (SPEED_EDGES[:-1] + SPEED_EDGES[1:]) / 2
    for (animal, tet, c) in keys:
        tr = _trial_of(animals, animal, env)
        _, _, f = trial_geometry(tr, vr_scale)
        spd = tr["speed"] * f
        sb = np.digitize(spd, SPEED_EDGES) - 1
        ok = (sb >= 0) & (sb < len(cen))
        ps = tr["spikes"].get((tet, c), np.array([], int))
        cnt = np.bincount(ps, minlength=tr["n"]).astype(float)
        dw = np.bincount(sb[ok], minlength=len(cen)) / POS_RATE
        sp = np.bincount(sb[ok], weights=cnt[ok], minlength=len(cen))
        with np.errstate(invalid="ignore", divide="ignore"):
            rate = sp / dw
        g = dw > 1.0  # bins with at least 1 s of data (a standard choice)
        out[(animal, tet, c)] = float(np.polyfit(cen[g], rate[g], 1)[0]) if g.sum() >= 3 else np.nan
    return out


def field_by_speed(animals, keys, env, reading, vr_scale="size"):
    """Per cell, field size (bins above 50% of peak, proportion of visited bins) from rate maps of
    the samples in each of three speed ranges. Reading (a): terciles of the trial's speed
    distribution over 2.5 to 30 cm/s; reading (b): three equal ranges over 2.5 to 30 cm/s."""
    out = {}
    cache = {}
    for (animal, tet, c) in keys:
        tr = _trial_of(animals, animal, env)
        if (animal, env) not in cache:
            xy, width, f = trial_geometry(tr, vr_scale)
            spd = tr["speed"] * f
            inr = (spd >= 2.5) & (spd <= 30)
            if reading == "a":
                e = np.percentile(spd[inr], [0, 100 / 3, 200 / 3, 100])
            else:
                e = np.linspace(2.5, 30, 4)
            bs = [Binner(xy, width, mask=(spd >= e[i]) & (spd < e[i + 1] + (1e-9 if i == 2 else 0)))
                  for i in range(3)]
            cache[(animal, env)] = bs
        bs = cache[(animal, env)]
        ps = tr["spikes"].get((tet, c), np.array([], int))
        cnt = np.bincount(ps, minlength=tr["n"]).astype(float)
        out[(animal, tet, c)] = [field_size(b.ratemap(cnt)) if np.nanmax(b.ratemap(cnt)) > 0 else np.nan for b in bs]
    return out
