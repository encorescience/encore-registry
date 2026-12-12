"""Loading and measures for Fan, To & Sciolino (2026) on DANDI:002009.

The dandiset holds processed, trial-aligned CNMFe activity (deltaF/noise) of gustatory cortex
neurons, one NWB file per mouse and experiment. Each file has a TimeSeries of shape
(151 frames, 96 trials, neurons): 10 Hz, -5 to +10 s around delivery (delivery at frame index 50,
zero-based), trials tastant-major with trials 1 to 12 of each tastant no-stim and 13 to 24 stim.

Where each parameter comes from is given beside it. "Claims M<n>" refers to the common methods
M1 to M8 at the head of claims/fan-2026.yaml; "Methods" to the paper's STAR Methods (Quantification
and statistical analysis); "code" to the paper's analysis code, Zenodo doi:10.5281/zenodo.21826182
(commit 050df40), Code/LC_GC_miniscope_analysis.mlx and Functions/.
"""
from __future__ import annotations

import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
from scipy import stats

DANDISET = "002009"
VERSION = "0.260928.1442"
API = "https://api.dandiarchive.org/api"

EXPERIMENTS = ["phasic-palatability", "phasic-mixture", "phasic-sucrose",
               "tonic-palatability", "tonic-mixture", "tonic-sucrose"]

# Frames, zero-based (frame k is at t = (k - 50) / 10 s).
DELIVERY = 50
BASELINE = slice(10, 40)        # code BL = 11:40 (one-based), -4.0 to -1.1 s; Methods "1-4 s before"
RESPONSE = slice(51, 101)       # code 52:101, 0.1 to 5.0 s, ten 500-ms bins (Methods; claims M1)
PCA_WINDOW_CODE = slice(40, 100)    # code window = 41:100, -1.0 to 4.9 s (claims M5, a variant)
SINGLE_WINDOW_METHODS = slice(65, 96)   # 1.5 to 4.5 s inclusive (Methods, PCA paragraph 1)
SINGLE_WINDOW_CODE = slice(64, 95)      # code average_window = 65:95, 1.4 to 4.4 s (variant)


def list_assets():
    """The pinned version's asset manifest, as the archive publishes it beside the version
    (dandisets/<id>/<version>/assets.jsonld in its bucket). Each asset's S3 blob URL is used to
    read it, so the reads do not depend on the API server being up."""
    url = f"https://dandiarchive.s3.amazonaws.com/dandisets/{DANDISET}/{VERSION}/assets.jsonld"
    d = json.load(_fetch(url))
    out = []
    for a in d:
        s3 = [u for u in a["contentUrl"] if "s3.amazonaws.com" in u][0]
        out.append(dict(path=a["path"], asset_id=a["identifier"], url=s3, size=a["contentSize"]))
    return sorted(out, key=lambda a: a["path"])


def _fetch(url, tries=6):
    """Read a whole file into memory (it is not written to disk), retrying on server errors."""
    import io
    import time
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return io.BytesIO(r.read())
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(5 * 2 ** k)


def _read(asset):
    with h5py.File(_fetch(asset["url"]), "r") as h:
        g = lambda p: h[p][()].decode() if isinstance(h[p][()], bytes) else h[p][()]
        ts = h["processing/ophys/trial_aligned_calcium_activity"]
        tm = h["processing/ophys/trial_metadata"]
        data = ts["data"][()].astype(np.float32)          # time x trial x neuron
        info = dict(
            path=asset["path"],
            subject=g("general/subject/subject_id"),
            group=g("general/subject/description").replace("Experimental group: ", ""),
            sex=g("general/subject/sex"),
            unit=ts["data"].attrs.get("unit"),
            rate=float(ts["starting_time"].attrs["rate"]),
            tastant=[x.decode() for x in tm["tastant"][:]],
            tastant_index=tm["tastant_index"][:],
            trial_within=tm["trial_within_tastant"][:],
            stim=[x.decode() for x in tm["stimulation_status"][:]],
            source_index=h["processing/ophys/neuron_metadata/source_neuron_index"][:],
            notes=g("general/notes"),
        )
    return info, data


def experiment_of(path):
    name = path.split("ses-")[1].replace(".nwb", "")
    return name.split("-", 1)[1]


def load_all(max_workers=4):
    """Stream every file. Returns a list of (info, X) with X neurons x 4 tastants x 24 trials x
    151 frames (float32), trials 0-11 no-stim and 12-23 stim, as the trial table orders them."""
    assets = list_assets()
    with ThreadPoolExecutor(max_workers) as ex:
        res = list(ex.map(_read, assets))
    out = []
    for info, data in res:
        ti = np.asarray(info["tastant_index"])
        tw = np.asarray(info["trial_within"])
        order = np.lexsort((tw, ti))
        assert (order == np.arange(96)).all()
        X = np.transpose(data, (2, 1, 0)).reshape(data.shape[2], 4, 24, data.shape[0])
        info["experiment"] = experiment_of(info["path"])
        info["tastant_names"] = list(dict.fromkeys(info["tastant"]))
        out.append((info, X))
    return out


def pool(sessions, experiment, group):
    """Pseudo-population of one experiment and group (Methods, "pooled across subjects")."""
    sel = [(i, X) for i, X in sessions if i["experiment"] == experiment and i["group"] == group]
    X = np.concatenate([x for _, x in sel], axis=0)
    subj = np.concatenate([[i["subject"]] * x.shape[0] for i, x in sel])
    return X, subj, sel[0][0]["tastant_names"]


# ----------------------------------------------------------------------------------------------
# M1 preprocessing
def preprocess(X):
    """Baseline-subtract (code BL frames 11:40) and bin 0-5 s in ten 500-ms bins (code bin_data)."""
    Xd = X - X[..., BASELINE].mean(-1, keepdims=True)
    B = Xd[..., RESPONSE].reshape(*Xd.shape[:-1], 10, 5).mean(-1)
    return Xd, B          # Xd: n x 4 x 24 x 151; B: n x 4 x 24 x 10


# ----------------------------------------------------------------------------------------------
# M2 selection: mixed ANOVA with one between factor (groups of trials) and time bins within.
def mixed_anova(Y, time="categorical"):
    """Y: cells x G groups x n trials x T bins. Returns p of the group main effect and of the
    group x time interaction (uncorrected, as the code reads ranova pValue).

    time="categorical": time bin as a 9-df factor (the usual RM two-way ANOVA; Methods).
    time="code": time bin as the numeric covariate the code's fitrm call gives it (WithinDesign
    a numeric TimeBin 1..10, WithinModel 'TimeBin'): ranova then tests the group effect on the
    contrast sum_t t * y_t (1 df). MATLAB's documentation of the repeated measures model says how
    a model string on a numeric within factor is read (RepeatedMeasuresModel.anova, WithinModel):
    "anova multiplies Y ... by the terms of the model, and uses the columns of the result as the
    responses. For example, if there is a Time factor and 'Time' is the model specification, then
    anova uses two terms, the constant and the uncentered Time term." fitrm "treats all numeric
    variables as continuous" (fitrm, WithinDesign). The between-group effect is tested on the
    constant column (the sum over bins) and the group x TimeBin effect on the uncentered TimeBin
    column. MATLAB itself was not run (it cannot be installed here), so this stays an assumption;
    it is also the only reading whose tdTomato false-positive share matches the paper's (notebook).
    time="linear": the same with the centered linear trend (a further variant).
    """
    Y = np.asarray(Y, dtype=np.float64)
    c, G, n, T = Y.shape
    N = G * n
    subj = Y.mean(3)                                   # c x G x n
    gmean = subj.mean(2)                               # c x G
    grand = gmean.mean(1)
    ss_g = T * n * ((gmean - grand[:, None]) ** 2).sum(1)
    ss_sg = T * ((subj - gmean[:, :, None]) ** 2).sum((1, 2))
    F = (ss_g / (G - 1)) / (ss_sg / (N - G))
    p_g = stats.f.sf(F, G - 1, N - G)
    if time == "categorical":
        gt = Y.mean(2)                                 # c x G x T
        tmean = gt.mean(1)                             # c x T
        inter = gt - gmean[:, :, None] - tmean[:, None, :] + grand[:, None, None]
        ss_gt = n * (inter ** 2).sum((1, 2))
        resid = Y - gt[:, :, None, :] - subj[:, :, :, None] + gmean[:, :, None, None]
        ss_e = (resid ** 2).sum((1, 2, 3))
        df1, df2 = (G - 1) * (T - 1), (N - G) * (T - 1)
        Fi = (ss_gt / df1) / (ss_e / df2)
        p_i = stats.f.sf(Fi, df1, df2)
    else:
        # "code": the contrast is the numeric TimeBin column itself (1..T, uncentered), as
        # ranova's WithinModel 'TimeBin' on a numeric within factor builds it; "linear": the
        # centered linear trend.
        t = np.arange(1, T + 1.0) if time == "code" else np.arange(T) - (T - 1) / 2
        L = (Y * t).sum(3)                             # c x G x n
        Lg = L.mean(2)
        Lgr = Lg.mean(1)
        ss_b = n * ((Lg - Lgr[:, None]) ** 2).sum(1)
        ss_w = ((L - Lg[:, :, None]) ** 2).sum((1, 2))
        Fi = (ss_b / (G - 1)) / (ss_w / (N - G))
        p_i = stats.f.sf(Fi, G - 1, N - G)
    return p_g, p_i


def responsive(B, alpha=0.001, threshold=1.0):
    """Code test_responsive: for each tastant and condition, a bin whose one-sample t-test against
    0 has p < alpha and whose absolute trial mean exceeds threshold. Returns cells x 4 x 2."""
    out = np.zeros(B.shape[:2] + (2,), bool)
    for k, sl in enumerate([slice(0, 12), slice(12, 24)]):
        Y = B[:, :, sl, :].astype(np.float64)
        m = Y.mean(2)
        p = stats.ttest_1samp(Y, 0, axis=2).pvalue
        out[:, :, k] = ((p < alpha) & (np.abs(m) > threshold)).any(-1)
    return out


def select(B, time="code", same_condition=False):
    """Claims M2. Returns dict of boolean masks over cells."""
    resp = responsive(B)                               # cells x 4 x cond
    disc = []
    for sl in [slice(0, 12), slice(12, 24)]:
        pg, pi = mixed_anova(B[:, :, sl, :], time)
        disc.append((pg < 0.05) | (pi < 0.05))
    disc = np.array(disc).T                            # cells x cond
    resp_c = resp.any(1)                               # cells x cond
    if same_condition:
        sd = (disc & resp_c).any(1)
    else:
        sd = disc.any(1) & resp_c.any(1)
    mod_pairs = np.zeros(B.shape[:2], bool)
    for t in range(4):
        Y = np.stack([B[:, t, :12, :], B[:, t, 12:, :]], 1)
        pg, pi = mixed_anova(Y, time)
        mod_pairs[:, t] = (pg < 0.01) | (pi < 0.01)
    return dict(sd=sd, mod_pairs=mod_pairs, mod=sd & mod_pairs.any(1), disc=disc.any(1),
                resp=resp_c.any(1))


def direction(B, pairs, thr=1.0):
    """Code, modulation direction: enhanced when the summed stim minus no-stim difference of the
    ten binned trial means exceeds thr (code: 1), suppressed otherwise; 0 for pairs not
    significant. Returns cells x 4 of +1/-1/0 and the per-neuron class."""
    d = (B[:, :, 12:, :].mean(2) - B[:, :, :12, :].mean(2)).sum(-1)
    s = np.where(d > thr, 1, -1) * pairs
    enh = (s == 1).any(1) & ~(s == -1).any(1)
    sup = (s == -1).any(1) & ~(s == 1).any(1)
    mixed = (s == 1).any(1) & (s == -1).any(1)
    return s, enh, sup, mixed


# ----------------------------------------------------------------------------------------------
# M4 Kendall correlation and the RM two-way ANOVA (stimulation x time)
def kendall_abs(B):
    """|tau| between the four trial-mean responses and ranks 1-4, per cell, bin and condition
    (code palatability_corr). Returns cells x 2 (no-stim, stim) x 10."""
    out = np.zeros((B.shape[0], 2, B.shape[-1]))
    r = np.arange(4)
    for k, sl in enumerate([slice(0, 12), slice(12, 24)]):
        M = B[:, :, sl, :].mean(2)                     # cells x 4 x T
        # Kendall tau-b against 1..4, vectorized: sum of sign(x_i - x_j) for i<j over 6 pairs
        num = 0
        ties = 0
        for i in range(4):
            for j in range(i + 1, 4):
                sgn = np.sign(M[:, j, :] - M[:, i, :])
                num = num + sgn
                ties = ties + (sgn == 0)
        out[:, k, :] = np.abs(num / np.sqrt((6 - ties) * 6))
    return out


def rm_anova_2x(Y):
    """Two-way RM ANOVA, both factors within subjects: Y subjects x 2 (condition) x T.
    Returns F, df and p of the condition effect and of the interaction, the interaction with the
    Greenhouse-Geisser correction (Prism's default, claims M4), and per-bin paired t-tests with
    Bonferroni correction over the T bins (a standard choice for Prism's Bonferroni post hoc)."""
    Y = np.asarray(Y, float)
    n, _, T = Y.shape
    D = Y[:, 1, :] - Y[:, 0, :]                        # stim - no-stim
    # condition main effect: paired test of the subject means of D, F = t^2
    md = D.mean(1)
    t = md.mean() / (md.std(ddof=1) / np.sqrt(n))
    F_c, p_c = t ** 2, stats.f.sf(t ** 2, 1, n - 1)
    # interaction = time effect on D (one-way RM ANOVA), GG corrected
    Dc = D - D.mean(1, keepdims=True)
    tm = D.mean(0) - D.mean()
    ss_t = n * (tm ** 2).sum()
    resid = D - D.mean(0) - D.mean(1, keepdims=True) + D.mean()
    ss_e = (resid ** 2).sum()
    df1, df2 = T - 1, (T - 1) * (n - 1)
    F_i = (ss_t / df1) / (ss_e / df2)
    S = np.cov(D, rowvar=False)
    C = np.eye(T) - 1.0 / T
    Sc = C @ S @ C
    eps = np.trace(Sc) ** 2 / ((T - 1) * (Sc ** 2).sum())
    p_i = stats.f.sf(F_i, df1 * eps, df2 * eps)
    tt = stats.ttest_rel(Y[:, 1, :], Y[:, 0, :], axis=0)
    p_bins = np.minimum(tt.pvalue * T, 1)
    # variant: one pooled error for all bins (the mean of the per-bin variances of D, df T(n - 1)),
    # the pooled-error reading of a Bonferroni post hoc test. The paired tests above, a separate error
    # per comparison, are the main reading of Prism's post hoc tests when sphericity is not assumed
    se_pool = np.sqrt(D.var(0, ddof=1).mean() / n)
    t_pool = D.mean(0) / se_pool
    p_pool = np.minimum(2 * stats.t.sf(np.abs(t_pool), T * (n - 1)) * T, 1)
    return dict(F_stim=F_c, df_stim=(1, n - 1), p_stim=p_c, F_int=F_i,
                df_int=(df1 * eps, df2 * eps), p_int=p_i, eps=eps,
                mean_nostim=Y[:, 0, :].mean(), mean_stim=Y[:, 1, :].mean(),
                bin_means=Y.mean(0), p_bins_bonf=p_bins, t_bins=tt.statistic,
                p_bins_pooled=p_pool, t_bins_pooled=t_pool)


# ----------------------------------------------------------------------------------------------
# M5 PCA and attribute axes, M6 permutations
def max_norm(B):
    """Code max_val: each cell's largest absolute trial-mean binned response over the 8 trial
    types (claims M5)."""
    M = np.concatenate([B[:, :, :12, :].mean(2), B[:, :, 12:, :].mean(2)], 1)
    return np.abs(M).max((1, 2))


def pca_space(Xd, B, cells, pca_window="code", single_window="methods", npc=6):
    """Claims M5. PCA on normalized trial-type mean traces; single trials averaged over the
    single-trial window, normalized and projected on the first npc PCs (uncentered, as the code
    projects them). Returns trial coordinates (96 x npc, trial types 1-8 in blocks of 12,
    no-stim S N C Q then stim S N C Q), the coefficients and the variance explained."""
    mv = max_norm(B)[cells]
    X = Xd[cells]
    if pca_window == "code":
        frames = np.arange(40, 100)
    elif pca_window == "all":
        frames = np.arange(151)
    elif pca_window == "baseline+10s":      # 1-4 s baseline (frames 10-40) and 0-10 s
        frames = np.r_[10:41, 50:151]
    tt = np.concatenate([X[:, :, :12, :].mean(2), X[:, :, 12:, :].mean(2)], 1)   # cells x 8 x 151
    D = tt[:, :, frames].reshape(len(mv), -1).T / mv                              # (8*F) x cells
    Dc = D - D.mean(0)
    U, s, Vt = np.linalg.svd(Dc, full_matrices=False)
    coeff = Vt.T
    # MATLAB pca sign convention: largest-magnitude element of each coefficient column positive
    sgn = np.sign(coeff[np.abs(coeff).argmax(0), np.arange(coeff.shape[1])])
    coeff = coeff * sgn
    explained = s ** 2 / (s ** 2).sum()
    sw = SINGLE_WINDOW_METHODS if single_window == "methods" else SINGLE_WINDOW_CODE
    sm = X[..., sw].mean(-1) / mv[:, None, None]       # cells x 4 x 24
    trials = np.concatenate([sm[:, :, :12].reshape(len(mv), 48), sm[:, :, 12:].reshape(len(mv), 48)], 1)
    P = trials.T @ coeff[:, :npc]
    return P, coeff, explained


LABELS = np.repeat(np.arange(8), 12)


def axis_measures(P, labels=LABELS, kind="PA"):
    """Code PA_project / SQ_project, dynamic_range_ratio and dispersion ratio. kind "PA": poles
    S+N and C+Q; "SQ": trial types 1 and 4 (end-range stimuli)."""
    cent = np.stack([P[labels == k].mean(0) for k in range(8)])
    if kind == "PA":
        pos = [(0, 1), (4, 5)]
        neg = [(2, 3), (6, 7)]
        p_ns = P[(labels == 0) | (labels == 1)].mean(0)
        n_ns = P[(labels == 2) | (labels == 3)].mean(0)
        p_s = P[(labels == 4) | (labels == 5)].mean(0)
        n_s = P[(labels == 6) | (labels == 7)].mean(0)
    else:
        p_ns, n_ns, p_s, n_s = cent[0], cent[3], cent[4], cent[7]
    ax_ns = (p_ns - n_ns) / np.linalg.norm(p_ns - n_ns)
    ax_s = (p_s - n_s) / np.linalg.norm(p_s - n_s)
    c_ns, c_s = (p_ns + n_ns) / 2, (p_s + n_s) / 2
    scale = np.linalg.norm(p_ns - c_ns)
    ns = labels < 4
    score = np.zeros(len(P))
    orth = np.zeros(len(P))
    for m, ax, c in [(ns, ax_ns, c_ns), (~ns, ax_s, c_s)]:
        Z = P[m] - c
        pr = Z @ ax
        score[m] = pr / scale
        orth[m] = np.linalg.norm(Z - np.outer(pr, ax), axis=1) / scale
    sc = np.array([score[labels == k].mean() for k in range(8)])
    dr_ns, dr_s = sc[0] - sc[3], sc[4] - sc[7]
    angle = np.degrees(np.arccos(np.clip(ax_ns @ ax_s, -1, 1)))
    disp = orth[~ns].mean() / orth[ns].mean()
    return dict(dr_ratio=dr_s / dr_ns, dr_ns=dr_ns, dr_s=dr_s, angle=angle, disp_ratio=disp,
                score_cent=sc, ax_ns=ax_ns, ax_s=ax_s, scale=scale, cent=cent, c_ns=c_ns)


def pairwise_changes(P, labels=LABELS, kind="PA"):
    """Stim minus no-stim change in separation of each tastant pair, divided by the no-stim DR
    (Methods). Readings: "axis", distance between centroid scores on each condition's own axis;
    "euclid", Euclidean distance between centroids in PC space, divided by the no-stim DR in the
    same units (no-stim DR score difference times the scale). Returns dict reading -> 6 values."""
    m = axis_measures(P, labels, kind)
    sc, cent = m["score_cent"], m["cent"]
    pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    a = np.array([(abs(sc[4 + i] - sc[4 + j]) - abs(sc[i] - sc[j])) / m["dr_ns"] for i, j in pairs])
    e = np.array([(np.linalg.norm(cent[4 + i] - cent[4 + j]) - np.linalg.norm(cent[i] - cent[j]))
                  / (m["dr_ns"] * m["scale"]) for i, j in pairs])
    return {"axis": a, "euclid": e}


def permute_labels(rng, labels=LABELS):
    """Code permute_labels: each trial swaps its label with the same-index trial of the other
    condition with probability 0.5, within tastant."""
    lab = labels.copy()
    for t in range(4):
        ns = np.arange(t * 12, t * 12 + 12)
        s = ns + 48
        sw = rng.random(12) > 0.5
        lab[ns[sw]], lab[s[sw]] = labels[s[sw]], labels[ns[sw]]
    return lab


def permutation_test(P, kind, rng, nperm=1000, pairwise=False):
    """Claims M6. Two-tailed p for DR ratio and dispersion ratio (|x - 1|), one-tailed for the
    angle; pairwise changes two- and one-tailed, Bonferroni x6."""
    obs = axis_measures(P, LABELS, kind)
    null = dict(dr=[], ang=[], disp=[])
    pw_obs = pairwise_changes(P, LABELS, kind) if pairwise else None
    pw_null = {"axis": [], "euclid": []}
    for _ in range(nperm):
        lab = permute_labels(rng)
        m = axis_measures(P, lab, kind)
        null["dr"].append(m["dr_ratio"])
        null["ang"].append(m["angle"])
        null["disp"].append(m["disp_ratio"])
        if pairwise:
            pw = pairwise_changes(P, lab, kind)
            for k in pw_null:
                pw_null[k].append(pw[k])
    nd = {k: np.array(v) for k, v in null.items()}
    res = dict(dr_ratio=obs["dr_ratio"], angle=obs["angle"], disp_ratio=obs["disp_ratio"],
               p_dr=np.mean(np.abs(nd["dr"] - 1) >= abs(obs["dr_ratio"] - 1)),
               p_angle=np.mean(nd["ang"] >= obs["angle"]),
               p_disp=np.mean(np.abs(nd["disp"] - 1) >= abs(obs["disp_ratio"] - 1)),
               null_angle_median=np.median(nd["ang"]), null_dr_median=np.median(nd["dr"]),
               obs=obs)
    if pairwise:
        res["pw"] = {}
        for k in pw_null:
            N = np.array(pw_null[k])
            o = pw_obs[k]
            res["pw"][k] = dict(change=o,
                                p2=np.minimum(6 * np.mean(np.abs(N) >= np.abs(o), 0), 1),
                                p1=np.minimum(6 * np.mean(N >= o, 0), 1))
    return res


# ----------------------------------------------------------------------------------------------
# M7 modulation types
def mod_types(R, rule="code", m_low=0.1):
    """Claims M7. R: cells x 4 tastants x 24 trials (trial means over the window). Null, response
    ~ tastant (4 coefficients); flexible, tastant x stim (8); scale-shift, r = b_t (1 + beta s) +
    a s (6). The scale-shift least-squares fit has a closed form: for a slope m = 1 + beta, the
    best b_t and a leave a residual of 12 / (1 + m^2) * sum_t (w_t - mean w)^2 with
    w_t = v_t - m u_t (u, v the no-stim and stim tastant means), minimized by the slope of the
    first principal axis of the four (u_t, v_t) points: the global least-squares optimum that
    fitnlm, started at beta = 0, approaches. AIC = n log(SSE/n) + 2k (+ constants), as MATLAB's
    LinearModel and NonLinearModel give it. Scale-shift is disqualified when m < m_low or
    m > 10 or |a| > 10 (code m_low 0.1; Methods 0)."""
    R = np.asarray(R, float)
    n = 96
    u = R[:, :, :12].mean(2)
    v = R[:, :, 12:].mean(2)
    ssw = ((R[:, :, :12] - u[:, :, None]) ** 2).sum((1, 2)) + ((R[:, :, 12:] - v[:, :, None]) ** 2).sum((1, 2))
    allm = R.mean(2)
    sse_null = ((R - allm[:, :, None]) ** 2).sum((1, 2))
    sse_flex = ssw
    uc = u - u.mean(1, keepdims=True)
    vc = v - v.mean(1, keepdims=True)
    suu, svv, suv = (uc * uc).sum(1), (vc * vc).sum(1), (uc * vc).sum(1)
    # slope of the principal axis of (u, v)
    m = (svv - suu + np.sqrt((svv - suu) ** 2 + 4 * suv ** 2)) / (2 * np.where(suv == 0, 1e-300, suv))
    w = v - m[:, None] * u
    a = w.mean(1)
    sse_ss = ssw + 12 / (1 + m ** 2) * ((w - a[:, None]) ** 2).sum(1)
    aic = lambda sse, k: n * np.log(sse / n) + 2 * k
    ic_null, ic_flex, ic_ss = aic(sse_null, 4), aic(sse_flex, 8), aic(sse_ss, 6)
    bad = (m > 10) | (m < m_low) | (np.abs(a) > 10)
    ic_ss = np.where(bad, np.inf, ic_ss)
    best = np.minimum(np.minimum(ic_null, ic_flex), ic_ss)
    if rule == "code":
        t = np.where(ic_null - best <= 2, "null", np.where(ic_ss - best <= 2, "scale-shift", "flexible"))
    else:   # strict hierarchical reading of the Methods
        flex = (ic_flex < ic_null - 2) & (ic_flex < ic_ss - 2)
        ss = ~flex & (ic_ss < ic_null - 2)
        t = np.where(flex, "flexible", np.where(ss, "scale-shift", "null"))
    return dict(type=t, m=m, a=a, disq=bad, aic=np.stack([ic_null, ic_ss, ic_flex], 1))


# ----------------------------------------------------------------------------------------------
# M3 decoding
def _class_matrix(labels, idx):
    """Averaging matrix: row k averages the trials in idx with label k."""
    A = np.zeros((4, 48))
    for k in range(4):
        sel = idx[labels[idx] == k]
        A[k, sel] = 1.0 / len(sel)
    return A


def make_folds(rng, n=48, k=6):
    """Random 6-fold partition of the 48 trials (code crossvalind('Kfold', 48, 6))."""
    perm = rng.permutation(n)
    return [np.sort(perm[i::k]) for i in range(k)]


class Decoder:
    """Linear discriminant decoding of 4 tastants from all ten bins of a sample of neurons
    (claims M3; code decode_pop, fitcdiscr 'linear', 6-fold CV).

    With 40 training trials and at least 50 predictors the pooled covariance is singular. MATLAB's
    fitcdiscr then regularizes the correlation matrix with the smallest Gamma that makes it
    invertible (fitcdiscr documentation, Gamma: "For linear discriminant analysis, if the
    empirical covariance matrix is singular, then the software automatically applies the minimal
    regularization required to invert the covariance matrix"); in the limit this classifies each test trial by the nearest class
    mean after removing the span of the within-class deviations, in the per-predictor
    standardized space ("mingamma", the main reading, an assumption). The variant "pinv" uses
    the pseudoinverse of the pooled correlation matrix (MATLAB's 'pseudolinear').

    Everything is computed from Gram matrices: each neuron contributes a 48 x 48 Gram matrix per
    fold (its ten bins scaled by their pooled within-class SD on the fold's training trials), and
    a sampled population's Gram matrix is the sum over its neurons."""

    def __init__(self, Bc, folds):
        # Bc: cells x 48 trials x 10 bins (one condition, trials tastant-major)
        self.labels = np.repeat(np.arange(4), 12)
        self.folds = folds
        X = np.asarray(Bc, np.float64)
        self.G = []
        self.info = []
        for test in folds:
            train = np.setdiff1d(np.arange(48), test)
            lab = self.labels[train]
            Xt = X[:, train, :]
            mu = np.stack([Xt[:, lab == k, :].mean(1) for k in range(4)], 1)   # c x 4 x 10
            dev = Xt - mu[:, lab, :]
            var = (dev ** 2).sum(1) / (len(train) - 4)                          # c x 10
            sd = np.sqrt(np.maximum(var, 1e-12))
            Z = X / sd[:, None, :]
            self.G.append((Z @ np.swapaxes(Z, 1, 2)).reshape(X.shape[0], -1))
            A = _class_matrix(self.labels, train)
            Cen = np.zeros((len(train), 48))
            Cen[np.arange(len(train)), train] = 1
            Cen -= A[lab]
            u, sv, vt = np.linalg.svd(Cen, full_matrices=False)
            Cen = vt[sv > 1e-9 * sv.max()]                                      # 36 x 48
            self.info.append((train, test, A, Cen, np.bincount(lab, minlength=4) / len(train)))

    def accuracy(self, counts, reading="mingamma"):
        """counts: draws x cells (multiplicity of each neuron in each sampled population)."""
        acc = np.zeros(counts.shape[0])
        for f, (train, test, A, Cen, prior) in enumerate(self.info):
            K = (counts @ self.G[f]).reshape(-1, 48, 48)                       # draws x 48 x 48
            # Cen spans the within-class deviations (rank 36); with an orthonormal basis of its
            # row space the 36 x 36 Gram matrix M is invertible, so solves replace eigh.
            KC = K @ Cen.T
            M = Cen @ KC                                                        # d x 36 x 36
            # A tiny ridge keeps M invertible when a sample repeats a neuron (fewer distinct
            # predictors than 36); the vectors solved for lie in M's range, so this gives M^+ r.
            M = M + 1e-10 * np.trace(M, axis1=1, axis2=2)[:, None, None] / M.shape[1] * np.eye(M.shape[1])
            # vectors: test trials (unit vectors) minus class means (rows of A)
            E = np.zeros((len(test), 4, 48))
            E[np.arange(len(test)), :, test] = 1
            E = (E - A[None]).reshape(-1, 48)                                   # (t*4) x 48
            KE = K @ E.T                                                        # d x 48 x t4
            ee = (E.T[None] * KE).sum(1)                                        # ||e||^2
            r = Cen @ KE                                                        # d x 36 x t4
            Mr = np.linalg.solve(M, r)
            qnull = (ee - (r * Mr).sum(1)).reshape(-1, len(test), 4)            # null-space distance
            maha = ((len(train) - 4) * (Mr * Mr).sum(1)).reshape(-1, len(test), 4)
            lda = 0.5 * maha - np.log(prior)[None, None, :]                     # pseudoinverse LDA
            if reading == "mingamma":
                # the null-space distance decides when the class means differ there; otherwise
                # (fewer distinct predictors than the within-class rank) ordinary LDA does
                spread = qnull.max(-1) - qnull.min(-1)
                use_null = spread > 1e-8 * ee.reshape(-1, len(test), 4).max(-1)
                pred = np.where(use_null, qnull.argmin(-1), lda.argmin(-1))
            else:
                pred = lda.argmin(-1)
            acc += (pred == self.labels[test][None, :]).sum(1)
        return acc / 48.0


def sample_counts(rng, ncells, size, draws):
    idx = rng.integers(0, ncells, size=(draws, size))
    C = np.zeros((draws, ncells))
    np.add.at(C, (np.repeat(np.arange(draws), size), idx.ravel()), 1)
    return C


def decode_curve(B_ns, B_s, rng, folds, sizes=range(5, 55, 5), draws=100, reading="mingamma"):
    """Mean accuracy per population size for the two conditions, the same neuron samples used
    for both (as the code's fixed rng(42) gives them)."""
    dn, ds = Decoder(B_ns, folds), Decoder(B_s, folds)
    sizes = list(sizes)
    C = np.concatenate([sample_counts(rng, B_ns.shape[0], s, draws) for s in sizes])
    a_n = dn.accuracy(C, reading).reshape(len(sizes), draws).mean(1)
    a_s = ds.accuracy(C, reading).reshape(len(sizes), draws).mean(1)
    return np.stack([a_n, a_s], 1)


def permute_datasets(rng, B_ns, B_s):
    """Code permute_datasets: swap each trial with the same-index trial of the other condition
    with probability 0.5, within tastant. B_*: cells x 48 x 10."""
    a, b = B_ns.copy(), B_s.copy()
    for t in range(4):
        idx = np.arange(t * 12, t * 12 + 12)
        sw = idx[rng.random(12) > 0.5]
        a[:, sw], b[:, sw] = B_s[:, sw], B_ns[:, sw]
    return a, b


def decode_test(B_ns, B_s, rng, folds, nperm=1000, draws_obs=100, draws_perm=50,
                sizes=range(5, 55, 5), reading="mingamma"):
    """Claims M3: observed difference (stim - no-stim) per size, null from nperm swaps with
    draws_perm samples each, two-tailed p; significant when >= 3 sizes have p < 0.05."""
    obs = decode_curve(B_ns, B_s, rng, folds, sizes, draws_obs, reading)
    diff = obs[:, 1] - obs[:, 0]
    null = np.zeros((nperm, len(diff)))
    for i in range(nperm):
        a, b = permute_datasets(rng, B_ns, B_s)
        c = decode_curve(a, b, rng, folds, sizes, draws_perm, reading)
        null[i] = c[:, 1] - c[:, 0]
    p = (np.abs(null) >= np.abs(diff)).mean(0)
    return dict(acc=obs, diff=diff, p=p, n_sig=int((p < 0.05).sum()), null=null)


def to_condition(B):
    """cells x 4 x 24 x T -> (no-stim, stim), each cells x 48 x T, tastant-major."""
    return (B[:, :, :12, :].reshape(B.shape[0], 48, -1), B[:, :, 12:, :].reshape(B.shape[0], 48, -1))


# ----------------------------------------------------------------------------------------------
def dunn(groups):
    """Dunn's test after Kruskal-Wallis, tie-corrected, Bonferroni-adjusted over the pairs
    (Prism's Dunn's multiple comparisons). Returns {(i, j): (z, p_adj)}."""
    allv = np.concatenate(groups)
    ranks = stats.rankdata(allv)
    N = len(allv)
    _, tc = np.unique(allv, return_counts=True)
    tie = (tc ** 3 - tc).sum() / (12 * (N - 1))
    out = {}
    pos = np.cumsum([0] + [len(g) for g in groups])
    R = [ranks[pos[i]:pos[i + 1]].mean() for i in range(len(groups))]
    npair = len(groups) * (len(groups) - 1) // 2
    for i in range(len(groups)):
        for j in range(i + 1, len(groups)):
            se = np.sqrt((N * (N + 1) / 12 - tie) * (1 / len(groups[i]) + 1 / len(groups[j])))
            z = (R[i] - R[j]) / se
            out[(i, j)] = (z, min(1, 2 * stats.norm.sf(abs(z)) * npair))
    return out


# ----------------------------------------------------------------------------------------------
def claim_seed(claim, k=0, j=0):
    """Seed of a claim's generator (docs/protocol.md): crc32 of "fan-2026/<claim>", plus k for
    the claim's k-th further generator, plus 1000 j for the seed-sensitivity runs."""
    import zlib
    return zlib.crc32(f"fan-2026/{claim}".encode()) + k + 1000 * j


def common_axis_tests(P):
    """fig2h: all 96 trials projected on the no-stim palatability axis, centred and scaled by the
    no-stim midpoint and half pole distance (code PA_project). Two readings: an ordinary two-way
    ANOVA tastant x stim (error df 88, the legend) with Bonferroni post hoc t-tests on its pooled
    error (x4); and the RM reading (stim within, trial index within tastant as subject; error df
    44) with paired post hoc tests (x4). The RM reading's pairing of no-stim trial i with stim
    trial i is arbitrary: the files keep no acquisition order, so no true pairing exists, and it
    is shown only as a variant."""
    m = axis_measures(P, LABELS, "PA")
    sc = (P - m["c_ns"]) @ m["ax_ns"] / m["scale"]
    Y = np.stack([sc[:48].reshape(4, 12), sc[48:].reshape(4, 12)], 0)        # stim x tastant x trial
    out = {}
    # ordinary two-way ANOVA (balanced)
    g = Y.mean()
    ms = Y.mean((1, 2)); mt = Y.mean((0, 2)); cell = Y.mean(2)
    ss_s = 48 * ((ms - g) ** 2).sum(); ss_t = 24 * ((mt - g) ** 2).sum()
    ss_i = 12 * ((cell - ms[:, None] - mt[None, :] + g) ** 2).sum()
    ss_e = ((Y - cell[:, :, None]) ** 2).sum(); dfe = 88; mse = ss_e / dfe
    out["ordinary"] = dict(
        F_stim=ss_s / mse, p_stim=stats.f.sf(ss_s / mse, 1, dfe),
        F_tastant=ss_t / 3 / mse, p_tastant=stats.f.sf(ss_t / 3 / mse, 3, dfe),
        F_int=ss_i / 3 / mse, p_int=stats.f.sf(ss_i / 3 / mse, 3, dfe),
        diff=cell[1] - cell[0],
        p_post=np.minimum(4 * 2 * stats.t.sf(np.abs((cell[1] - cell[0]) / np.sqrt(2 * mse / 12)), dfe), 1))
    # RM: subjects = trial index within tastant (48), stim within
    D = Y[1] - Y[0]                                                           # tastant x trial
    subjm = Y.mean(0)                                                         # tastant x trial
    ss_subj_t = 2 * ((subjm - mt[:, None]) ** 2).sum()                        # error for tastant
    resid = Y - cell[:, :, None] - subjm[None] + mt[None, :, None]
    ss_e2 = (resid ** 2).sum(); df2 = 44
    out["rm"] = dict(
        F_stim=ss_s / (ss_e2 / df2), p_stim=stats.f.sf(ss_s / (ss_e2 / df2), 1, df2),
        F_tastant=(ss_t / 3) / (ss_subj_t / 44), p_tastant=stats.f.sf((ss_t / 3) / (ss_subj_t / 44), 3, 44),
        F_int=(ss_i / 3) / (ss_e2 / df2), p_int=stats.f.sf((ss_i / 3) / (ss_e2 / df2), 3, df2),
        diff=D.mean(1),
        p_post=np.minimum(4 * stats.ttest_rel(Y[1], Y[0], axis=1).pvalue, 1))
    out["means"] = cell
    return out


def shift_vector(P, kind="PA"):
    """fig2e (the claims file's measure): shift = mean of the four stim centroids minus mean of
    the four no-stim centroids; its angles to the two axes, its length, and the mean absolute
    projection on the no-stim axis of the four per-tastant centroid shifts."""
    m = axis_measures(P, LABELS, kind)
    c = m["cent"]
    sh = c[4:].mean(0) - c[:4].mean(0)
    ang = lambda a: np.degrees(np.arccos(np.clip(sh @ a / np.linalg.norm(sh), -1, 1)))
    per = np.abs((c[4:] - c[:4]) @ m["ax_ns"])
    return dict(length=np.linalg.norm(sh), angle_ns=ang(m["ax_ns"]), angle_s=ang(m["ax_s"]),
                per_tastant_axis=per, ref=per.mean())


def procrustes_readings(P):
    """figs5bc readings on the tastant centroids in the first three PCs. Procrustes alignment
    (rotation, scaling, translation) leaves both measures unchanged, so they are computed on the
    centroids as they are. (a) |Kendall tau| between the centroids' order along their first
    principal direction and S, N, C, Q; (b) mean distance of the N and C centroids from the S-Q
    line, relative to the S-Q distance."""
    c = np.stack([P[LABELS == k, :3].mean(0) for k in range(8)])
    out = {}
    for name, cc in [("nostim", c[:4]), ("stim", c[4:])]:
        z = cc - cc.mean(0)
        v = np.linalg.svd(z, full_matrices=False)[2][0]
        tau = abs(stats.kendalltau(z @ v, [4, 3, 2, 1]).statistic)
        d = cc[0] - cc[3]
        L = np.linalg.norm(d)
        dist = [np.linalg.norm(np.cross(cc[i] - cc[3], d)) / L for i in (1, 2)]
        out[name] = dict(tau=tau, offline=np.mean(dist) / L)
    return out


def logistic_types(types_by_exp):
    """fig4ehk: logistic regression of type (scale-shift 1, flexible 0) on stimulus set (Methods),
    likelihood-ratio test, pairwise Wald tests of the log odds with Tukey adjustment (as R's
    emmeans gives it for a glm: studentized range on z with infinite df)."""
    import statsmodels.api as sm
    names = list(types_by_exp)
    y, g = [], []
    for k, n in enumerate(names):
        t = types_by_exp[n]
        keep = (t == "scale-shift") | (t == "flexible")
        y += list((t[keep] == "scale-shift").astype(float))
        g += [k] * int(keep.sum())
    y, g = np.array(y), np.array(g)
    X = np.column_stack([np.ones(len(g))] + [(g == k).astype(float) for k in range(1, len(names))])
    fit = sm.Logit(y, X).fit(disp=0)
    null = sm.Logit(y, np.ones((len(g), 1))).fit(disp=0)
    lr = 2 * (fit.llf - null.llf)
    p_lr = stats.chi2.sf(lr, len(names) - 1)
    b = np.r_[0.0, fit.params[1:]]
    V = np.zeros((len(names), len(names)))
    V[1:, 1:] = fit.cov_params()[1:, 1:]
    out = dict(lr=lr, p_lr=p_lr, pairs={})
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            d = b[i] - b[j]
            se = np.sqrt(V[i, i] + V[j, j] - 2 * V[i, j])
            z = d / se
            p = stats.studentized_range.sf(abs(z) * np.sqrt(2), len(names), 1e6)
            out["pairs"][(names[i], names[j])] = dict(odds_ratio=np.exp(d), z=z, p_tukey=p)
    out["counts"] = {n: dict(ss=int((types_by_exp[n] == "scale-shift").sum()),
                             flex=int((types_by_exp[n] == "flexible").sum()),
                             null=int((types_by_exp[n] == "null").sum())) for n in names}
    return out


def decode_job(args):
    """One decoding test (claims M3) under one seed, for a process pool. args: (B_ns, B_s, seed,
    nperm, reading). The generator draws the folds first, then the samples and permutations."""
    B_ns, B_s, seed, nperm, reading = args
    rng = np.random.default_rng(seed)
    folds = make_folds(rng)
    r = decode_test(B_ns, B_s, rng, folds, nperm=nperm, reading=reading)
    r.pop("null")
    return r
