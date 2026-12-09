"""Loading and measures for Inagaki, Chen et al. (2022) on dandiset 000221.

Every file holds one session: a trial table whose times are relative to each trial's start
(start_time and stop_time are all 0), spike times relative to the start of their trial with the
trial number of each spike (`units/trialsID`), a mean waveform per unit in `analysis/unit<k>`
(25 kHz) and one row per unit in the electrodes table with the unit's estimated position.

Where parameters come from:
- Putative pyramidal ALM cells, trough-to-peak spike width > 0.5 ms: STAR Methods, Extracellular
  recording analysis, paragraph 2.
- Selectivity, ranksum of spike counts in correct lick-right against lick-left trials in
  (T_go - 0.6, T_go) and (T_go, T_go + 0.6), 40 trials of each subsampled: same section,
  paragraphs 4 and 5 (claim fig1-selective-neurons).
- Single-neuron latency, Poisson test of the rate after T_go against the 100 ms baseline, first
  at alpha = 0.001 then the last crossing at alpha = 0.05: same section, paragraph 4. The counting
  window is not stated; the claims file's opening comment names a 5 ms causal boxcar at 1 ms steps
  (reading a, used here) and 1 ms bins (reading b). The search runs to T_go + 0.4 s (a standard
  choice; the paper gives no end, and the 50 ms bound of the claims that use it lies well inside).
- Modes: CD_delay over (T_go - 0.6, T_go), CD_response over (T_go, T_go + 0.4) orthogonalized to
  CD_delay, D_go as the mean rate in (T_go, T_go + 0.1) minus (T_go - 0.1, T_go), D_ramp from
  the 0.6 s before sample onset to the 0.1 s before T_go: Coding direction analysis, paragraph 1.
- Session-based analysis (50% of unperturbed correct trials define the directions, the rest are
  projected and normalized, neurons below 2 spikes/s excluded, sessions with fewer than 5 cells or
  without selectivity before the Go cue excluded): paragraph 2.
- Cell-pooled analysis (20 + 20 trials of each direction per cell, 10 ms causal boxcar, 5 SD then
  2 SD latency): paragraph 3.
- Hierarchical bootstrap (animals, then sessions, then trials, with replacement; 1000
  iterations): Behavioral analysis, paragraph 2, and Statistics.
- Time bins: 10 ms for session-based projections (a standard choice; every window the claims use
  is a multiple of 10 ms) and 1 ms for latencies and the cell-pooled analysis.
"""
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
from scipy import stats

DANDISET = "000221"
VERSION = "0.220307.1320"
API = "https://api.dandiarchive.org/api"

# Go cue relative window kept for session-based analyses (s), 10 ms bins.
WIN = (-1.4, 1.6)
DT = 0.01
# 1 ms window for latencies and cell-pooled projections (s).
WIN1 = (-0.7, 0.5)


def list_assets():
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        with urllib.request.urlopen(url) as r:
            d = json.load(r)
        out += d["results"]
        url = d["next"]
    return pd.DataFrame(out)


def open_asset(asset_id):
    url = f"{API}/assets/{asset_id}/download/"
    for _ in range(4):
        try:
            return h5py.File(remfile.File(url), "r")
        except Exception as err:  # network hiccup, retried
            last = err
    raise last


def _s(h, k):
    v = h[k][()]
    return v.decode().strip() if isinstance(v, bytes) else v


def read_meta(h):
    e = h["general/extracellular_ephys/electrodes"]
    return dict(
        session=_s(h, "general/session_id"),
        experiment=_s(h, "general/experiment_description"),
        subject=_s(h, "general/subject/subject_id"),
        strain=_s(h, "general/subject/strain"),
        location=",".join(sorted({x.decode() for x in e["location"][:]})),
        n_units=len(h["units/id"]),
        n_trials=len(h["intervals/trials/id"]),
    )


def read_trials(h):
    t = h["intervals/trials"]
    df = pd.DataFrame({c: t[c][:] for c in t if c not in ("id",)})
    df["ptype"] = df.PhotostimulationType.astype(int)
    # Trial type (instructed direction) from the outcome flags; early-lick trials carry no flag,
    # so their trial type is unknown (both False).
    df["right"] = (df.HitR + df.ErrR + df.NoLickR) > 0
    df["left"] = (df.HitL + df.ErrL + df.NoLickL) > 0
    df["hit"] = (df.HitR + df.HitL) > 0
    df["err"] = (df.ErrR + df.ErrL) > 0
    df["nolick"] = (df.NoLickR + df.NoLickL) > 0
    # Early lick. In Go cue omitted (1) and stimulation (2) trials the files flag licks after the
    # stimulation as LickEarly too (they precede the delayed Go cue), so for these trials an early
    # lick is a first lick before the normal Go cue time, T_delay + 1.2 s (the window of
    # Behavioral analysis, paragraph 2).
    fl = df.FirstLick - df.DelayOnset
    df["early"] = np.where(df.PhotostimulationType.isin([1, 2]), fl < 1.2, df.LickEarly > 0)
    # first lick in (T_delay + 1.2, T_delay + 1.8): a stimulation-triggered lick in type 2 trials
    df["lick_stimwin"] = (fl >= 1.2) & (fl < 1.8)
    # Alignment time: the Go cue, or for Go cue omitted (1) and stimulation (2) trials the normal
    # Go cue time T_delay + 1.2 s (STAR Methods, Behavioral analysis, paragraph 2).
    df["t0"] = np.where(df.ptype.isin([1, 2]), df.DelayOnset + 1.2, df.CueTime)
    return df


def read_units(h):
    """Spike times per unit (relative to trial start), trial ids, waveform width, depth.

    Spikes whose trial id is outside the trial table (a few sessions have spikes in a trial
    after the last row) are dropped and counted in `n_out`."""
    st = h["units/spike_times"][:]
    tid = h["units/trialsID"][:].astype(int)
    ntr = len(h["intervals/trials/id"])
    idx = h["units/spike_times_index"][:]
    ids = h["units/id"][:]
    e = h["general/extracellular_ephys/electrodes"]
    z = e["z"][:]
    x = e["x"][:]
    y = e["y"][:]
    width, ctype = {}, {}
    for k in h["analysis"]:
        a = h["analysis"][k]
        uid = int(a["control"][0])
        w = a["data"][:]
        ts = a["timestamps"][:]
        i = int(np.argmin(w))
        j = i + int(np.argmax(w[i:]))
        width[uid] = (ts[j] - ts[i]) * 1e3
        ctype[uid] = a.attrs.get("comments", "")
    units = []
    start = 0
    for n, uid in enumerate(ids):
        stop = idx[n]
        ok = (tid[start:stop] >= 1) & (tid[start:stop] <= ntr)
        units.append(dict(uid=int(uid), t=st[start:stop][ok], trial=tid[start:stop][ok],
                          n_out=int((~ok).sum()), max_trial=int(tid[start:stop].max()) if stop > start else 0,
                          width=width.get(int(uid), np.nan), ctype=ctype.get(int(uid), ""),
                          x=x[n], y=y[n], z=z[n]))
        start = stop
    return units


def load_session(asset_id):
    h = open_asset(asset_id)
    return read_meta(h), read_trials(h), read_units(h)


def iter_sessions(asset_ids, workers=6):
    """Yield (asset_id, meta, trials, units) in the given order, reading ahead in threads."""
    with ThreadPoolExecutor(workers) as ex:
        futs = [ex.submit(load_session, a) for a in asset_ids]
        for a, f in zip(asset_ids, futs):
            m, t, u = f.result()
            yield a, m, t, u
            f._result = None  # free memory once consumed


def trial_index(trials, unit):
    """Trial numbers in the file are 1-based row numbers of the trial table."""
    return unit["trial"] - 1


def binned(trials, unit, win=WIN, dt=DT, align="t0"):
    """Counts per trial and bin, aligned to `align` (trials x bins)."""
    nb = int(round((win[1] - win[0]) / dt))
    ti = trial_index(trials, unit)
    rel = unit["t"] - trials[align].values[ti]
    ok = (rel >= win[0]) & (rel < win[1])
    b = np.floor((rel[ok] - win[0]) / dt).astype(int)
    b = np.clip(b, 0, nb - 1)
    out = np.zeros((len(trials), nb), np.float32)
    np.add.at(out, (ti[ok], b), 1)
    return out


def counts_in(trials, unit, lo, hi, align="t0"):
    """Spike count per trial in (align + lo, align + hi)."""
    ti = trial_index(trials, unit)
    rel = unit["t"] - trials[align].values[ti]
    ok = (rel > lo) & (rel < hi)
    return np.bincount(ti[ok], minlength=len(trials)).astype(float)


def mean_rate(trials, unit, mask, trial_len=None):
    """Mean rate over the task epochs, from 3.0 s before to 1.5 s after the Go cue (sample,
    delay and response), on `mask` trials. The paper does not say over which period the 2
    spikes/s exclusion is computed, and the files give no trial stop times; this window is an
    assumption."""
    c = counts_in(trials, unit, -3.0, 1.5)
    m = mask.values if hasattr(mask, "values") else mask
    return c[m].mean() / 4.5


def trial_length(units):
    m = [u["t"].max() for u in units if len(u["t"])]
    return float(np.max(m)) if m else np.nan


def correct_unperturbed(trials):
    return (trials.ptype == 0) & trials.hit & ~trials.early & (trials.GoodTrials > 0)


def first_lick_rel(trials):
    return trials.FirstLick - trials.t0


# ---------- single-neuron measures ----------

def selectivity_p(cR, cL):
    if len(cR) == 0 or len(cL) == 0:
        return np.nan
    if np.all(cR == cR[0]) and np.all(cL == cL[0]) and cR[0] == cL[0]:
        return 1.0
    return stats.ranksums(cR, cL).pvalue


def poisson_latency(binsR, binsL, smooth=5, base_ms=100, maxlag=400):
    """Latency (ms) and sign of the change after T_go for one neuron.

    binsR, binsL: 1 ms counts (trials x bins) on the WIN1 grid. The counting window is a causal
    boxcar of `smooth` ms summed over all trials (reading a of the claims file; smooth=1 gives
    reading b). Returns (latency, +1/-1) or (nan, 0)."""
    c = np.concatenate([binsR, binsL]).sum(0)
    i0 = int(round(-WIN1[0] * 1000))
    base = c[i0 - base_ms:i0].sum() / base_ms * smooth  # expected count per window
    cs = np.convolve(c, np.ones(smooth))[: len(c)]
    seg = cs[i0: i0 + maxlag]
    base = max(base, 1e-6)
    up_p = stats.poisson.sf(seg - 1, base)      # P(X >= x)
    dn_p = stats.poisson.cdf(seg, base)         # P(X <= x)
    sig1 = np.nonzero((up_p < 0.001) | (dn_p < 0.001))[0]
    if len(sig1) == 0:
        return np.nan, 0
    k = sig1[0]
    sign = 1 if up_p[k] < 0.001 else -1
    p05 = up_p if sign > 0 else dn_p
    s05 = p05[: k + 1] < 0.05
    # last time in (T_go, T_p=0.001] at which the rate crosses the 0.05 level
    cross = np.nonzero(s05 & ~np.r_[False, s05[:-1]])[0]
    lat = cross[-1] + 1 if len(cross) else k + 1
    return float(lat), sign


# ---------- modes ----------

def unit_vec(v):
    n = np.linalg.norm(v)
    return v / n if n > 0 else v


def gram_schmidt(vs):
    out = []
    for v in vs:
        w = v.copy()
        for u in out:
            w = w - (w @ u) * u
        out.append(unit_vec(w))
    return out


def tb(win=WIN, dt=DT):
    nb = int(round((win[1] - win[0]) / dt))
    return win[0] + dt * (np.arange(nb) + 0.5)


def wmask(t, lo, hi):
    return (t > lo) & (t < hi)


# ---------- hierarchical bootstrap ----------

def hboot(df, value, groups, stat, n=1000, rng=None):
    """Hierarchical bootstrap over mice, sessions of each mouse, then trials of each session.

    df has columns mouse, session, `value` and the grouping column(s) used by `stat`, which takes
    the resampled frame and returns a number. Resampling of trials is within each session and
    within each level of `groups` (so each condition keeps its trials)."""
    mice = df.mouse.unique()
    by_m = {m: df[df.mouse == m].session.unique() for m in mice}
    cells = {}
    for (s, g), d in df.groupby(["session", groups]):
        cells.setdefault(s, []).append(d)
    out = np.empty(n)
    for i in range(n):
        parts = []
        for m in rng.choice(mice, len(mice)):
            ss = by_m[m]
            for s in rng.choice(ss, len(ss)):
                for d in cells.get(s, []):
                    parts.append(d.iloc[rng.integers(0, len(d), len(d))])
        out[i] = stat(pd.concat(parts))
    return out


def hboot_fast(arrs, stat, n=1000, rng=None):
    """Hierarchical bootstrap on nested lists: arrs[mouse][session] = dict(cond -> 1-D array).

    stat gets a dict(cond -> concatenated resampled array) and returns a number."""
    mice = list(arrs)
    out = np.empty(n)
    for i in range(n):
        acc = {}
        for mi in rng.integers(0, len(mice), len(mice)):
            sess = arrs[mice[mi]]
            for si in rng.integers(0, len(sess), len(sess)):
                for c, v in sess[si].items():
                    if len(v):
                        acc.setdefault(c, []).append(v[rng.integers(0, len(v), len(v))])
        out[i] = stat({c: np.concatenate(v) for c, v in acc.items()})
    return out


def auc(pos, neg):
    """Area under the ROC curve, P(pos > neg) + 0.5 P(tie)."""
    pos = np.asarray(pos)
    neg = np.asarray(neg)
    if len(pos) == 0 or len(neg) == 0:
        return np.nan
    r = stats.rankdata(np.r_[pos, neg])
    return (r[: len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))


# ---------- per-session processing of ALM sessions ----------

SEL_SEEDS = 5  # the claim's seed and the seed + 1000, 2000, 3000, 4000


def process_alm_session(meta, trials, units, seeds):
    """Reduce one ALM session to what the claims use.

    seeds: dict with the claim seeds used inside the loop, keys 'sel' (fig1-selective-neurons),
    'pool' (fig1f-selectivity-explained) and 'sess' (session-based split, the seed of the first
    session-based claim, figs1h-mode-angles). Each call makes its own generators from
    seed + crc of the session id, so that sessions do not depend on their order."""
    import zlib
    sid = meta["session"]
    off = zlib.crc32(sid.encode())
    good = trials.GoodTrials > 0
    cu = correct_unperturbed(trials)
    R = (cu & trials.right).values
    L = (cu & trials.left).values
    tlen = trial_length(units)
    t10 = tb()
    rows, pooled = [], []
    B10 = []
    # session split for the session-based analysis, made before the units are read
    g = np.random.default_rng(seeds["sess"] + off)
    iR, iL = np.nonzero(R)[0], np.nonzero(L)[0]
    define = np.zeros(len(trials), bool)
    define[g.choice(iR, len(iR) // 2, replace=False)] = True
    define[g.choice(iL, len(iL) // 2, replace=False)] = True
    ne = (~trials.early & good).values
    groups = {"defR": define & R, "defL": define & L}
    for k in sorted(trials.ptype.unique()):
        for side, sm in (("R", trials.right.values), ("L", trials.left.values)):
            groups[f"p{k}{side}"] = ne & (trials.ptype.values == k) & sm & ~define
            groups[f"p{k}{side}hit"] = groups[f"p{k}{side}"] & trials.hit.values
        if k == 2:
            groups["p2lick"] = ne & (trials.ptype.values == 2) & trials.lick_stimwin.values
            groups["p2nolick"] = ne & (trials.ptype.values == 2) & ~trials.lick_stimwin.values
    for u in units:
        r = dict(session=sid, mouse=meta["subject"], experiment=meta["experiment"],
                 uid=u["uid"], n_out=u["n_out"], max_trial=u["max_trial"], n_trials=len(trials), width=u["width"], ctype=u["ctype"], z=u["z"],
                 rate=mean_rate(trials, u, good, tlen), nR=int(R.sum()), nL=int(L.sum()))
        r["pyr"] = r["width"] > 0.5
        cdel = counts_in(trials, u, -0.6, 0.0)
        cres = counts_in(trials, u, 0.0, 0.6)
        # selectivity with 40 trials of each direction subsampled, five seeds
        if R.sum() >= 40 and L.sum() >= 40:
            iR, iL = np.nonzero(R)[0], np.nonzero(L)[0]
            for k in range(SEL_SEEDS):
                g = np.random.default_rng(seeds["sel"] + 1000 * k + off + u["uid"])
                sR = g.choice(iR, 40, replace=False)
                sL = g.choice(iL, 40, replace=False)
                r[f"pdel{k}"] = selectivity_p(cdel[sR], cdel[sL])
                r[f"pres{k}"] = selectivity_p(cres[sR], cres[sL])
                r[f"sdel{k}"] = np.sign(cdel[sR].mean() - cdel[sL].mean())
                r[f"sres{k}"] = np.sign(cres[sR].mean() - cres[sL].mean())
                if k == 0:
                    # Figure S1D windows: last 600 ms of delay, first 400 ms of response
                    c4 = counts_in(trials, u, 0.0, 0.4)
                    r["sres04"] = np.sign(c4[sR].mean() - c4[sL].mean())
                    b1 = binned(trials, u, WIN1, 0.001)
                    r["lat5"], r["latsign5"] = poisson_latency(b1[sR], b1[sL], 5)
                    r["lat1"], r["latsign1"] = poisson_latency(b1[sR], b1[sL], 1)
            # cell-pooled: 20 + 20 trials of each direction (fig1f), claim seed
            g = np.random.default_rng(seeds["pool"] + off + u["uid"])
            sR = g.choice(np.nonzero(R)[0], 40, replace=False)
            sL = g.choice(np.nonzero(L)[0], 40, replace=False)
            b1 = binned(trials, u, WIN1, 0.001) * 1000.0
            pre = counts_in(trials, u, -0.6, 0.0, align="SampleOnset") / 0.6
            sets = [sR[:20], sL[:20], sR[20:], sL[20:], sR, sL]
            pooled.append(dict(session=sid, mouse=meta["subject"], uid=u["uid"], pyr=r["pyr"],
                               psth=np.stack([b1[s].mean(0) for s in sets]).astype(np.float32),
                               base=np.array([pre[s].mean() for s in sets], np.float32)))
        # latency on all unperturbed correct trials (for cells of sessions with < 40 trials)
        b1 = binned(trials, u, WIN1, 0.001)
        r["latall5"], r["latallsign5"] = poisson_latency(b1[R], b1[L], 5)
        b10 = binned(trials, u) / DT
        r["cond"] = {k: b10[m].mean(0).astype(np.float32) for k, m in groups.items() if m.any()}
        r["ncond"] = {k: int(m.sum()) for k, m in groups.items()}
        # control against each manipulation, all outcomes pooled, early-lick trials excluded
        c0 = ne & (trials.ptype.values == 0)
        gr = counts_in(trials, u, 0.0, 0.1) - counts_in(trials, u, -0.1, 0.0)
        r["go_resp"] = {}
        for k in sorted(trials.ptype.unique()):
            ck = ne & (trials.ptype.values == k)
            r["go_resp"][int(k)] = gr[ck].mean() / 0.1
            if k in (0,):
                continue
            for lo, hi in ((0.0, 1.0), (0.0, 0.6), (-0.6, 0.0), (-0.6, 0.6)):
                c = counts_in(trials, u, lo, hi)
                r[f"p{k}_{lo}_{hi}"] = selectivity_p(c[c0], c[ck])
                r[f"d{k}_{lo}_{hi}"] = np.sign(c[ck].mean() - c[c0].mean())
                for side, sm in (("R", trials.right.values), ("L", trials.left.values)):
                    r[f"p{k}{side}_{lo}_{hi}"] = selectivity_p(c[c0 & sm], c[ck & sm])
                    r[f"d{k}{side}_{lo}_{hi}"] = np.sign(c[ck & sm].mean() - c[c0 & sm].mean())
        r["psthR10"] = b10[R].mean(0) if R.any() else np.full(len(t10), np.nan)
        r["psthL10"] = b10[L].mean(0) if L.any() else np.full(len(t10), np.nan)
        B10.append(b10)
        rows.append(r)
    sess = session_modes(meta, trials, rows, B10, define)
    return rows, pooled, sess


def session_modes(meta, trials, rows, B10, define):
    """Session-based modes: 50% of unperturbed correct trials of each direction define the
    directions, every other trial is projected; projections normalized as in the Methods."""
    t = tb()
    cu = correct_unperturbed(trials).values
    R = cu & trials.right.values
    L = cu & trials.left.values
    keep = [i for i, r in enumerate(rows) if r["pyr"] and r["rate"] >= 2]
    out = dict(session=meta["session"], mouse=meta["subject"], experiment=meta["experiment"],
               n_cells=len(keep), nR=int(R.sum()), nL=int(L.sum()))
    if len(keep) < 1 or R.sum() < 4 or L.sum() < 4:
        out["ok"] = False
        return out
    X = np.stack([B10[i] for i in keep], axis=2)  # trials x bins x cells
    dR, dL = np.nonzero(define & R)[0], np.nonzero(define & L)[0]
    mR, mL = X[dR].mean(0), X[dL].mean(0)
    w = mR - mL
    cdd_raw = w[wmask(t, -0.6, 0)].mean(0)
    cdr_raw = w[wmask(t, 0, 0.4)].mean(0)
    m = (mR + mL) / 2
    dgo = unit_vec(m[wmask(t, 0, 0.1)].mean(0) - m[wmask(t, -0.1, 0)].mean(0))
    cdd = unit_vec(cdd_raw)
    cdr = gram_schmidt([cdd, unit_vec(cdr_raw)])[1]
    out["angles"] = dict(
        dd_dr=np.arccos(np.clip(unit_vec(cdd_raw) @ unit_vec(cdr_raw), -1, 1)),
        go_dd=np.arccos(np.clip(dgo @ unit_vec(cdd_raw), -1, 1)),
        go_dr=np.arccos(np.clip(dgo @ unit_vec(cdr_raw), -1, 1)))
    P = np.stack([X @ cdd, X @ cdr, X @ dgo], axis=2)  # trials x bins x 3
    held = ~define
    hR, hL = held & R, held & L
    pre1, post1, post4 = wmask(t, -0.1, 0), wmask(t, 0, 0.1), wmask(t, 0, 0.4)
    # normalization from held-out unperturbed correct trials
    a0 = P[hL][:, pre1, 0].mean()
    a1 = P[hR][:, pre1, 0].mean()
    b0 = P[hL][:, post4, 1].mean()
    b1 = P[hR][:, post4, 1].mean()
    hc = hR | hL
    c0 = P[hc][:, pre1, 2].mean()
    c1 = P[hc][:, post1, 2].mean()
    N = np.empty_like(P)
    N[..., 0] = (P[..., 0] - a0) / (a1 - a0)
    N[..., 1] = (P[..., 1] - b0) / (b1 - b0)
    N[..., 2] = (P[..., 2] - c0) / (c1 - c0)
    # inclusion: (a) ranksum of held-out CD_delay projections in (T_go - 0.1, T_go);
    # (b) at least one neuron selective in that window (ranksum on all correct trials)
    pa = stats.ranksums(P[hR][:, pre1, 0].mean(1), P[hL][:, pre1, 0].mean(1)).pvalue
    cnt = X[:, pre1, :].sum(1)
    pb = min(selectivity_p(cnt[R, j], cnt[L, j]) for j in range(X.shape[2]))
    out.update(ok=True, p_incl_a=pa, p_incl_b=pb, held=held, proj=N.astype(np.float32),
               trials=trials.reset_index(drop=True), define=define)
    out["dirs"] = np.stack([cdd, cdr, dgo]).astype(np.float32)
    return out


# ---------- cell-pooled analysis (Figures 1F, 1G, S1I) ----------

def causal_boxcar(x, n=10, axis=-1):
    """Causal boxcar of n bins along the last axis (10 ms at 1 ms bins: Coding direction
    analysis, paragraph 3)."""
    c = np.cumsum(x, axis=axis, dtype=np.float64)
    out = c.copy()
    out[..., n:] = c[..., n:] - c[..., :-n]
    out[..., :n] = c[..., :n]
    div = np.minimum(np.arange(1, x.shape[-1] + 1), n)
    return (out / div).astype(np.float32)


def mode_latency(p, t, base=(-0.1, 0.0)):
    """5 SD then 2 SD latency (s) of a projection p on grid t (Coding direction analysis,
    paragraph 3); SD and mean from the baseline window."""
    b = (t > base[0]) & (t < base[1])
    mu, sd = p[b].mean(), p[b].std()
    if sd == 0:
        return np.nan
    post = np.nonzero(t > 0)[0]
    dev = np.abs(p - mu)
    over5 = post[dev[post] > 5 * sd]
    if len(over5) == 0:
        return np.nan
    k5 = over5[0]
    seg = np.arange(post[0], k5 + 1)
    above = dev[seg] > 2 * sd
    prev = dev[seg - 1] > 2 * sd
    cross = seg[above & ~prev]
    k = cross[-1] if len(cross) else k5
    return t[k]


def pooled_iteration(S, base, idx, t, what):
    """One subsample of cells. S: smoothed 1 ms rates, cells x 6 sets x time (sets defR, defL,
    projR, projL, allR, allL); base: pre-sample rate per set. Returns a dict of measures."""
    D = S[idx]
    Bs = base[idx]
    dR, dL = D[:, 0], D[:, 1]
    w = dR - dL
    m = (dR + dL) / 2
    cdd = unit_vec(w[:, (t > -0.6) & (t < 0)].mean(1))
    cdr_raw = unit_vec(w[:, (t > 0) & (t < 0.4)].mean(1))
    dgo_raw = unit_vec(m[:, (t > 0) & (t < 0.1)].mean(1) - m[:, (t > -0.1) & (t < 0)].mean(1))
    dramp = unit_vec(m[:, (t > -0.1) & (t < 0)].mean(1) - (Bs[:, 0] + Bs[:, 1]) / 2)
    Q = np.stack(gram_schmidt([cdd, cdr_raw, dgo_raw, dramp]))
    win = (t > -0.2) & (t < 0.2)
    out = {}
    if "sel" in what:
        for tr, (a, b) in (("held", (2, 3)), ("all", (4, 5))):
            s = (D[:, a] - D[:, b])[:, win]
            num = ((Q[:2] @ s) ** 2).sum(0)
            den = (s ** 2).sum(0)
            out[f"sel_{tr}_meanratio"] = np.mean(num / den)
            out[f"sel_{tr}_sumratio"] = num.sum() / den.sum()
    if "act" in what:
        xR = (D[:, 2] - Bs[:, 2:3])[:, win]
        xL = (D[:, 3] - Bs[:, 3:4])[:, win]
        for ty, xs in (("sum", (xR, xL)), ("avg", ((xR + xL) / 2,))):
            num = sum(((Q @ x) ** 2).sum(0) for x in xs)
            den = sum((x ** 2).sum(0) for x in xs)
            out[f"act_{ty}_meanratio"] = np.mean(num / den)
            out[f"act_{ty}_sumratio"] = num.sum() / den.sum()
    if "lat" in what:
        cdr = gram_schmidt([cdd, cdr_raw])[1]
        pg = dgo_raw @ ((D[:, 2] + D[:, 3]) / 2)
        pc = cdr @ (D[:, 2] - D[:, 3])
        out["lat_dgo_1ms"] = mode_latency(pg, t)
        out["lat_cdr_1ms"] = mode_latency(pc, t)
        t2 = t[: len(t) // 2 * 2].reshape(-1, 2).mean(1)
        r2 = lambda p: p[: len(p) // 2 * 2].reshape(-1, 2).mean(1)
        out["lat_dgo_2ms"] = mode_latency(r2(pg), t2)
        out["lat_cdr_2ms"] = mode_latency(r2(pc), t2)
    return out


def pooled_bootstrap(S, base, rng, what, n_iter=1000, n_cells=1000):
    t = WIN1[0] + 0.001 * (np.arange(S.shape[-1]) + 0.5)
    res = [pooled_iteration(S, base, rng.integers(0, len(S), n_cells), t, what) for _ in range(n_iter)]
    return pd.DataFrame(res)
