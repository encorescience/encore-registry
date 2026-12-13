"""Loading and measures for Patel, Kim et al. (2026) on dandiset 001454.

Where each parameter comes from:

- Lick bouts (`bouts`): two or more consecutive licks within 1 s, onset at the
  first lick (Methods, Lick microstructure analysis; claims file M1). Bout end
  is the last lick of the bout (claims file M1, a standard choice).
- Bouts for calcium analyses (`separated`): bouts separated by 3 s or more
  (Methods, Lick microstructure analysis; claims file M2). Reading "gap" counts
  the gap from the last lick of the previous bout to the onset, reading
  "onset" from onset to onset (M2).
- Mice with fewer than 50 licks at the alcohol bottle are excluded from
  calcium analyses (Methods, 2BC drinking; claims file M2).
- Z-score (`zscore_snippets`): z = (F(t) - F_m)/s.d. over a 3-s pre-bout
  baseline (Methods, Population-level mean response calculation; claims file
  M3), on the CNMF-E trace the files hold. A neuron's scalar response is its
  mean z from bout onset to 3 s (M3). Matching of bout counts across
  conditions: reading "random" (bouts drawn at random) or "first" (M3). A
  variant averages the random reading over many draws (`neuron_responses`).
- Responsive neurons: mean z at least +1.98 (excited) or at most -1.98
  (inhibited) (Methods; claims file M4); the Wilcoxon reading is a variant.
- Decoding (`decode`): claims file M5 and Methods, Pseudo-simultaneous
  population generation and decoding. T = 10,000 samples, five folds within
  each animal, majority class subsampled in training, linear SVM with C = 1
  (the library default, a standard choice named in M5). Features are
  standardised with the training population's mean and s.d. (a standard
  choice for a linear SVM; not stated in the paper).
- Excitability (`spike_counts`): action potentials per 500-ms step (Methods,
  Ex vivo whole-cell patch-clamp electrophysiology). Steps run from -120 pA in
  20-pA increments (Methods: "500-ms current injections from -120 to +500 pA in
  20-pA increments"); sweep i is taken as -120 + 20 i pA, the paper's protocol.
  The recorded steps of 11 cells are 2 to 3% larger (see the notebook). Spikes are upward
  crossings of 0 mV or of -20 mV (claims file M6, readings a and b).
- Post hoc tests across current steps: Sidak over the 26 steps (figure
  legends), with the pooled within-cell error (`pooled_step_tests`, as Prism
  does; Methods, Statistics) or with separate t-tests, both shown.
- Input resistance: steady-state voltage change to the -120 pA step divided by
  120 pA, over the last 100 ms or the last 50 ms of the step (claims file,
  supt1-male-input-resistance-up).
"""
import json
import urllib.request
import warnings

import h5py
import numpy as np
import pandas as pd
import remfile

DANDISET = "001454"
VERSION = "0.260911.2319"
API = "https://api.dandiarchive.org/api"
FS = 10.0  # imaging frame rate, Hz (file metadata, Methods: 10 Hz)
STEP_ON, STEP_OFF = 1313, 6313  # samples of the 500-ms step at 10 kHz (from the voltage traces)


def assets():
    """All assets of the pinned version, as a DataFrame with path, asset_id and size."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    rows = []
    while url:
        with urllib.request.urlopen(url) as r:
            page = json.load(r)
        rows += [dict(path=a["path"], asset_id=a["asset_id"], size=a["size"]) for a in page["results"]]
        url = page["next"]
    return pd.DataFrame(rows)


def s3_url(asset_id):
    req = urllib.request.Request(f"{API}/assets/{asset_id}/download/", method="HEAD")
    opener = urllib.request.build_opener(_NoRedirect)
    try:
        opener.open(req)
    except urllib.error.HTTPError as e:
        return e.headers["Location"]
    raise RuntimeError("no redirect for asset " + asset_id)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def open_asset(asset_id):
    """Stream an NWB file with remfile and h5py (no download to disk)."""
    return h5py.File(remfile.File(s3_url(asset_id)), "r")


def _s(x):
    return x.decode() if isinstance(x, bytes) else x


# ---------------------------------------------------------------- licks and bouts

def bouts(licks, ili=1.0):
    """Bouts of >= 2 licks with inter-lick intervals <= ili s. Returns (onset, end, n_licks) arrays."""
    licks = np.sort(np.asarray(licks, float))
    if len(licks) < 2:
        return np.zeros(0), np.zeros(0), np.zeros(0, int)
    brk = np.where(np.diff(licks) > ili)[0]
    starts = np.r_[0, brk + 1]
    stops = np.r_[brk, len(licks) - 1]
    n = stops - starts + 1
    keep = n >= 2
    return licks[starts[keep]], licks[stops[keep]], n[keep]


def separated(on, end, other_on=(), other_end=(), gap=3.0, reading="gap"):
    """Mask of bouts preceded by no other bout (of either liquid) within `gap` s.

    reading "gap": from the end of any earlier bout to this onset; "onset": onset to onset.
    """
    all_on = np.r_[on, other_on]
    all_end = np.r_[end, other_end]
    keep = np.ones(len(on), bool)
    for i, t in enumerate(on):
        prev = all_on < t
        if reading == "gap":
            d = t - all_end[prev]
        else:
            d = t - all_on[prev]
        keep[i] = not np.any(d < gap)
    return keep


# ---------------------------------------------------------------- imaging sessions

def read_session(asset_id, pre=5.0, post=10.0):
    """Read one cued-2BC imaging session, keeping only what the analyses need.

    Returns a dict with licks, trial codes and times, the trace length, and the
    trace itself as float32 (frames x neurons).
    """
    f = open_asset(asset_id)
    g = f["general"]
    lt = f["acquisition/LickTimes"]
    cs = f["stimulus/presentation/CS timestamps and type"]
    rr = f["processing/ophys/Fluorescence/RoiResponseSeries"]
    out = dict(
        subject=_s(g["subject/subject_id"][()]),
        cage_mouse=_s(g["subject/description"][()]),
        description=_s(f["session_description"][()]),
        location=_s(g["optophysiology/ImagingPlane/location"][()]),
        alc_on=lt["Etoh lick start timestamps/data"][:],
        wat_on=lt["Water lick start timestamps/data"][:],
        cs_t=cs["timestamps"][:],
        cs_type=cs["data"][:].astype(int),
        cs_comment=_s(cs.attrs.get("comments", "")),
        rate=float(rr["starting_time"].attrs["rate"]),
        t0=float(rr["starting_time"][()]),
        raw_frames=f["acquisition/OnePhotonSeries/data"].shape[0],
        seg_cols=tuple(_s(c) for c in f["processing/ophys/ImageSegmentation/PlaneSegmentation"].attrs["colnames"]),
        trace=rr["data"][:].astype(np.float32),
    )
    return out


def snippets(trace, onsets, pre=5.0, post=10.0, fs=FS):
    """Bout-aligned windows, shape (bouts, neurons, frames); NaN-free bouts only. Returns (snips, kept_index)."""
    a = int(round(pre * fs)); b = int(round(post * fs))
    idx = np.round(np.asarray(onsets) * fs).astype(int)
    ok = (idx - a >= 0) & (idx + b <= trace.shape[0])
    sn = np.stack([trace[i - a:i + b].T for i in idx[ok]]) if ok.any() else np.zeros((0, trace.shape[1], a + b), np.float32)
    return sn, np.where(ok)[0]


def zscore_snippets(sn, pre=5.0, base=3.0, fs=FS, session_sd=None, floor=0.01):
    """Z-score each bout window to its own pre-onset baseline of `base` s.

    A window whose baseline s.d. is below `floor` times the neuron's s.d. over the
    session has no defined z (flat stretches of non-negative CNMF-E traces give
    s.d. near 0 and z up to 1e20); it is set to NaN. This rule is this attempt's
    choice; the paper does not meet the case (see the notebook).
    """
    a = int(round(pre * fs)); nb = int(round(base * fs))
    bl = sn[:, :, a - nb:a]
    m = bl.mean(-1, keepdims=True); sd = bl.std(-1, ddof=1, keepdims=True)
    lim = 0 if session_sd is None else floor * np.asarray(session_sd)[None, :, None]
    sd = np.where(sd > lim, sd, np.nan)
    return (sn - m) / sd


def response_window(z, pre=5.0, t0=0.0, t1=3.0, fs=FS):
    """Mean z from t0 to t1 s after onset, per bout and neuron."""
    a = int(round(pre * fs))
    return np.nanmean(z[:, :, a + int(round(t0 * fs)):a + int(round(t1 * fs))], -1)


def matched(n_by_cond, rng=None, reading="random"):
    """Indices to keep per condition so that all conditions have the smallest count."""
    k = min(n_by_cond.values())
    out = {}
    for c, n in n_by_cond.items():
        if reading == "first":
            out[c] = np.arange(k)
        else:
            out[c] = np.sort(rng.choice(n, k, replace=False))
    return out


# ---------------------------------------------------------------- decoding

def decode(groups, rng, T=10000, k=5, chance=None, max_frames=None):
    """Pseudo-simultaneous population decoding of two labels (Methods; claims file M5).

    groups: list, one item per animal, each a dict {label: list of bout arrays (frames x neurons)}.
    chance: None, "train" (training labels shuffled) or "bouts" (bout labels shuffled before sampling).
    max_frames: None (every frame of the bout) or a number of frames from onset.
    Returns the test accuracy of each fold.
    """
    from sklearn.svm import LinearSVC
    folds = []
    for g in groups:
        bl = [(lab, b[:max_frames] if max_frames else b) for lab in (0, 1) for b in g[lab]]
        labs = np.array([x[0] for x in bl])
        if chance == "bouts":
            labs = rng.permutation(labs)
        fold_of = np.zeros(len(bl), int)
        for lab in (0, 1):
            ii = np.where(labs == lab)[0]
            ii = rng.permutation(ii)
            fold_of[ii] = np.arange(len(ii)) % k
        folds.append((bl, labs, fold_of))

    accs = []
    for f in range(k):
        Xs = {}
        for split in ("train", "test"):
            y = rng.integers(0, 2, T)
            cols = []
            for bl, labs, fold_of in folds:
                inpart = (fold_of != f) if split == "train" else (fold_of == f)
                pools = {}
                for lab in (0, 1):
                    ii = np.where(inpart & (labs == lab))[0]
                    pools[lab] = np.concatenate([bl[i][1] for i in ii], 0)
                col = np.empty((T, pools[0].shape[1]), np.float32)
                for lab in (0, 1):
                    m = y == lab
                    col[m] = pools[lab][rng.integers(0, pools[lab].shape[0], m.sum())]
                cols.append(col)
            Xs[split] = (np.concatenate(cols, 1), y)
        Xtr, ytr = Xs["train"]; Xte, yte = Xs["test"]
        # balance the training labels by subsampling the majority class
        n0, n1 = (ytr == 0).sum(), (ytr == 1).sum()
        keep = np.r_[rng.choice(np.where(ytr == 0)[0], min(n0, n1), replace=False),
                     rng.choice(np.where(ytr == 1)[0], min(n0, n1), replace=False)]
        Xtr, ytr = Xtr[keep], ytr[keep]
        if chance == "train":
            ytr = rng.permutation(ytr)
        mu = Xtr.mean(0); sd = Xtr.std(0); sd[sd == 0] = 1
        clf = LinearSVC(C=1.0, dual=False, max_iter=5000)
        clf.fit((Xtr - mu) / sd, ytr)
        accs.append(float((clf.predict((Xte - mu) / sd) == yte).mean()))
    return np.array(accs)


# ---------------------------------------------------------------- statistics

def mixed_anova(Y, groups):
    """Repeated-measures ANOVA with between-subject factors and one within factor.

    Y: (subjects, levels) array. groups: DataFrame of between factors, one row per subject.
    Returns a DataFrame of F tests: between effects against subjects within groups,
    within effects against level x subject within groups (sphericity assumed, as in Prism).
    """
    import statsmodels.formula.api as smf
    from statsmodels.stats.anova import anova_lm
    Y = np.asarray(Y, float)
    n, L = Y.shape
    facs = list(groups.columns)
    g = groups.reset_index(drop=True).astype(str)
    # between part, on subject means
    d = g.copy(); d["y"] = Y.mean(1)
    rhs = " * ".join(f"C({c}, Sum)" for c in facs)
    mb = smf.ols(f"y ~ {rhs}", d).fit()
    ab = anova_lm(mb, typ=3)
    rows = []
    res_df = ab.loc["Residual", "df"]; res_ss = ab.loc["Residual", "sum_sq"] * L
    for term in ab.index:
        if term in ("Intercept", "Residual"):
            continue
        ss = ab.loc[term, "sum_sq"] * L; df = ab.loc[term, "df"]
        F = (ss / df) / (res_ss / res_df)
        rows.append(dict(effect=term, df1=df, df2=res_df, F=F))
    # within part, on deviations from subject means
    D = Y - Y.mean(1, keepdims=True)
    long = pd.DataFrame({"y": D.ravel(), "lev": np.tile(np.arange(L), n).astype(str)})
    for c in facs:
        long[c] = np.repeat(g[c].values, L)
    mw = smf.ols(f"y ~ C(lev, Sum) * ({rhs})", long).fit()
    aw = anova_lm(mw, typ=3)
    err_df = (L - 1) * (n - len(d.groupby(facs)))
    err_ss = float(np.sum(mw.resid ** 2))
    for term in aw.index:
        if "lev" not in term:
            continue
        ss = aw.loc[term, "sum_sq"]; df = aw.loc[term, "df"]
        F = (ss / df) / (err_ss / err_df)
        rows.append(dict(effect=term, df1=df, df2=err_df, F=F))
    from scipy import stats
    out = pd.DataFrame(rows)
    out["p"] = stats.f.sf(out.F, out.df1, out.df2)
    return out


def sidak(p, m):
    return 1 - (1 - np.asarray(p)) ** m


def pooled_step_tests(Y, is_a):
    """Group difference at each level with the pooled within-cell error, two-sided p per level.

    Y: (subjects, levels); is_a: boolean mask of the first group. The error is
    the mixed ANOVA's subjects-within-groups and level x subjects-within-groups
    sums of squares pooled (the within-cell variance over all levels and
    groups), with their summed df. This is the textbook pooled-error comparison
    of groups at each level of a repeated factor, which Prism's Sidak tests use
    in place of separate t-tests (Methods, Statistics: "GraphPad Prism"); the
    exact df rule of Prism is not given in the paper, so this is a standard choice.
    """
    from scipy import stats
    Y = np.asarray(Y, float); a, b = Y[is_a], Y[~is_a]
    ss = ((a - a.mean(0)) ** 2).sum() + ((b - b.mean(0)) ** 2).sum()
    df = Y.shape[1] * (len(Y) - 2)
    se = np.sqrt(ss / df * (1 / len(a) + 1 / len(b)))
    t = (a.mean(0) - b.mean(0)) / se
    return 2 * stats.t.sf(np.abs(t), df)


# ---------------------------------------------------------------- patch clamp

def read_cell(asset_id):
    """Voltage sweeps (sweeps x samples, mV) and the recorded stimulus (pA) of one cell."""
    f = open_asset(asset_id)
    a = f["acquisition"][[k for k in f["acquisition"] if "data" in f["acquisition"][k]][0]]
    v = a["data"][:] * a["data"].attrs["conversion"] * 1e3
    sk = list(f["stimulus/presentation"].keys())[0]
    s = f["stimulus/presentation"][sk]
    i = s["data"][:] * s["data"].attrs["conversion"] * 1e12
    n = f["general/intracellular_ephys/intracellular_recordings/id"].shape[0]
    L = len(v) // n
    return v[:n * L].reshape(n, L), i[:n * L].reshape(n, L)


def spike_counts(V, thr=0.0, rearm=10.0):
    """Upward crossings of `thr` mV within the 500-ms step, per sweep.

    A crossing counts only when the voltage fell below thr - rearm mV since the
    last counted one, so that noise on a depolarised plateau is not counted
    (a standard hysteresis; the paper's Clampfit settings are not given).
    """
    w = V[:, STEP_ON:STEP_OFF]
    out = np.zeros(len(w), int)
    for k, x in enumerate(w):
        up = np.where((x[:-1] < thr) & (x[1:] >= thr))[0] + 1
        low = np.where(x < thr - rearm)[0]
        n, last = 0, -1
        for u in up:
            if last < 0 or np.any((low > last) & (low < u)):
                n += 1; last = u
        out[k] = n
    return out


def input_resistance(V, last_ms=100):
    """Steady-state response to the -120 pA step (sweep 0), in MOhm."""
    base = np.median(V[0, :STEP_ON - 100])
    ss = V[0, STEP_OFF - int(last_ms * 10):STEP_OFF].mean()
    return (base - ss) / 120.0 * 1e3


# ---------------------------------------------------------------- per-session measures

def trial_of(t, cs_t, access=61.0):
    """Index of the trial whose window [cue onset, cue onset + 3-s cue + 58-s access] holds t, or -1."""
    i = np.searchsorted(cs_t, t, side="right") - 1
    ok = (i >= 0) & (t - cs_t[np.clip(i, 0, None)] <= access)
    return np.where(ok, i, -1)


def session_measures(s, pre=5.0, post=10.0):
    """Reduce one session to bout tables and bout-aligned z-scored windows.

    Returns dict with
      bouts: DataFrame, one row per bout (liquid, onset, end, n_licks, trial, trial_type,
             sep_gap / sep_onset: separated by >= 3 s under the two M2 readings,
             dec: > 1 s long and >= 2 s from other bouts, for decoding (M5))
      z3, z5: (bouts, neurons, frames) z-scored windows with 3- and 5-s baselines
      cue3, cue5: the same around the 30 cue onsets
      dec_raw, dec_z: per bout, frames from onset to bout end (raw trace, and z with 3-s baseline)
    """
    rows = []
    for liq, lk in (("alc", s["alc_on"]), ("wat", s["wat_on"])):
        on, end, n = bouts(lk)
        for a, b, k in zip(on, end, n):
            rows.append(dict(liquid=liq, onset=a, end=b, n_licks=k))
    B = pd.DataFrame(rows, columns=["liquid", "onset", "end", "n_licks"]).sort_values("onset").reset_index(drop=True)
    on = B.onset.values; en = B.end.values
    for rd in ("gap", "onset"):
        B["sep_" + rd] = [separated(np.array([on[i]]), np.array([en[i]]), np.delete(on, i), np.delete(en, i), 3.0, rd)[0]
                          for i in range(len(B))]
    prev_end = np.r_[-np.inf, en[:-1]]; next_on = np.r_[on[1:], np.inf]
    B["dec"] = ((en - on) > 1.0) & ((on - prev_end) >= 2.0) & ((next_on - en) >= 2.0)
    B["trial"] = trial_of(on, s["cs_t"])
    B["trial_type"] = np.where(B.trial >= 0, s["cs_type"][np.clip(B.trial, 0, None)], 0)
    tr = s["trace"]
    sn, ok = snippets(tr, on, pre, post)
    B["has_window"] = False
    B.loc[ok, "has_window"] = True
    out = dict(bouts=B)
    ssd = tr.std(0)
    out["z3"] = zscore_snippets(sn, pre, 3.0, session_sd=ssd).astype(np.float32)
    out["z3_nofloor"] = zscore_snippets(sn, pre, 3.0).astype(np.float32)
    out["z5"] = zscore_snippets(sn, pre, 5.0, session_sd=ssd).astype(np.float32)
    cs, okc = snippets(tr, s["cs_t"], pre, post)
    out["cue3"] = zscore_snippets(cs, pre, 3.0, session_sd=ssd).astype(np.float32)
    out["cue5"] = zscore_snippets(cs, pre, 5.0, session_sd=ssd).astype(np.float32)
    dr, dz = [], []
    a = int(round(pre * FS))
    for j, i in enumerate(ok):
        if not B.dec.iloc[i]:
            dr.append(None); dz.append(None); continue
        i0 = int(round(on[i] * FS)); i1 = int(round(en[i] * FS)) + 1
        raw = tr[i0:i1]
        bl = tr[i0 - 30:i0]
        dr.append(raw.copy())
        bsd = bl.std(0, ddof=1)
        dz.append(((raw - bl.mean(0)) / np.where(bsd > 0.01 * ssd, bsd, np.nan)).astype(np.float32))
    out["dec_raw"] = dr; out["dec_z"] = dz
    out["n_neurons"] = tr.shape[1]; out["n_frames"] = tr.shape[0]
    return out


def neuron_responses(m, conds, rng=None, sep="sep_gap", match="random", zkey="z3", t0=0.0, t1=3.0, draws=1):
    """Per-neuron responses of one session to each condition (claims file M3).

    conds: {name: boolean Series over the session's bouts}. Only bouts separated
    per `sep` (M2) and with a full window are used; conditions are cut to the same
    number of bouts (`match`, M3 readings). With match "random" and draws > 1, the
    scalar response is the mean over that many random draws (a variant that
    removes the dependence on one draw; the traces are from the first draw).
    Returns ({name: (neurons,) mean z t0..t1}, {name: (neurons, frames) mean z
    trace}, {name: bouts used}) or None when a condition has no bout.
    """
    B = m["bouts"]
    pos = np.cumsum(B.has_window.values) - 1
    valid = (B.has_window & B[sep]).values
    idx = {c: np.where(np.asarray(mask) & valid)[0] for c, mask in conds.items()}
    if any(len(v) == 0 for v in idx.values()):
        return None
    keep = matched({c: len(v) for c, v in idx.items()}, rng, match)
    resp, trace, n = {}, {}, {}
    for c in conds:
        rows = idx[c][keep[c]]
        z = m[zkey][pos[rows]]
        with np.errstate(all="ignore"):
            import warnings
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                resp[c] = np.nanmean(response_window(z, t0=t0, t1=t1), 0)
                trace[c] = np.nanmean(z, 0)
        n[c] = len(rows)
    if match == "random" and draws > 1:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            rw = {c: response_window(m[zkey][pos[idx[c]]], t0=t0, t1=t1) for c in conds}
            acc = {c: [resp[c]] for c in conds}
            for _ in range(draws - 1):
                kk = matched({c: len(v) for c, v in idx.items()}, rng, "random")
                for c in conds:
                    acc[c].append(np.nanmean(rw[c][kk[c]], 0))
            resp = {c: np.nanmean(np.stack(acc[c]), 0) for c in conds}
    return resp, trace, n
