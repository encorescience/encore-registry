"""Loading and measures for Fiorilli et al. (2024) on EBRAINS dataset 10.25493/AM91-2D (v1).

The dataset holds one pickled neo 0.8 Block per session (``neo_<session>.pkl``). Current neo
cannot unpickle neo 0.8 objects, so :func:`load_session` uses an unpickler that replaces every
neo class with a plain record and keeps the arrays, then reduces the block to what the analyses
use: the spike trains with their annotations, the trial table, the event times, the noise epochs
and the frame times of the whisker tracking. Files are streamed from the archive into memory
(fsspec); nothing is written to disk.

Where each parameter comes from is said where it is defined.
"""
import io
import pickle
import zlib

import fsspec
import numpy as np
import pandas as pd

KG_ID = "d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094"
# The data proxy's /public/datasets/<kg_id> route answered 504 for every dataset during this
# attempt (2026-12-16); its bucket route serves the same objects anonymously (same names and
# ETags as the archive's listing), and is used here.
BASE = f"https://data-proxy.ebrains.eu/api/v1/buckets/d-{KG_ID}/hbp-data-002061"
VERSION = "v1"  # the only published version, DOI 10.25493/AM91-2D

AREAS = ["S1BF", "V2L", "PER", "HPC"]
# Area names in the files (tetrode_area) mapped to the paper's.
AREA_MAP = {"BR": "S1BF", "VIS": "V2L", "PER": "PER", "HPC": "HPC"}


def url(path):
    return f"{BASE}/{path}"


def list_files():
    import json
    import urllib.request
    with urllib.request.urlopen(f"https://data-proxy.ebrains.eu/api/v1/buckets/d-{KG_ID}?limit=500") as r:
        return json.load(r)["objects"]


def sessions():
    return pd.read_csv(url("data/sessions_df.csv"), index_col=0)


class _Obj:
    def __init__(self, *a, **k):
        self.args = a

    def __setstate__(self, st):
        self.state = st


class _Rec:
    def __init__(self, kind, args):
        self.kind = kind
        self.args = args

    def __setstate__(self, st):
        self.state = st


class _AD(dict):
    def __setstate__(self, st):
        self.state = st


class _Unpickler(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod.startswith("neo"):
            if name.startswith("_new_"):
                return lambda *a: _Rec(name, a)
            if name == "ArrayDict":
                return _AD
            return type(name, (_Obj,), {})
        return super().find_class(mod, name)


def _mag(q):
    return np.asarray(getattr(q, "magnitude", q), dtype=float)


def load_session(sid):
    """Stream neo_<sid>.pkl and reduce it to plain arrays and tables.

    Argument order of the neo 0.8 reconstructors: _new_event(cls, times, labels, units, name,
    file_origin, description, array_annotations, annotations, segment); _new_spiketrain(cls,
    signal, t_stop, units, dtype, copy, sampling_rate, t_start, waveforms, left_sweep, name,
    file_origin, description, array_annotations, annotations, ...); _new_epoch(cls, times,
    durations, labels, units, name, ...); _new_IrregularlySampledSignal(cls, times, signal,
    units, time_units, dtype, copy, name, ...)."""
    with fsspec.open(url(f"data/neo_{sid}.pkl"), "rb", block_size=2**24) as f:
        raw = f.read()
    blk = _Unpickler(io.BytesIO(raw)).load()
    del raw
    ann = blk.state["annotations"]
    seg = blk.state["segments"][0].state
    out = {"sid": sid, "rat": sid.split("_")[0], "block_annotations": {
        k: ann[k] for k in ("dataset_version", "unit_criteria", "eventnames", "trial_metanames") if k in ann}}
    # units
    units = []
    for sp in seg["spiketrains"]:
        a = sp.args
        d = {k: v for k, v in a[14].items() if np.ndim(v) == 0}
        d["t_stop"] = float(_mag(a[2]))
        d["t_start"] = float(_mag(a[7]))
        d["spike_units"] = str(getattr(a[3], "dimensionality", a[3]))
        d["spikes"] = np.asarray(a[1], dtype=float) * float(_mag(a[3]))
        units.append(d)
    out["units"] = units
    # events
    ev, raw_ev = {}, []
    for r in seg["events"]:
        a = r.args
        name = a[4]
        ann_e = a[8] or {}
        if ann_e.get("type") in ("meta", "tracker", "align") or name in ("trial_meta", "touch", "touch_L", "touch_R"):
            ev[name] = (np.asarray(a[1], dtype=float) * float(_mag(a[3])), np.asarray(a[2]).astype(str),
                        dict(a[7] or {}), a[8], a[6])
        else:
            raw_ev.append({"name": name, "times": np.asarray(a[1], dtype=float) * float(_mag(a[3])),
                           **{k: ann_e.get(k) for k in ("hex", "valid", "state", "port")}})
    out["raw_events"] = raw_ev
    tm_t, tm_l, tm_aa, _, _ = ev["trial_meta"]
    trials = pd.DataFrame({k: np.asarray(v) for k, v in tm_aa.items()
                           if np.ndim(v) == 1 and len(v) == len(tm_l)}, index=tm_l)
    trials["trial_meta_time"] = tm_t
    for name, (t, lab, _, _, _) in ev.items():
        if name in ("trial_meta", "touch", "touch_L", "touch_R") or name.endswith("_align"):
            continue
        s = pd.Series(t, index=lab)
        s = s[~s.index.duplicated(keep="first")]
        trials[name] = s.reindex(trials.index).to_numpy()
        trials[name + "_n"] = pd.Series(lab).value_counts().reindex(trials.index).fillna(0).to_numpy()
    out["trials"] = trials
    out["touch"] = {n: (ev[n][0], ev[n][1]) for n in ("touch", "touch_L", "touch_R") if n in ev}
    out["touch_desc"] = ev["touch"][4] if "touch" in ev else None
    # noise epochs
    out["noise_epochs"] = None
    for r in seg["epochs"]:
        if r.args[5] == "noise_epochs":
            t = _mag(r.args[1])
            out["noise_epochs"] = np.c_[t, t + _mag(r.args[2])]
    # video frame times of the whisker tracking
    for r in seg["irregularlysampledsignals"]:
        if r.args[7] == "whisker_angles":
            out["frame_times"] = _mag(r.args[1]) * 1.0
            out["frame_trial"] = np.asarray(r.args[11]["trial_id"]).astype(str)
    return out


def seed(paper_claim):
    """The protocol's seed for a claim: zlib.crc32(b"<paper key>/<claim id>")."""
    return zlib.crc32(paper_claim.encode())


# ---------------------------------------------------------------------------------------------
# Areas and units
# ---------------------------------------------------------------------------------------------

def unit_area(u, rat):
    """The paper's area of a unit, from the files' labels.

    rat-14 and rat-26 carry `tetrode_area` (BR, VIS, PRH, HPC). rat-16 has no `tetrode_area` but an
    `area` per unit (BR, V2, PR, CA1, CA3, DG and areas outside the paper's four: CA1 Ventral,
    HC_DV, LEC, TEA, MTPa, which are left out). rat-27 has `tetrode_area` 'unkown' for most units;
    for those the tetrode name (Barrel, Visual/vis, per/peri, Hipc) is used, an assumption (the
    only label the files hold; see the notebook's finding). HPC is kept only for rat-14 and rat-16:
    the paper recorded HPC "In 2 of these animals" (Results, Behavioral results and multi-area
    electrophysiology, paragraph 2) and Table S1 gives 0 HPC units for two rats.
    Returns (area or None, subregion or None, source of the label)."""
    ta = u.get("tetrode_area")
    ar = u.get("area")
    tet = str(u.get("tetrode", ""))
    sub = None
    if ta in AREA_MAP:
        area, src = AREA_MAP[ta], "tetrode_area"
    elif ta is None and ar is not None:
        m = {"BR": "S1BF", "V2": "V2L", "PR": "PER", "CA1": "HPC", "CA3": "HPC", "DG": "HPC"}
        area, src = m.get(ar), "area"
        if ar in ("CA1", "CA3", "DG"):
            sub = ar
    else:
        low = tet.lower()
        area = ("S1BF" if low.startswith("barrel") else "V2L" if low.startswith(("visual", "vis"))
                else "PER" if low.startswith("per") else "HPC" if low.startswith(("hpc", "hipc")) else None)
        src = "tetrode name"
    if area == "HPC" and rat not in ("rat-14", "rat-16"):
        area = None
    return area, sub, src


def isi_violation_fraction(spikes, refractory=0.0012):
    """Fraction of inter-spike intervals shorter than the 1.2 ms refractory period
    (Methods, Surgical procedures and electrophysiology: "less than 0.5% of spikes in a 1.2 ms
    refractory period")."""
    if len(spikes) < 2:
        return np.nan
    return float(np.mean(np.diff(np.sort(spikes)) < refractory))


# ---------------------------------------------------------------------------------------------
# Firing rates
# ---------------------------------------------------------------------------------------------

DT = 0.01  # 10 ms step of the convolved rate (Methods: "sigma 100 ms, step 10 ms")
SIGMA = 0.1  # alpha kernel sigma (Methods)


def alpha_kernel(sigma=SIGMA, dt=DT):
    """Alpha kernel as defined in elephant (tau = sigma / sqrt(2), k(t) = t/tau^2 exp(-t/tau)),
    centred on its median as elephant's instantaneous_rate does by default. The paper names an
    alpha kernel with sigma 100 ms and step 10 ms (Methods); the centring is elephant's default,
    a standard choice."""
    tau = sigma / np.sqrt(2)
    t = np.arange(0, 10 * tau + dt, dt)
    k = t / tau**2 * np.exp(-t / tau)
    k = k / k.sum()
    med = np.searchsorted(np.cumsum(k), 0.5)
    return k, med


def rates_aligned(spikes, centers, t0, t1, dt=DT, pad=1.0):
    """Convolved firing rate (Hz) of one unit at times centers + [t0, t1) in steps of dt.
    Returns (n_trials, n_bins)."""
    k, med = alpha_kernel(dt=dt)
    nb = int(round((t1 - t0) / dt))
    npad = int(round(pad / dt))
    edges = np.arange(-npad, nb + npad + 1) * dt + t0
    out = np.empty((len(centers), nb))
    for i, c in enumerate(centers):
        lo, hi = np.searchsorted(spikes, [c + edges[0], c + edges[-1]])
        h, _ = np.histogram(spikes[lo:hi] - c, edges)
        r = np.convolve(h, k)[med: med + len(h)] / dt
        out[i] = r[npad: npad + nb]
    return out


def counts_in(spikes, starts, ends):
    """Spike counts in [starts, ends) per trial."""
    return np.searchsorted(spikes, ends) - np.searchsorted(spikes, starts)


def warped_rates(spikes, anchors, med, grid_rel, dt=DT):
    """Linearly time-warped rate. anchors: (n_trials, k) event times per trial (increasing);
    med: (k,) median times of the anchors relative to the first; grid_rel: times on the warped axis
    (relative to the first anchor). Each warped time is mapped to real time piecewise-linearly
    between anchors, and outside them shifted with the nearest anchor (Results, Tactile and visual
    stimulation, paragraph 1; Fig. 2c legend)."""
    lo = grid_rel.min() + min(0, (anchors[:, 0][:, None] - anchors).min()) - 1
    out = np.empty((len(anchors), len(grid_rel)))
    span0 = min(grid_rel.min(), 0) - 0.5
    span1 = max(grid_rel.max(), med[-1]) + 0.5
    for i, a in enumerate(anchors):
        rel = a - a[0]
        real = np.interp(grid_rel, med, rel, left=np.nan, right=np.nan)
        left = grid_rel < med[0]
        right = grid_rel > med[-1]
        real[left] = grid_rel[left] - med[0] + rel[0]
        real[right] = grid_rel[right] - med[-1] + rel[-1]
        t_lo, t_hi = real.min() - 1.0, real.max() + 1.0
        r = rates_aligned(spikes, [a[0]], t_lo, t_hi, dt=dt / 2)[0]
        tt = t_lo + (np.arange(len(r)) + 0.5) * dt / 2
        out[i] = np.interp(real, tt, r)
    return out


# ---------------------------------------------------------------------------------------------
# Statistics
# ---------------------------------------------------------------------------------------------

def ztest_prop(k, n, p0, bonf=1):
    """One-sided z-test of a proportion against p0 with the observed proportion in the standard
    error, as the claims file's header derives from Fig. 10g (Z = 3.285 for 18 of 23 against 0.5);
    p is the upper-tail p times the family size, uncapped, as the paper prints it."""
    from scipy.stats import norm
    p = np.asarray(k, float) / n
    inner = (p > 0) & (p < 1)
    # at 0 or 1 the observed-proportion SE is 0; the null SE is used there
    se = np.where(inner, np.sqrt(np.clip(p * (1 - p), 1e-12, None) / n), np.sqrt(p0 * (1 - p0) / n))
    z = (p - p0) / se
    return z, norm.sf(z) * bonf


def auroc(x, y):
    """AUROC of x (positives) against y, from ranks (ties averaged)."""
    from scipy.stats import rankdata
    r = rankdata(np.r_[x, y])
    n1, n0 = len(x), len(y)
    return (r[:n1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


def auroc_perm(vals, labels, n_perm, rng):
    """AUROC of vals[labels == 1] against vals[labels == 0], and its surrogate distribution from
    n_perm permutations of the labels. vals may be (n,) or (n, k) for k measures sharing labels.
    Returns (auc (k,), surrogates (n_perm, k))."""
    from scipy.stats import rankdata
    v = np.asarray(vals, float)
    if v.ndim == 1:
        v = v[:, None]
    r = rankdata(v, axis=0)
    lab = np.asarray(labels).astype(bool)
    n1, n0 = lab.sum(), (~lab).sum()
    auc = (r[lab].sum(0) - n1 * (n1 + 1) / 2) / (n1 * n0)
    P = np.array([rng.permutation(lab) for _ in range(n_perm)], dtype=float)
    sur = (P @ r - n1 * (n1 + 1) / 2) / (n1 * n0)
    return auc, sur


def poisson_glm_batch(X, Y, n_iter=25, ridge=1e-8, tol=1e-6):
    """Poisson GLM with log link, fitted by IRLS to every column of Y at once (one fit per time
    point, Methods, Generalized linear model). X: (n, p) with an intercept column; Y: (n, T)
    non-negative. Returns coefficients (T, p), Wald z (T, p) and deviance (T,). Columns with no
    activity get NaN; columns still moving after n_iter iterations are flagged in the returned
    `converged` attribute of the function (see notebook)."""
    n, p = X.shape
    T = Y.shape[1]
    XX = (X[:, :, None] * X[:, None, :]).reshape(n, p * p)
    ym = Y.mean(0)
    B = np.zeros((T, p))
    B[:, 0] = np.log(np.maximum(ym, 1e-3))
    active = np.ones(T, bool)
    for _ in range(n_iter):
        Ba = B[active]
        eta = np.clip(X @ Ba.T, -30, 30)
        mu = np.exp(eta)
        z = eta + (Y[:, active] - mu) / mu
        XtWX = (XX.T @ mu).T.reshape(-1, p, p) + ridge * np.eye(p)
        XtWz = (X.T @ (mu * z)).T
        Bn = np.linalg.solve(XtWX, XtWz[..., None])[..., 0]
        moved = np.max(np.abs(Bn - Ba), axis=1)
        B[active] = Bn
        idx = np.nonzero(active)[0]
        active[idx[moved < tol]] = False
        if not active.any():
            break
    poisson_glm_batch.converged = ~active
    eta = np.clip(X @ B.T, -30, 30)
    mu = np.exp(eta)
    XtWX = (XX.T @ mu).T.reshape(-1, p, p) + ridge * np.eye(p)
    cov = np.linalg.inv(XtWX)
    se = np.sqrt(np.maximum(np.einsum("tpp->tp", cov), 1e-300))
    with np.errstate(divide="ignore", invalid="ignore"):
        dev = 2 * np.sum(np.where(Y > 0, Y * np.log(np.where(Y > 0, Y, 1) / mu), 0) - (Y - mu), axis=0)
    zw = B / se
    bad = ym <= 0
    B[bad], zw[bad], dev[bad] = np.nan, np.nan, np.nan
    return B, zw, dev


def glm_pvalues(X, Y, col, test="wald"):
    """p values over time of predictor `col`: (a) the Wald z of its coefficient, (b) the
    likelihood-ratio comparison of the full fit with a fit without it (the claims file's two
    readings of "a Z-statistic against a fit without that predictor"). Two-sided.
    Returns (coef (T,), z (T,), p (T,))."""
    from scipy.stats import norm, chi2
    B, zw, dev = poisson_glm_batch(X, Y)
    if test == "wald":
        return B[:, col], zw[:, col], 2 * norm.sf(np.abs(zw[:, col]))
    keep = [j for j in range(X.shape[1]) if j != col]
    _, _, dev0 = poisson_glm_batch(X[:, keep], Y)
    lr = np.maximum(dev0 - dev, 0)
    z = np.sign(B[:, col]) * np.sqrt(lr)
    return B[:, col], z, chi2.sf(lr, 1)


def bh(p, alpha=0.05):
    """Benjamini-Hochberg over a vector of p values (NaN ignored); returns the significant mask."""
    p = np.asarray(p, float)
    ok = ~np.isnan(p)
    out = np.zeros(len(p), bool)
    q = p[ok]
    if len(q) == 0:
        return out
    o = np.argsort(q)
    thr = alpha * np.arange(1, len(q) + 1) / len(q)
    below = q[o] <= thr
    if below.any():
        kmax = np.max(np.nonzero(below)[0])
        sig = np.zeros(len(q), bool)
        sig[o[: kmax + 1]] = True
        out[np.nonzero(ok)[0]] = sig
    return out


# ---------------------------------------------------------------------------------------------
# Whole dataset
# ---------------------------------------------------------------------------------------------

MODALITY = {"V": "V", "T": "T", "M": "VT", "P": "catch"}  # trial_meta codes; checked in the notebook


def prepare(data):
    """Unit table, spike trains and trial tables from the loaded sessions.

    Single units follow the Methods (Surgical procedures and electrophysiology): fewer than 0.5% of
    ISIs under 1.2 ms, isolation distance above 5 (the files' `isolation_distance`), and a mean
    rate above 0.5 Hz from 8 s before to 5 s after the NPR (`poke`), over the session's trials
    with a poke."""
    rows, spikes = [], []
    trials = {}
    for sid, d in data.items():
        T = d["trials"]
        T = T[~T.index.str.contains("xxx")].copy()
        T["mod"] = T["modality"].map(MODALITY)
        T["correct"] = T["correct"].astype(int)
        T["object"] = T["object"].astype(int)
        T["sid"] = sid
        trials[sid] = T
        pokes = T["poke"].dropna().to_numpy()
        for u in d["units"]:
            sp = np.sort(u["spikes"])
            area, sub, src = unit_area(u, d["rat"])
            c = counts_in(sp, pokes - 8, pokes + 5)
            rate_npr = c.sum() / (13.0 * len(pokes)) if len(pokes) else np.nan
            rows.append(dict(sid=sid, rat=d["rat"], unitid=u.get("unitid"), tetrode=u.get("tetrode"),
                             tetrode_area=u.get("tetrode_area"), area_label=u.get("area"), area=area,
                             subregion=sub, area_source=src, n_spikes=len(sp),
                             isi_viol=isi_violation_fraction(sp), iso=u.get("isolation_distance"),
                             sq_iso=u.get("sq_iso_dist"), rate_npr=rate_npr,
                             good_unit=u.get("good_unit"), cluster_group=u.get("cluster_group"),
                             idx=len(spikes)))
            spikes.append(sp)
    U = pd.DataFrame(rows)
    U["single"] = (U.isi_viol < 0.005) & (U.iso > 5) & (U.rate_npr > 0.5)
    # Variant B of the areas: rat-27's units on tetrodes named per/peri, whose tetrode_area is
    # 'unkown', counted as V2L, as Table S1 suggests (see the notebook's finding).
    U["area_alt"] = U.area.where(~((U.rat == "rat-27") & (U.area_source == "tetrode name") & (U.area == "PER")), "V2L")
    return U, spikes, trials


def load_all(sids=None, verbose=True):
    """Stream every session (about 5.5 GB of pickles, a few minutes) and keep the reduced data."""
    import time
    S = sessions()
    out = {}
    for sid in (sids if sids is not None else S.index):
        t = time.time()
        out[sid] = load_session(sid)
        if verbose:
            print(f"{sid}: {len(out[sid]['units'])} units, {len(out[sid]['trials'])} trials, {time.time() - t:.0f} s")
    return out


def glm_perm_pvalues(X, Y, col, n_shuffle, rng):
    """Reading (c) of the GLM test, from the Methods (Generalized linear model): "Statistical
    significance of a predictor at a given time point was determined with Z-statistics by
    comparing the explained variance against a model fit in which the tested predictor had no
    relation to the firing rates". The explained variance (R2 of fitted against actual rates) of
    the full fit at each time point is compared with its distribution over n_shuffle fits in which
    the tested predictor's trial labels are permuted: Z = (R2 - mean) / sd, one-sided p from the
    normal. Also the empirical permutation p, (1 + number of surrogates at or above R2) /
    (n_shuffle + 1), a variant that does not assume the surrogates are normal. The permutations
    are those of `rng` (a generator, or an (n_shuffle, n) array of index permutations).
    Returns (coef (T,), Z (T,), p (T,), empirical p (T,))."""
    from scipy.stats import norm

    def r2(Xm):
        B, _, _ = poisson_glm_batch(Xm, Y)
        mu = np.exp(np.clip(Xm @ B.T, -30, 30))
        ss = ((Y - Y.mean(0)) ** 2).sum(0)
        with np.errstate(divide="ignore", invalid="ignore"):
            return B, 1 - ((Y - mu) ** 2).sum(0) / ss

    B, r_full = r2(X)
    sur = []
    perms = rng if isinstance(rng, np.ndarray) else [rng.permutation(len(X)) for _ in range(n_shuffle)]
    for pm in perms:
        Xs = X.copy()
        Xs[:, col] = X[pm, col]
        sur.append(r2(Xs)[1])
    sur = np.array(sur)
    with np.errstate(divide="ignore", invalid="ignore"):
        z = (r_full - sur.mean(0)) / sur.std(0, ddof=1)
    p = norm.sf(z)
    p[~np.isfinite(z)] = np.nan
    p_emp = (1 + (sur >= r_full).sum(0)) / (len(sur) + 1)
    p_emp[~np.isfinite(r_full)] = np.nan
    return B[:, col], z, p, p_emp


def _perm_job(job):
    X, Y, cols, perms = job
    out = []
    for col in cols:
        c, z, p, pe = glm_perm_pvalues(X, Y, col, len(perms), perms)
        out.append((c.astype(np.float32), p.astype(np.float32), pe.astype(np.float32)))
    return out


def glm_perm_many(jobs, n_proc=4):
    """Runs glm_perm_pvalues over many units in parallel processes, one thread each.
    jobs: list of (X, Y, cols, perms), perms an (n_shuffle, n_trials) array of trial permutations
    drawn in the notebook from the claim's generator, so that the result does not depend on the
    number of processes. Returns, per job, a list of (coef, p, empirical p) per tested column."""
    import multiprocessing as mp
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        with mp.get_context("fork").Pool(n_proc) as pool:
            return pool.map(_perm_job, jobs, chunksize=4)


# ---------------------------------------------------------------------------------------------
# Touches and licks
# ---------------------------------------------------------------------------------------------

FRAME_GAP = 0.0021  # touch frames 2 ms apart (500 frames/s, Methods, Apparatus) belong to one epoch


def touch_epochs(d):
    """Onsets of touch epochs (runs of consecutive touch frames, left and right combined) with
    their trial ids. The files' `touch` event holds one time per video frame with a touch."""
    t, lab = d["touch"]["touch"]
    o = np.argsort(t)
    t, lab = t[o], lab[o]
    new = np.r_[True, np.diff(t) > FRAME_GAP]
    return t, lab, new


def touches_per_trial(d, T):
    """Number of touch epochs, first and last touch frame between sample start and retraction."""
    tt, tl, new = touch_epochs(d)
    n, first, last = [], [], []
    for tid, r in T.iterrows():
        m = (tl == tid) & (tt >= r.sample_start) & (tt < r.retraction)
        n.append(int((m & new).sum()))
        first.append(tt[m].min() if m.any() else np.nan)
        last.append(tt[m].max() if m.any() else np.nan)
    return np.array(n), np.array(first), np.array(last)


def touch_onsets(d, post_min=0.6, pre_max=0.3, w=0.05):
    """Touch onsets of Fig. 4d and e (Methods, Light and touch onset modulation indices): onsets
    of left and right whisker touches combined, with at least 60% of video frames in the next
    50 ms showing a touch and at most 30% in the previous 50 ms."""
    tt = np.unique(np.round(np.r_[d["touch"]["touch_L"][0], d["touch"]["touch_R"][0]], 4))
    ft = np.sort(d["frame_times"])
    isT = np.isin(np.round(ft, 4), tt)
    cs = np.r_[0, np.cumsum(isT)]
    on = []
    for i in np.nonzero(isT & np.r_[True, ~isT[:-1]])[0]:
        t = ft[i]
        a, b = np.searchsorted(ft, [t, t + w])
        c, e = np.searchsorted(ft, [t - w, t])
        if b - a < 5 or e - c < 5:  # fewer than 5 tracked frames in a window: no video there
            continue
        if (cs[b] - cs[a]) / (b - a) >= post_min and (cs[e] - cs[c]) / (e - c) <= pre_max:
            on.append(t)
    return np.array(on), float(np.isin(tt, np.round(ft, 4)).mean())


def licks(d):
    """Lick times: onsets of the lick beam break (`lick_L`, `lick_R` with state 'broken'), from
    the channels marked valid. Returns dict side -> times."""
    out = {}
    for e in d["raw_events"]:
        if e["name"] in ("lick_L", "lick_R") and e["valid"] and e["state"] == "broken":
            out[e["name"][-1]] = np.sort(e["times"])
    return out


# ---------------------------------------------------------------------------------------------
# Sensory modulation (Methods, Light and touch onset modulation indices)
# ---------------------------------------------------------------------------------------------

EXCLUDE_NOISE = False  # set by the notebook for the variant without the noise trials of Io.py


def sampling_trials(trials, data, sid):
    """V, T and VT trials of a session with sample start and retraction, with their touches.
    With EXCLUDE_NOISE, trials flagged `noise_trial` (the rule of the dataset's code/Io.py: over
    0.1 s of noise epochs between sample start and poke, or over 5 s from one to the other) are left
    out; the paper does not mention such an exclusion, so it is a variant."""
    T = trials[sid]
    T = T[T["mod"].isin(["V", "T", "VT"]) & T.sample_start.notna() & T.retraction.notna()].copy()
    if EXCLUDE_NOISE and "noise_trial" in T:
        T = T[~T.noise_trial.astype(bool)]
    n, first, last = touches_per_trial(data[sid], T)
    T["n_touch"], T["first_touch"], T["last_touch"] = n, first, last
    return T


def modulation(S, spikes, trials, data, measure, contrasts, n_perm, rng, sided="one"):
    """Per unit, AUROC of a trial measure between two trial types, against n_perm permutations of
    the trial-type labels. measure(T, sp) -> (values (n,), keep mask (n,)). contrasts: list of
    (a, b), AUROC of a against b. One-sided: significant when above the 95th percentile of the
    surrogates; two-sided: -1 below the 2.5th, +1 above the 97.5th percentile, else 0.
    Returns a DataFrame indexed like S with one column per contrast, and the surrogate false-positive
    rate per contrast (the fraction of surrogates beyond the bound, averaged over units)."""
    out, fp = {}, {}
    for sid, g in S.groupby("sid"):
        T = sampling_trials(trials, data, sid)
        mod = T["mod"].to_numpy()
        for i, u in g.iterrows():
            v, keep = measure(T, spikes[u.idx])
            for a, b in contrasts:
                m = np.isin(mod, [a, b]) & keep
                key = f"{a}>{b}" if sided == "one" else f"{a}~{b}"
                if (mod[m] == a).sum() < 2 or (mod[m] == b).sum() < 2:
                    out[(i, key)] = np.nan
                    continue
                auc, sur = auroc_perm(v[m], mod[m] == a, n_perm, rng)
                s = sur[:, 0]
                if sided == "one":
                    hi = np.percentile(s, 95)
                    out[(i, key)] = float(auc[0] > hi)
                    fp.setdefault(key, []).append(np.mean(s > hi))
                else:
                    lo, hi = np.percentile(s, [2.5, 97.5])
                    out[(i, key)] = -1.0 if auc[0] < lo else (1.0 if auc[0] > hi else 0.0)
                    fp.setdefault(key, []).append(np.mean((s < lo) | (s > hi)))
    R = pd.Series(out).unstack()
    return R.reindex(S.index), {k: float(np.mean(v)) for k, v in fp.items()}


def light_count(T, sp):
    """Spike count in the 200 ms after the start of sampling (light onset), reading (a)."""
    ss = T.sample_start.to_numpy()
    return counts_in(sp, ss, ss + 0.2).astype(float), np.ones(len(T), bool)


def light_conv(T, sp):
    """Mean convolved rate over the 200 ms after the start of sampling, reading (b)."""
    return rates_aligned(sp, T.sample_start.to_numpy(), 0, 0.2).mean(1), np.ones(len(T), bool)


def light_onset(T):
    """Light onset per trial: `visual_start` in VT trials, which in this dataset follows the start of
    sampling by 0 to 0.73 s (notebook, data check), and the start of sampling in V and T trials (in
    V trials the two coincide). The Fig. 3 legend says "Multisensory trials are aligned to the light
    onset" and that the values were measured "during the first 0.2 s after the light onset"."""
    vs = T.visual_start.to_numpy()
    return np.where((T["mod"].to_numpy() == "VT") & np.isfinite(vs), vs, T.sample_start.to_numpy())


def light_count_onset(T, sp):
    """Spike count in the 200 ms after the light onset (light_onset), reading (a) with VT trials
    aligned on the light."""
    on = light_onset(T)
    return counts_in(sp, on, on + 0.2).astype(float), np.ones(len(T), bool)


def light_conv_onset(T, sp):
    """Mean convolved rate in the 200 ms after the light onset (light_onset), reading (b) with VT
    trials aligned on the light."""
    return rates_aligned(sp, light_onset(T), 0, 0.2).mean(1), np.ones(len(T), bool)


def touch_window_a(T, sp):
    """Rate from the first to the last touch (Methods), the sampling epoch for V trials; T and VT
    trials with fewer than 3 touches left out (Methods)."""
    mod = T["mod"].to_numpy()
    w0 = np.where(mod == "V", T.sample_start, T.first_touch)
    w1 = np.where(mod == "V", T.retraction, T.last_touch)
    keep = (mod == "V") | (T.n_touch.to_numpy() >= 3)
    dur = np.maximum(w1 - w0, DT)
    keep &= np.isfinite(dur)
    return np.where(keep, counts_in(sp, np.nan_to_num(w0), np.nan_to_num(w1)) / dur, 0.0), keep


def touch_window_b(T, sp):
    """Rate from the start of sampling to retraction (Results, paragraph 4; Fig. 4a and c), T and
    VT trials with fewer than 3 touches left out."""
    mod = T["mod"].to_numpy()
    keep = (mod == "V") | (T.n_touch.to_numpy() >= 3)
    w0, w1 = T.sample_start.to_numpy(), T.retraction.to_numpy()
    return counts_in(sp, w0, w1) / np.maximum(w1 - w0, DT), keep


def touch_onset_modulation(S, spikes, data, n_perm, rng, min_onsets=30):
    """Fig. 4d and e: per unit, AUROC of spike counts in the 50 ms after against the 50 ms before
    each touch onset, against n_perm surrogates that swap the pre and post labels of each touch at
    random; significant outside the two-sided 95% interval. Sessions with at least 30 onsets."""
    rows = {}
    n_on = {}
    for sid, g in S.groupby("sid"):
        on, _ = touch_onsets(data[sid])
        n_on[sid] = len(on)
        if len(on) < min_onsets:
            continue
        for i, u in g.iterrows():
            sp = spikes[u.idx]
            post = counts_in(sp, on, on + 0.05)
            pre = counts_in(sp, on - 0.05, on)
            auc = auroc(post, pre)
            sur = []
            for _ in range(n_perm):
                sw = rng.random(len(on)) < 0.5
                sur.append(auroc(np.where(sw, pre, post), np.where(sw, post, pre)))
            lo, hi = np.percentile(sur, [2.5, 97.5])
            rows[i] = dict(auc=auc, sig=float((auc < lo) or (auc > hi)))
    return pd.DataFrame(rows).T.reindex(S.index), n_on
