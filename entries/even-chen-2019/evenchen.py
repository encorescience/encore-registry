"""Loading and measures for Even-Chen et al. (2019) on DANDI:000121.

Each session file is streamed from the archive and reduced, as it loads, to what the
analysis needs: the trials table, per-trial threshold-crossing counts of the 96 channels of
each array in a few windows, 20 ms bins aligned on target onset, and the hand kinematics of
each trial. Where a parameter comes from is said beside it:

- [claims] the claims file's criterion or its header's "Method choices fixed here";
- [paper] a passage of the paper (Methods unless said otherwise), quoted or cited;
- [standard] a standard choice for a detail that cannot change a result.
"""

import numpy as np
import pandas as pd
import h5py
import remfile
import requests
from scipy.ndimage import gaussian_filter1d

DANDISET = "000121"
VERSION = "0.261209.0511"  # asked for in the prompt; the newest published version
API = "https://api.dandiarchive.org/api"

# [claims] "Units 96 to 191, the array whose units point to the electrode rows of group '2' (PMd)".
PMD = slice(96, 192)
M1 = slice(0, 96)
# [paper] "Threshold crossings ... were binned during the 200 ms prior to the go cue".
DELAY_WIN = 0.200
# [claims] "Successful center-out trials ... with a delay of at least 250 ms"; [paper]
# "10% of the trials had no delay. Non-delayed trials were removed from the analysis."
MIN_DELAY = 0.250
# [claims] plane-timecourse: "Delay activity in 20 ms bins aligned on target onset";
# bins from 100 ms before onset ([claims] d0 is the mean over the 100 ms before onset) to
# 1000 ms after (the longest delay of R).
TC_BIN = 0.020
TC_START = -0.100
TC_NBINS = 55
# [claims] Kinematics: Gaussian of SD 20 ms; peak speed from the go cue to 1000 ms after it;
# onset is the last time before the peak that speed is below 10% of the peak.
KIN_SD_MS = 20
KIN_WIN_MS = 1000
KIN_PAD_MS = 100  # [standard] padding so that the smoothing has data at the window edges
ONSET_FRAC = 0.10

# Configurations by the dates the Methods give (Experimental design, paragraph 3).
METHODS_CONFIG = {
    "JenkinsC": {"ring": ["2015-10-09", "2015-10-15", "2015-10-26", "2015-10-27"],
                 "horizontal": ["2015-09-24", "2015-09-25", "2015-09-29", "2015-09-30"],
                 "vertical": ["2015-10-01", "2015-10-02", "2015-10-07", "2015-10-08"],
                 "3-rings": ["2016-01-27", "2016-01-28", "2016-01-29", "2016-02-02"]},
    "Reggie": {"ring": ["2017-01-24", "2017-01-25"],
               "horizontal": ["2017-01-17", "2017-01-18"],
               "vertical": ["2017-01-15", "2017-01-16"],
               "3-rings": ["2017-01-19"]},
}
MONKEY = {"JenkinsC": "J", "Reggie": "R"}


def methods_config(subject, date):
    for cfg, dates in METHODS_CONFIG[subject].items():
        if date in dates:
            return cfg
    return None


def list_assets():
    r = requests.get(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/",
                     params={"page_size": 200}).json()
    assert r["next"] is None
    return sorted(({"path": a["path"], "asset_id": a["asset_id"], "size": a["size"]}
                   for a in r["results"]), key=lambda a: a["path"])


def open_asset(asset_id):
    url = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True).url
    return h5py.File(remfile.File(url), "r")


def _ragged(t, name):
    d = t[name][:]
    ix = t[name + "_index"][:]
    return np.split(d, ix[:-1])


def read_trials(f):
    t = f["intervals/trials"]
    pos = _ragged(t, "target_pos")
    acq = _ragged(t, "target_acquire_times")
    xy = np.array([p[:2] for p in pos])
    df = pd.DataFrame({
        "start": t["start_time"][:], "stop": t["stop_time"][:],
        "success": t["is_successful"][:].astype(bool),
        "go": t["go_cue_time"][:], "shown": t["target_shown_time"][:],
        "tx": xy[:, 0], "ty": xy[:, 1],
        "acq1": [a[0] if len(a) else np.nan for a in acq],
        "save_tag": t["save_tag"][:], "decode_on": t["decode_on"][:].astype(bool),
    })
    df["delay"] = df.go - df.shown
    df["r"] = np.hypot(df.tx, df.ty)
    df["center_out"] = df.r > 0.5
    return df


def infer_config(df):
    """Configuration from the geometry of the target positions [claims, session-configurations].

    Returns the configuration and a boolean mask of the trials whose target belongs to it.
    Positions are grouped to 0.1 mm. The configuration is decided from the positions that hold
    most of the center-out trials; trials to positions outside it are dropped [claims].
    """
    co = df[df.center_out]
    pos = co.groupby([np.round(co.tx.values, 1), np.round(co.ty.values, 1)]).size()
    xs = np.array([p[0] for p in pos.index]); ys = np.array([p[1] for p in pos.index])
    n = pos.values
    on_x = np.abs(ys) < 0.05; on_y = np.abs(xs) < 0.05
    radii = np.round(np.hypot(xs, ys))
    if n[on_x].sum() > 0.9 * n.sum() and on_x.sum() >= 20:
        cfg, keep = "horizontal", on_x
    elif n[on_y].sum() > 0.9 * n.sum() and on_y.sum() >= 20:
        cfg, keep = "vertical", on_y
    elif set(np.unique(radii)) == {40, 80, 120} and len(n) == 48:
        cfg, keep = "3-rings", np.ones(len(n), bool)
    elif len(np.unique(radii)) == 1:
        cfg, keep = "ring", np.ones(len(n), bool)
    else:
        cfg, keep = "unknown", np.ones(len(n), bool)
    kept = set(zip(xs[keep], ys[keep]))
    mask = np.array([(x, y) in kept for x, y in zip(np.round(df.tx.values, 1), np.round(df.ty.values, 1))])
    mask &= df.center_out.values
    return cfg, mask


def _counts(st, edges):
    """Spike counts of one sorted spike train in [edges[..., k], edges[..., k+1])."""
    return np.searchsorted(st, edges[..., 1:]) - np.searchsorted(st, edges[..., :-1])


def kinematics(hand, t0, rate, go, acq1):
    """Hand kinematics of each trial from the 1 kHz hand series [claims, Kinematics].

    Returns max speed (mm/s), hand x,y at max speed (mm), movement onset (s), and a flag for
    trials whose window holds NaN samples (they get NaN).
    """
    n = len(go)
    out = np.full((n, 5), np.nan)
    L = KIN_WIN_MS + 2 * KIN_PAD_MS
    for i in range(n):
        if not np.isfinite(go[i]):
            continue
        i0 = int(round((go[i] - t0) * rate)) - KIN_PAD_MS
        if i0 < 0 or i0 + L > hand.shape[0]:
            continue
        w = hand[i0:i0 + L]
        if np.isnan(w).any():
            continue
        xs = gaussian_filter1d(w, KIN_SD_MS, axis=0)
        sp = np.hypot(*np.gradient(xs, 1.0 / rate, axis=0).T)
        s = sp[KIN_PAD_MS:KIN_PAD_MS + KIN_WIN_MS]
        k = int(np.argmax(s))
        below = np.nonzero(s[:k + 1] < ONSET_FRAC * s[k])[0]
        onset = go[i] + (below[-1] / rate if len(below) else np.nan)
        out[i] = [s[k], xs[KIN_PAD_MS + k, 0], xs[KIN_PAD_MS + k, 1], onset, 0]
    return out


def load_session(asset):
    """Stream one session and reduce it to trials, counts and kinematics."""
    f = open_asset(asset["asset_id"])
    subject = f["general/subject/subject_id"][()].decode()
    sid = f["general/session_id"][()].decode()
    date = f"{sid[:4]}-{sid[4:6]}-{sid[6:8]}"
    df = read_trials(f)
    cfg, in_cfg = infer_config(df)
    df["in_config"] = in_cfg
    u = f["units"]
    si = u["spike_times_index"][:]
    starts = np.r_[0, si[:-1]]
    obs = u["obs_intervals"][:]
    oix = u["obs_intervals_index"][:]
    ostart = np.r_[0, oix[:-1]]
    groups = np.array([f[r].name.split("/")[-1] for r in u["electrode_group"][:]])
    el = u["electrodes"][:]
    loc = f["general/extracellular_ephys/electrodes/location"][:].astype(str)

    go = df.go.values; shown = df.shown.values
    ok = np.isfinite(go)
    gof = np.where(ok, go, 0.0); shf = np.where(np.isfinite(shown), shown, 0.0)
    win = {
        "delay": np.stack([gof - DELAY_WIN, gof], 1),
        "pre_target": np.stack([shf - 0.2, shf], 1),
        "post_target": np.stack([shf + 0.1, shf + 0.3], 1),
        "post_go": np.stack([gof + 0.1, gof + 0.3], 1),
    }
    tc_edges = shf[:, None] + TC_START + TC_BIN * np.arange(TC_NBINS + 1)[None, :]
    counts = {k: np.zeros((len(df), 192), np.int32) for k in win}
    tc = np.zeros((len(df), TC_NBINS, 96), np.uint8)
    mean_rate = np.zeros(192)
    st_all = u["spike_times"]
    for j in range(192):
        st = st_all[starts[j]:si[j]]
        dur = sum(b - a for a, b in obs[ostart[j]:oix[j]].reshape(-1, 2))
        mean_rate[j] = len(st) / dur if dur > 0 else np.nan
        for k, e in win.items():
            counts[k][:, j] = _counts(st, e)[:, 0]
        if 96 <= j < 192:
            tc[:, :, j - 96] = np.minimum(_counts(st, tc_edges), 255)
    for k in counts:
        counts[k][~ok] = -1
    hs = f["processing/behavior/Position/Hand"]
    t0 = hs["starting_time"][()]; rate = hs["starting_time"].attrs["rate"]
    hand = hs["data"][:, :2]  # mm (the series' stated unit; conversion 0.001 to metres)
    kin = kinematics(hand, t0, rate, go, df.acq1.values)
    del hand
    df["max_speed"] = kin[:, 0]; df["hx"] = kin[:, 1]; df["hy"] = kin[:, 2]; df["onset"] = kin[:, 3]
    return {
        "subject": subject, "monkey": MONKEY[subject], "date": date, "path": asset["path"],
        "config": cfg, "methods_config": methods_config(subject, date),
        "description": f["session_description"][()].decode(),
        "trials": df, "counts": counts, "tc": tc, "mean_rate": mean_rate,
        "unit_group": groups, "unit_electrode": el, "electrode_location": loc,
        "n_spikes": np.diff(np.r_[0, si]),
    }


def analysed_mask(df, min_delay=MIN_DELAY):
    """Successful center-out trials in the session's configuration with a delay [claims]."""
    return (df.success & df.in_config & (df.delay >= min_delay) & np.isfinite(df.go)).values


def delay_activity(s, mask, array=PMD, baseline="session"):
    """Rates in the 200 ms before the go cue (spikes/s), minus the channel's mean rate.

    baseline "session": the channel's mean rate over the whole session [claims; paper
    "we subtracted from each channel's instantaneous firing rate its average rate (for that
    day)"]; "delay": the mean over the session's analysed delay windows [claims, variant].
    """
    r = s["counts"]["delay"][mask][:, array] / DELAY_WIN
    if baseline == "session":
        return r - s["mean_rate"][array][None, :]
    return r - r.mean(0, keepdims=True)


def cond_means(X, labels):
    labs = pd.unique(labels)
    return labs, np.stack([X[labels == c].mean(0) for c in labs])


def onoff(dx, dy, tx, ty):
    """Split deviations into on-axis (along the target direction) and off-axis (its normal)
    [claims, "The unit vector from the center to the target, and its normal"]."""
    r = np.hypot(tx, ty)
    ux, uy = tx / r, ty / r
    return dx * ux + dy * uy, -dx * uy + dy * ux


def fit_plane(Z, tx, ty):
    """x then y regressed (least squares, with intercept) from PC scores to target x and y,
    with the y fit in the null space of the x coefficients [claims; paper Methods,
    Dimensionality reduction: "sequentially fitting ... we projected the neural data into the
    null-space of the previous regression coefficients"]. Returns the two coefficient vectors
    and intercepts, in PC space."""
    A = np.c_[Z, np.ones(len(Z))]
    bx = np.linalg.lstsq(A, tx, rcond=None)[0]
    wx = bx[:-1]
    P = np.eye(Z.shape[1]) - np.outer(wx, wx) / (wx @ wx)
    Zp = Z @ P
    by = np.linalg.lstsq(np.c_[Zp, np.ones(len(Z))], ty, rcond=None)[0]
    wy = P @ by[:-1]
    return wx, bx[-1], wy, by[-1]


def plane_coords(Z, wx, cx, wy, cy):
    return np.c_[Z @ wx + cx, Z @ wy + cy]


def assemble(S, monkey, min_delay=MIN_DELAY, baseline="session"):
    """Analysed trials of one monkey over all its sessions, with their PMd delay activity."""
    rows, X, Xm1 = [], [], []
    for s in S:
        if s["monkey"] != monkey:
            continue
        m = analysed_mask(s["trials"], min_delay)
        d = s["trials"][m].copy()
        d["session"] = s["date"]
        d["config"] = s["config"]
        d["methods_config"] = s["methods_config"]
        rows.append(d)
        X.append(delay_activity(s, m, PMD, baseline))
        Xm1.append(delay_activity(s, m, M1, baseline))
    T = pd.concat(rows, ignore_index=True)
    T["cond"] = (T.config + ":" + np.round(T.tx, 1).astype(str) + "," + np.round(T.ty, 1).astype(str))
    T["theta"] = np.arctan2(T.ty, T.tx)
    return T, np.vstack(X), np.vstack(Xm1)


def pca_condavg(X, cond, d):
    """PCA on mean-centred condition averages [paper, Dimensionality reduction: "we performed
    PCA using N condition-average ... mean-centering across conditions before applying PCA"].
    Returns the condition labels, their means, the centre, the components (rows) and the
    cumulative explained variance (fractions)."""
    labs, C = cond_means(X, cond)
    mu = C.mean(0)
    U, sv, Vt = np.linalg.svd(C - mu, full_matrices=False)
    cum = np.cumsum(sv ** 2) / np.sum(sv ** 2)
    return labs, C, mu, Vt, cum


class Space:
    """The top PCs, the spatial plane and its orthonormal basis in channel space."""

    def __init__(self, X, T, d):
        self.d = d
        self.labs, self.C, self.mu, self.Vt, self.cum = pca_condavg(X, T.cond.values, d)
        self.A = self.Vt[:d]
        Z = (X - self.mu) @ self.A.T
        self.wx, self.cx, self.wy, self.cy = fit_plane(Z, T.tx.values, T.ty.values)
        V = np.c_[self.A.T @ self.wx, self.A.T @ self.wy]
        self.Q = np.linalg.qr(V)[0]

    def plane(self, X):
        """Plane coordinates in mm, the center target at the origin [claims]."""
        Z = (X - self.mu) @ self.A.T
        return plane_coords(Z, self.wx, self.cx, self.wy, self.cy)


def angle_diff(a, b):
    """Absolute angle between two directions, in radians (0 to pi)."""
    return np.abs((a - b + np.pi) % (2 * np.pi) - np.pi)


def svm_cv(F, y, seed, n_folds=10):
    """SVC, RBF kernel, default C and gamma, on features z-scored with a scaler fit on the
    training folds; one-vs-one; stratified 10-fold cross-validation [claims, SVM; paper
    "Multiclass classification was handled with one-vs-one classification ... radial-basis
    function ... mean accuracy across 10-fold cross validation, and errors are the standard
    error of the mean (SEM) across folds"]. Returns out-of-fold predictions and per-fold
    accuracies."""
    from sklearn.model_selection import StratifiedKFold
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.svm import SVC
    y = np.asarray(y)
    pred = np.empty_like(y)
    acc = []
    for tr, te in StratifiedKFold(n_folds, shuffle=True, random_state=seed).split(F, y):
        clf = make_pipeline(StandardScaler(), SVC(kernel="rbf", decision_function_shape="ovo"))
        clf.fit(F[tr], y[tr])
        pred[te] = clf.predict(F[te])
        acc.append(np.mean(pred[te] == y[te]))
    return pred, np.array(acc)
