"""Loading and measures for DANDI:001552 (Floeder et al. 2025), as used by Garud & Morris (2026).

Every parameter says where it comes from:
- [criterion] the claim's criterion in claims/garud-2026.yaml, which cites the paper;
- [paper] a passage of the paper (Garud & Morris 2026, bioRxiv 10.64898/2026.04.07.716149), cited;
- [assumption] a choice the paper leaves open, with the reason;
- [standard] a detail that cannot change a result, said to be a standard choice;
- [data] a fact read from the files, checked in the notebook.
"""
import hashlib
import time

import h5py
import numpy as np
import pandas as pd
import remfile
import requests

DANDISET = "001552"
VERSION = "0.250828.1728"  # the version the paper's Data Availability cites
API = "https://api.dandiarchive.org/api"

# Event codes, from the eventCode description in every file [data]
CUE = 15      # sound 1, the conditioned cue
REWARD = 10   # fixed solenoid 3, the reward (CSsolenoid / golicktube 3 in taskParameters) [data]
LICK = 5      # Lick3 onset, the lick spout that delivers the reward (golicktube = 3) [data]

# Methods, Floeder (2025) dataset [paper]
SHORT_LONG_SPLIT = 25.0       # "< 25 s = short, >= 25 s = long"
LICK_WINDOW = (5.0, 8.0)      # "lick onsets in the 5-8 s window after cue onset ... divided by 3s"
BIN = 1.0                     # "binned the dF/F signal in 1s windows locked to reward delivery"
TRUNC = 1.0                   # "truncating each trial's trace 1s before the next cue onset"
MIN_OBS = 20                  # "Bins with fewer than 20 observations were excluded"
MIN_ITI = 30.0                # "long-ITI trials with ITI duration >= 30 s"


def list_assets(version=VERSION):
    """All assets of the pinned version, as a DataFrame with subject, group and day."""
    url = f"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=1000"
    rows = []
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        d = r.json()
        rows += d["results"]
        url = d["next"]
    df = pd.DataFrame(rows)[["asset_id", "path", "size", "blob"]]
    df["subject"] = df.path.str.split("/").str[0].str.replace("sub-", "", regex=False)
    df["group"] = df.subject.str.extract(r"JF-(dLight-ramp2|VR-FP|FP)-")[0]
    df["day"] = df.path.str.extract(r"_ses-Day(\d+)\.nwb")[0].astype(int)
    return df.sort_values(["subject", "day"]).reset_index(drop=True)


def open_asset(asset_id, tries=4):
    """Stream an asset with remfile and h5py (no download to disk)."""
    for k in range(tries):
        try:
            r = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=False, timeout=60)
            return h5py.File(remfile.File(r.headers["Location"]), "r")
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 + 3 * k)


def read_header(h):
    """Session metadata, the photometry time base as stored, and the events."""
    acq = h["acquisition"]
    out = dict(description=h["session_description"][()].decode(),
               start=h["session_start_time"][()].decode(),
               has_events="eventCode" in acq)
    g = acq["photometry_470"]
    out["n_samples"] = g["data"].shape[0]
    if "starting_time" in g:
        out["time_base"] = "rate"
        out["stored_rate"] = float(g["starting_time"].attrs["rate"])
        out["stored_duration"] = out["n_samples"] / out["stored_rate"]
    else:
        ts = g["timestamps"]
        out["time_base"] = "timestamps"
        out["stored_rate"] = (ts.shape[0] - 1) / float(ts[-1] - ts[0])
        out["stored_duration"] = float(ts[-1] - ts[0])
    if out["has_events"]:
        out["codes"] = acq["eventCode/data"][:].astype(np.int64)
        out["event_times"] = acq["eventCode/timestamps"][:]
    return out


def align(ttl1, ttl2, cue_times, rate_guess):
    """Map photometry sample index to the event clock with the TTL channels [data].

    ttl2 goes high at each cue (its pulses last the cue's 8 s, the notebook checks this), and
    ttl1 goes high once, at the start of the behaviour session. When ttl2 has one rising edge
    per cue they are paired in order; otherwise the start is the ttl1 edge as time 0 and
    rate_guess samples per second. Each cue is then matched to the nearest rising edge of
    ttl2 within 0.5 s, first over the first 5 cues, then 15, then the whole session, and
    the line sample = a * t + b is refitted to the matched pairs each time. The final line is
    fitted without the pairs more than 0.1 s off a first fit (n_off counts them).
    Returns a, b, the number matched, those off by more than 0.1 s, the residual SD in s of
    the others, the largest offset, the edge and cue counts, and the first ttl1 rising edge
    (sample index) with the number of ttl1 rising edges.
    """
    up2 = np.flatnonzero(np.diff((ttl2 > 0.5).astype(np.int8)) == 1) + 1
    up1 = np.flatnonzero(np.diff((ttl1 > 0.5).astype(np.int8)) == 1) + 1
    out = dict(a=np.nan, b=np.nan, n=0, resid=np.nan, n_edges=len(up2), n_cues=len(cue_times),
               ttl1_edge=(int(up1[0]) if len(up1) else np.nan), n_ttl1=len(up1))
    if len(up2) < 3 or len(cue_times) < 3:
        return out
    if len(up2) == len(cue_times):
        t, s = cue_times, up2  # one edge per cue: pair them in order
    else:
        a, b = rate_guess, (up1[0] if len(up1) else up2[0] - rate_guess * cue_times[0])
        # match the early cues first, so that a rate a little off the guess does not drift
        # past the 0.5 s window over a long session
        for horizon in (5, 15, len(cue_times), len(cue_times)):
            sel = np.arange(len(cue_times)) < horizon
            pred = a * cue_times + b
            j = np.searchsorted(up2, pred).clip(1, len(up2) - 1)
            j = np.where(np.abs(up2[j - 1] - pred) < np.abs(up2[j] - pred), j - 1, j)
            ok = (np.abs(up2[j] - pred) < 0.5 * a) & sel
            if ok.sum() < 3:
                return out
            t, s = cue_times[ok], up2[j[ok]]
            a, b = np.polyfit(t, s, 1)
    # a few cue events lie 0.1 to 0.3 s off their pulse; refit without pairs over 0.1 s off
    a, b = np.polyfit(t, s, 1)
    keep = np.abs((s - (a * t + b)) / a) <= 0.1
    if keep.sum() >= 3:
        a, b = np.polyfit(t[keep], s[keep], 1)
    r = (s - (a * t + b)) / a
    out.update(a=a, b=b, n=int(len(t)), n_off=int((np.abs(r) > 0.1).sum()),
               resid=float(np.std(r[np.abs(r) <= 0.1])), max_off=float(np.abs(r).max()))
    return out


def light_off(f470, frac=0.1):
    """Samples where the 470 nm channel is near 0: below frac times the session median [standard;
    the notebook shows these are runs at the end of a session, the light off, and isolated zero
    samples]. Returns a boolean mask."""
    med = np.nanmedian(f470)
    return np.isfinite(f470) & (f470 < frac * med)


def dff(f470, f405, reading="a", exclude=None):
    """Motion-corrected dF/F of the 470 nm signal (Methods: "regressing out the isosbestic
    control signal (405 nm) and computing dF/F") [paper]. The formula is open [criterion]:
    (a) least-squares fit of 405 to 470 over the session, dF/F = (470 - fit) / fit;
    (b) dF/F of each channel against its own session mean, then the least-squares fitted 405
        dF/F subtracted from the 470 dF/F.
    No filtering is named, so none is applied [criterion]. Non-finite samples stay NaN.
    exclude: a mask of samples left out of the fit and the means and set to NaN (the light-off
    samples, a variant the notebook shows); None keeps every finite sample, as read.
    """
    ok = np.isfinite(f470) & np.isfinite(f405)
    if exclude is not None:
        ok &= ~exclude
    out = np.full(f470.shape, np.nan)
    if reading == "a":
        p = np.polyfit(f405[ok], f470[ok], 1)
        fit = np.polyval(p, f405[ok])
        out[ok] = (f470[ok] - fit) / fit
    else:
        d470 = f470[ok] / f470[ok].mean() - 1
        d405 = f405[ok] / f405[ok].mean() - 1
        p = np.polyfit(d405, d470, 1)
        out[ok] = d470 - np.polyval(p, d405)
    return out


def trial_table(codes, times):
    """Cues, the reward of each trial, the next cue, and the trial's ITI by both readings.

    A reward belongs to the trial of the last cue before it [data: one reward per cue, 9 s
    after it in long and short sessions alike]. ITI readings [criterion]: (a) reward to next
    cue, (b) cue to next cue. The last cue of a session has no next cue, so no ITI.
    """
    cues = np.unique(times[codes == CUE])
    rew = np.unique(times[codes == REWARD])
    nxt = np.r_[cues[1:], np.nan]
    k = np.searchsorted(cues, rew, side="right") - 1
    rw = np.full(len(cues), np.nan)
    rw[k[k >= 0]] = rew[k >= 0]
    tt = pd.DataFrame(dict(cue=cues, reward=rw, next_cue=nxt))
    tt["iti_a"] = tt.next_cue - tt.reward
    tt["iti_b"] = tt.next_cue - tt.cue
    return tt


def lick_rates(codes, times, cues):
    """Anticipatory lick rate per trial: lick onsets 5 to 8 s after the cue, over 3 s [paper]."""
    licks = np.sort(times[codes == LICK])
    lo = np.searchsorted(licks, cues + LICK_WINDOW[0], side="left")
    hi = np.searchsorted(licks, cues + LICK_WINDOW[1], side="left")
    return (hi - lo) / (LICK_WINDOW[1] - LICK_WINDOW[0])


def reward_locked_bins(t, x, tt):
    """1-s bins of the signal locked to reward, each trial cut 1 s before the next cue [paper].

    t: sample times on the event clock; x: dF/F. Returns one row per trial and bin: trial,
    bin index k (bin k spans reward + k to reward + k + 1 s), the bin's mean and its sample
    count, and the bin's start relative to reward. A bin keeps only samples before the cut.
    """
    rows = []
    for i, r in tt.dropna(subset=["reward", "next_cue"]).iterrows():
        end = r.next_cue - TRUNC
        if end <= r.reward:
            continue
        i0, i1 = np.searchsorted(t, [r.reward, end])
        tr, xr = t[i0:i1] - r.reward, x[i0:i1]
        k = np.floor(tr / BIN).astype(int)
        good = np.isfinite(xr)
        if not good.any():
            continue
        kk, inv = np.unique(k[good], return_inverse=True)
        s = np.bincount(inv, weights=xr[good])
        c = np.bincount(inv)
        rows.append(pd.DataFrame(dict(trial=i, k=kk, mean=s / c, n=c)))
    if not rows:
        return pd.DataFrame(columns=["trial", "k", "mean", "n"])
    return pd.concat(rows, ignore_index=True)


def load_session(asset_id, readings=("a", "b")):
    """Read one session: header, alignment, trials, licks and reward-locked bins per dF/F reading.

    Only the four photometry arrays and the events are read; the signal is reduced to 1-s
    reward-locked bins before it is returned, so a session costs a few MB at a time.
    """
    h = open_asset(asset_id)
    hd = read_header(h)
    if not hd["has_events"]:
        h.close()
        return hd
    acq = h["acquisition"]
    arr = {c: acq[f"photometry_{c}/data"][:] for c in ("470", "405", "ttl1", "ttl2")}
    h.close()
    tt = trial_table(hd["codes"], hd["event_times"])
    # the stored rate is 1000 times the true one in some files (notebook, finding) [data]
    guess = hd["stored_rate"] / 1000 if hd["stored_rate"] > 1000 else hd["stored_rate"]
    al = align(arr["ttl1"], arr["ttl2"], tt.cue.values, guess)
    hd["align"] = al
    # ttl2 pulse lengths, to check that ttl2 is the cue (8 s) [data]
    up = np.flatnonzero(np.diff((arr["ttl2"] > 0.5).astype(np.int8)) == 1) + 1
    dn = np.flatnonzero(np.diff((arr["ttl2"] > 0.5).astype(np.int8)) == -1) + 1
    m = min(len(up), len(dn))
    hd["ttl2_pulse_s"] = float(np.median((dn[:m] - up[:m]) / al["a"])) if m and np.isfinite(al["a"]) else np.nan
    hd["nan_samples"] = int((~np.isfinite(arr["470"])).sum())
    hd["range470"] = (float(np.nanmin(arr["470"])), float(np.nanmax(arr["470"])))
    hd["range405"] = (float(np.nanmin(arr["405"])), float(np.nanmax(arr["405"])))
    tt["lick_rate"] = lick_rates(hd["codes"], hd["event_times"], tt.cue.values)
    hd["trials"] = tt
    off = light_off(arr["470"])
    run = np.flatnonzero(~off[::-1])
    hd["light_off_samples"] = int(off.sum())
    hd["light_off_end_samples"] = int(run[0]) if len(run) else len(off)  # length of the run at the end
    if np.isfinite(al["a"]):
        t = (np.arange(len(arr["470"])) - al["b"]) / al["a"]
        x = {r: dff(arr["470"], arr["405"], r) for r in readings}
        hd["bins"] = {r: reward_locked_bins(t, x[r], tt) for r in readings}
        # variant: the light-off samples left out of the dF/F fit and set to NaN [notebook]
        for r in readings:
            hd["bins"][r + "x"] = (reward_locked_bins(t, dff(arr["470"], arr["405"], r, off), tt)
                                   if off.any() else hd["bins"][r])
        hd["light_off_end_s"] = hd["light_off_end_samples"] / al["a"]
        hd["last_event_to_end_s"] = float(t[-1] - hd["event_times"].max())
        # mean dF/F (reading a, light-off samples excluded) inside the trial windows, cue to 3 s
        # after reward, and outside them, from the first cue to the last [notebook, verifier]
        xa = dff(arr["470"], arr["405"], readings[0], off)
        inside = np.zeros(len(t), bool)
        for c, r in zip(tt.cue.values, tt.reward.values):
            end = (r if np.isfinite(r) else c + 9.0) + 3.0
            i0, i1 = np.searchsorted(t, [c, end])
            inside[i0:i1] = True
        span = (t >= tt.cue.values[0]) & (t <= tt.cue.values[-1])
        hd["window_means"] = dict(session=float(np.nanmean(xa)), inside=float(np.nanmean(xa[span & inside])),
                                  outside=float(np.nanmean(xa[span & ~inside])))
        # clock check [standard]: cue response (mean dF/F 0 to 1 s after the cue minus the 1 s
        # before), with the cue times shifted by -20 to +20 s, on the TTL-aligned clock and on
        # the files' own time base (sample / rate from 0, with the factor of 1000 removed)
        t_own = np.arange(len(arr["470"])) / guess
        hd["shifts"] = np.arange(-20, 21)
        hd["cue_response"] = {k: np.array([_response(tc, x[readings[0]], tt.cue.values + sh)
                                           for sh in hd["shifts"]])
                              for k, tc in (("aligned", t), ("own", t_own))}
        hd["hash470"] = hashlib.md5(np.nan_to_num(arr["470"]).tobytes()).hexdigest()
    return hd


def _response(t, x, events):
    i = np.searchsorted(t, events)
    w = int(round(1.0 / np.median(np.diff(t[:1000]))))
    ok = (i - w >= 0) & (i + w < len(x)) & (events > t[0]) & (events < t[-1])
    post = np.array([np.nanmean(x[j:j + w]) for j in i[ok]])
    pre = np.array([np.nanmean(x[j - w:j]) for j in i[ok]])
    return float(np.nanmean(post - pre))


def load_sessions(assets, workers=4):
    """load_session over the rows of an asset table, in threads; returns a dict by path."""
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(workers) as ex:
        res = list(ex.map(load_session, assets.asset_id))
    return dict(zip(assets.path, res))


# --- measures of the claims --------------------------------------------------------------

def session_table(sessions):
    """One row per session with events: subject, group, day, start, class by median
    inter-cue interval [paper], trial counts, mean anticipatory lick rate, alignment."""
    rows = []
    for path, s in sessions.items():
        if not s.get("has_events"):
            continue
        tt, al = s["trials"], s["align"]
        rows.append(dict(
            path=path, subject=path.split("/")[0][4:], day=int(path.split("_ses-Day")[1][:-4]),
            start=s["start"], time_base=s["time_base"], stored_rate=s["stored_rate"],
            fitted_rate=al["a"], offset_s=al["b"] / al["a"], n_matched=al["n"],
            n_cues=al["n_cues"], n_edges=al["n_edges"], n_off=al.get("n_off", np.nan),
            resid_ms=al["resid"] * 1e3, ttl2_pulse_s=s["ttl2_pulse_s"],
            nan_samples=s["nan_samples"], hash470=s.get("hash470"),
            n_trials=len(tt), n_rewards=int(tt.reward.notna().sum()),
            median_ici=float(np.median(np.diff(tt.cue))), lick_rate=float(tt.lick_rate.mean())))
    d = pd.DataFrame(rows)
    d["group"] = np.where(d.subject.str.contains("ramp2"), "dLight-ramp2", "FP")
    d["cls"] = np.where(d.median_ici < SHORT_LONG_SPLIT, "short", "long")
    return d.sort_values(["subject", "day"]).reset_index(drop=True)


def tonic_trials(s, corr="a", iti="a", obs="a"):
    """The kept second-half bins of tonic_measure, one row per trial and bin (trial, k, mean)."""
    tt, b = s["trials"], s["bins"][corr]
    lim = tt["iti_" + iti]
    sel = tt.index[(lim >= MIN_ITI) & tt.reward.notna()]
    b = b[b.trial.isin(sel)].copy()
    if b.empty:
        return b
    if obs == "a":
        cnt = b.groupby("k").trial.nunique()
        b = b[b.k.isin(cnt.index[cnt >= MIN_OBS])]
    else:
        b = b[b.n >= MIN_OBS]
    # midpoint relative to reward
    mid = (lim / 2) if iti == "a" else (tt.cue + lim / 2 - tt.reward)
    return b[b.k * BIN >= mid.reindex(b.trial).values]


def early_late(s, corr="a", iti="a", obs="a", start=3):
    """The tonic measure against a level the trace itself sets [notebook, verifier round 2]:
    the mean of the kept bins of tonic_measure's trials that start `start` s or more after
    reward and end at or before the ITI's midpoint (early ITI), and the mean of the
    second-half bins (late ITI, the tonic measure). `start` = 3 s leaves out the reward
    response, as the trial windows of the notebook do (cue to 3 s after reward) [standard].
    The two sets of bins are disjoint. Returns (early, late)."""
    tt, b = s["trials"], s["bins"][corr]
    lim = tt["iti_" + iti]
    sel = tt.index[(lim >= MIN_ITI) & tt.reward.notna()]
    b = b[b.trial.isin(sel)]
    if b.empty:
        return np.nan, np.nan
    if obs == "a":
        cnt = b.groupby("k").trial.nunique()
        b = b[b.k.isin(cnt.index[cnt >= MIN_OBS])]
    else:
        b = b[b.n >= MIN_OBS]
    mid = ((lim / 2) if iti == "a" else (tt.cue + lim / 2 - tt.reward)).reindex(b.trial).values
    early = b[(b.k * BIN >= start) & ((b.k + 1) * BIN <= mid)]["mean"]
    late = b[b.k * BIN >= mid]["mean"]
    return (float(early.mean()) if len(early) else np.nan), (float(late.mean()) if len(late) else np.nan)


def tonic_measure(s, corr="a", iti="a", obs="a"):
    """Per-session tonic dF/F: mean over the 1-s reward-locked bins from the midpoint of the
    ITI to 1 s before the next cue, in trials with ITI >= 30 s [paper, Methods, Floeder].

    Readings [criterion]: corr, the dF/F formula (see dff); iti, (a) reward to next cue or
    (b) cue to next cue, for the ITI's length and midpoint; obs, what the 20-observation rule
    counts, (a) the trials contributing to a bin (bins of the session's selected trials with
    fewer than 20 are dropped) or (b) the samples in a trial's bin (bins of under 20 samples
    are dropped). A bin is in the second half when its start is at or after the midpoint
    [standard]. The measure is the mean over the kept trial bins.
    corr may also be "ax" or "bx", the readings with the light-off samples excluded.
    Returns (measure, number of trials, number of trial bins).
    """
    b = tonic_trials(s, corr, iti, obs)
    if b.empty:
        return np.nan, 0, 0
    return (float(b["mean"].mean()) if len(b) else np.nan), int(b.trial.nunique()), len(b)


def last_bin(s, corr="a", obs="a"):
    """dF/F of the last kept 1-s reward-locked bin before the next cue, for the short-ITI
    part of fig4b [criterion]. obs (a): the session's mean trace over trials, bins with
    under 20 trials dropped, its last bin; (b): each trial's last bin of 20 samples or more,
    averaged over trials."""
    tt, b = s["trials"], s["bins"][corr]
    if b.empty:
        return np.nan
    if obs == "a":
        g = b.groupby("k").agg(m=("mean", "mean"), n=("trial", "nunique"))
        g = g[g.n >= MIN_OBS]
        return float(g.m.iloc[-1]) if len(g) else np.nan
    b = b[b.n >= MIN_OBS]
    return float(b.sort_values("k").groupby("trial")["mean"].last().mean())


def lme_trend(df, y, x):
    """Linear mixed-effects model y ~ x with random intercepts and slopes per subject [paper,
    Methods, Floeder: "linear mixed-effects models with random intercepts and slopes per
    subject"], fitted by REML with statsmodels' default optimiser, others where it fails (below)
    [standard]. Also the two
    readings of the printed r [criterion]: Pearson r over all subject-session values pooled,
    and after removing each subject's means. Returns a dict."""
    import statsmodels.formula.api as smf
    from scipy import stats
    import warnings
    df = df[[y, x, "subject"]].dropna().rename(columns={y: "y", x: "x"})
    # fitted on standardised x and y, which helps the optimiser with dF/F values near 0.005;
    # the slope is converted back to the original units and its p-value is unchanged [standard]
    sx, sy = df.x.std(), df.y.std()
    z = pd.DataFrame(dict(x=(df.x - df.x.mean()) / sx, y=(df.y - df.y.mean()) / sy, subject=df.subject))
    # a fit that does not converge with the default optimiser, or gives no p-value, is tried
    # again with others, and the first that converges with a p-value is kept; when none does, the
    # default fit is reported as it is. optimiser names which [standard]
    fits = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for method in ("default", "lbfgs", "powell", "nm"):
            try:
                kw = {} if method == "default" else dict(method=method)
                m = smf.mixedlm("y ~ x", z, groups=z.subject, re_formula="~x").fit(reml=True, **kw)
                fits.append((m.params["x"] * sy / sx, m.pvalues["x"], bool(m.converged), method))
            except Exception as e:  # reported in the notebook
                fits.append((np.nan, np.nan, f"failed: {e}", method))
            if fits[-1][2] is True and np.isfinite(fits[-1][1]):
                break
    good = [f for f in fits if f[2] is True and np.isfinite(f[1])]
    slope, p, conv, used = good[0] if good else fits[0]
    r_pooled, p_pooled = stats.pearsonr(df.x, df.y)
    dm = df.groupby("subject")[["x", "y"]].transform(lambda v: v - v.mean())
    r_within = stats.pearsonr(dm.x, dm.y)[0]
    return dict(slope=slope, p=p, converged=conv, optimiser=used, r_pooled=r_pooled, p_pooled=p_pooled,
                r_within=r_within, n_sessions=len(df), n_subjects=df.subject.nunique())
