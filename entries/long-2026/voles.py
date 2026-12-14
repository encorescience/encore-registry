"""Loading and measures for DANDI:001700 (Long, Hughes, Kumar et al. 2026, Nature Communications).

Each NWB file is one assay of one focal prairie vole: the processed Delta F/F of the NAc
(`processing/ophys/dFF`, 95.37 Hz), the hand-scored behavior (`intervals/
raw_manual_behavior_annotations`) on the same clock, and the assay metadata
(`general/vole_metadata`). Files are streamed with remfile and h5py; nothing is written to disk.

Where each parameter comes from:
- The neural method (events, -2 to 5 s traces z-scored to -2 to 0 s, peak and AUC over 0 to 2 s,
  AUC as trapz over samples, Box-Cox after adding |min| + 1, removal of traces that are 3 scaled
  MAD outliers in both peak and AUC, LME with vole as random intercept, effects coding, F tests,
  pairwise LMEs with Sidak correction): the claims file's opening comment ("the neural method"),
  which cites the Methods (Photometry Analysis; Photometry data) and the paper's code.
- The 2 s rule for social bouts and for the onsets of social touch: Table 1 and Methods
  (Photometry Analysis, "For social touch behaviors, we excluded bouts in which social behavior
  ... occurred within the 2 s prior").
- Which animals enter each assay's analysis: Supplementary File 1, sheet "Voles utilized" (Table 2
  of the paper's supplement), taken from the paper (protocol, author step 1.6).
- The male preference groups named in the paper's code (makeLfData.m, figure_3.m), as the claims
  file quotes them.
- The F test denominator degrees of freedom (N minus the number of fixed effects) is MATLAB
  fitlme's default residual method, which the paper's code (runLME.m) uses; the fit is by maximum
  likelihood, fitlme's default. Both are assumptions about the code's defaults, stated here.
- The mixed-effects Cox regression (`coxme`): the Methods (Survival regressions) name R's coxme;
  the fit follows coxme's method, with Breslow ties in place of Efron's (stated in the notebook).
- The demodulation of the raw channels (`demod_paper`): the paper's code
  (preprocessData_withTrimming.m, segSpectrogram.m), each setting cited in the docstring.
"""
from __future__ import annotations

import json
import urllib.request
import warnings
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
from scipy import stats

DANDISET = "001700"
VERSION = "0.260729.2330"
API = "https://api.dandiarchive.org/api"

# Assay names in the files and the paper's names for them.
ASSAYS = {
    "introduction": "intro",
    "timed_mating": "mating",
    "PPT": "ppt",
    "separation_reun": "reunion",
    "aggression": "stranger",
    "control_sociability_test": "sociability",
}
DURATION = {"intro": 1800.0, "mating": 1800.0, "reunion": 1800.0, "stranger": 1200.0, "ppt": 10800.0}

# Supplementary File 1, sheet "Voles utilized": animals excluded from each assay.
EXCLUDED = {
    "intro": {"V1618", "B1669", "V3974", "V4112", "V3582", "V4485", "V4064", "V8546"},
    "mating": {"V5488", "V3580", "V4485", "V4064"},
    "ppt": {"V1259", "V1618", "V3974", "V3977", "V5488", "V3583", "V4011", "B1661"},
    "reunion": {"V1259", "V1618", "V2210", "V2211", "V3580"},
    "stranger": {"V1259", "V1618", "V3977", "V4112", "V3580"},
}
# Male PPT groups as named in the paper's code (claims file, opening comment).
SPREF_CODE = {"V5161", "V5168", "V5457"}
NOPREF_CODE = {"V3975"}

# Behavior labels. Dyadic assays: Investigate = non-AG sniff, Sniff = AG sniff, Huddle =
# side-by-side contact (claims file, opening comment). In the PPT the same three carry a side,
# with "Interact" for the non-AG sniff.
NONAG, AG, SBS = "Investigate", "Sniff", "Huddle"
SOCIAL = (NONAG, AG, SBS)
NOT_BEHAVIOR = {"No interaction", "Start assay", "Assay start", "Intervention", "Don't Score",
                "Left", "Right", "Center"}
PPT_SOCIAL = {"Interact": NONAG, "Sniff": AG, "Huddle": SBS}

FS = 95.367431640625  # Hz, the dFF sampling rate in every file (checked in the notebook)
PRE, POST, WIN = 2.0, 5.0, 2.0


# ----------------------------------------------------------------------------------------------
# Loading

def list_assets():
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        with urllib.request.urlopen(url) as r:
            page = json.load(r)
        out += page["results"]
        url = page["next"]
    return out


def s3_url(asset_id):
    req = urllib.request.Request(f"{API}/assets/{asset_id}/download/", method="HEAD")

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None

    opener = urllib.request.build_opener(NoRedirect)
    try:
        opener.open(req)
    except urllib.error.HTTPError as e:
        return e.headers["Location"]
    raise RuntimeError("no redirect for asset " + asset_id)


def _str(x):
    x = x[()] if hasattr(x, "shape") else x
    return x.decode() if isinstance(x, bytes) else x


def load_session(asset):
    """Read one file: metadata, annotations and dFF (data and timestamps)."""
    for attempt in range(4):
        try:
            with h5py.File(remfile.File(s3_url(asset["asset_id"])), "r") as h:
                vm = h["general/vole_metadata"]
                meta = {k: _str(vm[k]) for k in vm.keys()}
                at = vm["assay_type"]
                meta.update({k: _str(v) for k, v in at.attrs.items()
                             if k not in ("namespace", "neurodata_type", "object_id")})
                sub = h["general/subject"]
                meta.update(subject=_str(sub["subject_id"]), sex=_str(sub["sex"]),
                            genotype=_str(sub["genotype"]), path=asset["path"],
                            identifier=_str(h["identifier"]))
                ann = h["intervals/raw_manual_behavior_annotations"]
                ann = pd.DataFrame({"start": ann["start_time"][:], "stop": ann["stop_time"][:],
                                    "label": [_str(b) for b in ann["Behavior"][:]]})
                d = h["processing/ophys/dFF"]
                dff = d["data"][:].astype(np.float64)
                ts = d["timestamps"][:]
                meta["raw_rate"] = float(h["acquisition/GCaMP_response_series/starting_time"].attrs["rate"])
                meta["raw_n"] = h["acquisition/GCaMP_response_series/data"].shape[0]
                meta["dff_unit"] = _str(d["data"].attrs.get("unit", ""))
                vts = h["acquisition/behavior_video/timestamps"][:]
            meta["assay"] = ASSAYS[meta["assay_type"]]
            return dict(meta=meta, ann=to_photometry_clock(ann, vts), ann_raw=ann, dff=dff, ts=ts,
                        vts=vts)
        except (OSError, KeyError) as e:  # network hiccups: retry, then fail loudly
            err = e
    raise RuntimeError(f"could not read {asset['path']}: {err!r}")


BORIS_FPS = 20.0


def media_to_clock(t, vts):
    """BORIS scores in media time at an assumed 20 frames per second. The paper's code
    (getInterpTimes.m) takes the frame number round(t * 20) and looks up that frame's TDT time
    (frameTimes(nrFrames), MATLAB indexing from 1, frame 0 set to 1). The same here."""
    n = np.round(np.asarray(t, float) * BORIS_FPS).astype(int)
    n = np.clip(n, 1, len(vts))
    return vts[n - 1]


def to_photometry_clock(ann, vts):
    a = ann.copy()
    a["start"] = media_to_clock(ann.start.values, vts)
    a["stop"] = media_to_clock(ann.stop.values, vts)
    return a


def load_all(threads=8):
    """Stream every NWB file of the pinned version. Returns (sessions, assets)."""
    assets = [a for a in list_assets() if a["path"].endswith(".nwb")]
    assets.sort(key=lambda a: a["path"])
    with ThreadPoolExecutor(threads) as ex:
        sessions = list(ex.map(load_session, assets))
    return sessions, assets


def session_table(sessions):
    rows = []
    for i, s in enumerate(sessions):
        m = s["meta"]
        rows.append(dict(i=i, subject=m["subject"], sex=m["sex"], genotype=m["genotype"],
                         assay=m["assay"], path=m["path"], duration=float(m["duration"]),
                         n_dff=len(s["dff"]), n_ann=len(s["ann"]),
                         exclude_flag=bool(m["exclude_flag"]),
                         partner_chamber=m.get("partner_chamber"),
                         days=m.get("days_post_pairing")))
    return pd.DataFrame(rows)


def drop_duplicates(sessions):
    """Keep one copy of each session deposited twice (files named ..._obj-<x>_image.nwb with the
    same session time and the same annotations). Returns kept sessions and the dropped pairs."""
    keep, seen, dropped = [], {}, []
    for s in sessions:
        key = s["meta"]["path"].split("_obj-")[0]
        if key in seen:
            dropped.append((seen[key]["meta"]["path"], s["meta"]["path"]))
            continue
        seen[key] = s
        keep.append(s)
    return keep, dropped


def assay_start(ann):
    st = ann[ann.label.isin(["Start assay", "Assay start"])].start
    return float(st.iloc[0])


def included(subject, assay):
    return subject not in EXCLUDED.get(assay, set())


# ----------------------------------------------------------------------------------------------
# Behavior

def ppt_side_table(s):
    """PPT annotations with each event's behavior, side and stimulus (partner or stranger)."""
    ann = s["ann"].copy()
    pside = s["meta"]["partner_chamber"].lower()
    parts = ann.label.str.rsplit(" ", n=1)
    side = parts.str[-1].str.lower().where(parts.str.len() == 2)
    ann["side"] = np.where(ann.label.isin(["Left", "Right"]), ann.label.str.lower(), side)
    ann["beh"] = np.where(parts.str.len() == 2, parts.str[0], ann.label)
    ann["beh"] = ann.beh.map(lambda b: PPT_SOCIAL.get(b, b))
    ann["stim"] = np.where(ann.side == pside, "partner", np.where(ann.side.isin(["left", "right"]),
                                                                    "stranger", None))
    return ann


def window(s):
    t0 = assay_start(s["ann"])
    return t0, t0 + DURATION[s["meta"]["assay"]]


def clip_events(ann, t0, t1):
    a = ann[(ann.stop > t0) & (ann.start < t1)].copy()
    a["start"] = a.start.clip(t0, t1)
    a["stop"] = a.stop.clip(t0, t1)
    return a


def behavior_events(ann):
    """Scored behaviors (not no interaction, chamber states, intervention or markers)."""
    return ann[~ann.label.isin(NOT_BEHAVIOR) & ~ann.label.isin(["Left", "Right", "Center"])]


def social_bouts(ev, social_labels=SOCIAL, gap=2.0):
    """Social bouts (Table 1): sequences of scored behaviors separated by less than 2 s of no
    interaction, initiated by non-AG sniff, AG sniff or side-by-side contact. `ev` holds the scored
    behavior events (columns start, stop, beh). Returns a frame of bouts with first behavior."""
    ev = ev.sort_values("start")
    bouts, cur = [], None
    for r in ev.itertuples():
        if cur is not None and r.start - cur["stop"] < gap:
            cur["stop"] = max(cur["stop"], r.stop)
            cur["n"] += 1
        else:
            if cur is not None:
                bouts.append(cur)
            cur = dict(start=r.start, stop=r.stop, first=r.beh, n=1)
    if cur is not None:
        bouts.append(cur)
    b = pd.DataFrame(bouts, columns=["start", "stop", "first", "n"])
    return b[b["first"].isin(social_labels)].reset_index(drop=True)


def dyadic_behavior(s):
    """Per-session behavior measures of a dyadic assay, within the assay window."""
    t0, t1 = window(s)
    dur = t1 - t0
    a = clip_events(s["ann"], t0, t1)
    ev = behavior_events(a).rename(columns={"label": "beh"})
    b = social_bouts(ev)
    out = dict(social_pct=100 * (b.stop - b.start).sum() / dur, n_bouts=len(b))
    for lab in [NONAG, AG, SBS, "Strike", "Mount", "Intromission"]:
        e = ev[ev.beh == lab]
        out[f"{lab}_pct"] = 100 * (e.stop - e.start).sum() / dur
        out[f"{lab}_n"] = len(e)
    tot = sum(out[f"{l}_pct"] for l in SOCIAL)
    for lab in SOCIAL:
        out[f"{lab}_share"] = 100 * out[f"{lab}_pct"] / tot if tot > 0 else np.nan
        out[f"{lab}_init"] = 100 * (b["first"] == lab).mean() if len(b) else np.nan
    sb = ev[ev.beh == SBS]
    out["sbs_bout_p95"] = float(np.percentile(sb.stop - sb.start, 95)) if len(sb) else np.nan
    return out


def ppt_behavior(s):
    """Per-session PPT measures by stimulus, within the 3 h window."""
    t0, t1 = window(s)
    dur = t1 - t0
    a = clip_events(ppt_side_table(s), t0, t1)
    out = {}
    for stim in ["partner", "stranger"]:
        ev = a[(a.stim == stim) & a.beh.isin(SOCIAL + ("Attack", "Mount/Intromit"))]
        b = social_bouts(ev)
        out[f"social_{stim}"] = 100 * (b.stop - b.start).sum() / dur
        for lab in SOCIAL:
            e = ev[ev.beh == lab]
            out[f"{lab}_{stim}"] = 100 * (e.stop - e.start).sum() / dur
            out[f"{lab}_n_{stim}"] = len(e)
    # chamber entries: first event on a side after a Center event
    ent = ppt_transitions(s)
    for stim in ["partner", "stranger"]:
        out[f"entries_{stim}"] = int(((ent.kind == "entry") & (ent.stim == stim)).sum())
    for k, lab in [("social", "social"), ("sbs", SBS)]:
        p, q = out[f"{lab}_partner"], out[f"{lab}_stranger"]
        out[f"{k}_index"] = (p - q) / (p + q) if p + q > 0 else np.nan
    p, q = out["entries_partner"], out["entries_stranger"]
    out["entry_index"] = (p - q) / (p + q) if p + q > 0 else np.nan
    return out


def ppt_transitions(s):
    """Chamber entries (Center to a side; time = onset of the first event on that side) and exits
    (a side to Center; time = onset of Center), within the 3 h window."""
    t0, t1 = window(s)
    a = ppt_side_table(s)
    a = a[(a.start >= t0) & (a.start < t1)]
    loc = np.where(a.label == "Center", "center", a.side.fillna(""))
    rows, prev, prev_stim = [], None, None
    for t, l, st in zip(a.start.values, loc, a.stim.values):
        if l == "":
            continue
        if prev == "center" and l in ("left", "right"):
            rows.append(dict(t=t, kind="entry", stim=st))
        elif prev in ("left", "right") and l == "center":
            rows.append(dict(t=t, kind="exit", stim=prev_stim))
        if l != prev:
            prev, prev_stim = l, (st if l in ("left", "right") else prev_stim)
    return pd.DataFrame(rows, columns=["t", "kind", "stim"])


# ----------------------------------------------------------------------------------------------
# Events for the neural analyses

def in_intervention(ann, t):
    iv = ann[ann.label == "Intervention"]
    return np.array([((iv.start <= x) & (iv.stop >= x)).any() for x in np.atleast_1d(t)], bool)


def touch_onsets(s, labels, require_clear=True, beh_col="label", ann=None):
    """Onsets of the given behaviors in the assay window, outside intervention. With
    require_clear, onsets with any scored behavior in the 2 s before are dropped (the 2 s of no
    interaction of Table 1 and the Methods; a strike in the baseline is thereby also excluded)."""
    ann = s["ann"] if ann is None else ann
    t0, t1 = window(s)
    if beh_col == "label":
        beh = behavior_events(ann)
    else:
        beh = ann[~ann[beh_col].isin(NOT_BEHAVIOR) & ann[beh_col].notna()]
    ev = beh[beh[beh_col].isin(labels) & (beh.start >= t0) & (beh.start < t1)]
    keep = []
    bs, be = beh.start.values, beh.stop.values
    for r in ev.itertuples():
        t = r.start
        if require_clear and ((be > t - PRE) & (bs < t - 1e-9)).any():
            keep.append(False)
            continue
        keep.append(True)
    ev = ev[np.array(keep, bool)] if len(ev) else ev
    ev = ev[~in_intervention(ann, ev.start.values)] if len(ev) else ev
    return ev


def ppt_bout_onsets(s):
    a = ppt_side_table(s)
    ev = touch_onsets(s, SOCIAL + ("Attack", "Mount/Intromit"), ann=a, beh_col="beh")
    ev = ev[ev.beh.isin(SOCIAL)]
    return pd.DataFrame({"t": ev.start.values, "stim": ev.stim.values, "first": ev.beh.values})


def transition_onsets(s, kind, rule="methods"):
    """PPT chamber entries or exits. rule 'methods': drop those with a strike or another chamber
    transition in the 2 s baseline (Methods, Photometry Analysis). rule 'code': keep only those
    at least 2 s after the previous transition of the same kind (figure_2.m, ieiType
    'thisBehavior')."""
    tr = ppt_transitions(s)
    a = ppt_side_table(s)
    strikes = a[a.beh == "Attack"].start.values
    sel = tr[tr.kind == kind]
    keep = []
    for r in sel.itertuples():
        if rule == "methods":
            other = tr.t.values
            bad = ((other >= r.t - PRE) & (other < r.t - 1e-9)).any() or \
                ((strikes >= r.t - PRE) & (strikes < r.t)).any()
        else:
            same = sel.t.values
            bad = ((same >= r.t - PRE) & (same < r.t - 1e-9)).any()
        keep.append(not bad)
    sel = sel[np.array(keep, bool)] if len(sel) else sel
    sel = sel[~in_intervention(a, sel.t.values)] if len(sel) else sel
    return sel.reset_index(drop=True)


# ----------------------------------------------------------------------------------------------
# Traces

def traces(s, times, signal=None):
    """z-scored traces from -2 to 5 s around each time, z to the -2 to 0 s mean and SD.
    Returns (Z, peak, auc, ok); peak is the max of z from 0 to 2 s and auc its trapz over samples
    (z x samples)."""
    x = s["dff"] if signal is None else signal
    ts = s["ts"]
    npre, npost = int(round(PRE * FS)), int(round(POST * FS))
    nwin = int(round(WIN * FS))
    Z, pk, au, ok = [], [], [], []
    for t in np.atleast_1d(times):
        i = int(np.searchsorted(ts, t))
        if i - npre < 0 or i + npost >= len(x):
            ok.append(False)
            continue
        seg = x[i - npre:i + npost + 1]
        base = seg[:npre]
        sd = base.std(ddof=1)
        if not np.isfinite(seg).all() or sd == 0:
            ok.append(False)
            continue
        z = (seg - base.mean()) / sd
        Z.append(z)
        resp = z[npre:npre + nwin + 1]
        pk.append(resp.max())
        au.append(np.trapezoid(resp))
        ok.append(True)
    return np.array(Z), np.array(pk), np.array(au), np.array(ok, bool)


TRACE_T = np.arange(-int(round(PRE * FS)), int(round(POST * FS)) + 1) / FS


# ----------------------------------------------------------------------------------------------
# Statistics

def boxcox_shift(x):
    x = np.asarray(x, float)
    y, lam = stats.boxcox(x + abs(x.min()) + 1)
    return y, lam


def mad_outlier(x):
    """MATLAB isoutlier default: more than 3 scaled MAD from the median."""
    med = np.median(x)
    mad = 1.4826 * np.median(np.abs(x - med))
    return np.abs(x - med) > 3 * mad


def prepare(df):
    """Box-Cox transform peak and AUC pooled over the table, and drop traces that are outliers
    in both. Returns the kept table with columns peak_bc and auc_bc, and the number dropped."""
    df = df.copy()
    df["peak_bc"], _ = boxcox_shift(df.peak)
    df["auc_bc"], _ = boxcox_shift(df.auc)
    out = mad_outlier(df.peak_bc.values) & mad_outlier(df.auc_bc.values)
    return df[~out].reset_index(drop=True), int(out.sum())


def _ri_fit(X, y, g):
    """ML fit of y = X b + u_g + e with a random intercept per group. Profiles the variance ratio
    gamma = var(u) / var(e) on a bounded 1-D search. Returns b, cov(b), sigma2, gamma."""
    from scipy.optimize import minimize_scalar
    groups = [np.flatnonzero(g == k) for k in np.unique(g)]
    N = len(y)
    sx = [X[i].sum(0) for i in groups]
    sy = [y[i].sum() for i in groups]
    XtX, Xty = X.T @ X, X.T @ y
    ns = np.array([len(i) for i in groups], float)

    def solve(gam):
        A, c = XtX.copy(), Xty.copy()
        for n, a, b in zip(ns, sx, sy):
            w = gam / (1 + n * gam)
            A -= w * np.outer(a, a)
            c -= w * a * b
        beta = np.linalg.solve(A, c)
        r = y - X @ beta
        rr = r @ r - sum(gam / (1 + n * gam) * r[i].sum() ** 2 for n, i in zip(ns, groups))
        s2 = rr / N
        nll = 0.5 * (N * np.log(2 * np.pi * s2) + np.log1p(ns * gam).sum() + N)
        return nll, beta, s2, A

    res = minimize_scalar(lambda lg: solve(np.exp(lg))[0], bounds=(-20, 8), method="bounded")
    gam = np.exp(res.x)
    if solve(0.0)[0] <= res.fun:
        gam = 0.0
    nll, beta, s2, A = solve(gam)
    return beta, s2 * np.linalg.inv(A), s2, gam


def lme(df, y, factors, group="vole"):
    """LME y ~ factors with all interactions (effects coding) + (1|vole), by ML. Returns a table
    of F tests per term (F = Wald chi2 / q, denominator df = N - p, MATLAB fitlme's residual
    method) and a dict with the fit."""
    import patsy
    rhs = "*".join(f"C({f}, Sum)" for f in factors)
    X = patsy.dmatrix(rhs, df, return_type="dataframe")
    beta, cov, s2, gam = _ri_fit(X.values, df[y].values.astype(float), df[group].values)
    n, p = X.shape
    rows = []
    di = X.design_info
    for term, sl in di.term_name_slices.items():
        if term == "Intercept":
            continue
        b, Vb = beta[sl], cov[sl, sl]
        q = len(b)
        F = float(b @ np.linalg.solve(Vb, b)) / q
        name = " x ".join(t.split(",")[0][2:] for t in term.split(":"))
        rows.append(dict(term=name, F=F, df1=q, df2=n - p, p=float(stats.f.sf(F, q, n - p))))
    return pd.DataFrame(rows), dict(beta=pd.Series(beta, X.columns), s2=s2, gamma=gam)


def pair_lme(df, y, col, a, b, group="vole"):
    """Pairwise LME between two cells (values of `col`), y ~ cell + (1|vole). Returns the
    uncorrected p, the F and the medians of a and b."""
    d = df[df[col].isin([a, b])].copy()
    d["cell"] = (d[col] == a).astype(int)
    t, _ = lme(d, y, ["cell"], group)
    return dict(a=a, b=b, F=t.F[0], p=t.p[0], med_a=d.loc[d.cell == 1, y].median(),
                med_b=d.loc[d.cell == 0, y].median(), n_a=int(d.cell.sum()), n_b=int((1 - d.cell).sum()))


def sidak(p, m):
    return 1 - (1 - np.asarray(p, float)) ** m


def emd_1d(a, b):
    return stats.wasserstein_distance(a, b)


def perm_test(stat, x, labels, rng, n=10000):
    """Permutation test: shuffle labels n times; p = fraction of null >= observed (two-sided for
    statistics that are distances or F)."""
    obs = stat(x, labels)
    null = np.array([stat(x, rng.permutation(labels)) for _ in range(n)])
    return obs, float((null >= obs - 1e-12).mean())


def f_stat(x, labels):
    """One-way ANOVA F (the same value as scipy.stats.f_oneway, computed directly for speed)."""
    x = np.asarray(x, float)
    gs = np.unique(labels)
    m = x.mean()
    ssb = sse = 0.0
    for g in gs:
        xg = x[labels == g]
        mg = xg.mean()
        ssb += len(xg) * (mg - m) ** 2
        sse += ((xg - mg) ** 2).sum()
    return (ssb / (len(gs) - 1)) / (sse / (len(x) - len(gs)))


def t_abs(x, labels):
    g = np.unique(labels)
    return abs(stats.ttest_ind(x[labels == g[0]], x[labels == g[1]]).statistic)


# ----------------------------------------------------------------------------------------------
# Tables and behavior statistics

def neural_rows(sessions, onsets, **labels):
    """Run `onsets(s)` (a frame with column t and optional label columns) on each session and
    return one row per kept trace with vole, sex, genotype, peak, auc and the label columns."""
    rows, Zs = [], []
    for s in sessions:
        ev = onsets(s)
        if len(ev) == 0:
            continue
        Z, pk, au, ok = traces(s, ev.t.values)
        ev = ev[ok].reset_index(drop=True)
        m = s["meta"]
        d = ev.drop(columns="t").assign(vole=m["subject"], sex=m["sex"], geno=m["genotype"],
                                        peak=pk, auc=au, **labels)
        rows.append(d)
        Zs.append(Z)
    return pd.concat(rows, ignore_index=True), (np.vstack(Zs) if Zs else np.zeros((0, len(TRACE_T))))


def onsets_of(labels, require_clear=True):
    def f(s):
        ev = touch_onsets(s, labels, require_clear)
        return pd.DataFrame({"t": ev.start.values, "beh": ev.label.values})
    return f


def anova2(df, y, a, b):
    """Two-way ANOVA with interaction, type III sums of squares with effects coding (Prism's
    choice for unbalanced designs)."""
    import statsmodels.formula.api as smf
    from statsmodels.stats.anova import anova_lm
    m = smf.ols(f"{y} ~ C({a}, Sum)*C({b}, Sum)", df).fit()
    t = anova_lm(m, typ=3).drop(index="Intercept")
    t.index = [i.replace("C(", "").replace(", Sum)", "").replace(":", " x ") for i in t.index]
    return t, m


def posthoc_pooled(df, y, cell, pairs, mse, dfres):
    """Sidak post hoc tests between cell means with the pooled ANOVA error (Prism's Sidak
    multiple comparisons after a two-way ANOVA)."""
    rows = []
    for a, b in pairs:
        xa, xb = df.loc[df[cell] == a, y], df.loc[df[cell] == b, y]
        se = np.sqrt(mse * (1 / len(xa) + 1 / len(xb)))
        t = (xa.mean() - xb.mean()) / se
        p = 2 * stats.t.sf(abs(t), dfres)
        rows.append(dict(a=a, b=b, diff=xa.mean() - xb.mean(), t=t, p=p))
    r = pd.DataFrame(rows)
    r["p_sidak"] = sidak(r.p, len(pairs))
    return r


def rm_anova_2x2(wide, between, w1, w2):
    """Two-way repeated measures ANOVA, one between factor and a within factor of two levels
    (columns w1 and w2 of `wide`). Uses the identity that with two within levels the within main
    effect and the interaction are the tests on the per-animal difference. Returns F and p for
    the between factor, the within factor and the interaction."""
    d = wide[w1] - wide[w2]
    s = (wide[w1] + wide[w2]) / 2
    g = wide[between].values
    levels = np.unique(g)
    k, n = len(levels), len(d)
    # interaction: one-way ANOVA of the differences across groups
    Fi = stats.f_oneway(*[d[g == l] for l in levels])
    # within main effect: unweighted mean of group means of d against 0, with the pooled error
    means = np.array([d[g == l].mean() for l in levels])
    ns = np.array([(g == l).sum() for l in levels])
    sse = sum(((d[g == l] - d[g == l].mean()) ** 2).sum() for l in levels)
    mse = sse / (n - k)
    est = means.mean()
    se = np.sqrt(mse * (1 / ns).sum() / k ** 2)
    Fw = (est / se) ** 2
    Fb = stats.f_oneway(*[s[g == l] for l in levels])
    return pd.DataFrame([
        dict(term=between, F=Fb.statistic, df1=k - 1, df2=n - k, p=Fb.pvalue),
        dict(term="within", F=Fw, df1=1, df2=n - k, p=stats.f.sf(Fw, 1, n - k)),
        dict(term=f"{between} x within", F=Fi.statistic, df1=k - 1, df2=n - k, p=Fi.pvalue)])


def genpoisson(df, formula):
    """Generalized Poisson GLM (statsmodels GeneralizedPoisson, p=1). Returns the fit."""
    from statsmodels.discrete.discrete_model import GeneralizedPoisson
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return GeneralizedPoisson.from_formula(formula, df, p=1).fit(disp=0, maxiter=500)


def markov(s, t_len=1800.0):
    """Transition probabilities between no interaction, non-AG sniff, AG sniff and side-by-side
    contact in the introduction (Methods, Markov chains; makeMarkov.m as the claims file gives
    it): intervention, markers and point events removed, other states dropped, self transitions
    set to zero, rows normalised."""
    t0, t1 = window(s)
    a = s["ann"]
    a = a[(a.start >= t0) & (a.start < t1)]
    states = ["No interaction", NONAG, AG, SBS]
    seq = [l for l in a.label if l in states]
    M = np.zeros((4, 4))
    for x, y in zip(seq[:-1], seq[1:]):
        M[states.index(x), states.index(y)] += 1
    np.fill_diagonal(M, 0)
    rs = M.sum(1, keepdims=True)
    return np.divide(M, rs, out=np.full_like(M, np.nan), where=rs > 0)


# ----------------------------------------------------------------------------------------------
# Mixed-effects Cox regression

def _cox_derivs(W, time, event, gam):
    """Breslow partial log-likelihood of eta = W gam, with its gradient and negative Hessian."""
    o = np.argsort(-time, kind="stable")
    W, time, event = W[o], time[o], event[o]
    eta = W @ gam
    w = np.exp(eta - eta.max())
    S0 = np.cumsum(w)
    S1 = np.cumsum(w[:, None] * W, axis=0)
    S2 = np.cumsum(w[:, None, None] * (W[:, :, None] * W[:, None, :]), axis=0)
    # within tied times the risk set is the last row of the tie (time sorted descending)
    last = np.r_[np.flatnonzero(time[1:] != time[:-1]), len(time) - 1]
    idx = np.searchsorted(last, np.arange(len(time)))
    idx = last[idx]
    e = event.astype(bool)
    s0, s1, s2 = S0[idx][e], S1[idx][e], S2[idx][e]
    ll = float((eta[e] - eta.max()).sum() - np.log(s0).sum())
    grad = W[e].sum(0) - (s1 / s0[:, None]).sum(0)
    m = s1 / s0[:, None]
    H = (s2 / s0[:, None, None]).sum(0) - np.einsum("ij,ik->jk", m, m)
    return ll, grad, H


def coxme(X, time, event, group, theta=None):
    """Cox regression with a normal random intercept per group (frailty b_g ~ N(0, theta)), fit as
    R's coxme does: the penalized partial likelihood is maximized over the fixed and random
    effects for a given theta, and theta maximizes its Laplace approximation of the integrated
    partial likelihood, PPL - log det(I + theta H_bb) / 2. Ties by Breslow's method (coxme uses
    Efron's; the latencies here are times in seconds and rarely tie). Wald z for the fixed
    effects from the inverse of the penalized information. An implementation of the paper's
    model (Methods, Survival regressions: mixed effects Cox regression, R coxme), written here
    because R is not in the entry's environment."""
    from scipy.optimize import minimize_scalar
    X = np.asarray(X, float)
    levels, gi = np.unique(np.asarray(group), return_inverse=True)
    Z = np.zeros((len(gi), len(levels)))
    Z[np.arange(len(gi)), gi] = 1.0
    W = np.hstack([X, Z])
    p, q = X.shape[1], Z.shape[1]
    time, event = np.asarray(time, float), np.asarray(event, int)

    def fit(th, start=None):
        gam = np.zeros(p + q) if start is None else start.copy()
        P = np.zeros((p + q, p + q))
        P[p:, p:] = np.eye(q) / th
        def obj(g):
            ll, gr, H = _cox_derivs(W, time, event, g)
            return ll - 0.5 * g @ P @ g, gr - P @ g, H + P
        f, gr, H = obj(gam)
        for _ in range(100):
            step = np.linalg.solve(H, gr)
            t = 1.0
            while True:
                f2, gr2, H2 = obj(gam + t * step)
                if f2 >= f - 1e-10 or t < 1e-6:
                    break
                t /= 2
            gam = gam + t * step
            done = abs(f2 - f) < 1e-9
            f, gr, H = f2, gr2, H2
            if done:
                break
        Hbb = H[p:, p:] - P[p:, p:]
        lap = f - 0.5 * np.linalg.slogdet(np.eye(q) + th * Hbb)[1]
        return lap, gam, H

    if theta is None:
        r = minimize_scalar(lambda lt: -fit(np.exp(lt))[0], bounds=(np.log(1e-6), np.log(10.0)), method="bounded")
        theta = float(np.exp(r.x))
    lap, gam, H = fit(theta)
    cov = np.linalg.inv(H)[:p, :p]
    beta = gam[:p]
    se = np.sqrt(np.diag(cov))
    z = beta / se
    return dict(beta=beta, se=se, z=z, p=2 * stats.norm.sf(np.abs(z)), hr=np.exp(beta),
                theta=theta, loglik=lap, b=gam[p:])


def ri_intercept_tests(Y, g):
    """For each column of Y (n x m), the ML fit of y = b + u_g + e (random intercept per group)
    and the F test of b = 0 on 1 and n - 1 df: the same model and test as `lme` with no factors,
    computed for all columns at once (a vectorized golden-section search over log var(u)/var(e)
    in [-20, 8], as `_ri_fit`'s bounded search). Returns (b, p)."""
    Y = np.asarray(Y, float)
    levels, gi = np.unique(np.asarray(g), return_inverse=True)
    G = np.zeros((len(levels), len(gi)))
    G[gi, np.arange(len(gi))] = 1.0
    ns = G.sum(1)[:, None]
    N = Y.shape[0]
    sy, syy, gy = Y.sum(0), (Y ** 2).sum(0), G @ Y

    def solve(lg):
        gam = np.exp(lg) if np.ndim(lg) else np.full(Y.shape[1], np.exp(lg))
        w = gam / (1 + ns * gam)                       # q x m
        A = N - (w * ns ** 2).sum(0)
        c = sy - (w * ns * gy).sum(0)
        b = c / A
        rr = syy - 2 * b * sy + N * b ** 2 - (w * (gy - ns * b) ** 2).sum(0)
        s2 = rr / N
        nll = 0.5 * (N * np.log(2 * np.pi * s2) + np.log1p(ns * gam).sum(0) + N)
        return nll, b, s2 / A

    lo, hi = np.full(Y.shape[1], -20.0), np.full(Y.shape[1], 8.0)
    r = (np.sqrt(5) - 1) / 2
    x1, x2 = hi - r * (hi - lo), lo + r * (hi - lo)
    f1, f2 = solve(x1)[0], solve(x2)[0]
    for _ in range(80):
        left = f1 < f2
        hi = np.where(left, x2, hi); lo = np.where(left, lo, x1)
        x2n = np.where(left, x1, lo + r * (hi - lo)); x1n = np.where(left, hi - r * (hi - lo), x2)
        x1, x2 = x1n, x2n
        f1, f2 = solve(x1)[0], solve(x2)[0]
    lg = (lo + hi) / 2
    nll, b, vb = solve(lg)
    nll0, b0, vb0 = solve(-np.inf)
    use0 = nll0 <= nll
    b, vb = np.where(use0, b0, b), np.where(use0, vb0, vb)
    return b, stats.f.sf(b ** 2 / vb, 1, N - 1)


def demod_paper(asset, ts):
    """The paper's demodulation of both raw channels (preprocessData_withTrimming.m and
    segSpectrogram.m of the paper's code, github.com/manolilab/Long_et_al_NatComms2026 at commit
    b011f342): a spectrogram with a 256-sample Hamming window (2^nextpow2(0.04 s x Fs)) and a
    64-sample step (overlap 192, 0.01 s asked), evaluated at 100:5:500 Hz with 217 Hz inserted; the
    mean magnitude over the 8 frequencies on either side of 217 Hz (GCaMP) and 320 Hz (tdTomato);
    then MATLAB's designfilt('lowpassiir', FilterOrder 8, PassbandFrequency 100, PassbandRipple
    0.01, SampleRate Fs), a Chebyshev type I filter designed at the raw rate Fs, applied with
    filtfilt to the 95.37 Hz series, as the code does. Returns the filtered GCaMP and tdTomato
    series interpolated to the dFF timestamps `ts` (window centres, from the start of the raw
    series)."""
    from numpy.lib.stride_tricks import sliding_window_view
    from scipy.signal import cheby1, sosfiltfilt
    freqs = np.r_[np.arange(100, 216, 5), 217, np.arange(220, 501, 5)].astype(float)
    out = {}
    with h5py.File(remfile.File(s3_url(asset["asset_id"])), "r") as h:
        for name, f0 in [("GCaMP_response_series", 217.0), ("tdTomato_response_series", 320.0)]:
            d = h[f"acquisition/{name}"]
            fs = float(d["starting_time"].attrs["rate"])
            x = d["data"][:].astype(np.float32)
            k = int(np.flatnonzero(freqs == f0)[0])
            band = freqs[k - 8:k + 9]
            nwin = 2 ** int(np.ceil(np.log2(fs * 0.04)))
            step = nwin - int(np.ceil(nwin - nwin * (0.01 / 0.04)))
            n = np.arange(nwin)
            K = (np.hamming(nwin)[:, None] * np.exp(-2j * np.pi * band[None, :] * n[:, None] / fs)).astype(np.complex64)
            fr = sliding_window_view(x, nwin)[::step]
            mag = np.concatenate([np.abs(fr[i:i + 20000] @ K).mean(1) for i in range(0, len(fr), 20000)])
            sos = cheby1(8, 0.01, 100, fs=fs, output="sos")
            filt = sosfiltfilt(sos, mag.astype(np.float64))
            t = (np.arange(len(mag)) * step + nwin / 2) / fs
            out[name] = np.interp(ts, t, filt)
            del x, fr
    return out["GCaMP_response_series"], out["tdTomato_response_series"]
