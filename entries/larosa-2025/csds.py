"""Loading and measures for ZENODO:14647059 (Larosa et al. 2025).

The record holds three zips (control, resilient, susceptible). Each recording is a pair of MATLAB
files, init_<mouse>_<session>_data.mat (tracking table `coordinates`, CNMF-E output `neuron`, frame
clock `timestamp`) and init_<mouse>_<session>_seg.mat (channels, frame counts, SIT session limits).

Where parameters come from. "Header A" to "Header F" are the shared-method paragraphs at the top of
claims/larosa-2025.yaml, which cite the paper's Methods and its code
(github.com/tpwonglab/social-ensemble-analysis, commit f428913: binning.m, ensemble.m, csi.m and the
live script ensemble_activity_firingrate_seg40_CSDS.mlx, "the mlx").
"""
import io
import itertools
import os
import struct
import time
import zipfile
import zlib

import fsspec
import openpyxl
import matio
import numpy as np
import pandas as pd
import requests
import scipy.io
import scipy.sparse as sp
from scipy import stats

RECORD = "14647059"
URL = "https://zenodo.org/api/records/" + RECORD + "/files/{}.zip/content"
MD5 = {"control": "147cffdbf4980e33bb487cf10bac7702",
       "susceptible": "e8e3c66c466fd95a5595f6f13bd78eb2",
       "resilient": "f79c939e8d8cf6246240e5e1c97e27a4"}
GROUPS = {"control": "con", "resilient": "res", "susceptible": "sus"}
G = ["con", "res", "sus"]
DEF = ["Def2", "Def5", "Def8"]
FS = 5.0          # Hz, Methods "In Vivo Calcium Imaging"
BIN_MS = 200.0    # binning.m: 6 frames of 1/30 s
PRE, POST = 25, 15  # frames around an event, ensemble.m (header D)


# ------------------------------------------------------------------ reading
def _retry(f, n=6):
    for k in range(n):
        try:
            return f()
        except Exception:
            if k == n - 1:
                raise
            time.sleep(5 * (k + 1))


def list_files():
    """Every member of the three zips, from their central directories."""
    rows = []
    for g in GROUPS:
        def read():
            with fsspec.open(URL.format(g), block_size=2**20).open() as f:
                return zipfile.ZipFile(f).infolist()
        for i in _retry(read):
            if i.is_dir():
                continue
            _, mouse, rest = i.filename.split("/")[1].split("_", 2)
            session, kind = rest.rsplit("_", 1)
            rows.append(dict(group=GROUPS[g], zip=g, mouse=mouse, session=session.replace("_", ""),
                             kind=kind.split(".")[0], name=i.filename, offset=i.header_offset,
                             csize=i.compress_size, size=i.file_size, crc=i.CRC))
    return pd.DataFrame(rows)


def read_member(row):
    """One zip member read into memory with a single range request; its CRC-32 is checked."""
    def get():
        r = requests.get(URL.format(row["zip"]), timeout=900, headers={
            "Range": f"bytes={row['offset']}-{row['offset'] + 30 + 600 + row['csize']}"})
        r.raise_for_status()
        b = r.content
        nl, el = struct.unpack("<HH", b[26:30])
        a = 30 + nl + el
        d = zlib.decompressobj(-15).decompress(b[a:a + row["csize"]])
        if zlib.crc32(d) != row["crc"]:
            raise IOError("CRC mismatch " + row["name"])
        return d
    return _retry(get)


def _tables(b):
    """MATLAB `table` objects are opaque to scipy; matio decodes them. It wants a path, so the bytes
    are given as an in-memory file (memfd), not written to disk."""
    fd = os.memfd_create("m")
    try:
        with os.fdopen(os.dup(fd), "wb") as f:
            f.write(b)
        return matio.load_from_mat(f"/proc/self/fd/{fd}", variable_names=["coordinates", "timestamp"])
    finally:
        os.close(fd)


def findpeaks(x):
    """Indices of the local maxima of a vector, as MATLAB's findpeaks with no options: strict maxima,
    a flat top counted once at its first sample, end points never."""
    keep = np.r_[True, np.diff(x) != 0]
    i = np.flatnonzero(keep)
    v = x[i]
    p = np.flatnonzero((v[1:-1] > v[:-2]) & (v[1:-1] > v[2:])) + 1
    return i[p]


def _angle(nx, ny, hx, hy, tx, ty):
    """Angle at the head between nose and target, degrees, NaN when head and nose coincide."""
    ux, uy, vx, vy = nx - hx, ny - hy, tx - hx, ty - hy
    with np.errstate(invalid="ignore", divide="ignore"):
        c = (ux * vx + uy * vy) / (np.hypot(ux, uy) * np.hypot(vx, vy))
        return np.degrees(np.arccos(np.clip(c, -1, 1)))


def read_seg(files, mouse, session):
    """The small _seg file of a recording: channels, frame counts and SIT session limits."""
    q = files[(files.mouse == mouse) & (files.session == session) & (files.kind == "seg")].iloc[0]
    m = scipy.io.loadmat(io.BytesIO(read_member(q)), squeeze_me=True)
    return {k: v for k, v in m.items() if not k.startswith("__")}


def read_tables(files, mouse, session):
    """The raw `coordinates` and `timestamp` tables of a recording."""
    q = files[(files.mouse == mouse) & (files.session == session) & (files.kind == "data")].iloc[0]
    t = _tables(read_member(q))
    return t["coordinates"], t["timestamp"]


def process(data_bytes, seg_bytes, keep_footprints=True):
    """One recording at 5 Hz, following binning.m (header A, B). Returns a dict of small arrays."""
    seg = {k: v for k, v in scipy.io.loadmat(io.BytesIO(seg_bytes), squeeze_me=True).items()
           if not k.startswith("__")}
    tab = _tables(data_bytes)
    co, ts = tab["coordinates"], tab["timestamp"]
    neu = scipy.io.loadmat(io.BytesIO(data_bytes), squeeze_me=True, struct_as_record=False,
                           variable_names=["neuron"])["neuron"]
    S = sp.csr_matrix(neu.S)
    n = int(seg["seg"])
    edges_n = int(float(seg["CaImgRawtime"]) / BIN_MS) + 1
    clock = lambda ch: ts.sysClock.values[ts.camNum.values == ch].astype(float)
    def binned(t):
        b = np.floor(t / BIN_MS).astype(int)
        b[t == edges_n * BIN_MS] = edges_n - 1     # discretize closes the last bin
        return b
    ca = clock(int(seg["CaImgChannel"]))
    ca3 = ca[::3]
    bca = binned(ca3)
    nf = min(len(bca), S.shape[1])
    ok = bca[:nf] < edges_n
    B = sp.csr_matrix((np.ones(ok.sum()), (np.flatnonzero(ok), bca[:nf][ok])), shape=(nf, edges_n))
    NeuS = np.asarray((S[:n, :nf] @ B).todense())
    NeuS = NeuS[:, bca[0]:min(bca[nf - 1], edges_n - 1) + 1]
    be = clock(int(seg["BehavChannel"]))
    m = min(len(be), len(co))
    bb = binned(be[:m])
    good = bb < edges_n
    cnt = np.bincount(bb[good], minlength=edges_n)
    lo, hi = bb[int(seg["BehavStartFN"]) - 1], bb[min(int(seg["BehavEndFN"]), m) - 1]
    hi = min(hi, edges_n - 1)
    empty = int((cnt[lo:hi + 1] == 0).sum())
    def pos(c):
        s = np.bincount(bb[good], weights=co[c].values[:m][good].astype(float), minlength=edges_n)
        with np.errstate(invalid="ignore", divide="ignore"):
            v = np.where(cnt > 0, s / cnt, np.nan)[lo:hi + 1]
        # accumarray (binning.m) leaves 0 in a bin without a frame, a jump to the image corner and back.
        # Such bins are interpolated here; step_code below keeps the code's version.
        k = np.arange(len(v)); g = np.isfinite(v)
        return np.interp(k, k[g], v[g])
    def pos0(c):
        s = np.bincount(bb[good], weights=co[c].values[:m][good].astype(float), minlength=edges_n)
        return (s / np.maximum(cnt, 1))[lo:hi + 1]
    P = {k: pos(c) for k, c in dict(hx="xn", hy="yn", nx="xh", ny="yh", bx="xb", by="yb").items()}
    social = "xn2" in co.columns
    if social:
        P.update({k: pos(c) for k, c in dict(hx2="xn2", hy2="yn2", nx2="xh2", ny2="yh2").items()})
    raw_len = (len(P["hx"]), NeuS.shape[1])
    L = min(raw_len)
    P = {k: v[:L] for k, v in P.items()}
    NeuP = np.zeros((n, L), bool)
    for i in range(n):
        p = findpeaks(NeuS[i])
        NeuP[i, p[p < L]] = True
    if social:
        tx, ty = P["hx2"], P["hy2"]
    else:
        tx, ty = float(co.xbox.mean()), float(co.ybox.mean())
    r = dict(P, NeuP=NeuP, n=n, frames=L, raw_len=raw_len, empty_bins=empty,
             n_cnmfe=S.shape[0], cnmfe_frames=S.shape[1], coord_rows=len(co), behav_clock=len(be),
             ca_clock=len(ca), dur_s=float(seg["CaImgRawtime"]) / 1000,
             behav_dur_s=float(seg["BehavRawtime"]) / 1000, columns=list(co.columns),
             xprob=float((co.xProb < 0.9).mean()) if "xProb" in co else np.nan,
             clock_back=int((np.diff(be) < 0).sum() + (np.diff(ca) < 0).sum()),
             nan_rows=int(co[["xn", "yn", "xh", "yh"]].isna().any(axis=1).sum()),
             seg={k: v for k, v in seg.items()}, target=(None if social else (tx, ty)))
    r["dist"] = np.hypot(P["hx"] - tx, P["hy"] - ty)
    r["angle"] = _angle(P["nx"], P["ny"], P["hx"], P["hy"], tx, ty)
    # binning.m: Compass is +h when nose, head, (head x, nose y + head y) run clockwise, else -h, with
    # h the angle between the head-to-nose vector and the image's +y axis
    ux, uy = P["nx"] - P["hx"], P["ny"] - P["hy"]
    r["compass"] = np.degrees(np.arctan2(ux, uy))
    st = np.r_[0, np.hypot(np.diff(P["hx"]), np.diff(P["hy"]))]
    r["step"], r["speed"] = st, st * FS
    r["hx_code"], r["hy_code"] = pos0("xn")[:L], pos0("yn")[:L]
    r["step_code"] = np.r_[0, np.hypot(np.diff(r["hx_code"]), np.diff(r["hy_code"]))]
    if keep_footprints:
        A = sp.csc_matrix(neu.A).astype(np.float32)
        A.data[A.data < 0] = 0
        r["A"] = A
    return r


def load_one(rows):
    """rows: dict with 'data' and 'seg' file rows. Download and reduce one recording."""
    return process(read_member(rows["data"]), read_member(rows["seg"]))


def _job(rows):
    try:
        return load_one(rows)
    except Exception as e:
        raise RuntimeError(rows["data"]["name"] + ": " + repr(e))


def load_all(files, workers=8, each=None):
    """Every distinct recording, reduced: {(group, mouse, session): dict}. SI1 and SI2 are byte for
    byte the same file, so each SIT is read once, under the session name SIT."""
    from concurrent.futures import ProcessPoolExecutor, as_completed
    jobs = {}
    for (g, m, s), q in files.groupby(["group", "mouse", "session"]):
        if s == "SI2":
            continue
        jobs[(g, m, "SIT" if s == "SI1" else s)] = {k: q[q.kind == k].iloc[0].to_dict() for k in ["data", "seg"]}
    out = {}
    order = sorted(jobs, key=lambda k: -jobs[k]["data"]["csize"])
    with ProcessPoolExecutor(workers) as ex:
        fut = {ex.submit(_job, jobs[k]): k for k in order}
        for f in as_completed(fut):
            out[fut[f]] = f.result()
            if each:
                each(fut[f], out[fut[f]])
    return {k: out[k] for k in sorted(out)}


# ------------------------------------------------------------------ bouts, ensembles, CSI
def bouts(mask, minlen=5):
    """Interaction frames and events (header C, ensemble.m): the first 25 and last 16 frames are
    cleared, and an event is the fifth frame of a run. Returns B (all interaction frames left), the
    events, and Bb (only the frames of runs of at least 5 frames)."""
    b = np.array(mask, bool)
    b[:25] = False
    b[-16:] = False
    d = np.diff(np.r_[0, b.astype(int), 0])
    on, off = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
    keep = off - on >= minlen
    bb = np.zeros(len(b), bool)
    for a, z in zip(on[keep], off[keep]):
        bb[a:z] = True
    return b, on[keep] + minlen - 1, bb


def close_mask(r):
    return (r["dist"] < 10) & (r["angle"] < 50)       # D10 and A50


def far_mask(r):
    return (r["dist"] > 25) & (r["angle"] < 50)       # binning.m Behav_A50_Dfar


def windows(ev):
    return ev[:, None] + np.arange(-PRE, POST + 1)[None, :]


def ensemble(NeuP, ev, frac=0.4, strict=False):
    """Neurons active (one inferred spike or more, 25 frames before to 15 after) in at least `frac` of
    the events (Methods); strict=True is ensemble.m's rule, count > fix(frac x events)."""
    if len(ev) == 0:
        return np.zeros(0, int)
    act = NeuP[:, windows(ev)].any(axis=2).sum(1)
    if strict:
        return np.flatnonzero(act > int(frac * len(ev) + 1e-9))
    return np.flatnonzero(act >= frac * len(ev) - 1e-9)


def cosine(c, b):
    c, b = np.asarray(c, float), np.asarray(b, float)
    d = np.linalg.norm(c) * np.linalg.norm(b)
    return float(c @ b / d) if d > 0 else np.nan


def event_rate(NeuP, ens, ev):
    """Inferred spikes per second and neuron around the events: sum over the 41 frames / 8 s (mlx)."""
    if len(ev) == 0 or len(ens) == 0:
        return np.nan
    return float(NeuP[ens][:, windows(ev)].sum(2).mean() / 8)


def shuffle_csi(c, v, rng, runs=10000):
    """CSI of c with v cut into 8 consecutive pieces and rebuilt in `runs` distinct random orders
    (ensemble.m). c.v is summed piece by piece for every offset at which a piece can land."""
    c, v = np.asarray(c, float), np.asarray(v, float)
    n = len(v); q = n // 8
    cut = [k * q for k in range(8)] + [n]
    perms = PERMS[rng.permutation(len(PERMS))[:runs]]
    lens = np.diff(cut)
    pieces = [v[cut[k]:cut[k + 1]] for k in range(8)]
    # a piece starts at slot*q, or slot*q + (longer last piece - q) when the last piece came before it
    extra = lens[7] - q
    dot = np.zeros((8, 8, 2))
    for k in range(8):
        for s in range(8):
            for e in range(2):
                a = s * q + e * extra
                if a + lens[k] <= n:
                    dot[k, s, e] = c[a:a + lens[k]] @ pieces[k]
    poslast = np.argmax(perms == 7, axis=1)
    slots = np.arange(8)[None, :]
    after = (slots > poslast[:, None]).astype(int)
    tot = dot[perms, slots, after].sum(1)
    return tot / (np.linalg.norm(c) * np.linalg.norm(v))


PERMS = np.array(list(itertools.permutations(range(8))), dtype=np.int8)


# ------------------------------------------------------------------ spatial information
def _binpicker(x, nbins):
    """Bin edges of MATLAB's discretize(x, nbins), used only for the code variant."""
    lo, hi = x.min(), x.max()
    raw = (hi - lo) / nbins
    p = 10.0 ** np.floor(np.log10(raw))
    w = p * np.floor(raw / p)
    left = min(w * np.floor(lo / w), lo)
    ll, ul = (hi - left) / nbins, (hi - left) / (nbins - 1)
    p10 = 10.0 ** np.floor(np.log10(ul - ll))
    w = p10 * np.ceil(ll / p10)
    return np.r_[left + w * np.arange(nbins), max(left + nbins * w, hi)]


def spatial_info(r, frames=None, code=False, NeuP=None, min_speed=5.0, overall=False):
    """Spatial information per neuron, bits/s (Methods; header, claim fig4c): sum p lambda_x
    log2(lambda_x / lambda) over 2 x 2 cm bins, moving frames only. code=True repeats csi.m, whose
    occupancy is divided by all frames and whose per-bin spikes are taken at misplaced frames. There a
    neuron without a spike in the moving frames (lambda 0) gets an infinite value when the misplaced
    frames hold one; it is NaN here, as the mean takes finite values only (criterion of fig4c), and
    bins without a video frame are at position 0, 0. overall=True takes lambda over all frames of the
    recording, another reading of the Methods' "overall mean firing rate"."""
    P = r["NeuP"] if NeuP is None else NeuP
    x, y = (r["hx_code"], r["hy_code"]) if code else (r["hx"], r["hy"])
    mv = (r["step_code"] * FS if code else r["speed"]) >= min_speed
    if frames is not None:
        mv = mv & frames
    f = np.flatnonzero(mv)
    if len(f) == 0:
        return np.full(len(P), np.nan)
    x0, x1, y0, y1 = np.fix(x.min()), np.ceil(x.max()), np.fix(y.min()), np.ceil(y.max())
    nx, ny = int(np.ceil((x1 - x0) / 2)), int(np.ceil((y1 - y0) / 2))
    if code:
        ix = np.clip(np.searchsorted(_binpicker(x, nx), x, "right") - 1, 0, nx - 1)
        iy = np.clip(np.searchsorted(_binpicker(y, ny), y, "right") - 1, 0, ny - 1)
    else:
        ix = np.clip(np.floor((x - x0) / 2).astype(int), 0, nx - 1)
        iy = np.clip(np.floor((y - y0) / 2).astype(int), 0, ny - 1)
    b = (ix * ny + iy)[f]
    occ = np.bincount(b, minlength=nx * ny).astype(float)
    M = sp.csr_matrix((np.ones(len(f)), (np.arange(len(f)), b)), shape=(len(f), nx * ny))
    src = np.arange(len(f)) if code else f
    cnt = np.asarray(P[:, src].astype(float) @ M)
    u = occ > 0
    lam = (P if overall else P[:, f]).mean(1) * FS
    lx = cnt[:, u] / occ[u] * FS
    p = occ[u] / (len(x) if code else len(f))
    with np.errstate(divide="ignore", invalid="ignore"):
        t = p * lx * np.log2(lx / lam[:, None])
    out = np.nansum(np.where(np.isfinite(t), t, 0), axis=1)
    if code:
        out[np.isinf(t).any(1)] = np.nan
    else:
        out[P[:, f].sum(1) == 0] = np.nan
    return out


# ------------------------------------------------------------------ the SIT
def sit_limits(r):
    """0-based half-open frame ranges of the two SIT sessions, and the end of the full second one. The
    _seg file gives startS1, endS1, startS2, endS2 (in 5 Hz frames) and endS2new, which the mlx puts in
    place of endS2 for the behavior."""
    g = r["seg"]
    return (g["startS1"] - 1, g["endS1"]), (g["startS2"] - 1, min(g.get("endS2new", g["endS2"]), r["frames"])), g["endS2"]


def in_range(n, a, b):
    k = np.zeros(n, bool)
    k[a:b] = True
    return k


def sit_mask(r, session, trim=False, cap=None):
    """Interaction frames toward the enclosure in one SIT session, the other session's frames set to
    zero (header D). In ensemble.m the second session runs to the end of the recording; trim=True stops
    it at endS2new, cap (frames) keeps only the first part of the session."""
    s1, s2, _ = sit_limits(r)
    a, b = s1 if session == "SIT1" else s2
    if session == "SIT1":
        a, b = 0, s2[0]
    elif not trim:
        b = r["frames"]
    if cap:
        a = (s1 if session == "SIT1" else s2)[0]
        b = min(a + cap, (s1 if session == "SIT1" else s2)[1])
    return close_mask(r) & in_range(r["frames"], a, b)


FIELD = 44.0          # cm, side of the open field (Methods, Chronic Social Defeat Stress)
CORNER = 9.4          # cm, side of the corner zones, measured on the drawing of Figure S1A (60 of 282 px)


def zones(r, shape="text"):
    """Interaction and corner zones of the SIT from the head position. The enclosure is 10 x 5 cm at the
    middle of one wall; the zone is 10 cm around it (Methods). shape: "text" a rectangle grown by 10 cm,
    "round" within 10 cm of the enclosure's edge, "drawn" the rectangle of Figure S1A (7.5 cm to the
    sides, 6.7 cm in front). The field is placed at the middle of the range of the nose (the 0.1 and
    99.9 percentiles), as the files do not give its walls."""
    x0, x1 = np.percentile(r["nx"], [.1, 99.9])
    y0, y1 = np.percentile(r["ny"], [.1, 99.9])
    h = FIELD / 2
    le, ri, lo, hi = (x0 + x1) / 2 - h, (x0 + x1) / 2 + h, (y0 + y1) / 2 - h, (y0 + y1) / 2 + h
    bx, by = r["target"]
    wall = min((bx - le, "x-"), (ri - bx, "x+"), (by - lo, "y-"), (hi - by, "y+"))[1]
    hx, hy = r["hx"], r["hy"]
    u, v = (np.abs(hx - bx), np.abs(hy - by)) if wall[0] == "y" else (np.abs(hy - by), np.abs(hx - bx))
    if shape == "text":
        z = (u <= 15) & (v <= 12.5)
    elif shape == "drawn":
        z = (u <= 12.5) & (v <= 9.2)
    else:
        z = np.hypot(np.maximum(u - 5, 0), np.maximum(v - 2.5, 0)) <= 10
    far = {"y+": hy < lo + CORNER, "y-": hy > hi - CORNER, "x-": hx > ri - CORNER, "x+": hx < le + CORNER}[wall]
    side = (hx < le + CORNER) | (hx > ri - CORNER) if wall[0] == "y" else (hy < lo + CORNER) | (hy > hi - CORNER)
    return z, far & side, wall


# ------------------------------------------------------------------ approach and escape
def own_change(r, a, b, who, path=False):
    """How much one animal's own movement from frame a to b brings the two heads together (cm). Along
    the line between the heads at frame a, or with path=True summed frame by frame."""
    x, y, tx, ty = (r[k] for k in (("hx", "hy", "hx2", "hy2") if who == "subject" else ("hx2", "hy2", "hx", "hy")))
    if path:
        f = np.arange(a, b)
        return float((np.hypot(x[f] - tx[f], y[f] - ty[f]) - np.hypot(x[f + 1] - tx[f], y[f + 1] - ty[f])).sum())
    vx, vy = tx[a] - x[a], ty[a] - y[a]
    return float(((x[b] - x[a]) * vx + (y[b] - y[a]) * vy) / (np.hypot(vx, vy) + 1e-9))


# ------------------------------------------------------------------ statistics (header F)
def two_way(T, value, second="session"):
    """Group x session ANOVA with interaction, type III, and Tukey's test on the least-squares means of
    the groups. Computed from the cell means: with unbalanced cells the type III test of group is the
    test that the unweighted means over sessions are equal."""
    T = T.dropna(subset=[value])
    ss = sorted(T[second].unique())
    c = T.groupby(["group", second])[value].agg(["mean", "size"])
    mu = np.array([[c.loc[(g, s), "mean"] for s in ss] for g in G])
    n = np.array([[c.loc[(g, s), "size"] for s in ss] for g in G])
    sse = sum(((T[(T.group == g) & (T[second] == s)][value] - mu[i, j]) ** 2).sum()
              for i, g in enumerate(G) for j, s in enumerate(ss))
    df = int(n.sum() - n.size)
    mse = sse / df
    ls, v = mu.mean(1), (1 / n).sum(1) / len(ss) ** 2
    K = np.array([[1, -1, 0], [0, 1, -1]])
    F = float((K @ ls) @ np.linalg.solve(K @ np.diag(v) @ K.T, K @ ls) / 2 / mse)
    out = dict(F=F, df=df, p=float(stats.f.sf(F, 2, df)), ls=dict(zip(G, ls)), mean=mu, n=n, levels=ss)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        q = abs(ls[i] - ls[j]) / np.sqrt(mse * (v[i] + v[j]) / 2)
        out[G[i] + "-" + G[j]] = float(stats.studentized_range.sf(q, 3, df))
    return out


def one_way(T, value, by="group", levels=None):
    """One-way ANOVA and Tukey's HSD (Tukey-Kramer)."""
    levels = levels or G
    x = [T[T[by] == g][value].dropna().values for g in levels]
    F, p = stats.f_oneway(*x)
    t = stats.tukey_hsd(*x).pvalue
    out = dict(F=float(F), p=float(p), n=[len(v) for v in x], ls={g: v.mean() for g, v in zip(levels, x)})
    for i, j in itertools.combinations(range(len(levels)), 2):
        out[levels[i] + "-" + levels[j]] = float(t[i, j])
    return out


def kruskal_wilcoxon(T, value):
    """Kruskal-Wallis, then pairwise Wilcoxon rank-sum tests by the normal approximation with
    continuity correction (criterion of figs1b)."""
    x = [T[T.group == g][value].dropna().values for g in G]
    h, p = stats.kruskal(*x)
    out = dict(H=float(h), p=float(p), n=[len(v) for v in x], ls={g: v.mean() for g, v in zip(G, x)})
    for i, j in ((0, 1), (0, 2), (1, 2)):
        out[G[i] + "-" + G[j]] = float(stats.mannwhitneyu(x[i], x[j], method="asymptotic").pvalue)
    return out


# ------------------------------------------------------------------ the paper's per-recording values
REF_URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC11925529.1/mmc2.xlsx"
REF_MD5 = "952928e18db98176607c6c1a9b683a0f"


def reference():
    """The paper's supplement mmc2.xlsx (Raw Data and Statistical Analyses), from the PubMed Central
    open access copy of the article. Used only to compare measures recording by recording; no outcome
    is decided by it."""
    import hashlib
    def get():
        r = requests.get(REF_URL, timeout=120)
        r.raise_for_status()
        if hashlib.md5(r.content).hexdigest() != REF_MD5:
            raise IOError("mmc2.xlsx changed")
        return r.content
    wb = openpyxl.load_workbook(io.BytesIO(_retry(get)), data_only=True)
    return {ws.title: [list(r) for r in ws.iter_rows(values_only=True)] for ws in wb}


def ref_block(ref, sheet, title, levels):
    """One block of mmc2: {(mouse, level): value}. Three ID columns (con, res, sus), then one column per
    group and level."""
    rows = ref[sheet]
    top, col = next((i, j) for i, r in enumerate(rows) for j, c in enumerate(r)
                    if isinstance(c, str) and c.strip() == title)
    out = {}
    for r in rows[top + 2:top + 14]:
        if r[col + 2] == "Mean":
            break
        for g in range(3):
            for s, lev in enumerate(levels):
                v = r[col + 3 + g * len(levels) + s]
                if r[col + g] is not None and isinstance(v, (int, float)):
                    out[(str(r[col + g]), lev)] = float(v)
    return out


def ref_columns(ref, sheet, title, offset=3):
    """One value per mouse from a block of mmc2 with three ID columns (con, res, sus) and one value
    column per group from `offset` on: {mouse: value}."""
    rows = ref[sheet]
    top = next(i for i, r in enumerate(rows) if any(isinstance(c, str) and c.strip() == title for c in r))
    col = next(j for j, c in enumerate(rows[top]) if isinstance(c, str) and c.strip() == title)
    out = {}
    for r in rows[top + 2:top + 14]:
        if r[col + 2] == "Mean":
            break
        for g in range(3):
            m, v = r[col + g], r[col + offset + g]
            if isinstance(m, (int, float)) and isinstance(v, (int, float)):
                out[str(int(m))] = float(v)
    return out


def ref_zone_times(ref, title):
    """TopScan times of the SIT (mmc2, sheet Fig S1): {mouse: (session 1, session 2)}, seconds. Each
    group has its own ID column followed by the two sessions."""
    rows = ref["Fig S1"]
    top = next(i for i, r in enumerate(rows) if isinstance(r[0], str) and r[0].strip() == title)
    out = {}
    for r in rows[top + 2:top + 12]:
        for j in (0, 3, 6):
            if all(isinstance(v, (int, float)) for v in r[j:j + 3]):
                out[str(int(r[j]))] = (float(r[j + 1]), float(r[j + 2]))
    return out
