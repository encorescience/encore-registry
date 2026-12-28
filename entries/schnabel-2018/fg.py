"""Loading and measures for Schnabel et al. (2018) on EBRAINS dataset 10.25493/NHHM-1S5 (v1).

The dataset is read anonymously through the EBRAINS data proxy and streamed into memory with
fsspec; nothing is written to disk.

Where a parameter comes from is said beside it:
- "Methods" or "Results" cite a passage of the paper (paper/10.1038-s41598-018-36087-8.txt);
- "claims" cites the claims file (claims/schnabel-2018.yaml, O1 to O5 are its shared method notes);
- "code" cites the authors' MATLAB code deposited in the dataset (MUA_LFP_analysis.m,
  SUA_analysis.m, ExamplePenetration.m and Matlab/*.m), used only for a detail the paper and the
  claims file leave open, and named as such;
- "assumption" or "standard choice" mark a choice made here.
"""
from __future__ import annotations

import io
import re

import fsspec
import numpy as np
import requests
import scipy.io as sio
from scipy import optimize, stats
from scipy.ndimage import label as nd_label

KG_ID = "476f9d47-d7b4-4ee0-a0a1-3ec075a10069"  # NHHM-1S5 v1, the only published version
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"

# Stimulus codes (`word`), from the authors' code (MUA_LFP_analysis.m and SUA_analysis.m):
# 3|4 figure, 5|6 ground (figure in the opposite hemifield), 9|10 edge, 7|8 grey hole. The two
# codes of each pair are the two figure/background orientations (Methods, Visual stimuli). Codes
# 1, 2, 11 and 12 are not described in the paper or the data descriptor.
COND_CODES = {"fig": (3, 4), "ground": (5, 6), "edge": (9, 10), "hole": (7, 8)}
CONDS = list(COND_CODES)

# Windows in ms (Methods, Normalization and statistics), open at both ends as in the code
# (xinterp > 0 & xinterp < 80).
EARLY = (0.0, 80.0)
LATE = (80.0, 300.0)

# Layer boundaries in um relative to the L4/L5 border (Methods, CSD analysis): the shallowest
# 200 um are L2/3, then 100 um of L4, then 400 um split evenly into L5 and L6.
LAYERS = {"L2/3": (100.0, 300.0), "L4": (0.0, 100.0), "L5": (-200.0, 0.0), "L6": (-400.0, -200.0)}


def list_files():
    r = requests.get(BASE + "?limit=500", timeout=60)
    r.raise_for_status()
    return r.json()["objects"]


def read_bytes(name):
    with fsspec.open(f"{BASE}/{name}", "rb") as f:
        return f.read()


def loadmat(name):
    return sio.loadmat(io.BytesIO(read_bytes(name)), squeeze_me=True, struct_as_record=False)


def session_names(files=None):
    """The 29 penetrations in the order the authors' code reads them (MATLAB `dir`, sorted by
    name), which is the order of Shiftby.mat and channeldepth.mat."""
    files = files or list_files()
    names = sorted(o["name"] for o in files if re.match(r"MUA_LFP/FG\w+\d{8}\.mat$", o["name"]))
    return [n.split("/")[-1][2:-4] for n in names]


def mouse_of(session):
    return re.match(r"[A-Za-z]+", session).group(0)


def depth_info():
    """Shiftby.mat (sinkmax, the row of the CSD sink on the 481-row interpolated depth grid,
    used by the code to align penetrations) and channeldepth.mat."""
    s = loadmat("MUA_LFP/Shiftby.mat")
    cd = loadmat("MUA_LFP/channeldepth.mat")["channeldepth"]
    return {"sinkmax": np.asarray(s["sinkmax"], float), "bestfit": np.asarray(s["bestfit"], float),
            "channeldepth": [np.asarray(c, float) for c in cd]}


def channel_depths(sinkmax, i):
    """Depth (um, positive up, 0 at the L4/L5 border) of the 16 contacts of penetration i.

    From the code's alignment (MUA_LFP_analysis.m): the 16 channels are interpolated onto 481
    rows (32 rows per 100 um), each penetration is shifted so that its row sinkmax(i) lies at the
    same depth, and depth is (row position in channels - 8.5) * 100 on penetration 1's grid. So
    channel c (1-based) of penetration i lies at (c - 8.5) * 100 - (sinkmax(i) - sinkmax(1)) * 3.125.
    Channel 16 is the most superficial contact.
    """
    c = np.arange(1, 17, dtype=float)
    return (c - 8.5) * 100.0 - (sinkmax[i] - sinkmax[0]) * 100.0 / 32.0


def load_session(session, keep_trials=False):
    """Load one FG file and reduce it to what the analyses need.

    Returns trial-averaged time courses per condition (MUA and LFP, from the trials in the file),
    the stored averages, per-trial window means, the per-trial pre-stimulus means, and per trial
    the normalized MUA averaged over the channels that pass the SNR rule (SNR >= 2, reading
    "peak" on the background; used to resample trials). keep_trials keeps the MUA of every trial.
    """
    m = loadmat(f"MUA_LFP/FG{session}.mat")
    w = np.asarray(m["word"]).astype(int)
    t = np.asarray(m["time"], float) * 1000.0  # ms
    mua = np.stack([np.asarray(x, np.float32) for x in m["data"]])  # ch x time x trial
    lfp = np.stack([np.asarray(x, np.float32) for x in m["lfpdata"]])
    out = {"session": session, "word": w, "time": t, "sr": np.asarray(m["sr"], float),
           "goodchans": np.atleast_1d(np.asarray(m["goodchans"], int)), "n_trials": len(w),
           "nan_trials_per_channel": np.isnan(mua).any(1).sum(1)}
    out["stored"] = {c: np.asarray(m[c], float) for c in ["fig", "ground", "edge", "grey"]}
    out["stored_lfp"] = {c: np.asarray(m["lfp" + c], float) for c in ["fig", "ground", "edge", "grey"]}
    pre = t <= 0  # the file starts at -100 ms; the Methods' 200 ms baseline is not available
    out["pre_trial"] = np.nanmean(mua[:, pre, :], 1)  # ch x trial
    win = {"early": (t > EARLY[0]) & (t < EARLY[1]), "late": (t > LATE[0]) & (t < LATE[1])}
    out["win_trial"] = {k: np.nanmean(mua[:, v, :], 1) for k, v in win.items()}  # ch x trial
    out["avg"], out["lfp_avg"], out["n"] = {}, {}, {}
    out["avg_all"] = np.nanmean(mua, 2)
    for c, codes in COND_CODES.items():
        sel = np.isin(w, codes)
        out["n"][c] = int(sel.sum())
        if sel.any():
            out["avg"][c] = np.nanmean(mua[:, :, sel], 2).astype(float)
            out["lfp_avg"][c] = np.nanmean(lfp[:, :, sel], 2).astype(float)
    ok = snr(out) >= 2
    base = np.nanmean(out["avg"]["ground"][:, pre], 1)
    mx = np.nanmax(out["avg"]["ground"][:, (t > 0) & (t <= 500)], 1) - base
    norm_tr = (mua[ok] - base[ok, None, None]) / mx[ok, None, None]
    out["trial_curve"] = np.nanmean(norm_tr, 0).astype(np.float32)  # time x trial
    if keep_trials:
        out["mua_trials"] = mua
    return out


# ---------------------------------------------------------------- MUA measures

def snr(sess, reading="peak", cond="ground"):
    """Channel SNR (Methods, Normalization and statistics: "visual response divided by the
    standard deviation of pre-stimulus activity ... across trials"); readings O2 of the claims.

    reading "peak": peak of the trial-averaged response minus baseline, over 0 to 500 ms;
    reading "early": mean baseline-subtracted response in 0 to 80 ms. The SD is across trials of
    the per-trial pre-stimulus mean (100 ms, all the file holds). cond "ground" reads the
    background condition; "pooled" pools the four conditions.
    """
    t, w = sess["time"], sess["word"]
    if cond == "ground":
        sel = np.isin(w, COND_CODES["ground"])
        avg = sess["avg"]["ground"]
    else:
        sel = np.isin(w, sum(COND_CODES.values(), ()))
        avg = np.nanmean(np.stack([sess["avg"][c] * sess["n"][c] for c in sess["avg"]]), 0) \
            * len(sess["avg"]) / sum(sess["n"][c] for c in sess["avg"])
    sd = np.nanstd(sess["pre_trial"][:, sel], 1, ddof=1)
    base = np.nanmean(avg[:, t <= 0], 1)
    if reading == "peak":
        resp = np.nanmax(avg[:, (t > 0) & (t <= 500)], 1) - base
    else:
        resp = np.nanmean(avg[:, (t > EARLY[0]) & (t < EARLY[1])], 1) - base
    return resp / sd


def normalized(sess, norm="500", source="trials"):
    """Baseline-subtracted, normalized trial-averaged MUA per condition (ch x time).

    Baseline: the mean before onset (the 100 ms the file holds; Methods give 200 ms).
    norm "500" or "300": divided by the maximum of the background (ground) response in 0 to 500
    or 0 to 300 ms (claims O1, readings a and b); norm "code": by the maximum over all time of
    the background response, as MUA_LFP_analysis.m does (variant).
    source "trials": averages of the trials in the file; "stored": the file's stored averages
    (fig, ground, edge, grey), which the authors' code uses.
    """
    t = sess["time"]
    if source == "trials":
        avg = dict(sess["avg"])
    else:
        names = {"fig": "fig", "ground": "ground", "edge": "edge", "hole": "grey"}
        avg = {c: sess["stored"][names[c]] for c in CONDS if np.isfinite(sess["stored"][names[c]]).any()}
    out = {}
    for c, a in avg.items():
        out[c] = a - np.nanmean(a[:, t <= 0], 1, keepdims=True)
    g = out["ground"]
    if norm == "500":
        mx = np.nanmax(g[:, (t > 0) & (t <= 500)], 1)
    elif norm == "300":
        mx = np.nanmax(g[:, (t > 0) & (t <= 300)], 1)
    else:
        mx = np.nanmax(g, 1)
    for c in out:
        out[c] = out[c] / mx[:, None]
    return out


def window_mean(x, t, win):
    sel = (t > win[0]) & (t < win[1])
    return np.nanmean(x[..., sel], -1)


def layer_of(depth, boundary="deeper"):
    """Layer of a contact at `depth` (um). Contacts outside -400 to 300 um get None (claims O4).
    boundary "deeper": a contact exactly on a boundary goes to the deeper layer (O4 a);
    "shallower": to the shallower layer (O4 b)."""
    if boundary == "deeper":
        for name, (lo, hi) in LAYERS.items():
            if lo < depth <= hi or (name == "L6" and depth == lo):
                return name
    else:
        for name, (lo, hi) in LAYERS.items():
            if lo <= depth < hi or (name == "L2/3" and depth == hi):
                return name
    return None


def dprime_eq(a, b):
    """d' with the pooled SD read as sqrt((s1^2 + s2^2) / 2) (claims fig3e-dprime, reading a;
    the code's Matlab/dprime.m uses the same)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    return (a.mean() - b.mean()) / np.sqrt(0.5 * (a.var(ddof=1) + b.var(ddof=1)))


def dprime_weighted(a, b):
    """d' with the trial-count-weighted pooled SD (claims fig3e-dprime, reading b)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    na, nb = len(a), len(b)
    sp = np.sqrt(((na - 1) * a.var(ddof=1) + (nb - 1) * b.var(ddof=1)) / (na + nb - 2))
    return (a.mean() - b.mean()) / sp


# ---------------------------------------------------------------- statistics

def rm_anova(Y):
    """One-way repeated measures ANOVA on Y (subjects x levels), with the Greenhouse-Geisser
    epsilon (Methods, Statistical testing). Returns F, df1, df2, p, eps, p_gg, df1*eps, df2*eps."""
    Y = np.asarray(Y, float)
    n, k = Y.shape
    gm = Y.mean()
    ss_cond = n * ((Y.mean(0) - gm) ** 2).sum()
    ss_subj = k * ((Y.mean(1) - gm) ** 2).sum()
    ss_tot = ((Y - gm) ** 2).sum()
    ss_err = ss_tot - ss_cond - ss_subj
    df1, df2 = k - 1, (k - 1) * (n - 1)
    F = (ss_cond / df1) / (ss_err / df2)
    p = stats.f.sf(F, df1, df2)
    S = np.cov(Y, rowvar=False)
    C = np.eye(k) - 1.0 / k
    Sc = C @ S @ C
    eps = np.trace(Sc) ** 2 / ((k - 1) * np.sum(Sc * Sc))
    eps = min(eps, 1.0)
    p_gg = stats.f.sf(F, df1 * eps, df2 * eps)
    return dict(F=F, df1=df1, df2=df2, p=p, eps=eps, p_gg=p_gg, df1_gg=df1 * eps, df2_gg=df2 * eps)


def oneway_anova(groups):
    F, p = stats.f_oneway(*groups)
    k = len(groups)
    n = sum(len(g) for g in groups)
    return dict(F=F, df1=k - 1, df2=n - k, p=p)


# ---------------------------------------------------------------- latency (code: latencyfit4AM.m)

def _model(t, a, b, c, d, e, f, g, h, k):
    return (a * stats.norm.pdf(t, b, c) + d * stats.norm.pdf(t, e, f) + g * stats.norm.cdf(t, h, k))


# Limits and starting values from Matlab/latencyfit4AM.m (ref. 12's fitting function, which the
# Methods cite for the latency fit): peak 1 for a visual response, 2 for a modulation. In the
# code's modulation limits two starting STDs (0.03) lie above their upper bounds (0.025); they
# are clipped to the bounds here, as a fit cannot start outside them (standard choice).
_LIM = {
    1: ([0.001, 0.02, 0.001, 0, 0.04, 0.001, 0, 0.05, 0.001],
        [0.015, 0.05, 0.01, 0.01, 0.1, 0.02, 0.1, 0.1, 0.05],
        [0.5, 0.1, 0.1, 0.5, 0.2, 0.2, 0.5, 0.2, 1.0]),
    2: ([0, 0.05, 0.005, 0, 0.1, 0.005, 0, 0.05, 0.005],
        [0.004, 0.07, 0.03, 0.004, 0.12, 0.03, 0.06, 0.12, 0.05],
        [0.2, 0.125, 0.025, 0.3, 0.2, 0.025, 0.5, 0.4, 0.2]),
}


def latency_fit(y, t_s, peak):
    """Fit two Gaussians plus a cumulative Gaussian (latencyfit4AM.m) and return the latency (ms)
    at which the fit first comes within 1% of 33% of its maximum, searching forward from the
    start of the window up to the maximum (the code's approach 1). Also returns the fit."""
    lo, p0, hi = (np.array(v, float) for v in _LIM[peak])
    p0 = np.clip(p0, lo + 1e-9, hi - 1e-9)
    y = np.asarray(y, float)
    try:
        popt, _ = optimize.curve_fit(_model, t_s, y, p0=p0, bounds=(lo, hi), maxfev=4000)
    except RuntimeError:
        return np.nan, None
    yf = _model(t_s, *popt)
    imax = int(np.argmax(yf))
    mf = yf[imax]
    perc = 0.0
    idx = []
    while len(idx) == 0 and perc < 1.0:
        perc += 0.01
        idx = np.where(np.abs(yf[: imax + 1] - 0.33 * mf) < perc * mf)[0]
    if len(idx) == 0:
        return np.nan, yf
    return t_s[idx[0]] * 1000.0, yf


# ---------------------------------------------------------------- CSD

SIGMA = 0.4  # S/m written as 400 S/mm in the Methods; only the scale of the CSD depends on it


def csd(lfp, depth_um, h_um=200.0):
    """CSD = -sigma * (phi(x+h) - 2 phi(x) + phi(x-h)) / h^2 on the contacts (claims O5).

    lfp is (ch x time) on contacts 100 um apart; h_um 200 uses every other contact (reading of
    the claims), 100 neighbouring contacts (variant). Returns the CSD at the inner contacts
    (positive values are sources, negative values sinks, with the leading minus sign) and their
    depths."""
    s = int(round(h_um / 100.0))
    n = lfp.shape[0]
    rows = np.arange(s, n - s)
    out = -SIGMA * (lfp[rows + s] - 2 * lfp[rows] + lfp[rows - s]) / (h_um * 1e-3) ** 2
    return out, depth_um[rows]


def cluster_test(a, b=None, n_perm=1000, rng=None, alpha=0.05):
    """Cluster-based permutation test over a depth x time map (Maris and Oostenveld 2007), the
    method of ref. 12 that the Methods cite (claims fig6a-csd-feedforward).

    a, b: (depth x time x penetration). With b, paired t-tests of a against b across
    penetrations; without b, one-sample t-tests of a against zero. Points with p < alpha are
    clustered separately for positive and negative t (4-connectivity, a standard choice); the cluster statistic is the sum of |t|.
    The null distribution is that of the largest cluster statistic of either sign under random
    sign flips of each penetration's map (the standard permutation for a paired or one-sample
    design; a standard choice, the code's label reshuffling is described in the notebook).
    Points where a penetration has no value are left out of that point's test.
    Returns the t map, the map of significant clusters (+1 positive, -1 negative), the critical
    value and the number of penetrations.
    """
    rng = rng if rng is not None else np.random.default_rng(0)
    d = a if b is None else a - b
    n_pt = np.isfinite(d).sum(2)
    tcrit = stats.t.ppf(1 - alpha / 2, np.maximum(n_pt - 1, 1))

    def tmap(x):
        m = np.nanmean(x, 2)
        sd = np.nanstd(x, 2, ddof=1)
        return m / (sd / np.sqrt(n_pt))

    def clusters(tm):
        res = []
        for sign in (1, -1):
            lab, k = nd_label(sign * tm > tcrit)
            for j in range(1, k + 1):
                sel = lab == j
                res.append((sign, sel, np.abs(tm[sel]).sum()))
        return res

    tm = tmap(d)
    null = np.zeros(n_perm)
    for i in range(n_perm):
        flip = rng.choice([-1.0, 1.0], size=d.shape[2])
        null[i] = max([c[2] for c in clusters(tmap(d * flip))], default=0.0)
    crit = np.quantile(null, 0.95)
    sig = np.zeros(tm.shape)
    for sign, sel, ssum in clusters(tm):
        if ssum > crit:
            sig[sel] = sign
    return tm, sig, crit, d.shape[2]


CSD_GRID = np.arange(-400.0, 301.0, 25.0)  # um; a standard choice of resolution


def pen_csd(lfp, depths, h_um=200.0, grid=CSD_GRID, baseline=None, time=None):
    """CSD of one penetration's trial-averaged LFP (ch x time), interpolated linearly onto a
    common depth grid (NaN outside the contacts the CSD is defined on). baseline "pre" subtracts
    each depth's mean pre-stimulus CSD (claims fig6a, reading b)."""
    cs, dep = csd(lfp, depths, h_um)
    o = np.argsort(dep)
    out = np.full((len(grid), lfp.shape[1]), np.nan)
    for k in range(lfp.shape[1]):
        out[:, k] = np.interp(grid, dep[o], cs[o, k], left=np.nan, right=np.nan)
    if baseline == "pre":
        out = out - np.nanmean(out[:, time <= 0], 1, keepdims=True)
    return out


# ---------------------------------------------------------------- the code's depth grid (variant)

def code_interp(sinkmax, i, n_rows=481):
    """The authors' code (MUA_LFP_analysis.m) interpolates the 16 channels linearly onto 481 rows
    (interp2) and aligns penetrations on sinkmax. Returns the interpolation matrix W (rows x 16)
    and each row's depth (um, as `channel_depths`). A row between two channels is NaN when either
    is NaN, as interp2 gives."""
    y = np.linspace(1, 16, n_rows)
    W = np.zeros((n_rows, 16))
    lo = np.clip(np.floor(y).astype(int), 1, 15)
    f = y - lo
    for r in range(n_rows):
        W[r, lo[r] - 1] = 1 - f[r]
        W[r, lo[r]] = f[r]
    depth = (y - 8.5) * 100.0 - (sinkmax[i] - sinkmax[0]) * 100.0 / 32.0
    return W, depth


def apply_interp(W, values):
    """values (16 x ...) -> rows (481 x ...), NaN where a contributing channel is NaN."""
    v = np.asarray(values, float)
    nanmask = np.isnan(v)
    filled = np.where(nanmask, 0.0, v)
    out = np.tensordot(W, filled, axes=(1, 0))
    bad = np.tensordot(W > 0, nanmask.astype(float), axes=(1, 0)) > 0
    out[bad] = np.nan
    return out


CODE_LAYERS = {"L2/3": (100.0, 350.0), "L4": (0.0, 100.0), "L5": (-200.0, 0.0), "L6": (-400.0, -200.0)}


def code_rows_mask(depth, name):
    """Rows of a layer as the code defines them: L2/3 100 to 350 um (both ends included), L4 0 to
    100, L5 -200 to 0, L6 -400 to -200 (lower end included), "all" -400 to 350."""
    if name == "all":
        return (depth >= -400) & (depth <= 350)
    lo, hi = CODE_LAYERS[name]
    if name == "L2/3":
        return (depth >= lo) & (depth <= hi)
    return (depth >= lo) & (depth < hi)


def code_channel_mask(sr):
    """Channels the code keeps: sr > 3 (the file's stored SNR; the Methods say 2), and it also
    sets to NaN the last good channel before each gap in the good channels."""
    good = np.asarray(sr) > 3
    gch = np.where(good)[0]
    keep = good.copy()
    if len(gch) > 1:
        gap = np.diff(gch) > 1
        keep[gch[:-1][gap]] = False
    return keep


# ---------------------------------------------------------------- single units (SUA_analysis.m)

def matlab_smooth(y, span):
    """MATLAB's smooth(y, span) moving average: an even span is reduced by one, and the span
    shrinks symmetrically near the ends."""
    y = np.asarray(y, float)
    span = span - 1 if span % 2 == 0 else span
    h = span // 2
    n = len(y)
    out = np.empty(n)
    for i in range(n):
        k = min(h, i, n - 1 - i)
        out[i] = y[i - k:i + k + 1].mean()
    return out


def load_units(session):
    """Single units of one session with the code's quality measures (SUA_analysis.m), which
    implement the Methods' rules (Single-unit activity: no more than 3% of inter-spike intervals
    below 3 ms, evoked response above 2 Hz, SNR above 1.5).

    Returns a list of dicts with per-trial rates (spikes/s) in the baseline (time < 0), early and
    late windows, the trial codes and the quality measures.
    """
    m = loadmat(f"SUA/UnitData{session}.mat")
    w = np.asarray(m["word"]).astype(int)
    U = m["units"]
    if U.ndim == 1:
        U = U[:, None]
    out = []
    for ch in range(U.shape[0]):
        for j in range(U.shape[1]):
            u = U[ch, j]
            if isinstance(u, np.ndarray):
                continue
            P = np.asarray(u.PSTH, float)  # trial x time
            t = np.asarray(u.time, float)
            # SNR (testSUResponse.m) over trials with code < 7
            sel = w < 7
            data = P[sel].T
            pre = np.nanmean(data[t <= 0], 0)
            s2 = np.nanstd(pre, ddof=1)
            dm = np.nanmean(data, 1)
            base = np.nanmean(dm[t <= 0])
            snr_u = (dm - base).max() / s2 if s2 > 0 else np.inf
            st = np.atleast_1d(np.asarray(u.spiketimes, float))
            isi = np.mean(np.diff(st) < 3) if len(st) > 1 else np.nan
            rest = np.nanmean(P[sel][:, t > 0], 0)
            sm = matlab_smooth(rest, 20)  # the code's smooth(restrate, 20)
            spont = sm.max()
            out.append({"session": session, "channel": ch + 1, "index": j + 1, "word": w,
                        "snr": snr_u, "isi": isi, "evoked": spont,
                        "base": np.nanmean(P[:, t < 0], 1),
                        "early": np.nanmean(P[:, (t * 1000 > EARLY[0]) & (t * 1000 < EARLY[1])], 1),
                        "late": np.nanmean(P[:, (t * 1000 > LATE[0]) & (t * 1000 < LATE[1])], 1)})
    return out
