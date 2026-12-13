"""Loading and measures for the widefield and grasping data of dandiset 001635.

Panzeri, Thiem, Hoffmann, Schillinger, Barapatre, Musall, Helmchen & Wahl (2025), bioRxiv,
doi:10.1101/2025.11.24.690099. The claims file is claims/panzeri-2025.yaml; its header defines
the shared methods M1 to M6 cited below.

Each NWB file holds one session of one mouse: the trial table (100 trials, cue, reward and
success), segmented task-limb movements (`TaskLimbEpochs`, classed rewarded, miss, other and
excluded) and support-limb movements (`SupportLimbEpochs`), the limb features at 150 Hz
(distance to the joystick, velocity, limb rotation, hand aperture and finger bend, in degrees for
the angles), and the hemodynamics-corrected dF/F of 28 Allen ROIs at 20 Hz, already named
ipsilesional and contralesional. Files are streamed from the archive at the pinned version;
nothing is written to disk. Only what the analyses use is kept: the ROI traces, the event times,
and per rewarded grasp the feature summaries and the -50 to 300 ms feature windows.

Where the parameters come from:

- Grasp features (M1): rotation range is max minus min of limb rotation from onset to offset,
  aperture and bend are means from onset to offset (Figure 1H legend). The dataset holds the
  features as time series, so the angles are not recomputed from keypoints.
- Accuracy and reward rate (M2): accuracy is rewarded over rewarded plus missed grasps, in %
  (Methods, Analysis of motor behavior). Reward rate (a) is the task performance in % (rewarded
  trials of 100) over the session duration in s, the duration being the end of the last trial
  (Methods); (b) is the number of rewarded grasps over the end time of the last trial (code
  reading in the claims file).
- Responses (M4): the mean of the 20 frames from the onset frame of a rewarded grasp, in % dF/F,
  keeping grasps whose -5 to +5 s window lies in the recording; the onset frame is the first
  imaging frame at or after the onset, a standard choice. Each response has the median of the
  mouse's pre-stroke responses in the same ROI subtracted.
- Mixed models (M3, M4): statsmodels MixedLM, random intercept per mouse and, where the claims
  file nests day in mouse, a variance component per day; estimated marginal means of each group
  within each phase from the fixed effects, and Wald (z) tests and 95% intervals of their
  differences. Each model is fit with the four optimizers of MixedLM, keeping the converged fit
  of highest REML likelihood. lme4 and emmeans are R packages that a Python entry cannot use; emmeans gives
  Kenward-Roger or asymptotic degrees of freedom, and with 21 mice and thousands of grasps the
  z test is the asymptotic one the claims file names for M4 (an assumption for M3).
- Ridge model (M5): lags -60 to +60 frames for the task and support limbs and 0 to +60 for cue
  and reward, five contiguous folds, alphas logspace(-3, 7, 50) chosen by variance-weighted
  cross-validated R2, an intercept, cross-validated predictions, partitioned predictions as the
  design columns of a variable times their coefficients (claims file, M5). The target is the 28
  ROI traces of the dataset in place of the 100 SVD components, which the dataset does not hold
  (a deviation forced by the data). Cue is `t_cue`; reward is `t_servo_out` of successful
  trials, which the file describes as the reward time in successful trials. The penalty is
  chosen once per session, on the variance-weighted R2 of the ROIs; predictions with a penalty
  chosen per ROI, and with the "excluded" task-limb epochs left out, are sensitivity checks.
  Unique explained variance is the R2 of the full model minus that of a model with the
  variable's onsets permuted in time before lagging (Methods, Ridge Regression Models; claims
  file, M5), per ROI trace.
- Matched grasps (claims file, figs3-matched-grasps; Methods, Matched movements analysis): five
  features from -50 to 300 ms (frames -7 to +45 at 150 Hz, 53 frames), a per-mouse template
  from the pre-stroke grasps, the shape-based distance (SBD) of Paparrizos & Gravano, and a
  threshold at the median SBD of the mouse's pre-stroke grasps. How the five features are
  scaled before the SBD is not given; the paper cites k-Shape, which z-normalizes each series,
  and that is reading (a); reading (b) uses the raw features.
"""

from __future__ import annotations

import ast
import time
import warnings
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests

DANDISET_ID = "001635"
DANDISET_VERSION = "0.251111.1144"
API = "https://api.dandiarchive.org/api"

FEATURES = ["distance", "velocity", "limb_rotation", "hand_aperture", "finger_bend"]
GROUPS = ["Sham", "Stroke", "Rehab"]
GROUP_NAME = {"Sham": "Sham", "Stroke": "Stroke", "Stroke + training": "Rehab"}
PHASE_NAME = {"Pre-stroke": "pre", "Early post-stroke": "early", "Late post-stroke": "late"}
CONTRASTS = [("Stroke", "Sham"), ("Rehab", "Sham"), ("Rehab", "Stroke")]

RESPONSE_FRAMES = 20        # M4: 1 s at 20 Hz from the onset frame
EDGE_S = 5.0                # M4: keep grasps whose -5 to +5 s window is inside the recording
MATCH_PRE, MATCH_POST = 7, 45   # Methods: -50 to 300 ms, 53 frames at 150 Hz
LIMB_LAGS = np.arange(-60, 61)  # M5: -3 to +3 s in frames
TASK_LAGS = np.arange(0, 61)    # M5: 0 to +3 s
ALPHAS = np.logspace(-3, 7, 50)
N_FOLDS = 5
# partitioned predictions: "task variables" are cue plus reward (Figure 4 legend)
PARTS = {"task_limb": ["task_limb"], "support_limb": ["support_limb"], "cue": ["cue"],
         "reward": ["reward"], "task_vars": ["cue", "reward"]}
PREDICTIONS = ["full"] + list(PARTS)


# ---------------------------------------------------------------- loading

def list_assets():
    """Assets of the pinned version, with their S3 URLs."""
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=500"
    out = []
    while url:
        r = requests.get(url, timeout=60).json()
        out += r["results"]
        url = r["next"]
    return out


def _s3_url(asset_id):
    m = requests.get(f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/"
                     f"{asset_id}/", timeout=60).json()
    return [u for u in m["contentUrl"] if "s3" in u][0]


def _open(asset_id, tries=4):
    for k in range(tries):
        try:
            return h5py.File(remfile.File(_s3_url(asset_id)), "r")
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def _table(g, cols):
    return pd.DataFrame({c: (g[c][:].astype(str) if g[c].dtype.kind == "O" else g[c][:])
                         for c in cols})


def _windows(feat, onset_idx):
    """(n, 5, 53) feature windows around each onset; NaN where outside the recording."""
    n = feat.shape[1]
    out = np.full((len(onset_idx), feat.shape[0], MATCH_PRE + MATCH_POST + 1), np.nan, np.float32)
    for j, k in enumerate(onset_idx):
        a, b = k - MATCH_PRE, k + MATCH_POST + 1
        if a >= 0 and b <= n:
            out[j] = feat[:, a:b]
    return out


def _summaries(feat, rate, on, off):
    """Rotation range, mean aperture and mean bend from onset to offset (Figure 1H legend)."""
    rows = []
    for a, b in zip(on, off):
        i, j = int(round(a * rate)), int(round(b * rate)) + 1
        rot, ap, bend = feat[2, i:j], feat[3, i:j], feat[4, i:j]
        if j - i < 1 or np.all(np.isnan(rot)):
            rows.append((np.nan, np.nan, np.nan))
            continue
        rows.append((np.nanmax(rot) - np.nanmin(rot), np.nanmean(ap), np.nanmean(bend)))
    return np.array(rows, float).reshape(-1, 3)


def load_session(asset):
    """Read one session and reduce it to what the analyses use."""
    f = _open(asset["asset_id"])
    meta = ast.literal_eval(f["session_description"][()].decode())
    desc = f["general/subject/description"][()].decode()
    s = dict(path=asset["path"], mouse=f["general/subject/subject_id"][()].decode(),
             group=GROUP_NAME[desc.split("experimental group: ")[1]],
             phase=PHASE_NAME[meta["phase"]], day=int(meta["days relative to stroke surgery"]),
             date=meta["date"], start_time=f["session_start_time"][()].decode())
    tr = f["intervals/trials"]
    s["trials"] = _table(tr, ["start_time", "stop_time", "successful", "autoreward", "t_cue",
                              "t_servo_in", "t_servo_out"])
    s["task_epochs"] = _table(f["processing/behavior/TaskLimbEpochs"],
                              ["start_time", "stop_time", "epoch_class"])
    s["support_epochs"] = _table(f["processing/behavior/SupportLimbEpochs"],
                                 ["start_time", "stop_time"])
    o = f["processing/ophys"]
    s["rois"] = sorted(o.keys())
    s["dff"] = np.stack([o[k]["data"][:] for k in s["rois"]]).astype(np.float32)
    st = o[s["rois"][0]]["starting_time"]
    s["ophys_t0"], s["ophys_rate"] = float(st[()]), float(st.attrs["rate"])
    s["ophys_units"] = o[s["rois"][0]]["data"].attrs["unit"]
    feats = {}
    for limb in ["TaskLimb", "SupportLimb"]:
        g = f[f"processing/behavior/{limb}Features"]
        feats[limb] = np.stack([g[k]["data"][:] for k in FEATURES]).astype(np.float32)
        s[f"{limb}_rate"] = float(g["limb_rotation/starting_time"].attrs["rate"])
        s[f"{limb}_t0"] = float(g["limb_rotation/starting_time"][()])
        s[f"{limb}_n"] = feats[limb].shape[1]
        s[f"{limb}_units"] = {k: g[k]["data"].attrs["unit"] for k in FEATURES}
    f.close()
    ep = s["task_epochs"]
    rew = ep[ep.epoch_class == "rewarded"]
    on, off = rew.start_time.to_numpy(), rew.stop_time.to_numpy()
    rate = s["TaskLimb_rate"]
    idx = np.round(on * rate).astype(int)
    s["grasp_task"] = _summaries(feats["TaskLimb"], rate, on, off)
    s["grasp_support"] = _summaries(feats["SupportLimb"], s["SupportLimb_rate"], on, off)
    s["win_task"] = _windows(feats["TaskLimb"], idx)
    s["win_support"] = _windows(feats["SupportLimb"],
                                np.round(on * s["SupportLimb_rate"]).astype(int))
    s["feature_ranges"] = {limb: {k: (float(np.nanmin(feats[limb][i])),
                                      float(np.nanmax(feats[limb][i])))
                                  for i, k in enumerate(FEATURES)} for limb in feats}
    return s


def load_all(assets=None, workers=8):
    assets = assets if assets is not None else list_assets()
    with ThreadPoolExecutor(workers) as ex:
        sessions = list(ex.map(load_session, assets))
    return sorted(sessions, key=lambda s: (s["mouse"], s["day"]))


# ---------------------------------------------------------------- session measures

def session_table(sessions):
    """One row per session: M2 measures, support-limb movement rate, counts."""
    rows = []
    for k, s in enumerate(sessions):
        tr, ep = s["trials"], s["task_epochs"]
        end = float(tr.stop_time.iloc[-1])
        n_rew = int((ep.epoch_class == "rewarded").sum())
        n_miss = int((ep.epoch_class == "miss").sum())
        perf = 100.0 * tr.successful.mean()
        rows.append(dict(sid=k, mouse=s["mouse"], group=s["group"], phase=s["phase"],
                         day=s["day"], n_trials=len(tr), n_success=int(tr.successful.sum()),
                         n_rewarded=n_rew, n_missed=n_miss,
                         n_other=int((ep.epoch_class == "other").sum()),
                         n_excluded=int((ep.epoch_class == "excluded").sum()),
                         performance=perf, duration=end,
                         reward_rate_a=perf / end, reward_rate_b=n_rew / end,
                         accuracy=100.0 * n_rew / (n_rew + n_miss) if n_rew + n_miss else np.nan,
                         support_rate=len(s["support_epochs"]) / end))
    return pd.DataFrame(rows)


def subtract_pre_median(df, cols, by="mouse"):
    """Each value minus the median of the same mouse's pre-stroke values."""
    out = df.copy()
    pre = df[df.phase == "pre"].groupby(by)[cols].median()
    for c in cols:
        out[c] = df[c] - df[by].map(pre[c])
    return out


# ---------------------------------------------------------------- grasp responses

def onset_frames(s, times):
    t = s["ophys_t0"] + np.arange(s["dff"].shape[1]) / s["ophys_rate"]
    return np.searchsorted(t, times), t


def responses(s, traces, onsets):
    """Mean of the 20 frames from each onset frame, in %, and which grasps are kept (M4).

    The response is given for every grasp whose 20 frames lie in the recording; `keep` marks
    those whose -5 to +5 s window does, which every analysis of M4 selects.
    """
    idx, t = onset_frames(s, onsets)
    keep = (onsets - EDGE_S >= t[0]) & (onsets + EDGE_S <= t[-1])
    r = np.full((len(onsets), traces.shape[0]), np.nan)
    for j, k in enumerate(idx):
        if k + RESPONSE_FRAMES <= len(t):
            r[j] = traces[:, k:k + RESPONSE_FRAMES].mean(axis=1) * 100.0
    return r, keep


def grasp_table(sessions, traces_key="dff"):
    """One row per rewarded grasp: features of both limbs and the ROI responses."""
    rows = []
    for k, s in enumerate(sessions):
        ep = s["task_epochs"]
        rew = ep[ep.epoch_class == "rewarded"]
        on = rew.start_time.to_numpy()
        traces = s[traces_key] if isinstance(traces_key, str) else traces_key(s)
        r, keep = responses(s, traces, on)
        d = pd.DataFrame(r, columns=s["rois"])
        d["keep"] = keep
        d[["rot_range", "aperture", "bend"]] = s["grasp_task"]
        d[["sup_rot_range", "sup_aperture", "sup_bend"]] = s["grasp_support"]
        d["sid"], d["mouse"], d["group"], d["phase"], d["day"] = (k, s["mouse"], s["group"],
                                                                  s["phase"], s["day"])
        d["gid"] = np.arange(len(d))
        rows.append(d)
    return pd.concat(rows, ignore_index=True)


# ---------------------------------------------------------------- mixed models

def lmm_contrasts(df, y, nested=True, interaction=True, phases=("early", "late")):
    """Group contrasts within each phase from a linear mixed model (M3, M4).

    `y ~ C(group) * C(phase)` (or `+` without interaction), random intercept per mouse and,
    with `nested`, a variance component per day within mouse. Returns estimate, SE, z, p
    (unadjusted) and the 95% interval of each contrast in CONTRASTS, within each phase.
    """
    import statsmodels.formula.api as smf
    from patsy import build_design_matrices

    d = df.dropna(subset=[y]).copy()
    scale = float(d[y].std())      # fit on a unit scale, for the optimizer; estimates rescaled
    d["_y"] = d[y] / scale
    d["group"] = pd.Categorical(d.group, GROUPS)
    d["phase"] = pd.Categorical(d.phase, [p for p in ["pre", "early", "late"]
                                          if p in set(d.phase)])
    op = "*" if interaction else "+"
    kw = dict(groups="mouse", re_formula="1")
    if nested:
        kw["vc_formula"] = {"day": "0 + C(day)"}
    m = smf.mixedlm(f"_y ~ C(group) {op} C(phase)", d, **kw)
    # Every optimizer is run and the converged fit with the highest REML likelihood is kept:
    # lbfgs alone can stop at a lower optimum and report it as converged on one machine and
    # not on another, which moved BH p values between executions.
    fits = {}
    for method in ["lbfgs", "bfgs", "powell", "nm"]:
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                fits[method] = m.fit(reml=True, method=method)
        except (np.linalg.LinAlgError, ValueError):
            continue
    ok = {k: f for k, f in fits.items() if f.converged} or fits
    method = max(ok, key=lambda k: ok[k].llf)
    res = ok[method]
    fe = res.fe_params
    cov = res.cov_params().loc[fe.index, fe.index].to_numpy()
    di = m.data.design_info if hasattr(m.data, "design_info") else m.data.orig_exog.design_info
    out = []
    for ph in phases:
        cells = pd.DataFrame({"group": pd.Categorical(GROUPS, GROUPS),
                              "phase": pd.Categorical([ph] * 3, d.phase.cat.categories)})
        X = np.asarray(build_design_matrices([di], cells)[0])
        for a, b in CONTRASTS:
            L = X[GROUPS.index(a)] - X[GROUPS.index(b)]
            est = scale * float(L @ fe.to_numpy())
            se = scale * float(np.sqrt(L @ cov @ L))
            z = est / se
            from scipy.stats import norm
            out.append(dict(phase=ph, contrast=f"{a} - {b}", estimate=est, se=se, z=z,
                            p=2 * norm.sf(abs(z)), ci_low=est - 1.96 * se,
                            ci_high=est + 1.96 * se))
    r = pd.DataFrame(out)
    r.attrs["converged"] = bool(res.converged)
    r.attrs["n"] = len(d)
    r.attrs["method"] = method
    return r


def bonferroni_within_phase(r):
    """Bonferroni over the three contrasts of a phase, with the matching adjusted 95% intervals
    (z at 1 - 0.05 / 6), as emmeans gives them with adjust='bonferroni'."""
    from scipy.stats import norm
    r = r.copy()
    r["p_bonf"] = np.minimum(1.0, r.p * 3)
    z = norm.isf(0.05 / 6)
    r["ci_low_bonf"], r["ci_high_bonf"] = r.estimate - z * r.se, r.estimate + z * r.se
    return r


def bh(p):
    from statsmodels.stats.multitest import multipletests
    return multipletests(p, method="fdr_bh")[1]


# ---------------------------------------------------------------- ridge model

def _events(s, times, n, t0, rate):
    idx = np.searchsorted(t0 + np.arange(n) / rate, np.asarray(times, float))
    v = np.zeros(n, np.float32)
    v[idx[(idx >= 0) & (idx < n)]] = 1
    return v


def _lagged(v, lags):
    n = len(v)
    X = np.zeros((n, len(lags)), np.float32)
    for j, L in enumerate(lags):
        if L >= 0:
            X[L:, j] = v[:n - L]
        else:
            X[:n + L, j] = v[-L:]
    return X


def design(s, drop_excluded=False, permute=None, rng=None):
    """Design matrix of M5 and the column slices of each variable.

    Task-limb onsets are those of every segmented task-limb movement, the "excluded" class
    included, as M5 says all task-limb movements; `drop_excluded` leaves that class out, as a
    sensitivity check. `permute` names a variable whose onset vector is permuted in time with
    `rng` before lagging (the reduced models of `unique_variance`).
    """
    n, t0, rate = s["dff"].shape[1], s["ophys_t0"], s["ophys_rate"]
    tr = s["trials"]
    tep = s["task_epochs"]
    if drop_excluded:
        tep = tep[tep.epoch_class != "excluded"]
    ev = {"task_limb": tep.start_time.to_numpy(),
          "support_limb": s["support_epochs"].start_time.to_numpy(),
          "cue": tr.t_cue.to_numpy(),
          "reward": tr.t_servo_out[tr.successful].to_numpy()}
    blocks, slices, c = [], {}, 0
    for name, lags in [("task_limb", LIMB_LAGS), ("support_limb", LIMB_LAGS),
                       ("cue", TASK_LAGS), ("reward", TASK_LAGS)]:
        v = _events(s, ev[name], n, t0, rate)
        if name == permute:
            v = rng.permutation(v)
        blocks.append(_lagged(v, lags))
        slices[name] = slice(c, c + len(lags))
        c += len(lags)
    return np.hstack(blocks), slices


def _cv_fit(X, Y):
    """Ridge predictions of Y from X for every alpha of ALPHAS, over N_FOLDS contiguous folds.

    Per fold the training design is centred and its Gram matrix diagonalised once, so that the
    coefficients for every alpha are V diag(1 / (lambda + alpha)) V' X' Y, the same as from the
    SVD of X. Returns the predictions (alphas, frames, targets) and, per fold, what is needed to
    form the coefficients of any alpha.
    """
    n = len(Y)
    folds = np.array_split(np.arange(n), N_FOLDS)
    preds = np.zeros((len(ALPHAS), n, Y.shape[1]))
    fits = []
    for te in folds:
        tr = np.setdiff1d(np.arange(n), te)
        xm, ym = X[tr].mean(0, dtype=np.float64), Y[tr].mean(0)
        Xc = X[tr] - xm
        lam, V = np.linalg.eigh(Xc.T @ Xc)
        lam = np.clip(lam, 0, None)
        VtXtY = V.T @ (Xc.T @ (Y[tr] - ym))
        XteV = (X[te] - xm) @ V
        for a, al in enumerate(ALPHAS):
            preds[a, te] = XteV @ (VtXtY / (lam + al)[:, None]) + ym
        fits.append((te, xm, ym, lam, V, VtXtY))
    return preds, fits


def _r2(Y, P):
    """Cross-validated R2 per target of predictions P (..., frames, targets)."""
    return 1 - ((Y - P) ** 2).sum(-2) / ((Y - Y.mean(0)) ** 2).sum(0)


def _targets(s):
    Yall = s["dff"].T.astype(np.float64)
    valid = ~np.isnan(Yall).any(axis=0)
    return Yall, valid


def ridge_cv(s, drop_excluded=False):
    """Cross-validated ridge predictions of the ROI traces (M5).

    Returns the full prediction, the partitioned predictions (task limb, support limb, cue,
    reward, task variables = cue + reward), the chosen alpha and the cross-validated R2 per ROI.
    The alpha is chosen once per session on the variance-weighted R2 of the ROIs (as the code
    chooses one alpha for the 100 SVD components). The same predictions with an alpha chosen per
    ROI on that ROI's own R2 are returned under the same names with "_roi" appended, as a
    sensitivity check of that choice. An ROI whose trace is all NaN in the session (the dataset
    has a few) is left out of the fit and its predictions are NaN.
    """
    X, sl = design(s, drop_excluded=drop_excluded)
    Yall, valid = _targets(s)
    Y = Yall[:, valid]
    k = Y.shape[1]
    preds, fits = _cv_fit(X, Y)
    sst = ((Y - Y.mean(0)) ** 2).sum()
    r2w = [1 - ((Y - p) ** 2).sum() / sst for p in preds]
    best = int(np.argmax(r2w))
    best_roi = np.argmax(_r2(Y, preds), axis=0)          # alpha index per ROI
    parts = {k_: np.zeros_like(Y) for k_ in PARTS}
    parts_roi = {k_: np.zeros_like(Y) for k_ in PARTS}
    for te, xm, ym, lam, V, VtXtY in fits:
        B = V @ (VtXtY / (lam + ALPHAS[best])[:, None])
        B_roi = np.zeros_like(B)
        for a in np.unique(best_roi):
            cols = best_roi == a
            B_roi[:, cols] = V @ (VtXtY[:, cols] / (lam + ALPHAS[a])[:, None])
        for k_, cs in PARTS.items():
            for c in cs:
                parts[k_][te] += X[te][:, sl[c]] @ B[sl[c]]
                parts_roi[k_][te] += X[te][:, sl[c]] @ B_roi[sl[c]]
    out = dict(full=preds[best], **parts, full_roi=preds[best_roi, :, np.arange(k)].T,
               **{f"{k_}_roi": v for k_, v in parts_roi.items()})
    for k_, v in out.items():
        a = np.full(Yall.shape, np.nan, np.float32)
        a[:, valid] = v
        out[k_] = a.T
    r2 = np.full(Yall.shape[1], np.nan)
    r2[valid] = _r2(Y, preds[best])
    return dict(out, alpha=float(ALPHAS[best]), r2w=float(r2w[best]), r2=r2,
                alpha_roi=_fill(valid, ALPHAS[best_roi]))


def _fill(valid, v):
    a = np.full(len(valid), np.nan)
    a[valid] = v
    return a


def unique_variance(s, variables, rng):
    """Unique explained variance (Delta R2) per ROI of each variable (M5; Methods, "reduced
    models where the variable of interest (+ time-lags) was randomly permuted along the time
    axis"). The variable's onset vector is permuted in time before lagging, as the code does
    (claims file, M5), and the reduced model is fit as the full one, with its own alpha.
    """
    Yall, valid = _targets(s)
    Y = Yall[:, valid]

    def r2_of(X):
        preds, _ = _cv_fit(X, Y)
        sst = ((Y - Y.mean(0)) ** 2).sum()
        best = int(np.argmax([1 - ((Y - p) ** 2).sum() / sst for p in preds]))
        return _r2(Y, preds[best])

    full = r2_of(design(s)[0])
    out = {}
    for v in variables:
        out[v] = _fill(valid, full - r2_of(design(s, permute=v, rng=rng)[0]))
    return out


# ---------------------------------------------------------------- matched grasps

def _znorm(w):
    m = np.nanmean(w, axis=-1, keepdims=True)
    sd = np.nanstd(w, axis=-1, keepdims=True)
    return (w - m) / np.where(sd > 0, sd, 1)


def sbd(x, y):
    """Shape-based distance of two multivariate series (channels, time): 1 - max NCC_c.

    The cross-correlation is summed over channels and divided by the product of the norms of
    the two whole series, as in the multivariate k-Shape (tslearn cdist_normalized_cc).
    """
    cc = np.zeros(2 * x.shape[1] - 1)
    for c in range(x.shape[0]):
        cc += np.correlate(x[c], y[c], mode="full")
    den = np.linalg.norm(x) * np.linalg.norm(y)
    return 1.0 - (cc.max() / den if den > 0 else 0.0)


def matched_mask(gt, windows, znorm=True):
    """Keep a grasp when its SBD to its mouse's pre-stroke template is below the mouse's median
    pre-stroke SBD (Methods, Matched movements analysis). `windows` is (n, 5, 53) aligned with
    `gt`. Grasps with missing samples in the window are not kept."""
    w = _znorm(windows) if znorm else windows.astype(float)
    ok = ~np.isnan(w).any(axis=(1, 2))
    dist = np.full(len(gt), np.nan)
    keep = np.zeros(len(gt), bool)
    phase = gt.phase.to_numpy()
    for mouse, idx in gt.groupby("mouse").indices.items():
        pre = idx[(phase[idx] == "pre") & ok[idx]]
        tmpl = w[pre].mean(axis=0)
        for i in idx[ok[idx]]:
            dist[i] = sbd(w[i], tmpl)
        keep[idx] = dist[idx] < np.median(dist[pre])
    return keep, dist


def prediction_tables(sessions, drop_excluded=False):
    """Fit M5 per session and return, per prediction, the grasp table of predicted responses
    (rows as in `grasp_table`), and a table of the alpha and cross-validated R2 per session.
    The full predictions are not kept, to save memory."""
    names = PREDICTIONS + [f"{k}_roi" for k in PREDICTIONS]
    tabs, fits = {k: [] for k in names}, []
    for sid, s in enumerate(sessions):
        r = ridge_cv(s, drop_excluded=drop_excluded)
        for k in names:
            t = grasp_table([dict(s, pred=r[k])], "pred")
            t["sid"] = sid
            tabs[k].append(t)
        fits.append(dict(sid=sid, mouse=s["mouse"], group=s["group"], phase=s["phase"],
                         alpha=r["alpha"], r2w=r["r2w"], alpha_roi_median=np.nanmedian(r["alpha_roi"]),
                         **dict(zip(s["rois"], r["r2"]))))
    return {k: pd.concat(v, ignore_index=True) for k, v in tabs.items()}, pd.DataFrame(fits)
