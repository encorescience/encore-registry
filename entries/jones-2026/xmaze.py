"""Loading and decoding for dandiset 001701 (Aery Jones, Lee, Coulter and Giocomo 2026).

Where each parameter comes from is said beside it:
- "claims": the criterion in claims/jones-2026.yaml (which cites the paper or its code);
- "Methods, <section>": the paper's Methods, taken by the author (protocol, author step 1.6);
- "code": github.com/emilyasterjones/AeryJones_2025 at commit dfbbde1, the paper's code;
- "assumption": a choice the paper does not make, stated in the attempt record;
- "standard": a choice that cannot change a result.

The decoder is a re-implementation in numpy and numba of the state space model the code builds
with replay_trajectory_classification (Sequences/sequences.py build_model). The package itself
does not run with current numpy (its Environment.fit_place_grid writes to a read-only array) and
its dense transition matrix is too slow for 2-ms bins on four CPUs, so the same model is written
out here: see the deviations in the attempt record.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import h5py
import remfile
import requests
from numba import njit
from scipy import sparse, signal
from scipy.sparse.csgraph import shortest_path

DANDISET = "001701"
VERSION = "0.260120.0303"  # the version the paper's Data availability cites
API = "https://api.dandiarchive.org/api"

BIN_S = 0.002  # 2-ms decoding bins (Methods, Decoding)
PLACE_BIN_CM = 2.0  # linearized 2-cm position bins (Methods, Decoding)
POSITION_STD_CM = 6.0  # KDE position_std (code, build_model)
MOVEMENT_VAR = 1.0  # continuous dynamic, sigma 1 (Methods, Decoding)
P_STAY = 0.98  # 2% chance of changing dynamic per step (Methods, Decoding)
SPEED_THRESH = 2.0  # cm/s, movement and immobility (Methods)
NONLOCAL_CM = 20.0  # LOCAL_REMOTE_THRESH (code, sequences.py; claims)
AT_REWARD_CM = 10.0  # AT_LOC_THRESH, within 10 cm of a port (code; claims)
EDGE_SPACING = [15, 0, 0, 15]  # linearization buffer (Methods, Position tracking; code arena.py)
# Track graph of the X-maze (code, Position/arena.py DoubleYMaze): nodes are the TL poke, the BL
# poke, the left junction, the right junction, the TR poke and the BR poke. Sample pokes are TL
# and BL (code, sequences.py frac_reward_sample uses TL and BL).
EDGES = [(0, 2), (1, 2), (2, 3), (3, 4), (3, 5)]
MEC_PREFIXES = ("Entorhinal area medial", "ENTm")


# ----------------------------------------------------------------------------- archive

def list_sessions() -> pd.DataFrame:
    """Every asset of the pinned version, with subject and day from the file name."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/"
    rows, params = [], {"page_size": 400}
    while url:
        r = requests.get(url, params=params, timeout=60).json()
        rows += r["results"]
        url, params = r["next"], None
    df = pd.DataFrame(rows)[["asset_id", "path", "size"]]
    df["subject"] = df.path.str.extract(r"sub-([A-Za-z]+)/")[0]
    df["day"] = df.path.str.extract(r"DY(\d+)")[0].astype(int)
    return df.sort_values(["subject", "day"]).reset_index(drop=True)


def version_blobs(version: str) -> pd.DataFrame:
    """Path, size and blob of every asset in a published version (to compare versions)."""
    url = f"{API}/dandisets/{DANDISET}/versions/{version}/assets/"
    rows, params = [], {"page_size": 400}
    while url:
        r = requests.get(url, params=params, timeout=60).json()
        rows += r["results"]
        url, params = r["next"], None
    return pd.DataFrame(rows)[["path", "size", "blob"]].sort_values("path").reset_index(drop=True)


def open_asset(asset_id: str) -> h5py.File:
    """Stream an asset from the archive (no download to disk)."""
    url = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60).url
    return h5py.File(remfile.File(url), "r")


def is_mec(loc: str) -> bool:
    return str(loc).startswith(MEC_PREFIXES)


# ----------------------------------------------------------------------------- loading

def hanning_smooth(x: np.ndarray, n: int = 15) -> np.ndarray:
    """Hanning filter of 15 frames (Methods, Position tracking), NaN-aware."""
    w = np.hanning(n + 2)[1:-1]
    w = w / w.sum()
    ok = np.isfinite(x)
    num = np.convolve(np.where(ok, x, 0.0), w, mode="same")
    den = np.convolve(ok.astype(float), w, mode="same")
    out = num / np.where(den > 0, den, np.nan)
    out[~ok] = np.nan
    return out


def load_session(asset_id: str, with_spikes: bool = True) -> dict:
    """Position, head direction, speed and the units of one session.

    Units are kept with their electrode's location. In the files a unit's electrode index is
    an index into the electrodes table, which is how it is read here; whether that location is
    right is checked in the notebook (all units point at probe_0 rows).
    """
    f = open_asset(asset_id)
    p = f["processing/behavior/Position/position"]
    rate = float(p["starting_time"].attrs["rate"])
    t0 = float(p["starting_time"][()])
    xy = p["data"][:].astype(float)
    t = t0 + np.arange(len(xy)) / rate
    hd = f["processing/behavior/CompassDirection/head direction/data"][:].astype(float)
    E = "general/extracellular_ephys/electrodes/"
    loc = f[E + "location"][:].astype(str)
    group = f[E + "group_name"][:].astype(str)
    rel_y = f[E + "rel_y"][:]
    rel_z = f[E + "rel_z"][:]
    out = dict(t=t, xy=xy, hd=hd, rate=rate, n_probes=len(set(group)),
               lfp=[k for k in f["processing"] if k != "behavior"])
    # speed: position smoothed, differentiated, speed smoothed (Methods, Position tracking)
    xs = np.column_stack([hanning_smooth(xy[:, 0]), hanning_smooth(xy[:, 1])])
    v = np.linalg.norm(np.gradient(xs, axis=0), axis=1) * rate
    out["xy_s"] = xs
    out["speed"] = hanning_smooth(v)
    el = f["units/electrodes"][:]
    out["unit_loc"] = loc[el]
    out["unit_group"] = group[el]
    out["unit_depth_z"] = rel_z[el]
    out["unit_shank_x"] = rel_y[el]
    if with_spikes:
        idx = f["units/spike_times_index"][:]
        st = f["units/spike_times"][:]
        out["spikes"] = np.split(st, idx[:-1])
    return out


# ----------------------------------------------------------------------------- track graph

def estimate_nodes(xy: np.ndarray) -> np.ndarray:
    """Node positions of the X-maze track graph, estimated from the session's occupancy.

    Assumption: the files hold no arena coordinates (the code reads them from per-arena files
    that were not deposited). The pokes are taken as the mean of the 1% of positions farthest
    from the maze centre in each quadrant; the junctions as the ends (2nd and 98th percentile of
    x) of the centre hallway, the positions within 3 cm of the hallway's y, where the hallway's y
    is the 3-cm band holding most positions within 12 cm of the middle of the occupied y range.
    """
    ok = np.all(np.isfinite(xy), axis=1)
    p = xy[ok]
    c = (np.percentile(p, 1, axis=0) + np.percentile(p, 99, axis=0)) / 2
    # hallway: the horizontal band of 3 cm holding most positions, within 12 cm of the middle
    # of the occupied y range
    ys = np.arange(c[1] - 12, c[1] + 12, 1.0)
    count = [np.sum(np.abs(p[:, 1] - y) < 1.5) for y in ys]
    yc = ys[int(np.argmax(count))]
    hall = p[np.abs(p[:, 1] - yc) < 3]
    xl, xr = np.percentile(hall[:, 0], [2, 98])
    cx = (xl + xr) / 2
    nodes = np.zeros((6, 2))
    quad = {0: (p[:, 0] < cx) & (p[:, 1] < yc), 1: (p[:, 0] < cx) & (p[:, 1] > yc),
            4: (p[:, 0] > cx) & (p[:, 1] < yc), 5: (p[:, 0] > cx) & (p[:, 1] > yc)}
    for k, m in quad.items():
        q = p[m]
        d = np.linalg.norm(q - [cx, yc], axis=1)
        nodes[k] = q[d >= np.percentile(d, 99)].mean(axis=0)
    nodes[2] = [xl, yc]
    nodes[3] = [xr, yc]
    return nodes


class Track:
    """Linearized X-maze with 2-cm bins, graph distances and the random-walk transition."""

    def __init__(self, nodes: np.ndarray, movement_var: float = MOVEMENT_VAR):
        self.nodes = nodes
        self.movement_var = movement_var
        self.len = np.array([np.linalg.norm(nodes[b] - nodes[a]) for a, b in EDGES])
        starts, s = [], 0.0
        for i, L in enumerate(self.len):
            starts.append(s)
            s += L + (EDGE_SPACING[i] if i < len(EDGE_SPACING) else 0)
        self.start = np.array(starts)
        # bins: per edge, n = ceil(L/2) bins spanning the edge
        centers, edge_of, frac = [], [], []
        for i, L in enumerate(self.len):
            n = int(np.ceil(L / PLACE_BIN_CM))
            fr = (np.arange(n) + 0.5) / n
            centers += list(self.start[i] + fr * L)
            edge_of += [i] * n
            frac += list(fr)
        self.centers = np.array(centers)
        self.edge_of = np.array(edge_of)
        self.frac = np.array(frac)
        self.n = len(self.centers)
        a = np.array([nodes[EDGES[e][0]] for e in self.edge_of])
        b = np.array([nodes[EDGES[e][1]] for e in self.edge_of])
        self.xy = a + (b - a) * self.frac[:, None]
        # position of each bin on the code's linear axis in bins, with the 15-cm buffer
        # (EDGE_SPACING, 8 bins) left empty between edges not adjacent on the maze; used so
        # that rate-map smoothing and field runs do not join bins across that buffer
        gap = np.r_[0, np.cumsum([int(np.ceil(sp / PLACE_BIN_CM)) for sp in EDGE_SPACING])]
        self.ext = np.arange(self.n) + gap[self.edge_of]
        self._distances()
        self._transition()

    def _distances(self):
        n = self.n
        rows, cols, w = [], [], []
        for e, (na, nb) in enumerate(EDGES):
            ids = np.where(self.edge_of == e)[0]
            L = self.len[e]
            pos = self.frac[ids] * L
            rows += [n + na, ids[-1]]
            cols += [ids[0], n + nb]
            w += [pos[0], L - pos[-1]]
            rows += list(ids[:-1])
            cols += list(ids[1:])
            w += list(np.diff(pos))
        g = sparse.coo_matrix((w, (rows, cols)), shape=(n + 6, n + 6)).tocsr()
        d = shortest_path(g, directed=False)
        self.dist = d[:n, :n]

    def _transition(self):
        """RandomWalk(movement_var=1): Gaussian of graph distance, rows normalised (code)."""
        k = np.exp(-self.dist ** 2 / (2 * self.movement_var))
        k[k < 1e-12] = 0
        k /= k.sum(axis=1, keepdims=True)
        self.rw = sparse.csr_matrix(k)

    def linearize(self, xy: np.ndarray):
        """Project each point on its nearest edge; returns linear position and bin index."""
        best = np.full(len(xy), np.inf)
        lin = np.full(len(xy), np.nan)
        edge = np.full(len(xy), -1)
        fr_out = np.full(len(xy), np.nan)
        for e, (na, nb) in enumerate(EDGES):
            a, b = self.nodes[na], self.nodes[nb]
            ab = b - a
            fr = np.clip(((xy - a) @ ab) / (ab @ ab), 0, 1)
            proj = a + fr[:, None] * ab
            d = np.linalg.norm(xy - proj, axis=1)
            m = d < best
            best[m] = d[m]
            lin[m] = self.start[e] + fr[m] * self.len[e]
            edge[m] = e
            fr_out[m] = fr[m]
        b = np.full(len(xy), -1)
        ok = edge >= 0
        for e in range(len(EDGES)):
            ids = np.where(self.edge_of == e)[0]
            m = ok & (edge == e)
            b[m] = ids[np.minimum((fr_out[m] * len(ids)).astype(int), len(ids) - 1)]
        return lin, b

    def segment_of_bin(self) -> np.ndarray:
        """Fig. 5a segments per bin: 0 sample reward, 1 sample arm, 2 centre, 3 choice arm,
        4 choice reward. Reward is within 10 cm of a port (code, AT_LOC_THRESH)."""
        seg = np.empty(self.n, int)
        for i in range(self.n):
            e = self.edge_of[i]
            dpoke = min(np.linalg.norm(self.xy[i] - self.nodes[k]) for k in (0, 1, 4, 5))
            if e in (0, 1):
                seg[i] = 0 if dpoke < AT_REWARD_CM else 1
            elif e == 2:
                seg[i] = 2
            else:
                seg[i] = 4 if dpoke < AT_REWARD_CM else 3
        return seg


def segment_of_position(track: Track, xy: np.ndarray) -> np.ndarray:
    """Segment of the animal (0 to 4 as Track.segment_of_bin), from 2D distance to the pokes."""
    _, b = track.linearize(xy)
    e = track.edge_of[np.maximum(b, 0)]
    dl = np.min([np.linalg.norm(xy - track.nodes[k], axis=1) for k in (0, 1)], axis=0)
    dr = np.min([np.linalg.norm(xy - track.nodes[k], axis=1) for k in (4, 5)], axis=0)
    seg = np.where(np.isin(e, (0, 1)), np.where(dl < AT_REWARD_CM, 0, 1),
                   np.where(e == 2, 2, np.where(dr < AT_REWARD_CM, 4, 3)))
    seg[b < 0] = -1
    return seg


# ----------------------------------------------------------------------------- binning

def bin_session(s: dict, track: Track, units: np.ndarray):
    """2-ms bins over the position record: position upsampled to the bins, speed, and a
    sparse (bins x units) spike count matrix (Methods, Decoding)."""
    t0, t1 = s["t"][0], s["t"][-1]
    edges = np.arange(t0, t1 + BIN_S, BIN_S)
    tb = edges[:-1] + BIN_S / 2
    ok = np.all(np.isfinite(s["xy_s"]), axis=1)
    x = np.interp(tb, s["t"][ok], s["xy_s"][ok, 0])
    y = np.interp(tb, s["t"][ok], s["xy_s"][ok, 1])
    okv = np.isfinite(s["speed"])
    v = np.interp(tb, s["t"][okv], s["speed"][okv])
    # bins far from any valid frame (gaps left blank in the files) are marked invalid
    gap = np.interp(tb, s["t"], (~ok).astype(float)) > 0.5
    lin, pbin = track.linearize(np.column_stack([x, y]))
    rows, cols = [], []
    for j, u in enumerate(units):
        st = s["spikes"][u]
        k = np.floor((st - t0) / BIN_S).astype(np.int64)
        k = k[(k >= 0) & (k < len(tb))]
        rows.append(k)
        cols.append(np.full(len(k), j))
    rows = np.concatenate(rows) if rows else np.array([], int)
    cols = np.concatenate(cols) if cols else np.array([], int)
    S = sparse.coo_matrix((np.ones(len(rows), np.float32), (rows, cols)),
                          shape=(len(tb), len(units))).tocsr()
    return dict(t=tb, x=x, y=y, speed=v, lin=lin, pbin=pbin, valid=~gap, S=S)


def immobility_bouts(t: np.ndarray, speed: np.ndarray, x: np.ndarray, y: np.ndarray,
                     valid: np.ndarray | None = None):
    """Bouts of speed < 2 cm/s; neighbours joined when < 1 s and < 2 cm apart (Methods,
    Position tracking; code get_concat_velocity_intervals). Returns (start, stop) bin indices,
    stop exclusive."""
    imm = speed < SPEED_THRESH
    if valid is not None:
        imm &= valid
    d = np.diff(np.r_[0, imm.astype(int), 0])
    st, en = np.where(d == 1)[0], np.where(d == -1)[0]
    if len(st) == 0:
        return np.zeros((0, 2), int)
    out = [[st[0], en[0]]]
    for a, b in zip(st[1:], en[1:]):
        pa = out[-1][1] - 1
        gap_t = t[a] - t[pa]
        gap_d = np.hypot(x[a] - x[pa], y[a] - y[pa])
        if gap_t < 1.0 and gap_d < 2.0:
            out[-1][1] = b
        else:
            out.append([a, b])
    return np.array(out)


# ----------------------------------------------------------------------------- encoding

def place_fields(S: sparse.csr_matrix, pbin: np.ndarray, train: np.ndarray, track: Track):
    """Firing rate (spikes/s) per unit and position bin from the training bins.

    The code uses spiking_likelihood_kde with position_std 6 cm, a Gaussian kernel density of
    the positions at spikes over that of all positions, on the linear coordinate. Here the
    same ratio is computed from 2-cm bin counts, each smoothed with a Gaussian of 6 cm (3 bins)
    along the bins of each edge (assumption: the KDE evaluated on the bin grid; the buffer
    between edges is not crossed).
    """
    m = train & (pbin >= 0)
    occ = np.bincount(pbin[m], minlength=track.n).astype(float)
    cnt = (S[np.where(m)[0]].T @ sparse.csr_matrix(
        (np.ones(m.sum()), (np.arange(m.sum()), pbin[m])), shape=(m.sum(), track.n))).toarray()
    sig = POSITION_STD_CM / PLACE_BIN_CM
    occ_s = np.zeros_like(occ)
    cnt_s = np.zeros_like(cnt)
    for e in range(len(EDGES)):
        ids = np.where(track.edge_of == e)[0]
        k = np.arange(len(ids))
        G = np.exp(-(k[:, None] - k[None, :]) ** 2 / (2 * sig ** 2))
        occ_s[ids] = G @ occ[ids]
        cnt_s[:, ids] = cnt[:, ids] @ G.T
    rate = cnt_s / np.maximum(occ_s, 1e-9) / BIN_S
    floor = 1e-3  # spikes/s, keeps log finite in unvisited bins (standard)
    rate = np.where(occ_s > 1e-6, rate, floor)
    return np.maximum(rate, floor), occ


# ----------------------------------------------------------------------------- decoding

@njit(cache=True)
def _forward_backward(loglik, rw_indptr, rw_idx, rw_val, p_stay, out_map, out_state, out_hpd,
                      out_frag):
    """Three dynamics (continuous random walk, fragmented uniform, stationary identity) with
    the transitions of build_model in the code; acausal posterior by forward-backward.

    Continuous <- RW from continuous and stationary, uniform from fragmented.
    Fragmented <- uniform from all.  Stationary <- identity from continuous and stationary,
    uniform from fragmented.  Dynamic switches with probability (1 - p_stay) / 2 each.
    """
    T, X = loglik.shape
    q = (1.0 - p_stay) / 2.0
    filt = np.empty((T, 3, X), np.float32)
    pred_store = np.empty((T, 3, X), np.float32)
    prev = np.full((3, X), 1.0 / (3 * X))
    for t in range(T):
        pc = prev[0]
        pf = prev[1]
        ps = prev[2]
        # random walk applied to a vector: rw[i, j] = P(j | i)
        rw_c = np.zeros(X)
        rw_s = np.zeros(X)
        for i in range(X):
            for k in range(rw_indptr[i], rw_indptr[i + 1]):
                j = rw_idx[k]
                rw_c[j] += pc[i] * rw_val[k]
                rw_s[j] += ps[i] * rw_val[k]
        sf = pf.sum() / X
        pred = np.empty((3, X))
        pred[0] = p_stay * rw_c + q * sf + q * rw_s
        pred[1] = q * pc.sum() / X + p_stay * sf + q * ps.sum() / X
        pred[2] = q * pc + q * sf + p_stay * ps
        mx = loglik[t].max()
        lk = np.exp(loglik[t] - mx)
        post = pred * lk
        z = post.sum()
        post /= z
        filt[t] = post
        pred_store[t] = pred
        prev = post
    # backward
    sm = filt[T - 1].astype(np.float64)
    for t in range(T - 1, -1, -1):
        if t < T - 1:
            ratio = sm / np.maximum(pred_store[t + 1].astype(np.float64), 1e-300)
            rc = ratio[0]
            rf = ratio[1]
            rs = ratio[2]
            # back-propagate through the transition: b_s'(i) = sum_s sum_j P(s,j | s',i) r_s(j)
            rw_back_c = np.zeros(X)
            for i in range(X):
                acc = 0.0
                for k in range(rw_indptr[i], rw_indptr[i + 1]):
                    acc += rw_val[k] * rc[rw_idx[k]]
                rw_back_c[i] = acc
            mean_c = rc.sum() / X
            mean_f = rf.sum() / X
            mean_s = rs.sum() / X
            f = filt[t].astype(np.float64)
            bc = p_stay * rw_back_c + q * mean_f + q * rs
            bf = q * mean_c + p_stay * mean_f + q * mean_s
            bs = q * rw_back_c + q * mean_f + p_stay * rs
            sm = np.empty((3, X))
            sm[0] = f[0] * bc
            sm[1] = f[1] * bf
            sm[2] = f[2] * bs
            sm /= sm.sum()
        marg = sm[0] + sm[1] + sm[2]
        out_map[t] = np.argmax(marg)
        st = np.array([sm[0].sum(), sm[1].sum(), sm[2].sum()])
        out_state[t] = np.argmax(st)
        out_frag[t] = st[1]
        # 95% highest posterior density: number of bins needed for 95% of the mass
        srt = np.sort(marg)[::-1]
        c = 0.0
        n = 0
        while c < 0.95 and n < X:
            c += srt[n]
            n += 1
        out_hpd[t] = n / X


def decode_window(S_win: sparse.csr_matrix, log_rate: np.ndarray, sum_rate: np.ndarray,
                  track: Track):
    """Decode one window of 2-ms bins from uniform initial conditions.

    Returns the MAP bin, the MAP dynamic (0 continuous, 1 fragmented, 2 stationary), the 95%
    HPD fraction and the fragmented posterior per bin.
    Poisson likelihood: sum_n s_n log(lambda_n(x) dt) - dt sum_n lambda_n(x).
    """
    ll = (S_win @ log_rate).astype(np.float64) - sum_rate[None, :] * BIN_S
    T = ll.shape[0]
    out_map = np.empty(T, np.int32)
    out_state = np.empty(T, np.int8)
    out_hpd = np.empty(T, np.float32)
    out_frag = np.empty(T, np.float32)
    rw = track.rw
    _forward_backward(ll, rw.indptr, rw.indices, rw.data, P_STAY, out_map, out_state, out_hpd,
                      out_frag)
    return out_map, out_state, out_hpd, out_frag


def decode_bins(B: dict, rate: np.ndarray, track: Track, windows: np.ndarray, pad: int = 500):
    """Decode the bins of each window (start, stop) with `pad` bins (1 s) of context on each
    side (assumption: the code decodes the whole session; decoding each window with 1 s of
    context on either side, from uniform initial conditions, is used to fit the time limit)."""
    T = B["S"].shape[0]
    res = dict(map=np.full(T, -1, np.int32), state=np.full(T, -1, np.int8),
               hpd=np.full(T, np.nan, np.float32), frag=np.full(T, np.nan, np.float32))
    log_rate = np.log(rate * BIN_S).astype(np.float32)  # units x bins
    sum_rate = rate.sum(axis=0)
    # merge padded windows that overlap
    spans = []
    for a, b in windows:
        a0, b0 = max(0, a - pad), min(T, b + pad)
        if spans and a0 <= spans[-1][1]:
            spans[-1][1] = max(spans[-1][1], b0)
        else:
            spans.append([a0, b0])
    for a0, b0 in spans:
        m, s, h, fr = decode_window(B["S"][a0:b0], log_rate, sum_rate, track)
        res["map"][a0:b0] = m
        res["state"][a0:b0] = s
        res["hpd"][a0:b0] = h
        res["frag"][a0:b0] = fr
    return res


# ----------------------------------------------------------------------------- clock

def spatial_info_at_rate(s: dict, rate: float, units: np.ndarray, tmax: float = 600.0,
                         t_from: float = 0.0, lag: float = 0.0) -> float:
    """Mean spatial information (bits/spike, 4-cm 2D bins, movement) of the units over `tmax` s
    of spikes from `t_from` s after the first frame, with position frames placed at `rate`
    frames/s and shifted by `lag` s; units with fewer than 100 spikes in movement are left out.
    Used to check the frame clock against the spikes: the right clock gives the sharpest maps
    (standard measure). The units' spikes are merged once and kept in `s`."""
    units = np.asarray(units)
    cache = s.get("_si_spikes")
    if cache is None or not np.array_equal(cache[0], units):
        st = np.concatenate([s["spikes"][u] for u in units])
        uid = np.repeat(np.arange(len(units)), [len(s["spikes"][u]) for u in units])
        o = np.argsort(st, kind="stable")
        cache = (units.copy(), st[o], uid[o])
        s["_si_spikes"] = cache
    t = s["t"][0] + lag + np.arange(len(s["xy"])) / rate
    a, b = s["t"][0] + t_from, s["t"][0] + t_from + tmax
    ok = np.all(np.isfinite(s["xy_s"]), axis=1) & (s["speed"] > SPEED_THRESH) & (t >= a) & (t < b)
    xy = np.nan_to_num(s["xy_s"])
    xb = (xy[:, 0] // 4).astype(int).clip(0, 24) * 25 + (xy[:, 1] // 4).astype(int).clip(0, 24)
    occ = np.bincount(xb[ok], minlength=625).astype(float)
    P = occ / occ.sum()
    i0, i1 = np.searchsorted(cache[1], [a, b])
    st, uid = cache[1][i0:i1], cache[2][i0:i1]
    k = np.searchsorted(t, st) - 1
    keep = (k >= 0) & (k < len(t))
    k, uid = k[keep], uid[keep]
    keep = ok[k]
    k, uid = k[keep], uid[keep]
    cnt = np.bincount(uid * 625 + xb[k], minlength=len(units) * 625).reshape(len(units), 625)
    cnt = cnt[cnt.sum(axis=1) >= 100]
    if not len(cnt):
        return np.nan
    r = cnt / np.maximum(occ, 1)
    lam = r @ P
    with np.errstate(divide="ignore", invalid="ignore"):
        terms = np.where((r > 0) & (P > 0), P * r / lam[:, None] * np.log2(r / lam[:, None]), 0.0)
    return float(np.mean(terms.sum(axis=1)))


def fit_frame_rate(s: dict, units: np.ndarray, t_from: float = 0.0):
    """Scan frame rates from 1 below to 1.5 above the stated one in 0.05 steps, then from 0.05
    below to 0.05 above the best in 0.01 steps, and return the rate with the highest spatial
    information over the 600 s from `t_from` (finding-frame-rate in the notebook), the rates
    scanned and their values. The first frame stays at its stated time."""
    rates = np.round(np.arange(s["rate"] - 1.0, s["rate"] + 1.5001, 0.05), 3)
    si = np.array([spatial_info_at_rate(s, r, units, t_from=t_from) for r in rates])
    best = rates[np.nanargmax(si)]
    fine = np.round(np.arange(best - 0.05, best + 0.0501, 0.01), 3)
    fine = fine[~np.isin(fine, rates)]
    rates = np.r_[rates, fine]
    si = np.r_[si, [spatial_info_at_rate(s, r, units, t_from=t_from) for r in fine]]
    o = np.argsort(rates)
    rates, si = rates[o], si[o]
    return float(rates[np.nanargmax(si)]), rates, si


def fit_lag(s: dict, units: np.ndarray, rate: float, t_from: float, lo: float = -3.0, hi: float = 3.0):
    """Shift of the position frames, placed at `rate` frames/s, that gives the highest spatial
    information over the 600 s from `t_from`: 0.1-s steps from `lo` to `hi`, then 0.01-s steps
    within 0.1 s of the best."""
    lags = np.round(np.arange(lo, hi + 1e-9, 0.1), 3)
    si = np.array([spatial_info_at_rate(s, rate, units, t_from=t_from, lag=l) for l in lags])
    best = lags[np.nanargmax(si)]
    fine = np.round(np.arange(best - 0.1, best + 0.1 + 1e-9, 0.01), 3)
    si = np.array([spatial_info_at_rate(s, rate, units, t_from=t_from, lag=l) for l in fine])
    return float(fine[np.nanargmax(si)]), float(np.nanmax(si))


def fit_clock(s: dict, units: np.ndarray) -> dict:
    """Clock of the position frames against the spikes, rate and offset fitted together
    (finding-frame-rate in the notebook). The rate is first fitted on the first 600 s with the
    first frame at its stated time (fit_frame_rate); at that rate the frames' shift is fitted in
    the first and in the last 600 s, and the clock is the straight line through the two shifts:
    frame k at t0 + offset + k / rate. A shift that is the same in both windows is a constant
    offset; one that grows is a rate error."""
    r0, rates, si = fit_frame_rate(s, units)
    T = (len(s["xy"]) - 1) / r0
    t_last = max(0.0, T - 600.0)
    l1, si1 = fit_lag(s, units, r0, 0.0)
    l2, si2 = fit_lag(s, units, r0, t_last)
    slope = (l2 - l1) / (t_last if t_last > 0 else np.inf)
    rate = r0 / (1 + slope)
    offset = l1 - slope * 300.0  # the shift at the first frame, from the shift at the first window's centre
    return dict(stated=s["rate"], rate_first600=r0, lag_first600=l1, lag_last600=l2, rate=float(rate),
                offset=float(offset),
                si_stated=float(si[np.argmin(np.abs(rates - s["rate"]))]), si_rate_first600=float(np.nanmax(si)),
                si_clock_first600=spatial_info_at_rate(s, rate, units, lag=offset),
                si_rate_last600=spatial_info_at_rate(s, r0, units, t_from=t_last),
                si_clock_last600=spatial_info_at_rate(s, rate, units, t_from=t_last, lag=offset))


def ratemaps_2d(asset_id: str) -> tuple:
    """Movement rate maps (4-cm 2D bins, Gaussian sigma 1 bin) of every unit of a session on the
    fitted clock, the bins occupied for at least 0.5 s, and the clock. Used to match units across
    days (finding-units-on-probe0)."""
    from scipy.ndimage import gaussian_filter
    s = load_session(asset_id)
    c = fit_clock(s, np.arange(len(s["spikes"])))
    s = set_frame_rate(s, c["rate"], c["offset"])
    ok = np.all(np.isfinite(s["xy_s"]), axis=1) & (s["speed"] > SPEED_THRESH)
    xy = np.nan_to_num(s["xy_s"])
    xb = (xy[:, 0] // 4).astype(int).clip(0, 29) * 30 + (xy[:, 1] // 4).astype(int).clip(0, 29)
    occ = np.bincount(xb[ok], minlength=900) / s["rate"]
    maps = []
    for st in s["spikes"]:
        k = np.searchsorted(s["t"], st) - 1
        k = k[(k >= 0) & (k < len(xb))]
        k = k[ok[k]]
        m = np.bincount(xb[k], minlength=900) / np.maximum(occ, 1e-9)
        maps.append(gaussian_filter(m.reshape(30, 30), 1).ravel())
    return np.array(maps), occ > 0.5, c


def map_matches(a: tuple, b: tuple) -> dict:
    """For each unit of session a, the best Pearson correlation of its rate map with any unit of
    session b over the bins occupied in both; counts at 0.8 and 0.9, and the pairs at 0.8 or
    more that are each other's best match."""
    m = a[1] & b[1]
    X, Y = a[0][:, m], b[0][:, m]
    X = (X - X.mean(1, keepdims=True)) / (X.std(1, keepdims=True) + 1e-12)
    Y = (Y - Y.mean(1, keepdims=True)) / (Y.std(1, keepdims=True) + 1e-12)
    C = X @ Y.T / m.sum()
    bx, by, best = C.argmax(1), C.argmax(0), C.max(1)
    mutual = by[bx] == np.arange(len(X))
    return dict(units=len(X), pool=len(Y), median_best=round(float(np.median(best)), 2),
                best_ge_08=int(np.sum(best >= 0.8)), best_ge_09=int(np.sum(best >= 0.9)),
                mutual_ge_08=int(np.sum(mutual & (best >= 0.8))))


def set_frame_rate(s: dict, rate: float, offset: float = 0.0) -> dict:
    """Place the position frames at `rate` frames/s from the stated first frame plus `offset` s."""
    s = dict(s)
    s["t"] = s["t"][0] + offset + np.arange(len(s["xy"])) / rate
    v = np.linalg.norm(np.gradient(s["xy_s"], axis=0), axis=1) * rate
    s["speed"] = hanning_smooth(v)
    s["rate"] = rate
    return s


# ----------------------------------------------------------------------------- fields

def smooth_on_track(fr, ext):
    """Gaussian smoothing, sigma 1 bin, along the code's linear axis: the bins are placed at
    `ext` (Track.ext), the 15-cm buffers between edges hold zeros, as the code's rate map on the
    linearized position does (code, find_fields)."""
    from scipy.ndimage import gaussian_filter1d
    full = np.zeros((ext.max() + 1,) + fr.shape[1:])
    full[ext] = fr
    return gaussian_filter1d(full, 1, axis=0)[ext]


def movement_ratemap(S, pbin, move, ext):
    """Firing rate per linear bin over movement bins (code, find_fields): counts over
    occupancy in seconds, Gaussian smoothing sigma 1 bin along the linear axis."""
    n_bins = len(ext)
    idx = np.where(move & (pbin >= 0))[0]
    occ = np.bincount(pbin[idx], minlength=n_bins).astype(float) * BIN_S
    cnt = np.zeros((n_bins, S.shape[1]))
    Sm = S[idx].tocoo()
    np.add.at(cnt, (pbin[idx][Sm.row], Sm.col), Sm.data)
    fr = np.where(occ[:, None] > 0, cnt / np.maximum(occ[:, None], 1e-9), 0.0)
    return smooth_on_track(fr, ext), cnt, occ


def find_fields(S, pbin, move, ext, rng, n_shuffles=1000):
    """Fields as the code's find_fields: smoothed movement rate map above the 95th percentile
    of 1,000 shuffles for at least 8 contiguous bins. The code permutes the animal's bin over
    movement time bins; here each cell's spikes are redrawn over the occupied bins in
    proportion to occupancy (multinomial), which is that permutation when no 2-ms bin holds
    two spikes of a cell (assumption, for speed). Bins are contiguous only along the code's
    linear axis (`ext`, Track.ext), so a field does not run across the buffer between edges.
    Also returns spatial information in bits per spike (Skaggs) from the unsmoothed map."""
    fr_s, cnt, occ = movement_ratemap(S, pbin, move, ext)
    p = occ / occ.sum()
    n_sp = cnt.sum(axis=0).astype(int)
    fields, sizes, si = [], [], []
    for u in range(S.shape[1]):
        if n_sp[u] == 0:
            fields.append(np.zeros(0, int)); sizes.append([]); si.append(np.nan)
            continue
        sh = rng.multinomial(n_sp[u], p, size=n_shuffles).T.astype(float)
        sh = np.where(occ[:, None] > 0, sh / np.maximum(occ[:, None], 1e-9), 0.0)
        thr = np.percentile(smooth_on_track(sh, ext), 95, axis=1)
        over = np.where(fr_s[:, u] > thr)[0]
        runs = []
        if len(over):
            a = b = over[0]
            for k in over[1:]:
                if k == b + 1 and ext[k] == ext[b] + 1:
                    b = k
                else:
                    runs.append([a, b]); a = b = k
            runs.append([a, b])
        fb, sz = [], []
        for a, b in runs:
            if b - a + 1 >= 8:
                fb.append(np.arange(a, b))  # the code's np.arange(c[0], c[1])
                sz.append((b - a + 1) * PLACE_BIN_CM)
        fields.append(np.concatenate(fb) if fb else np.zeros(0, int))
        sizes.append(sz)
        r = cnt[:, u] / np.maximum(occ, 1e-9)
        lam = (p * r).sum()
        m = (r > 0) & (p > 0)
        si.append(np.sum(p[m] * r[m] / lam * np.log2(r[m] / lam)) if lam > 0 else np.nan)
    return fields, sizes, np.array(si)


# ----------------------------------------------------------------------------- per session

def runs_of(mask: np.ndarray):
    d = np.diff(np.r_[0, mask.astype(int), 0])
    return np.column_stack([np.where(d == 1)[0], np.where(d == -1)[0]])


SEED_OFFSETS = (0, 1000, 2000, 3000, 4000)  # the claim's seed and four more (protocol)


def movement_cv_map(B: dict, track: Track, move: np.ndarray, decode_mask: np.ndarray,
                    train_mask: np.ndarray | None = None) -> np.ndarray:
    """Decoded bin for every bin of `decode_mask` with 5-fold cross-validation (Methods,
    Decoding: trained on 4/5 of the data, decoding the remaining 1/5). Folds are five
    contiguous blocks of the session's bins (assumption: the code's folds are not in its
    decoding cells); training uses `train_mask` (default: movement) outside the fold."""
    T = len(B["t"])
    train_mask = move if train_mask is None else train_mask
    out = np.full(T, -1, np.int32)
    for fold in np.array_split(np.arange(T), 5):
        infold = np.zeros(T, bool)
        infold[fold] = True
        rate_i, _ = place_fields(B["S"], B["pbin"], train_mask & ~infold, track)
        w = runs_of(infold & decode_mask)
        if len(w) == 0:
            continue
        r_i = decode_bins(B, rate_i, track, w)
        sel = infold & decode_mask
        out[sel] = r_i["map"][sel]
    return out


def naive_bayes_map(B: dict, track: Track, move: np.ndarray, valid: np.ndarray):
    """Naive Bayesian decoder (Methods, Decoding, ref. 48): spikes in 100-ms bins summed over a
    sliding 1-s window (4 bins before, the bin, 5 after, Neural_Decoding's recommendation for
    hippocampal data), trained on 100-ms bins during movement, 5-fold cross-validated as
    movement_cv_map. Poisson likelihood of the 1-s counts under the 6-cm place fields of
    place_fields with a uniform prior (assumption: the package's polynomial encoding model and
    transition prior are not reproduced). Returns, per 100-ms bin, the decoded bin, the
    animal's bin, and whether the bin is valid, plus its 2-ms index."""
    T = len(B["t"])
    nb = T // 50
    centre = np.arange(nb) * 50 + 25
    agg = sparse.csr_matrix((np.ones(nb * 50), (np.repeat(np.arange(nb), 50), np.arange(nb * 50))),
                            shape=(nb, T))
    C = (agg @ B["S"]).toarray()
    cs = np.vstack([np.zeros((1, C.shape[1])), np.cumsum(C, axis=0)])
    lo = np.clip(np.arange(nb) - 4, 0, nb)
    hi = np.clip(np.arange(nb) + 6, 0, nb)
    W = cs[hi] - cs[lo]
    width = (hi - lo) * 50 * BIN_S
    anim = B["pbin"][centre]
    ok = valid[centre] & (anim >= 0)
    out = np.full(nb, -1, np.int32)
    for fold in np.array_split(np.arange(nb), 5):
        infold2 = np.zeros(T, bool)
        infold2[fold[0] * 50:(fold[-1] + 1) * 50] = True
        rate_i, _ = place_fields(B["S"], B["pbin"], move & ~infold2, track)
        lr = np.log(rate_i)
        ll = W[fold] @ lr - width[fold, None] * rate_i.sum(axis=0)[None, :]
        out[fold] = np.argmax(ll, axis=1)
    return out, anim, ok, centre


def decoder_variants(B: dict, track: Track, move: np.ndarray, bouts: np.ndarray, valid2: np.ndarray):
    """Extended Data Fig. 3j to 3l (claim ed3jm-decoder-robust): the percent of immobile and of
    moving time decoded > 20 cm away, and the percent of immobility bouts with any such bin,
    under (a) the continuous dynamic with movement variance 6, (b) the decoder trained on all
    times, (c) a naive Bayesian decoder. Every bin is decoded with 5-fold cross-validation, so
    that training and decoded bins never overlap (Methods, Decoding)."""
    T = len(B["t"])
    imm = np.zeros(T, bool)
    bid = np.full(T, -1)
    for i, (a, b) in enumerate(bouts):
        imm[a:b] = True
        bid[a:b] = i
    imm &= valid2
    out = {}
    for name, tr, train in (("movement variance 6", Track(track.nodes, 6.0), move),
                            ("trained on all times", track, valid2)):
        m = movement_cv_map(B, tr, move, imm | move, train_mask=train)
        ok = (m >= 0) & (B["pbin"] >= 0)
        d = np.full(T, np.nan)
        d[ok] = tr.dist[m[ok], B["pbin"][ok]]
        nl = d > NONLOCAL_CM
        bi = imm & ok
        anyb = pd.Series(nl[bi]).groupby(bid[bi]).any()
        out[name] = dict(imm_nl=float(np.mean(nl[bi])), move_nl=float(np.mean(nl[move & ok])),
                         bouts_nl=float(100 * anyb.mean()))
    m, anim, ok, centre = naive_bayes_map(B, track, move, valid2)
    d = np.full(len(m), np.nan)
    d[ok] = track.dist[m[ok], anim[ok]]
    nl = d > NONLOCAL_CM
    im = ok & imm[centre]
    mv = ok & move[centre]
    anyb = pd.Series(nl[im]).groupby(bid[centre][im]).any()
    out["naive Bayes"] = dict(imm_nl=float(np.mean(nl[im])), move_nl=float(np.mean(nl[mv])),
                              bouts_nl=float(100 * anyb.mean()))
    return out


def fig2_summary(s: dict, units: np.ndarray, nodes: np.ndarray) -> dict:
    """The Fig. 2 quantities of one session at the frame rate `s` carries: per immobility bout
    whether any bin is nonlocal and the percent of nonlocal bins, the durations of nonlocal
    runs (non-fragmented), and the movement decode with cross-validation. Used to show the
    results at the stated frame rate next to the fitted one."""
    track = Track(nodes)
    B = bin_session(s, track, units)
    move = (B["speed"] > SPEED_THRESH) & B["valid"] & (B["pbin"] >= 0)
    rate, _ = place_fields(B["S"], B["pbin"], move, track)
    bouts = immobility_bouts(B["t"], B["speed"], B["x"], B["y"], B["valid"])
    res = decode_bins(B, rate, track, bouts)
    T = len(B["t"])
    imm = np.zeros(T, bool)
    for a, b in bouts:
        imm[a:b] = True
    valid = imm & (B["pbin"] >= 0) & (res["map"] >= 0)
    dist = np.full(T, np.nan)
    dist[valid] = track.dist[res["map"][valid], B["pbin"][valid]]
    nl = dist > NONLOCAL_CM
    rows = []
    for a, b in bouts:
        v = valid[a:b]
        if v.sum():
            rows.append(dict(n=int(v.sum()), any_nl=bool(nl[a:b][v].any()), pct_nl=100 * nl[a:b][v].mean()))
    runs = runs_of(valid & (res["state"] != 1) & nl)
    m = movement_cv_map(B, track, move, move)
    dm = track.dist[m[move], B["pbin"][move]]
    return dict(bouts=pd.DataFrame(rows), nl_durs=(runs[:, 1] - runs[:, 0]) * BIN_S,
                move_frac_nl=float(np.mean(dm > NONLOCAL_CM)), imm_frac_nl=float(np.mean(nl[valid])))


def decode_check(asset_id: str, start_s: float = 600.0, length_s: float = 600.0) -> dict:
    """Check of the windowed decoding (decode_bins, 1 s of context, uniform start) against one
    continuous decode of a 10-minute stretch of the session, on the immobile bins of the bouts
    that lie 30 s or more inside the stretch: agreement of the decoded bin, of the dynamic and
    of the nonlocal label."""
    s = load_session(asset_id)
    units = np.where([is_mec(l) for l in s["unit_loc"]])[0]
    c_ = fit_clock(s, units)
    s = set_frame_rate(s, c_["rate"], c_["offset"])
    track = Track(estimate_nodes(s["xy_s"]))
    B = bin_session(s, track, units)
    move = (B["speed"] > SPEED_THRESH) & B["valid"] & (B["pbin"] >= 0)
    rate, _ = place_fields(B["S"], B["pbin"], move, track)
    bouts = immobility_bouts(B["t"], B["speed"], B["x"], B["y"], B["valid"])
    a0 = int(start_s / BIN_S)
    b0 = min(len(B["t"]), a0 + int(length_s / BIN_S))
    inner = bouts[(bouts[:, 0] >= a0 + 15000) & (bouts[:, 1] <= b0 - 15000)]
    win = decode_bins(B, rate, track, inner)
    log_rate = np.log(rate * BIN_S).astype(np.float32)
    m, st, _, _ = decode_window(B["S"][a0:b0], log_rate, rate.sum(axis=0), track)
    sel = np.zeros(len(B["t"]), bool)
    for a, b in inner:
        sel[a:b] = True
    sel &= B["pbin"] >= 0
    idx = np.where(sel)[0]
    mw, mc = win["map"][idx], m[idx - a0]
    nlw = track.dist[mw, B["pbin"][idx]] > NONLOCAL_CM
    nlc = track.dist[mc, B["pbin"][idx]] > NONLOCAL_CM
    return dict(bins=len(idx), bouts=len(inner), same_bin=float(np.mean(mw == mc)),
                within_4cm=float(np.mean(track.dist[mw, mc] <= 4)),
                same_state=float(np.mean(win["state"][idx] == st[idx - a0])),
                same_nonlocal=float(np.mean(nlw == nlc)),
                nonlocal_windowed=float(np.mean(nlw)), nonlocal_continuous=float(np.mean(nlc)))


def analyze_session(asset_id: str, subject: str, day: int, k: int, seed_fields: int,
                    seed_recruit: int, seed_shuffle: int = 0, frame_rate=None, full: bool = True,
                    movement_cv: bool = False, n_shuffles: int = 1000, variants: bool = False) -> dict:
    """Everything the claims use from one session's MEC units: immobility bouts, local and
    nonlocal bouts, decoded locations, fields and recruitment.

    With full False (days 11 to 20, used only by the Fig. 2 claims) the removal decode, the
    recruitment shuffles and the extra field seeds are skipped.

    Random draws: session k uses np.random.default_rng([claim seed + offset, k]) for the
    field shuffles (claim fig3b-local-cells-persist) and the recruitment shuffles (claim
    ed4c-recruited-fraction), for each of the five seed offsets; the main results use offset 0.
    """
    s = load_session(asset_id)
    units = np.where([is_mec(l) for l in s["unit_loc"]])[0]
    fit = None
    stated_summary = None
    offset = 0.0
    if frame_rate == "fit":
        fit = fit_clock(s, units)
        # the fitted clock (rate and offset) is used in every session (the spikes are the
        # reference clock); the Fig. 2 quantities are also computed at the stated rate, to show
        # what the choice changes
        if len(units) >= 5:
            stated_summary = fig2_summary(s, units, estimate_nodes(s["xy_s"]))
        frame_rate, offset = fit["rate"], fit["offset"]
    if frame_rate is not None:
        s = set_frame_rate(s, frame_rate, offset)
    out = dict(frame_rate_fit=fit, subject=subject, day=day, n_units=len(s["unit_loc"]), n_mec=len(units),
               n_probes=s["n_probes"], rate=s["rate"], at_stated_rate=stated_summary)
    # behaviour on frames (ed1b, ed1d)
    nodes = estimate_nodes(s["xy_s"])
    track = Track(nodes)
    okf = np.isfinite(s["speed"]) & np.all(np.isfinite(s["xy_s"]), axis=1)
    dpoke = np.min([np.linalg.norm(s["xy_s"] - nodes[k], axis=1) for k in (0, 1, 4, 5)], axis=0)
    out["frac_immobile"] = float(np.mean(s["speed"][okf] < SPEED_THRESH))
    end = okf & (dpoke < AT_REWARD_CM)
    far = okf & (dpoke >= AT_REWARD_CM)
    out["imm_at_end"] = float(np.mean(s["speed"][end] < SPEED_THRESH))
    out["imm_elsewhere"] = float(np.mean(s["speed"][far] < SPEED_THRESH))
    out["nodes"] = nodes
    if len(units) < 5:
        return out
    B = bin_session(s, track, units)
    move = (B["speed"] > SPEED_THRESH) & B["valid"] & (B["pbin"] >= 0)
    rate, _ = place_fields(B["S"], B["pbin"], move, track)
    bouts = immobility_bouts(B["t"], B["speed"], B["x"], B["y"], B["valid"])
    res = decode_bins(B, rate, track, bouts)
    field_sets = []
    for off in (SEED_OFFSETS if full else SEED_OFFSETS[:1]):
        rng = np.random.default_rng([seed_fields + off, k])
        f_, sz_, si_ = find_fields(B["S"], B["pbin"], move, track.ext, rng, n_shuffles)
        field_sets.append(f_)
        if off == 0:
            fields, sizes, si = f_, sz_, si_
    out["has_field"] = np.array([[len(f) > 0 for f in fs] for fs in field_sets])
    out["field_sizes"] = sizes
    out["unit_si"] = si
    out["unit_depth_z"] = s["unit_depth_z"][units]
    out["unit_shank_x"] = s["unit_shank_x"][units]
    seg_bin = track.segment_of_bin()
    anim_seg = segment_of_position(track, np.column_stack([B["x"], B["y"]]))
    T = len(B["t"])
    out["imm_frac_nl"] = None
    imm = np.zeros(T, bool)
    bout_id = np.full(T, -1)
    for i, (a, b) in enumerate(bouts):
        imm[a:b] = True
        bout_id[a:b] = i
    valid = imm & (B["pbin"] >= 0) & (res["map"] >= 0)
    dist = np.full(T, np.nan)
    dist[valid] = track.dist[res["map"][valid], B["pbin"][valid]]
    nonlocal_ = dist > NONLOCAL_CM
    frag = res["state"] == 1
    hb = np.arange(0, 252, 2)
    out["imm_dist_hist"] = np.histogram(dist[valid], hb)[0]
    out["imm_dist_hist_nf"] = np.histogram(dist[valid & ~frag], hb)[0]
    out["chance"] = chance_table(track)
    if movement_cv:
        # movement bins decoded with 5-fold cross-validation (Methods, Decoding)
        mv = np.where(move)[0]
        mres = movement_cv_map(B, track, move, move)
        dm = track.dist[mres[mv], B["pbin"][mv]]
        out["move_dist_hist"] = np.histogram(dm, hb)[0]
        out["move_frac_nl"] = float(np.mean(dm > NONLOCAL_CM))
        out["move_median"] = float(np.median(dm))
    if variants:
        out["variants"] = decoder_variants(B, track, move, bouts, B["valid"] & (B["pbin"] >= 0))
    # head direction of the frame each 2-ms bin falls in (radians in the files; see the
    # notebook); frames without a head direction stay NaN
    fi = np.clip(np.round((B["t"] - s["t"][0]) * s["rate"]).astype(int), 0, len(s["hd"]) - 1)
    hd = s["hd"][fi]
    # per immobility bout (Fig. 2f-i, Fig. 5b,c)
    rows = []
    for i, (a, b) in enumerate(bouts):
        v = valid[a:b]
        if v.sum() == 0:
            continue
        nl = nonlocal_[a:b][v]
        fr_ = frag[a:b][v]
        nf = ~fr_
        segs = anim_seg[a:b][anim_seg[a:b] >= 0]
        rows.append(dict(bout=i, dur=(b - a) * BIN_S, n=v.sum(), any_nl=bool(nl.any()),
                         pct_nl=100 * nl.mean(), frac_frag=fr_.mean(),
                         any_nl_nf=bool((nl & nf).any()),
                         pct_nl_nf=100 * (nl & nf).sum() / max(nf.sum(), 1),
                         n_nf=nf.sum(),
                         seg=int(np.bincount(segs).argmax()) if len(segs) else -1,
                         min_dpoke=float(np.min(np.min([np.hypot(B["x"][a:b] - nodes[k][0], B["y"][a:b] - nodes[k][1]) for k in (0, 1, 4, 5)], axis=0)))))
    out["bouts"] = pd.DataFrame(rows)
    # local / nonlocal bouts: runs of immobile, non-fragmented bins split at 20 cm
    S = B["S"].tocsr()
    act_units = S.shape[1]
    sub = []
    for kind, mask in (("local", valid & ~frag & ~nonlocal_), ("nonlocal", valid & ~frag & nonlocal_)):
        for a, b in runs_of(mask):
            sub.append((kind, a, b))
    rows = []
    for kind, a, b in sub:
        cnt = np.asarray(S[a:b].sum(axis=0)).ravel()
        active = cnt > 0
        n_act = active.sum()
        dur = (b - a) * BIN_S
        dec = res["map"][a:b]
        anim = B["pbin"][a:b]
        decsegs = np.bincount(seg_bin[dec], minlength=5) / len(dec)
        an_set = set(np.unique(anim))
        de_set = set(np.unique(dec))
        loc_cells = np.array([len(an_set.intersection(f)) > 0 for f in fields])
        dec_cells = np.array([len(de_set.intersection(f)) > 0 for f in fields])
        both = loc_cells & dec_cells
        sp = cnt.sum()
        hseg = hd[a:b]
        hok = np.isfinite(hseg)
        vec = track.xy[dec] - np.column_stack([B["x"][a:b], B["y"][a:b]])
        # ahead: decoded at the animal's bin, or in the half-plane the head points to
        # (assumption standing in for the code's non-negative ahead-behind distance); bins
        # without a head direction are left out
        ahead = ((dec == anim) | (np.cos(np.arctan2(vec[:, 1], vec[:, 0]) - hseg) >= 0))[hok]
        r = dict(kind=kind, a=a, b=b, dur=dur, bout=bout_id[a], hpd=float(np.mean(res["hpd"][a:b])),
                 n_act=n_act, pct_active=100 * n_act / act_units,
                 fr=sp / max(n_act, 1) / dur if n_act else 0.0,
                 si=float(np.nansum(cnt[active] * si[active]) / max(np.sum(cnt[active][np.isfinite(si[active])]), 1)) if n_act else np.nan,
                 loc_act=100 * (active & loc_cells).sum() / n_act if n_act else np.nan,
                 loc_sp=100 * cnt[loc_cells].sum() / sp if sp else np.nan,
                 dec_act=100 * (active & dec_cells).sum() / n_act if n_act else np.nan,
                 dec_sp=100 * cnt[dec_cells].sum() / sp if sp else np.nan,
                 both_act=100 * (active & both).sum() / n_act if n_act else np.nan,
                 both_sp=100 * cnt[both].sum() / sp if sp else np.nan,
                 maxdist=float(np.nanmax(dist[a:b])),
                 # the code's HD_var, np.var of head direction (sequences.py); circular variance
                 # as a variant
                 hd_var=float(np.var(hseg[hok])) if hok.any() else np.nan,
                 hd_cvar=float(1 - np.abs(np.mean(np.exp(1j * hseg[hok])))) if hok.any() else np.nan,
                 frac_ahead=100 * float(np.mean(ahead)) if hok.any() else np.nan,
                 # the code's Spatial_coverage_percent: distinct decoded bins over track bins
                 cov=len(np.unique(dec)) / track.n,
                 seg=int(np.bincount(np.maximum(anim_seg[a:b], 0)).argmax()),
                 min_dpoke=float(np.min(np.min([np.hypot(B["x"][a:b] - nodes[k][0], B["y"][a:b] - nodes[k][1]) for k in (0, 1, 4, 5)], axis=0))))
        for k in range(5):
            r[f"dec_seg{k}"] = 100 * decsegs[k]
        rows.append(r)
    nl = pd.DataFrame(rows)
    out["sub"] = nl
    # fig3b/c proportions under the five field seeds
    if len(sub):
        A = sparse.lil_matrix((len(sub), track.n), dtype=bool)
        D = sparse.lil_matrix((len(sub), track.n), dtype=bool)
        C = sparse.lil_matrix((len(sub), act_units))
        for i, (kind, a, b) in enumerate(sub):
            pb_ = np.unique(B["pbin"][a:b]); A[i, pb_[pb_ >= 0]] = True
            D[i, np.unique(res["map"][a:b])] = True
            C[i] = np.asarray(S[a:b].sum(axis=0)).ravel()
        A, D, C = A.tocsr().astype(float), D.tocsr().astype(float), C.toarray()
        act = C > 0
        nact = np.maximum(act.sum(1), 1)
        nsp = np.maximum(C.sum(1), 1)
        variants = []
        for fs in field_sets:
            F = np.zeros((act_units, track.n))
            for u, f in enumerate(fs):
                F[u, f] = 1
            L = (A @ F.T) > 0
            Dd = (D @ F.T) > 0
            variants.append(pd.DataFrame(dict(
                kind=nl.kind.values,
                loc_act=100 * (act & L).sum(1) / nact, loc_sp=100 * (C * L).sum(1) / nsp,
                dec_act=100 * (act & Dd).sum(1) / nact, dec_sp=100 * (C * Dd).sum(1) / nsp,
                both_act=100 * (act & L & Dd).sum(1) / nact, both_sp=100 * (C * (L & Dd)).sum(1) / nsp)))
        out["sub_seed_variants"] = variants
    # recruitment (ed4c): mean rate over nonlocal bouts against 1,000 time-bin permutations
    nlb = nl[nl.kind == "nonlocal"]
    if full and len(nlb):
        idx = np.concatenate([np.arange(a, b) for a, b in zip(nlb.a, nlb.b)])
        w = np.concatenate([np.full(b - a, 1.0 / ((b - a) * BIN_S) / len(nlb)) for a, b in zip(nlb.a, nlb.b)])
        real = np.asarray(S[idx].multiply(w[:, None]).sum(axis=0)).ravel()
        rec = []
        for off in SEED_OFFSETS:
            rng = np.random.default_rng([seed_recruit + off, k])
            null = np.empty((n_shuffles, act_units))
            for i in range(n_shuffles):
                j = rng.integers(0, T, size=len(idx))  # with replacement (assumption, for speed)
                null[i] = np.asarray(S[j].multiply(w[:, None]).sum(axis=0)).ravel()
            rec.append(real > np.percentile(null, 95, axis=0))
        out["recruited"] = rec[0]
        out["recruited_seeds"] = np.array(rec)
    # removal (Fig. 3d,e): zero spikes of decoded-position cells in each nonlocal bout, decode again
    if full and len(nlb):
        R = np.zeros((len(nlb), act_units), bool)
        row_bout = np.full(T, -1)
        for k, (_, r) in enumerate(nlb.iterrows()):
            dec = set(np.unique(res["map"][r.a:r.b]))
            R[k] = [len(dec.intersection(f)) > 0 for f in fields]
            row_bout[r.a:r.b] = k
        C = S.tocoo()
        rb = row_bout[C.row]
        drop = np.zeros(len(C.data), bool)
        m = rb >= 0
        drop[m] = R[rb[m], C.col[m]]
        S2 = sparse.coo_matrix((C.data[~drop], (C.row[~drop], C.col[~drop])), shape=S.shape)
        B2 = dict(B)
        B2["S"] = S2.tocsr()
        res2 = decode_bins(B2, rate, track, bouts)
        dist2 = np.full(T, np.nan)
        v2 = valid & (res2["map"] >= 0)
        dist2[v2] = track.dist[res2["map"][v2], B["pbin"][v2]]
        nl2 = dist2 > NONLOCAL_CM
        fr2 = res2["state"] == 1
        rr = []
        for i, (a, b) in enumerate(bouts):
            v = v2[a:b]
            if v.sum() == 0:
                continue
            rr.append(dict(bout=i, n=v.sum(), any_nl=bool(nl2[a:b][v].any()), pct_nl=100 * nl2[a:b][v].mean(),
                           any_nl_nf=bool((nl2[a:b] & ~fr2[a:b])[v].any()),
                           pct_nl_nf=100 * (nl2[a:b] & ~fr2[a:b])[v].sum() / max((~fr2[a:b])[v].sum(), 1)))
        out["bouts_removed"] = pd.DataFrame(rr)
    # decoder trained on temporally shuffled spikes (claim shuffle-model-controls; code,
    # "classifier trained on shuffled spikes"): the 2-ms bins permuted in time, one permutation
    # for all cells, then applied to the real spikes of the real nonlocal bouts
    if full and len(nlb):
        rng = np.random.default_rng([seed_shuffle, k])
        perm = rng.permutation(T)
        rate_sh, _ = place_fields(S[perm], B["pbin"], move, track)
        res_sh = decode_bins(B, rate_sh, track, bouts)
        rows = []
        for _, r in nlb.iterrows():
            dec = res_sh["map"][r.a:r.b]
            dec = dec[dec >= 0]
            rows.append(np.bincount(seg_bin[dec], minlength=5) / max(len(dec), 1) * 100)
        out["shuffled_model_shares"] = pd.DataFrame(rows, columns=[f"dec_seg{i}" for i in range(5)])
    out["imm_frac_nl"] = float(np.mean(nonlocal_[valid]))
    out["imm_frac_nl_nf"] = float(np.mean(nonlocal_[valid & ~frag]))
    out["imm_bins"] = int(valid.sum())
    out["frag_bins"] = int((valid & frag).sum())
    return out


def behaviour_session(asset_id: str) -> dict:
    """Immobility from the position alone, at the stated frame rate (ed1b, ed1d)."""
    s = load_session(asset_id, with_spikes=False)
    nodes = estimate_nodes(s["xy_s"])
    okf = np.isfinite(s["speed"]) & np.all(np.isfinite(s["xy_s"]), axis=1)
    dk = np.array([np.linalg.norm(s["xy_s"] - nodes[k], axis=1) for k in (0, 1, 4, 5)])
    dpoke = np.min(dk, axis=0)
    imm = s["speed"] < SPEED_THRESH
    # the pokes visited in order (a visit is a run of frames within 10 cm of a poke), to tell
    # the sample side from the choice side without trial data: the sample arm is set by the doors
    # and switches every ten trials (Results, Recording from MEC and CA1), so on the sample side
    # a visit goes to the same poke as the previous visit on that side about 90% of the time; on
    # the choice side it does so only as often as the mouse's choices repeat
    near = np.full(len(dpoke), -1)
    for i, k in enumerate((0, 1, 4, 5)):
        near[okf & (dk[i] < AT_REWARD_CM)] = k
    seq = near[near >= 0]
    visits = seq[np.r_[True, seq[1:] != seq[:-1]]] if len(seq) else seq
    stay = {}
    for side, pk in (("low_x", (0, 1)), ("high_x", (4, 5))):
        v = visits[np.isin(visits, pk)]
        stay[side] = float(np.mean(v[1:] == v[:-1])) if len(v) > 1 else np.nan
    return dict(rate=s["rate"], frac_immobile=float(np.mean(imm[okf])),
                first_poke_low_x=bool(visits[0] in (0, 1)) if len(visits) else None,
                n_visits=len(visits), stay_low_x=stay["low_x"], stay_high_x=stay["high_x"],
                imm_at_end=float(np.mean(imm[okf & (dpoke < AT_REWARD_CM)])),
                imm_elsewhere=float(np.mean(imm[okf & (dpoke >= AT_REWARD_CM)])),
                frac_time_at_end=float(np.mean(dpoke[okf] < AT_REWARD_CM)), nodes=nodes,
                n_frames=len(s["xy"]), frac_missing=float(np.mean(~okf)))


def _run_one(args):
    import os
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    try:
        return analyze_session(**args)
    except Exception as e:  # recorded and reported in the notebook, never dropped silently
        return dict(subject=args["subject"], day=args["day"], error=repr(e))


def run_sessions(jobs: list, workers: int = 3) -> list:
    """Run analyze_session over sessions in `workers` processes."""
    import multiprocessing as mp
    with mp.get_context("spawn").Pool(workers) as pool:
        return pool.map(_run_one, jobs, chunksize=1)


def chance_table(track: Track) -> np.ndarray:
    """Chance of each decoded segment (columns) for a mouse in each segment (rows), as in
    Methods, Statistics: over every position in the animal's segment, the share of the track
    beyond 20 cm that each segment takes, averaged over the positions; computed on this
    session's track."""
    seg = track.segment_of_bin()
    tab = np.zeros((5, 5))
    for a in range(5):
        rows = []
        for i in np.where(seg == a)[0]:
            far = track.dist[i] > NONLOCAL_CM
            rows.append([np.sum(far & (seg == k)) / max(far.sum(), 1) for k in range(5)])
        tab[a] = np.mean(rows, axis=0)
    return tab


# ----------------------------------------------------------------------------- statistics

def paired_test(a, b):
    """The paper's two-condition rule (code, plot.py): two-sided paired t-test over mice, or
    Wilcoxon signed-rank when n >= 8 and either condition fails D'Agostino-Pearson at 0.05.
    Pairs with a missing value are dropped. Returns (test, statistic, p, n, mean difference)."""
    from scipy import stats
    a, b = np.asarray(a, float), np.asarray(b, float)
    m = np.isfinite(a) & np.isfinite(b)
    a, b = a[m], b[m]
    n = len(a)
    if n < 3:
        return ("none", np.nan, np.nan, n, np.nan)
    if n >= 8 and (stats.normaltest(a).pvalue < 0.05 or stats.normaltest(b).pvalue < 0.05):
        r = stats.wilcoxon(a, b)
        return ("Wilcoxon", float(r.statistic), float(r.pvalue), n, float(np.mean(a - b)))
    r = stats.ttest_rel(a, b)
    return ("paired t", float(r.statistic), float(r.pvalue), n, float(np.mean(a - b)))


def rm_test(wide: pd.DataFrame):
    """The paper's rule for several conditions (code, plot.py): one-way repeated measures
    ANOVA, or Friedman when n >= 8 and a condition fails normality. Rows are mice, columns
    conditions; mice with a missing condition are dropped."""
    from scipy import stats
    import pingouin as pg
    w = wide.dropna()
    n = len(w)
    if n < 3:
        return ("none", np.nan, np.nan, n)
    nonnormal = n >= 8 and any(stats.normaltest(w[c]).pvalue < 0.05 for c in w.columns)
    if nonnormal:
        r = stats.friedmanchisquare(*[w[c] for c in w.columns])
        return ("Friedman", float(r.statistic), float(r.pvalue), n)
    long = w.reset_index().melt(id_vars=w.index.name or "index", var_name="cond", value_name="y")
    r = pg.rm_anova(data=long, dv="y", within="cond", subject=w.index.name or "index")
    return ("rm ANOVA", float(r["F"].iloc[0]), float(r["p_unc"].iloc[0] if "p_unc" in r else r["p-unc"].iloc[0]), n)


# ----------------------------------------------------------------------------- matching

def match_durations(df: pd.DataFrame, ref: str, other: str, by=("subject",)) -> pd.DataFrame:
    """For each `ref` bout, the `other` bout of the same mouse nearest in duration, with
    replacement (code, Figures_published_edition.ipynb, cells "match durations": per animal,
    the argmin of the absolute duration difference). Returns the `ref` bouts and their
    matches."""
    out = []
    for _, g in df.groupby(list(by)):
        r_, o_ = g[g.kind == ref], g[g.kind == other]
        if len(r_) == 0 or len(o_) == 0:
            continue
        order = np.argsort(o_.dur.values, kind="stable")
        od = o_.dur.values[order]
        rd = r_.dur.values
        j = np.clip(np.searchsorted(od, rd), 1, max(len(od) - 1, 1)) if len(od) > 1 else np.zeros(len(rd), int)
        if len(od) > 1:
            j = np.where(np.abs(od[j - 1] - rd) <= np.abs(od[j] - rd), j - 1, j)
        out.append(r_)
        out.append(o_.iloc[order[j]])
    return pd.concat(out)


def match_exact(df: pd.DataFrame, ref: str, other: str) -> pd.DataFrame:
    """Variant with equal durations: per session and duration in 2-ms bins, the first k bouts
    of each kind in time order, k the smaller of the two counts (no random draw)."""
    d = df.assign(nb=np.round(df.dur / BIN_S).astype(int))
    out = []
    for _, g in d.groupby(["subject", "day", "nb"]):
        r_, o_ = g[g.kind == ref].sort_values("a"), g[g.kind == other].sort_values("a")
        k = min(len(r_), len(o_))
        if k:
            out.append(r_.iloc[:k])
            out.append(o_.iloc[:k])
    return pd.concat(out).drop(columns="nb")
