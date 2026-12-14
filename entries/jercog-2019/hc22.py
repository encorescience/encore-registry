"""Loading and measures for CRCNS hc-22 (Jercog, Abbott & Kandel), the data of
Jercog et al. (2019), Nature Communications 10, 2333, doi:10.1038/s41467-019-10139-7.

The data set is one MATLAB 7.3 file, RatesNew10BinsEnvABC.mat (data description version 0.71,
April 2024), streamed from the public bucket crcnsarchive with fsspec and h5py; nothing is
written to disk. It holds no spike times. Per animal (12), day (up to 10) and environment (A, B,
C) it holds:

- `RateBigBinsXYDirectionAnimalDay{day, animal}{env, 1}`: r(x, y, H) per cell, stored by h5py
  as (H, y, x, cell); returned here as (cell, x, y, H).
- `TrajectoryAnglesAnimalDay{env, day, animal}`: per frame x, y, the heading H in degrees
  (atan2 of the displacement from the previous frame, 0 towards +x) and an angle `lm` to a
  reference point. The data description calls these bin indices; they are continuous values.
- `JointProbXYHeadingPerAnimalDay{env, day, animal}`: the occupancy of the (H, y, x) bins, as a
  probability.

Where the parameters come from:

- 10 by 10 spatial bins and 10 heading bins of 36 degrees: the claims file's common method
  (Results, HD modulation, paragraph 1). Positions are binned over the range of each session
  (min to max), and headings from -180 to 180 degrees: this is the binning the file's own
  occupancy (`JointProb...`) uses, shown in the notebook's data check.
- FRAME_HZ = 29.97: rate times frames divided by 29.97 gives whole spike counts (data check);
  the paper gives 1/30 s. A rate is total spikes over total time in the bin, which settles the
  claims file's open point on r(x, y, H) for these data: the rates are stored, not recomputed.
- Occupancy rule, 500 ms (15 frames) on at least 4 visits, and the rate cutoff 0.5 Hz on
  r(x, y): the claims file (Results paragraph 3; Methods, Data analysis). The readings of where
  the rule applies (`READINGS`) are those the claims file lists. A visit is a run of consecutive
  frames in the bin: an assumption, the paper does not define it.
- Tuning strength: the length of sum_H R(x, y, H) e^{iH} divided by 10, averaged over used
  spatial bins (claims file; dividing by 10 is its standard choice).
- Heading shuffle (Methods, shuffling procedure 2): headings permuted over the frames of the
  session, positions and spikes kept. Without spike times it is drawn here per spatial bin: the
  bin's frames take headings drawn from the session's heading distribution, the S frames that
  carry its S spikes among them. This assumes at most one spike per frame (an assumption, stated
  in the notebook; `burst` > 1 groups spikes into frames of `burst` spikes as a variant). The
  shuffled data use the bins the actual data use (a standard choice).
- Pseudo spike trains (`pseudo_spikes`), for the analyses that need frames (time shifts,
  reference angle per frame, circular spike shifts): each (x, y, H) bin's spikes are put on
  frames of that bin drawn at random. This keeps r(x, y, H) exactly and is an assumption.
- Model fit (Methods, Model fitting): R = alpha + g cos(theta - theta_p) with theta the angle
  from the line to the reference point to the heading; alpha per spatial bin makes the model's
  mean over the bin's used headings 1 (Results); squared error over used bins; Nelder-Mead with
  MATLAB fminsearch's defaults (initial steps 5% and 0.00025, tolerances 1e-4, 800
  iterations), start g = 0, theta_p = 0, reference point at the rate-weighted centre of mass of
  r(x, y). Coordinates are in bins (1 bin = 5 cm, the paper's 5 cm bins of a 50 cm enclosure).
"""

from __future__ import annotations

import time
import zlib
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

import fsspec
import h5py
import numpy as np
import pandas as pd
from scipy.optimize import minimize

URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-22/live/RatesNew10BinsEnvABC.mat"
DATASET_ID = "hc-22"                 # CRCNS data set
DATASET_DOI = "10.6080/K09W0CP7"
DATASET_VERSION = "unversioned"      # CRCNS data sets are not versioned (docs/archives.md); see MD5
MD5 = "ea7250ce06065f3c110c1482926a9da9"  # checksums.md5 of hc-22/live
PAPER = "jercog-2019"
ENVS = ("A", "B", "C")
NB = 10                      # spatial bins per axis and heading bins
FRAME_HZ = 29.97             # see the docstring
MIN_FRAMES = 15              # 500 ms at 30 Hz
MIN_VISITS = 4
CUTOFF_HZ = 0.5
BIN_CM = 5.0
HC = np.deg2rad(-180 + 36 * np.arange(NB) + 18)   # heading bin centres, radians
EH = np.exp(1j * HC)

# Readings of the occupancy rule (claims file, common method):
#   level "xy": the rule applies to the spatial bin (Methods); "xyH": to each (x, y, H) bin
#   (Results). "total": 500 ms in all over at least 4 visits; "visit": 500 ms on each of 4 visits.
#   For "xyH", a failing angular bin is dropped from the average and the vector sum ("dropH"),
#   or the whole spatial bin is dropped ("dropxy").
READINGS = {
    "xy_total": ("xy", "total", None),
    "xy_visit": ("xy", "visit", None),
    "xyH_total_dropH": ("xyH", "total", "dropH"),
    "xyH_total_dropxy": ("xyH", "total", "dropxy"),
    "xyH_visit_dropH": ("xyH", "visit", "dropH"),
    "xyH_visit_dropxy": ("xyH", "visit", "dropxy"),
}
MAIN = "xy_total"


def seed(claim: str, extra: int = 0) -> int:
    """The claim's seed (docs/protocol.md): crc32 of "<paper>/<claim>", plus extra."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + extra


def open_file():
    f = fsspec.open(URL, block_size=2**22, cache_type="blockcache").open()
    return h5py.File(f, "r")


def _binidx(v, lo, hi):
    return np.clip(np.floor((v - lo) / (hi - lo) * NB).astype(np.int16), 0, NB - 1)


def _runs(code):
    """Start index and length of runs of equal values."""
    ch = np.r_[True, code[1:] != code[:-1]]
    starts = np.flatnonzero(ch)
    lens = np.diff(np.r_[starts, len(code)])
    return starts, lens


def load(envs=(0, 1, 2), verbose=True):
    """Every animal-day-environment with its cells. Returns a list of session dicts."""
    t0 = time.time()
    h = open_file()
    R = h["RateBigBinsXYDirectionAnimalDay"][()]
    L = h["RateBigBinsXYLMAnimalDay"][()]
    T = h["TrajectoryAnglesAnimalDay"][()]
    J = h["JointProbXYHeadingPerAnimalDay"][()]
    sessions = []
    for day in range(R.shape[0]):
        for an in range(R.shape[1]):
            o = h[R[day, an]]
            if o.attrs.get("MATLAB_empty") is not None:
                continue
            rr = o[()]
            ll = h[L[day, an]][()]
            for e in envs:
                rates = h[rr[e, 0]][()].transpose(3, 2, 1, 0)   # (cell, x, y, H)
                n_lm = h[ll[e, 0]].shape[-1]
                tr = h[T[e, day, an]][()]
                j = h[J[e, day, an]][()].transpose(2, 1, 0)      # (x, y, H)
                sessions.append(_session(an + 1, day + 1, e, rates, tr, j, n_lm))
    if verbose:
        print(f"loaded {len(sessions)} sessions in {time.time() - t0:.0f} s")
    return sessions


def _session(animal, day, env, rates, tr, jp, n_lm):
    ok = np.isfinite(tr).all(0)
    n_nan = int((~ok).sum())
    x, y, a, lm = tr[:, ok]
    ix, iy = _binidx(x, x.min(), x.max()), _binidx(y, y.min(), y.max())
    ia = _binidx(a, -180.0, 180.0)
    nf = len(x)
    occ = np.zeros((NB, NB, NB))
    np.add.at(occ, (ix, iy, ia), 1)
    sb = ix * NB + iy
    # visits to spatial bins and to (x, y, H) bins: runs of consecutive frames
    vis_xy, vis15_xy = np.zeros(NB * NB), np.zeros(NB * NB)
    st, ln = _runs(sb)
    np.add.at(vis_xy, sb[st], 1)
    np.add.at(vis15_xy, sb[st], ln >= MIN_FRAMES)
    code = sb * NB + ia
    vis_xyh, vis15_xyh = np.zeros(NB ** 3), np.zeros(NB ** 3)
    st, ln = _runs(code)
    np.add.at(vis_xyh, code[st], 1)
    np.add.at(vis15_xyh, code[st], ln >= MIN_FRAMES)
    # bin-unit coordinates (1 bin = 5 cm), velocity in bins/s
    xb = (x - x.min()) / (x.max() - x.min()) * NB
    yb = (y - y.min()) / (y.max() - y.min()) * NB
    vx = np.r_[np.nan, np.diff(xb)] * FRAME_HZ
    vy = np.r_[np.nan, np.diff(yb)] * FRAME_HZ
    with np.errstate(invalid="ignore"):
        counts = np.nan_to_num(np.where(occ[None] > 0, np.round(rates * occ[None] / FRAME_HZ), 0))
        resid = np.where(occ[None] > 0, np.abs(rates * occ[None] / FRAME_HZ - counts), 0)
        nan_rate_occupied = int((np.isnan(rates) & (occ[None] > 0)).sum())
    return dict(
        animal=animal, day=day, env=env, n_cells=rates.shape[0], n_lm_cells=n_lm,
        n_frames=nf, n_nan=n_nan, x_range=(float(x.min()), float(x.max())), y_range=(float(y.min()), float(y.max())),
        a_range=(float(a.min()), float(a.max())), lm_range=(float(lm.min()), float(lm.max())),
        ix=ix.astype(np.int8), iy=iy.astype(np.int8), ia=ia.astype(np.int8), xb=xb.astype(np.float32),
        yb=yb.astype(np.float32), aa=np.deg2rad(a).astype(np.float32), vx=vx, vy=vy,
        rates=rates, occ=occ, jp_diff=float(np.abs(occ / nf - jp).max()), counts=counts,
        count_resid=resid, nan_rate_occupied=nan_rate_occupied, vis_xy=vis_xy.reshape(NB, NB), vis15_xy=vis15_xy.reshape(NB, NB),
        vis_xyh=vis_xyh.reshape(NB, NB, NB), vis15_xyh=vis15_xyh.reshape(NB, NB, NB),
        p_h=np.bincount(ia, minlength=NB) / nf,
    )


def mean_rate(s):
    """Mean rate (Hz) of each cell over the session's frames, and its spike count."""
    spikes = s["counts"].sum(axis=(1, 2, 3))
    return spikes / s["n_frames"] * FRAME_HZ, spikes


def masks(s, reading=MAIN, cutoff=CUTOFF_HZ, rates=None):
    """Used (x, y, H) bins per cell (cell, x, y, H), and r(x, y) per cell (cell, x, y)."""
    level, rule, drop = READINGS[reading]
    rates = s["rates"] if rates is None else rates
    occ = s["occ"]
    if level == "xy":
        n = occ.sum(-1)
        ok = (n >= MIN_FRAMES) & (s["vis_xy"] >= MIN_VISITS) if rule == "total" else (s["vis15_xy"] >= MIN_VISITS)
        hmask = np.broadcast_to(ok[..., None] & (occ > 0), occ.shape)
    else:
        okh = (occ >= MIN_FRAMES) & (s["vis_xyh"] >= MIN_VISITS) if rule == "total" else (s["vis15_xyh"] >= MIN_VISITS)
        if drop == "dropxy":
            okh = okh & okh.all(-1, keepdims=True)
        hmask = okh
    hmask = np.broadcast_to(hmask, rates.shape)
    with np.errstate(invalid="ignore"):
        rsum = np.where(hmask, rates, 0).sum(-1)
        nh = hmask.sum(-1)
        rxy = np.where(nh > 0, rsum / np.maximum(nh, 1), np.nan)
    used_xy = (nh > 0) & (rxy > cutoff)
    return hmask & used_xy[..., None], rxy, used_xy


def ratio(rates, rxy, mask):
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(mask, rates / rxy[..., None], 0.0)


def strength(Rm, used_xy):
    """Tuning strength: mean over used spatial bins of |sum_H R e^{iH}| / 10."""
    v = np.abs((Rm * EH).sum(-1)) / NB
    nb = used_xy.sum((-2, -1))
    with np.errstate(invalid="ignore"):
        return np.where(nb > 0, (v * used_xy).sum((-2, -1)) / np.maximum(nb, 1), np.nan)


def pref_vectors(Rm):
    """Preferred heading vector per spatial bin, complex (sum_H R e^{iH})."""
    return (Rm * EH).sum(-1)


def behaviour_maps(s):
    """Mean velocity vector (bins/s) and mean unit heading vector per spatial bin, complex."""
    sb = s["ix"].astype(int) * NB + s["iy"]
    ok = np.isfinite(s["vx"])
    vel = np.zeros(NB * NB, complex)
    np.add.at(vel, sb[ok], s["vx"][ok] + 1j * s["vy"][ok])
    dirn = np.zeros(NB * NB, complex)
    np.add.at(dirn, sb, np.exp(1j * s["aa"].astype(float)))
    n = np.bincount(sb, minlength=NB * NB)
    with np.errstate(invalid="ignore"):
        return (vel / np.maximum(np.bincount(sb[ok], minlength=NB * NB), 1)).reshape(NB, NB), (dirn / np.maximum(n, 1)).reshape(NB, NB)


def behaviour_corr(pref, beh, used_xy):
    """(a) sum over used bins of the dot product; (b) mean over used bins of the cosine."""
    dot = (pref.real * beh.real + pref.imag * beh.imag)
    with np.errstate(invalid="ignore", divide="ignore"):
        cos = dot / (np.abs(pref) * np.abs(beh))
    cos = np.where(np.isfinite(cos), cos, 0.0)
    nb = np.maximum(used_xy.sum((-2, -1)), 1)
    return (dot * used_xy).sum((-2, -1)), (cos * used_xy).sum((-2, -1)) / nb


def shuffle_cell(s, c, hmask, used_xy, rng, n_shuf=1000, burst=1):
    """Heading-shuffle surrogate of one cell: rates (n_shuf, x, y, H) on the cell's used bins.

    Frames of each used spatial bin take headings drawn from the session's heading
    distribution; the S spike-carrying frames are S of them (at most one spike per frame, or
    `burst` spikes per frame as a variant)."""
    idx = np.argwhere(used_xy[c])
    out = np.zeros((n_shuf, NB, NB, NB))
    if len(idx) == 0:
        return out
    k = s["counts"][c][idx[:, 0], idx[:, 1]].sum(-1).astype(np.int64)
    n = s["occ"][idx[:, 0], idx[:, 1]].sum(-1).astype(np.int64)
    p = s["p_h"]
    sf = np.minimum(-(-k // burst), n)             # frames that carry spikes
    kf = rng.multinomial(np.broadcast_to(sf, (n_shuf, len(sf))), p)
    ks = kf * burst if burst > 1 else kf * np.where(sf > 0, k / np.maximum(sf, 1), 0)[None, :, None]
    ns = kf + rng.multinomial(np.broadcast_to(n - sf, (n_shuf, len(sf))), p)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = np.where(ns > 0, ks / np.maximum(ns, 1) * FRAME_HZ, 0.0)
    out[:, idx[:, 0], idx[:, 1], :] = r
    return out


def shuffle_strengths(s, c, hmask, used_xy, rng, n_shuf=1000, burst=1, beh=None):
    """Tuning strengths of the shuffles of one cell (and behaviour correlations if beh given)."""
    rs = shuffle_cell(s, c, hmask, used_xy, rng, n_shuf, burst)
    m = hmask[c][None]
    with np.errstate(invalid="ignore", divide="ignore"):
        nh = m.sum(-1)
        rxy = np.where(nh > 0, (rs * m).sum(-1) / np.maximum(nh, 1), np.nan)
        Rm = np.where(m & (rxy[..., None] > 0), rs / rxy[..., None], 0.0)
    st = strength(Rm, np.broadcast_to(used_xy[c], Rm.shape[:-1]))
    if beh is None:
        return st
    pref = pref_vectors(Rm)
    u = np.broadcast_to(used_xy[c], pref.shape)
    return st, [behaviour_corr(pref, b, u) for b in beh]


def pseudo_spikes(s, c, rng, burst=1):
    """Frame index of each spike of cell c, put on random frames of its (x, y, H) bin.

    With burst > 1 the spikes of a bin are put on frames in groups of `burst` (a variant)."""
    code = (s["ix"].astype(np.int64) * NB + s["iy"]) * NB + s["ia"]
    order = np.argsort(code, kind="stable")
    starts = np.searchsorted(code[order], np.arange(NB ** 3))
    ends = np.searchsorted(code[order], np.arange(NB ** 3), side="right")
    k = s["counts"][c].reshape(-1).astype(int)
    out = []
    for b in np.flatnonzero(k):
        n = ends[b] - starts[b]
        if n == 0:
            continue
        nf = -(-k[b] // burst)
        fr = order[starts[b] + rng.integers(0, n, size=nf)]
        out.append(np.repeat(fr, burst)[:k[b]])
    return np.concatenate(out) if out else np.zeros(0, int)


def rates_from_frames(s, spk_list, heading_bin):
    """r(x, y, H) (cell, x, y, H) from spike frames and a per-frame heading bin."""
    code = (s["ix"].astype(np.int64) * NB + s["iy"]) * NB + heading_bin
    occ = np.bincount(code, minlength=NB ** 3).reshape(NB, NB, NB)
    out = np.zeros((len(spk_list), NB, NB, NB))
    for i, spk in enumerate(spk_list):
        cnt = np.bincount(code[spk], minlength=NB ** 3).reshape(NB, NB, NB)
        with np.errstate(invalid="ignore", divide="ignore"):
            out[i] = np.where(occ > 0, cnt / np.maximum(occ, 1) * FRAME_HZ, np.nan)
    return out, occ


def spatial_information(rmap, occ_xy):
    """Skaggs information (bits per spike) of a rate map over occupied bins."""
    p = occ_xy / occ_xy.sum()
    m = (occ_xy > 0) & np.isfinite(rmap)
    rbar = (p[m] * rmap[m]).sum()
    if rbar <= 0:
        return np.nan
    q = rmap[m] / rbar
    with np.errstate(divide="ignore", invalid="ignore"):
        t = np.where(q > 0, q * np.log2(q), 0.0)
    return float((p[m] * t).sum())


def centre_of_mass(rxy, used=None):
    """Rate-weighted centre of mass of r(x, y), in bins (bin centres at i + 0.5)."""
    w = np.nan_to_num(rxy) if used is None else np.where(used, np.nan_to_num(rxy), 0)
    if w.sum() <= 0:
        return np.nan, np.nan
    xc = np.arange(NB) + 0.5
    return float((w.sum(1) * xc).sum() / w.sum()), float((w.sum(0) * xc).sum() / w.sum())


def model_parts(hmask_c):
    """Bin centres and heading centres of the used (x, y, H) bins of one cell."""
    ii = np.argwhere(hmask_c)
    return ii[:, 0] + 0.5, ii[:, 1] + 0.5, HC[ii[:, 2]], ii[:, 0] * NB + ii[:, 1]


SUB = (np.arange(3) - 1) / 3.0   # sub-positions of the "area" variant, a standard choice


def model_predict(params, xc, yc, hc, sbin, area=False):
    """Model R per used bin. area=False: theta from the bin centre (the claims file's reading);
    area=True: the cosine term averaged over 3 by 3 positions in the bin (a variant that removes
    the singularity of theta when the reference point sits on a bin centre)."""
    g, thp, xr, yr = params
    if area:
        m = 0.0
        for dx in SUB:
            for dy in SUB:
                m = m + np.cos(hc - np.arctan2(yr - (yc + dy), xr - (xc + dx)) - thp)
        m = g * m / len(SUB) ** 2
    else:
        theta = hc - np.arctan2(yr - yc, xr - xc)
        m = g * np.cos(theta - thp)
    # alpha per spatial bin: mean of the model over the bin's used headings is 1
    sums = np.bincount(sbin, weights=m, minlength=NB * NB)
    cnt = np.bincount(sbin, minlength=NB * NB)
    alpha = 1 - sums[sbin] / cnt[sbin]
    return alpha + m


def fit_model(Rvals, xc, yc, hc, sbin, start_xy, area=False):
    """Nelder-Mead fit of g, theta_p and the reference point (bins), fminsearch defaults."""
    def loss(p):
        pred = model_predict(p, xc, yc, hc, sbin, area)
        if np.any(pred <= 0):
            return 1e6 + float(((pred - Rvals) ** 2).sum())
        return float(((pred - Rvals) ** 2).sum())
    x0 = np.array([0.0, 0.0, start_xy[0], start_xy[1]])
    sim = [x0]
    for i in range(4):
        v = x0.copy()
        v[i] = v[i] * 1.05 if v[i] != 0 else 0.00025
        sim.append(v)
    res = minimize(loss, x0, method="Nelder-Mead",
                   options=dict(initial_simplex=np.array(sim), xatol=1e-4, fatol=1e-4, maxiter=800, maxfev=800))
    return res


def wrap(a):
    return (a + np.pi) % (2 * np.pi) - np.pi


def cell_table(s, reading=MAIN, cutoff=CUTOFF_HZ):
    """Per cell: mean rate, spikes, used spatial bins, heading span, tuning strength."""
    hm, rxy, used = masks(s, reading, cutoff)
    st = strength(ratio(s["rates"], rxy, hm), used)
    mr, spk = mean_rate(s)
    rows = []
    for c in range(s["n_cells"]):
        nb = int(used[c].sum())
        span = 36 * len(np.unique(np.nonzero(hm[c])[2])) if nb else 0
        rows.append(dict(animal=s["animal"], day=s["day"], env=ENVS[s["env"]], cell=c, rate=mr[c],
                         spikes=spk[c], n_bins=nb, span=span, strength=st[c]))
    return pd.DataFrame(rows)


def selections(df):
    """The claims file's readings of the neuron selection (common method)."""
    a = (df.rate > 0.1) & (df.n_bins >= 1)
    return {"a: rate > 0.1 Hz, a used bin": a,
            "b: (a) and the fitting rule": a & (df.n_bins >= 20) & (df.span > 50),
            "c: > 400 spikes, a used bin": (df.spikes > 400) & (df.n_bins >= 1)}


_POOL = {}


def _hd_worker(args):
    i, reading, burst, ss, cutoff, n_shuf = args
    s = _POOL["sessions"][i]
    rng = np.random.default_rng(ss)
    df = cell_table(s, reading, cutoff)
    hm, rxy, used = masks(s, reading, cutoff)
    m, p95, p975 = (np.full(len(df), np.nan) for _ in range(3))
    for c in range(s["n_cells"]):
        if df.n_bins[c] == 0 or (df.rate[c] <= 0.1 and df.spikes[c] <= 400):
            continue
        sh = shuffle_strengths(s, c, hm, used, rng, n_shuf, burst)
        m[c], p95[c], p975[c] = sh.mean(), np.percentile(sh, 95), np.percentile(sh, 97.5)
    df["sh_mean"], df["sh_p95"], df["sh_p975"] = m, p95, p975
    return df


def hd_shuffle_table(sessions, reading, burst, seed_value, cutoff=CUTOFF_HZ, n_shuf=1000, workers=3):
    """Heading-shuffle surrogate for every cell of the sessions, in parallel over sessions.

    Each session takes a child stream of the claim's seed (SeedSequence.spawn), so the result
    does not depend on the number of workers."""
    _POOL["sessions"] = sessions
    kids = np.random.SeedSequence(seed_value).spawn(len(sessions))
    jobs = [(i, reading, burst, kids[i], cutoff, n_shuf) for i in range(len(sessions))]
    with ProcessPoolExecutor(workers, mp_context=get_context("fork")) as ex:
        out = list(ex.map(_hd_worker, jobs))
    return pd.concat(out, ignore_index=True)


def time_shift_strengths(s, cells, shifts, rng, burst=1, reading=MAIN):
    """Tuning strength of the cells with headings shifted by each number of frames (circular),
    from pseudo spike trains (see pseudo_spikes). Rows: shifts; columns: cells."""
    spk = [pseudo_spikes(s, c, rng, burst) for c in cells]
    out = np.zeros((len(shifts), len(cells)))
    for j, sh in enumerate(shifts):
        ia = np.roll(s["ia"].astype(np.int64), -sh)
        rates, occ = rates_from_frames(s, spk, ia)
        s2 = dict(s, occ=occ.astype(float))
        hm, rxy, used = masks(s2, reading, rates=np.nan_to_num(rates))
        out[j] = strength(ratio(np.nan_to_num(rates), rxy, hm), used)
    return out
