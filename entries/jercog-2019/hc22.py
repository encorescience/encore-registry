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
- `StdRateBigBinsXYDirectionAnimalDay{day, animal}{env, 1}`: the standard deviation of the rate
  in each (x, y, H) bin. It is the sample standard deviation (N - 1) over the bin's frames of
  the per-frame rate (spikes in the frame times 29.97), so that with the count k and frames N it
  gives the sum over frames of the squared spike count, Q = s^2 (N - 1) / 29.97^2 + k^2 / N, a
  whole number in 99% of bins (data check). Q fixes how the bin's spikes share frames to second
  order (`frame_parts`), which is what the heading shuffle needs.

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
  session, without replacement, positions and spikes kept, 1000 times (`perm_shuffle_session`).
  The spikes stay on their frames; which frames of a spatial bin carry them does not matter, as
  a uniform permutation treats the frames of a bin alike, so each spike-carrying frame is put on
  a frame of its spatial bin (the bin's first frames in time). How many spikes each such frame
  carries comes from k and Q per (x, y, H) bin (`frame_parts`): the fewest frames with more
  than one spike that give Q, the rest single spikes. This is exact when no frame carries more
  than two spikes and otherwise matches k and Q. The shuffled data use the spatial bins the
  actual data use, and the angular bins the shuffle occupies within them (a standard choice).
  The behaviour correlations of shuffling procedure 3 are computed on the same shuffles.
- Pseudo spike trains (`pseudo_spikes`, `pseudo_spikes_parts`), for the analyses that need
  frames (time shifts): each (x, y, H) bin's spikes are put on frames of that bin drawn at
  random, as single spikes, in groups of `burst`, or in the groups `frame_parts` gives. This
  keeps r(x, y, H) exactly; where in the bin's frames the spikes fall is an assumption.
- Model fit (Methods, Model fitting): R = alpha + g cos(theta - theta_p) with theta the angle
  from the line to the reference point to the heading; alpha per spatial bin makes the model's
  mean over the bin's used headings 1 (Results); squared error over used bins; Nelder-Mead with
  MATLAB fminsearch's defaults (initial steps 5% and 0.00025, tolerances 1e-4, 800
  iterations), start g = 0, theta_p = 0, reference point at the rate-weighted centre of mass of
  r(x, y) of the common method (the claims file; over the spatial bins that pass the occupancy
  rule). Coordinates are in bins (1 bin = 5 cm, the paper's 5 cm bins of a 50 cm enclosure).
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
    S = h["StdRateBigBinsXYDirectionAnimalDay"][()]
    sessions = []
    for day in range(R.shape[0]):
        for an in range(R.shape[1]):
            o = h[R[day, an]]
            if o.attrs.get("MATLAB_empty") is not None:
                continue
            rr = o[()]
            ll = h[L[day, an]][()]
            ss = h[S[day, an]][()]
            for e in envs:
                rates = h[rr[e, 0]][()].transpose(3, 2, 1, 0)   # (cell, x, y, H)
                n_lm = h[ll[e, 0]].shape[-1]
                tr = h[T[e, day, an]][()]
                j = h[J[e, day, an]][()].transpose(2, 1, 0)      # (x, y, H)
                std = h[ss[e, 0]][()].transpose(3, 2, 1, 0)
                sessions.append(_session(an + 1, day + 1, e, rates, tr, j, n_lm, std))
    if verbose:
        print(f"loaded {len(sessions)} sessions in {time.time() - t0:.0f} s")
    return sessions


def _session(animal, day, env, rates, tr, jp, n_lm, std=None):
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
        if std is not None:
            q_raw = np.where((occ[None] > 0) & (counts > 0),
                             np.nan_to_num(std) ** 2 * (occ[None] - 1) / FRAME_HZ ** 2 + counts ** 2 / np.maximum(occ[None], 1), 0)
            q = np.maximum(np.round(q_raw), counts)
            q = q - ((q - counts) % 2)               # sum of n(n - 1) is even
            q_resid = np.where(counts > 0, np.abs(q_raw - np.round(q_raw)), 0)
        else:
            q = q_resid = None
    return dict(
        animal=animal, day=day, env=env, n_cells=rates.shape[0], n_lm_cells=n_lm,
        n_frames=nf, n_nan=n_nan, x_range=(float(x.min()), float(x.max())), y_range=(float(y.min()), float(y.max())),
        a_range=(float(a.min()), float(a.max())), lm_range=(float(lm.min()), float(lm.max())),
        ix=ix.astype(np.int8), iy=iy.astype(np.int8), ia=ia.astype(np.int8), xb=xb.astype(np.float32),
        yb=yb.astype(np.float32), aa=np.deg2rad(a).astype(np.float32), vx=vx, vy=vy,
        rates=rates, occ=occ, jp_diff=float(np.abs(occ / nf - jp).max()), counts=counts,
        count_resid=resid, std=std, sumsq=q, sumsq_resid=q_resid, nan_rate_occupied=nan_rate_occupied, vis_xy=vis_xy.reshape(NB, NB), vis15_xy=vis15_xy.reshape(NB, NB),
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


def frame_parts(k, q):
    """Spikes per spike-carrying frame for a bin with k spikes and sum of squared counts q.

    Each frame with n spikes adds n(n - 1) to q - k. The largest groups that fit are taken first,
    the rest are single spikes: the fewest multi-spike frames that give q (exact when no frame
    holds more than two spikes)."""
    k, e = int(k), int(q - k)
    parts = []
    while e > 0 and k > 1:
        n = int((1 + np.sqrt(1 + 4 * e)) // 2)
        n = max(2, min(n, k))
        while n > 2 and n * (n - 1) > e:
            n -= 1
        parts.append(n)
        e -= n * (n - 1)
        k -= n
    parts.extend([1] * k)
    return parts


def cell_parts(s, c, mask=None):
    """Per (x, y, H) bin with spikes (optionally within mask): flat bin index and frame_parts."""
    k = s["counts"][c].reshape(-1)
    q = s["sumsq"][c].reshape(-1)
    ok = k > 0 if mask is None else (k > 0) & mask.reshape(-1)
    out = []
    for b in np.flatnonzero(ok):
        out.append((b, [1] * int(k[b]) if q[b] <= k[b] else frame_parts(k[b], q[b])))
    return out


def pseudo_spikes_parts(s, c, rng):
    """Spike frames and weights of cell c: the groups of frame_parts put on distinct random frames
    of their (x, y, H) bin."""
    code = (s["ix"].astype(np.int64) * NB + s["iy"]) * NB + s["ia"]
    order = np.argsort(code, kind="stable")
    starts = np.searchsorted(code[order], np.arange(NB ** 3))
    ends = np.searchsorted(code[order], np.arange(NB ** 3), side="right")
    fr, w = [], []
    for b, parts in cell_parts(s, c):
        n = ends[b] - starts[b]
        if n == 0:
            continue
        m = min(len(parts), n)
        pick = rng.choice(n, size=m, replace=False)
        fr.append(order[starts[b] + pick])
        pp = np.array(parts[:m], float)
        pp[-1] += sum(parts[m:])
        w.append(pp)
    if not fr:
        return np.zeros(0, int), np.zeros(0)
    return np.concatenate(fr), np.concatenate(w)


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
    """r(x, y, H) (cell, x, y, H) from spike frames (or (frames, weights)) and a per-frame
    heading bin."""
    code = (s["ix"].astype(np.int64) * NB + s["iy"]) * NB + heading_bin
    occ = np.bincount(code, minlength=NB ** 3).reshape(NB, NB, NB)
    out = np.zeros((len(spk_list), NB, NB, NB))
    for i, spk in enumerate(spk_list):
        fr, w = spk if isinstance(spk, tuple) else (spk, None)
        cnt = np.bincount(code[fr], weights=w, minlength=NB ** 3).reshape(NB, NB, NB)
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


def fit_model(Rvals, xc, yc, hc, sbin, start_xy, area=False, maxfev=800):
    """Nelder-Mead fit of g, theta_p and the reference point (bins), fminsearch defaults
    (maxfev larger than 800 is a variant that lets the search run on)."""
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
                   options=dict(initial_simplex=np.array(sim), xatol=1e-4, fatol=1e-4, maxiter=maxfev, maxfev=maxfev))
    return res


def frame_sse(k, q, n, pred_rate):
    """Sum over frames of (spikes - predicted spikes)^2, from per-bin counts k, sums of squares q
    and frames n, the prediction a rate per bin (Hz), constant over the bin's frames."""
    p = pred_rate / FRAME_HZ
    return float((q - 2 * p * k + n * p ** 2).sum())


def frame_sst(k, q, n):
    """Sum over frames of (spikes - mean spikes)^2 over the same frames."""
    return float(q.sum() - k.sum() ** 2 / n.sum())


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


def _spatial_spike_frames(s, c, rng=None):
    """Spike-carrying frames of cell c and their spike counts, per spatial bin: the frame_parts
    groups of the bin's (x, y, H) bins on the bin's first frames in time (rng None), or on
    frames of the spatial bin drawn at random (an untuned cell: spikes independent of heading
    within the spatial bin)."""
    sb = s["ix"].astype(np.int64) * NB + s["iy"]
    order = np.argsort(sb, kind="stable")
    starts = np.searchsorted(sb[order], np.arange(NB * NB))
    ends = np.searchsorted(sb[order], np.arange(NB * NB), side="right")
    per_xy = {}
    for b, parts in cell_parts(s, c):
        per_xy.setdefault(b // NB, []).extend(parts)
    fr, w = [], []
    for bxy, parts in per_xy.items():
        n = ends[bxy] - starts[bxy]
        m = min(len(parts), n)
        pick = np.arange(m) if rng is None else rng.choice(n, size=m, replace=False)
        fr.append(order[starts[bxy] + pick])
        pp = np.array(parts[:m], float)
        pp[-1] += sum(parts[m:])
        w.append(pp)
    if not fr:
        return np.zeros(0, np.int64), np.zeros(0)
    return np.concatenate(fr), np.concatenate(w)


def _shuffle_measures(rates, occ_ok, hm_c, used_c, level, beh):
    """Tuning strength and behaviour correlations of rate maps (n, x, y, H) of one cell."""
    m = (used_c[..., None] & occ_ok) if level == "xy" else (hm_c & occ_ok)
    with np.errstate(invalid="ignore", divide="ignore"):
        nh = m.sum(-1)
        rxy = np.where(nh > 0, (rates * m).sum(-1) / np.maximum(nh, 1), 0.0)
        Rm = np.where(m & (rxy[..., None] > 0), rates / np.where(rxy > 0, rxy, 1)[..., None], 0.0)
    u = np.broadcast_to(used_c, Rm.shape[:-1])
    st = strength(Rm, u)
    pref = pref_vectors(Rm)
    bc = [behaviour_corr(pref, b, u) for b in beh]
    return st, np.stack([bc[0][0], bc[0][1], bc[1][0], bc[1][1]], -1)


BEH_NAMES = ("velocity, dot", "velocity, cosine", "direction, dot", "direction, cosine")


def perm_shuffle_session(s, configs, seed_seq, n_shuf=1000, chunk=50):
    """Heading permutation over the session's frames (Methods, shuffling procedure 2), n_shuf
    times, for every cell evaluated under each (reading, cutoff) in configs. Per cell and config:
    the actual tuning strength and behaviour correlations (BEH_NAMES), those of an untuned cell
    with the same spikes per spatial bin (spikes on random frames of the bin), and the mean and
    percentiles of the shuffles."""
    rng = np.random.default_rng(seed_seq)
    sb = s["ix"].astype(np.int64) * NB + s["iy"]
    ia = s["ia"].astype(np.int8)
    beh = behaviour_maps(s)
    mr, spk = mean_rate(s)
    info = {}
    for cfg in configs:
        reading, cutoff = cfg
        hm, rxy, used = masks(s, reading, cutoff)
        info[cfg] = (READINGS[reading][0], hm, rxy, used)
    cells = sorted({c for cfg in configs for c in range(s["n_cells"])
                    if info[cfg][3][c].sum() > 0 and (mr[c] > 0.1 or spk[c] > 400)})
    frames = {c: _spatial_spike_frames(s, c) for c in cells}
    null_frames = {c: _spatial_spike_frames(s, c, rng) for c in cells}
    occ_ok = s["occ"] > 0
    acc = {(c, cfg): [[], []] for c in cells for cfg in configs}
    offs = np.arange(chunk, dtype=np.int64)[:, None] * NB ** 3
    for j0 in range(0, n_shuf, chunk):
        nc = min(chunk, n_shuf - j0)
        perm = rng.permuted(np.tile(ia, (nc, 1)), axis=1)
        code = sb[None] * NB + perm + offs[:nc]
        occ_sh = np.bincount(code.ravel(), minlength=nc * NB ** 3).reshape(nc, NB, NB, NB)
        del code
        ok_sh = occ_sh > 0
        for c in cells:
            fr, w = frames[c]
            idx = sb[fr][None] * NB + perm[:, fr] + offs[:nc]
            cnt = np.bincount(idx.ravel(), weights=np.tile(w, nc), minlength=nc * NB ** 3).reshape(nc, NB, NB, NB)
            with np.errstate(invalid="ignore", divide="ignore"):
                r = np.where(ok_sh, cnt / np.maximum(occ_sh, 1) * FRAME_HZ, 0.0)
            for cfg in configs:
                level, hm, rxy, used = info[cfg]
                if used[c].sum() == 0:
                    continue
                st, bc = _shuffle_measures(r, ok_sh, hm[c], used[c], level, beh)
                acc[(c, cfg)][0].append(st)
                acc[(c, cfg)][1].append(bc)
    rows = []
    for c in cells:
        # actual and untuned-cell maps on the actual occupancy
        fr0, w0 = null_frames[c]
        idx0 = sb[fr0] * NB + ia[fr0]
        cnt0 = np.bincount(idx0, weights=w0, minlength=NB ** 3).reshape(NB, NB, NB)
        with np.errstate(invalid="ignore", divide="ignore"):
            r0 = np.where(occ_ok, cnt0 / np.maximum(s["occ"], 1) * FRAME_HZ, 0.0)
        r_act = np.nan_to_num(s["rates"][c])
        for cfg in configs:
            level, hm, rxy, used = info[cfg]
            if not acc[(c, cfg)][0]:
                continue
            st_a, bc_a = _shuffle_measures(r_act[None], occ_ok[None], hm[c], used[c], level, beh)
            st_0, bc_0 = _shuffle_measures(r0[None], occ_ok[None], hm[c], used[c], level, beh)
            sh = np.concatenate(acc[(c, cfg)][0])
            bsh = np.concatenate(acc[(c, cfg)][1])
            row = dict(animal=s["animal"], day=s["day"], env=ENVS[s["env"]], cell=c, reading=cfg[0], cutoff=cfg[1],
                       rate=mr[c], spikes=spk[c], n_bins=int(used[c].sum()),
                       span=36 * len(np.unique(np.nonzero(hm[c])[2])),
                       strength=float(st_a[0]), strength_null=float(st_0[0]),
                       sh_mean=sh.mean(), sh_p95=np.percentile(sh, 95), sh_p975=np.percentile(sh, 97.5))
            lo, hi = np.percentile(bsh, [2.5, 97.5], axis=0)
            for i, name in enumerate(BEH_NAMES):
                row[f"beh {name}"] = bc_a[0, i]
                row[f"beh null {name}"] = bc_0[0, i]
                row[f"beh lo {name}"], row[f"beh hi {name}"] = lo[i], hi[i]
            rows.append(row)
    return pd.DataFrame(rows)


def _perm_worker(args):
    i, configs, ss, n_shuf = args
    return perm_shuffle_session(_POOL["sessions"][i], configs, ss, n_shuf)


def perm_shuffle_table(sessions, configs, seed_value, n_shuf=1000, workers=3):
    """perm_shuffle_session over sessions in parallel; each session takes a child stream of the
    claim's seed (SeedSequence.spawn), so the result does not depend on the number of workers."""
    _POOL["sessions"] = sessions
    kids = np.random.SeedSequence(seed_value).spawn(len(sessions))
    jobs = [(i, configs, kids[i], n_shuf) for i in range(len(sessions))]
    with ProcessPoolExecutor(workers, mp_context=get_context("fork")) as ex:
        out = list(ex.map(_perm_worker, jobs))
    return pd.concat(out, ignore_index=True)


def time_shift_strengths(s, cells, shifts, rng, burst=1, reading=MAIN):
    """Tuning strength of the cells with headings shifted by each number of frames (circular),
    from pseudo spike trains (see pseudo_spikes). Rows: shifts; columns: cells. burst="Q" puts
    the spikes in the groups frame_parts gives (pseudo_spikes_parts)."""
    if burst == "Q":
        spk = [pseudo_spikes_parts(s, c, rng) for c in cells]
    else:
        spk = [pseudo_spikes(s, c, rng, burst) for c in cells]
    out = np.zeros((len(shifts), len(cells)))
    for j, sh in enumerate(shifts):
        ia = np.roll(s["ia"].astype(np.int64), -sh)
        rates, occ = rates_from_frames(s, spk, ia)
        s2 = dict(s, occ=occ.astype(float))
        hm, rxy, used = masks(s2, reading, rates=np.nan_to_num(rates))
        out[j] = strength(ratio(np.nan_to_num(rates), rxy, hm), used)
    return out
