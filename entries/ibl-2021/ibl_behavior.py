"""Loading and measures for The International Brain Laboratory (2021), eLife 10:e63711, on DANDI:000045.

Every NWB file of the dandiset is one behavioural session of one mouse. `load_sessions` streams each
file from the archive (remfile + h5py; nothing is written to disk) and keeps only the session metadata
and the trials table, reduced to the columns the analyses use.

Where each parameter comes from:
- The trial coding, psychometric fit, proficiency criteria and session selections follow the shared
  definitions in the header of claims/ibl-2021.yaml, which cite the paper's Methods, Appendix 1
  (table 1d) and its code (int-brain-lab/paper-behavior at edc4531; IBL-pipeline at 7abec78).
- A detail taken from the paper is cited at the function that uses it.
- Choices the paper leaves open are marked "assumption" (what and why) or "standard choice" (a detail
  that cannot change a result).
"""
import json
import concurrent.futures as cf
import datetime as dt

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
import scipy.optimize
import scipy.special

DANDISET = "000045"
VERSION = "0.211209.1413"
API = "https://api.dandiarchive.org/api"
S3 = "https://dandiarchive.s3.amazonaws.com/blobs"

# Code lab numbers and time zones (claims header, from paper-behavior at edc4531,
# paper_behavior_functions.py). Keys are the institution names as the files give them; the
# match is claim lab-link.
LAB_NUMBER = {"cortexlab": "Lab 1", "mainenlab": "Lab 2", "churchlandlab": "Lab 3",
              "angelakilab": "Lab 4", "wittenlab": "Lab 5", "hoferlab": "Lab 6",
              "mrsicflogellab": "Lab 6", "zadorlab": "Lab 3", "danlab": "Lab 7"}
# Paper-behavior's institution map: Lab 1 UCL, Lab 2 CCU, Lab 3 CSHL, Lab 4 NYU, Lab 5 Princeton,
# Lab 6 SWC, Lab 7 Berkeley; hoferlab and mrsicflogellab are both SWC.
TIME_ZONE = {"Lab 1": 0, "Lab 2": 0, "Lab 3": -5, "Lab 4": -5, "Lab 5": -5, "Lab 6": 0, "Lab 7": -7}

# Paper's selection (claims header, code CUTOFF_DATE and the excluded session).
CUTOFF_DATE = dt.date(2020, 3, 23)
EXCLUDED_SESSION = "a9fb578a-9d7d-42b4-8dbc-3b419ce9f424"
PROJECT = "ibl_neuropixel_brainwide_01"

TRIAL_COLUMNS = ["choice", "contrastLeft", "contrastRight", "feedbackType", "stimOn_times",
                 "response_times", "feedback_times", "goCue_times", "probabilityLeft", "included",
                 "start_time", "stop_time", "repNum"]


def list_assets(version=VERSION):
    """All assets of the pinned version, from the DANDI REST API."""
    url = f"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=1000"
    out = []
    while url:
        r = requests.get(url, timeout=60).json()
        out += r["results"]
        url = r["next"]
    return out


def blob_url(asset):
    b = asset["blob"]
    return f"{S3}/{b[:3]}/{b[3:6]}/{b}"


def _s(x):
    return x.decode() if isinstance(x, bytes) else x


def _get(g, k):
    """A scalar string field, or None where the file lacks it."""
    return _s(g[k][()]) if k in g else None


def read_session(asset, retries=3):
    """Session metadata and trials of one asset, streamed."""
    for attempt in range(retries):
        try:
            with h5py.File(remfile.File(blob_url(asset)), "r") as f:
                g = f["general"]
                sd = g["Ibl_session_data"]
                sub = g["subject"]
                js = json.loads(_s(sd["json"][()])) if "json" in sd else {}
                meta = dict(
                    path=asset["path"], size=asset["size"],
                    session_id=_s(g["session_id"][()]),
                    subject_id=_s(sub["subject_id"][()]),
                    nickname=_s(sub["nickname"][()]),
                    sex=_get(sub, "sex"),
                    dob=_get(sub, "date_of_birth"),
                    subject_lab=_get(sub, "lab"),
                    subject_projects=";".join(_s(x) for x in sub["projects"][()]) if "projects" in sub else "",
                    lab=_get(g, "lab"), institution=_get(g, "institution"),
                    protocol=_get(g, "protocol"),
                    project=_get(sd, "project"),
                    experiment_description=_get(g, "experiment_description"),
                    start=_s(f["session_start_time"][()]),
                    end=_get(sd, "end_time"),
                    number=int(sd["number"][()]),
                    session_type=_get(sd, "type"),
                    rig_datetime=js.get("SESSION_DATETIME"),
                    disengaged_trialnum=js.get("SUBJECT_DISENGAGED_TRIALNUM"),
                    disengaged_triggered=js.get("SUBJECT_DISENGAGED_TRIGGERED"),
                    contrast_set=json.dumps(js.get("CONTRAST_SET")),
                    stim_probability_left=js.get("STIM_PROBABILITY_LEFT"),
                    rig_protocol=js.get("_PROTOCOL"),
                    has_trials="trials" in f.get("intervals", {}),
                )
                trials = None
                if meta["has_trials"]:
                    t = f["intervals/trials"]
                    trials = pd.DataFrame({c: t[c][:] for c in TRIAL_COLUMNS if c in t})
                    trials["session_id"] = meta["session_id"]
                meta["n_trials_file"] = 0 if trials is None else len(trials)
            return meta, trials
        except Exception as e:  # network errors: try again
            err = e
    return dict(path=asset["path"], error=repr(err)), None


def _read_chunk(assets, threads=12):
    metas, trials = [], []
    with cf.ThreadPoolExecutor(threads) as ex:
        for m, t in ex.map(read_session, assets):
            metas.append(m)
            if t is not None:
                trials.append(t)
    return metas, trials


def load_sessions(assets, processes=4, chunk=100):
    """Stream every asset (processes x threads, since one process is bound by its interpreter);
    return (sessions table, trials table)."""
    chunks = [assets[i:i + chunk] for i in range(0, len(assets), chunk)]
    metas, trials = [], []
    with cf.ProcessPoolExecutor(processes) as ex:
        for m, t in ex.map(_read_chunk, chunks):
            metas += m
            trials += t
    ses = pd.DataFrame(metas)
    tr = pd.concat(trials, ignore_index=True) if trials else pd.DataFrame()
    return ses, tr


# ---------------------------------------------------------------------------------------------
# Trial coding (claims header, "Trial coding", from paper-behavior dj2pandas)

def code_trials(tr, ses):
    """Add the coded columns. Rightward choice is choice == -1: in the files a correct choice to a
    left stimulus is +1 and to a right stimulus -1 (checked in the notebook); 0 is no response."""
    t = tr.copy()
    cl = t.contrastLeft.fillna(0).to_numpy()
    cr = t.contrastRight.fillna(0).to_numpy()
    t["signed_contrast"] = np.round((cr - cl) * 100, 2)
    t["abs_contrast"] = np.abs(t.signed_contrast)
    t["noresp"] = t.choice == 0
    t["right"] = np.where(t.choice == 0, np.nan, (t.choice == -1).astype(float))
    t["correct"] = (t.feedbackType == 1).astype(float)
    t["rt"] = t.response_times - t.stimOn_times
    t["rt"] = t.rt.where(~t.noresp)
    t["prob_left"] = np.round(t.probabilityLeft, 1)
    m = ses.set_index("session_id")
    for c in ["subject_id", "task", "date", "lab_number"]:
        t[c] = t.session_id.map(m[c])
    # the pipeline gives prob_left 0.5 to every trial of a training-protocol day (claims header,
    # "50:50 sessions"); block probability is read from the file in biased and ephys sessions only
    t.loc[t.task == "training", "prob_left"] = 0.5
    return t


def add_session_columns(ses):
    s = ses.copy()
    s["startdt"] = pd.to_datetime(s.start.str[:19])  # the clock the files give (local time, see notebook)
    s["date"] = s.startdt.dt.date
    s["task"] = s.protocol.str.extract(r"tasks_(\w+?)ChoiceWorld")[0]
    s["lab_number"] = s.lab.map(LAB_NUMBER)
    return s


# ---------------------------------------------------------------------------------------------
# Psychometric fit (Methods, Psychometric curves; claims header; psychofit erf_psycho_2gammas)

def erf_psycho_2gammas(p, x):
    mu, sigma, gamma, lam = p
    return gamma + (1 - gamma - lam) * (scipy.special.erf((x - mu) / sigma) + 1) / 2


# Starting points: psychofit starts from parstart [0, 20, .05, .05] and adds random starts; here
# the extra starts are a fixed grid (standard choice: it only guards against local optima, and
# needs no seed).
_STARTS = [(0, 20, .05, .05), (-20, 10, .1, .1), (20, 10, .1, .1), (0, 35, .02, .02), (0, 6, .2, .2)]


def psych_fit(sc, right):
    """Fit the four-parameter curve by maximum likelihood to the fraction of rightward choices per
    signed contrast (in %). Bounds: mu within the smallest and largest contrast, sigma 5 to 40,
    lapses 0 to 1 (claims header, from fit_psychfunc). NaN with fewer than four signed contrasts.
    Returns mu (bias), sigma (threshold), gamma (left lapse), lambda (right lapse)."""
    sc = np.asarray(sc, float)
    right = np.asarray(right, float)
    ok = ~np.isnan(right)
    sc, right = sc[ok], right[ok]
    xs, inv = np.unique(sc, return_inverse=True)
    if len(xs) < 4:
        return np.array([np.nan] * 4)
    n = np.bincount(inv).astype(float)
    k = np.bincount(inv, weights=right)
    bounds = [(xs.min(), xs.max()), (5, 40), (0, 1), (0, 1)]

    def nll(p):
        pr = np.clip(erf_psycho_2gammas(p, xs), 1e-9, 1 - 1e-9)
        return -np.sum(k * np.log(pr) + (n - k) * np.log(1 - pr))

    best = None
    for s in _STARTS:
        s = np.clip(s, [b[0] for b in bounds], [b[1] for b in bounds])
        r = scipy.optimize.minimize(nll, s, method="L-BFGS-B", bounds=bounds)
        if best is None or r.fun < best.fun:
            best = r
    return best.x


def fit_frame(t):
    """psych_fit on a trial frame, as a Series."""
    p = psych_fit(t.signed_contrast, t.right)
    return pd.Series(dict(bias=p[0], threshold=p[1], lapse_low=p[2], lapse_high=p[3]))


# ---------------------------------------------------------------------------------------------
# Session summaries and training status (Appendix 1, table 1d; claims header, P1 and P2)

def session_summary(t, ses):
    """One row per session: trials (all, no-response included: n_trials = len(choice)), easy-trial
    performance (contrast >= 50%, no-response counted as incorrect), contrasts presented, median
    reaction time at 0% contrast, duration in minutes."""
    g = t.groupby("session_id", sort=False)
    easy = t[t.abs_contrast >= 50].groupby("session_id").correct.mean() * 100
    zero_rt = t[t.abs_contrast == 0].groupby("session_id").rt.median()
    contr = g.abs_contrast.agg(lambda x: frozenset(x.unique()))
    out = ses.set_index("session_id").copy()
    out["n_trials"] = g.size()
    out["perf_easy"] = easy
    out["contrasts"] = contr
    out["rt0"] = zero_rt
    out["n_trials"] = out.n_trials.fillna(0).astype(int)
    return out.reset_index()


ALL_CONTRASTS = frozenset([100.0, 25.0, 12.5, 6.25, 0.0])


def training_status(summ, t, contrasts="each", rule_1b_after=None):
    """For each mouse, the first session at which the basic-task criteria (trained 1a or 1b) are met
    over that session and the two before it, any protocol (claims header, P1; the pipeline's
    SessionTrainingStatus), and the first at which full-task proficiency is met (P2).

    contrasts: "each" (main reading (a): each of the three sessions presents 100, 25, 12.5, 6.25
    and 0%), or "current" (variant (c): the current session presents 0% and 6.25%).
    rule_1b_after: None (main: 1a or 1b at any date), or a date from which only 1b counts (variant,
    2019-09-12, code text_trained1a_to_1b_sessions.py).
    Returns a frame with one row per mouse: p1_session, p2_session (or None)."""
    tt = t.set_index("session_id")
    rows = []
    for sid, s in summ.sort_values("startdt").groupby("subject_id", sort=False):
        s = s.reset_index(drop=True)
        p1 = p2 = None
        p1_level = None
        for i in range(2, len(s)):
            w = s.iloc[i - 2:i + 1]
            ids = list(w.session_id)
            if p1 is None:
                if contrasts == "each":
                    cok = all(ALL_CONTRASTS <= c for c in w.contrasts)
                else:
                    cok = {0.0, 6.25} <= s.contrasts.iloc[i]
                if not cok:
                    continue
                levels = []
                if (w.n_trials > 400).all() and (w.perf_easy > 90).all():
                    levels.append("1b")
                if (w.n_trials > 200).all() and (w.perf_easy > 80).all():
                    levels.append("1a")
                if rule_1b_after is not None and s.date.iloc[i] >= rule_1b_after:
                    levels = [x for x in levels if x == "1b"]
                if not levels:
                    continue
                trials = tt.loc[ids]
                f = psych_fit(trials.signed_contrast, trials.right)
                for lev in levels:
                    if lev == "1b":
                        rt0 = trials[trials.abs_contrast == 0].rt.median()
                        if abs(f[0]) < 10 and f[1] < 20 and f[2] < .1 and f[3] < .1 and rt0 < 2:
                            p1, p1_level = s.session_id.iloc[i], "1b"
                            break
                    else:
                        if abs(f[0]) < 16 and f[1] < 19 and f[2] < .2 and f[3] < .2:
                            p1, p1_level = s.session_id.iloc[i], "1a"
                            break
            else:
                if not w.task.isin(["biased", "ephys"]).all():
                    continue
                if not ((w.n_trials > 400).all() and (w.perf_easy > 90).all()):
                    continue
                trials = tt.loc[ids]
                rt0 = trials[trials.abs_contrast == 0].rt.median()
                if not rt0 < 2:
                    continue
                f80 = psych_fit(*trials[trials.prob_left == 0.8][["signed_contrast", "right"]].T.values)
                f20 = psych_fit(*trials[trials.prob_left == 0.2][["signed_contrast", "right"]].T.values)
                if (np.r_[f80[2:], f20[2:]] < .1).all() and f80[0] - f20[0] > 5:
                    p2 = s.session_id.iloc[i]
                    break
        rows.append(dict(subject_id=sid, p1_session=p1, p1_level=p1_level, p2_session=p2))
    return pd.DataFrame(rows)


def complete_history(summ):
    """Mice whose first session in the dataset is a basic-task session presenting only 100% and 50%
    contrasts, the first stage of training (Appendix 1, table 1b): their training history is whole.
    Assumption: other mice began training before the dataset's first date (see notebook)."""
    first = summ.sort_values("startdt").groupby("subject_id").first()
    ok = (first.task == "training") & first.contrasts.apply(lambda c: c <= frozenset([100.0, 50.0]))
    return set(first.index[ok])


def training_days(summ):
    """One row per mouse and date with a session (the per-day summary the code reads), with the
    0-based training day, the day's trials and its protocols."""
    d = (summ.groupby(["subject_id", "date"])
         .agg(n_trials=("n_trials", "sum"), tasks=("task", lambda x: frozenset(x.dropna())))
         .reset_index().sort_values(["subject_id", "date"]))
    d["training_day"] = d.groupby("subject_id").cumcount()
    return d


def days_before(days, ses_dates, n_before=2, task=None):
    """For each mouse, the dates from n_before training days before its criterion date to that date
    (code days_from_criterion [2, 0]). ses_dates: Series subject_id -> criterion date."""
    out = {}
    for sid, dte in ses_dates.dropna().items():
        d = days[days.subject_id == sid]
        k = d.index[d.date == dte]
        if not len(k):
            continue
        i = d.training_day.loc[k[0]]
        out[sid] = set(d.date[(d.training_day >= i - n_before) & (d.training_day <= i)])
    return out


def select_trials(t, dates_by_mouse, task=None):
    """Trials of each mouse on its given dates, optionally of one protocol."""
    keys = pd.DataFrame([(s, d) for s, ds in dates_by_mouse.items() for d in ds],
                        columns=["subject_id", "date"])
    x = t.merge(keys, on=["subject_id", "date"])
    if task is not None:
        x = x[x.task.isin(task if isinstance(task, (list, tuple, set)) else [task])]
    return x


def lab_test(df, var, named=None):
    """Claims header, "Lab test": normality over all mice (scipy normaltest); Kruskal-Wallis across
    labs when p < 0.05, one-way ANOVA otherwise (the code). named: "kruskal" or "anova" forces the
    test the paper names. Returns (test name, p)."""
    import scipy.stats as ss
    x = df[[var, "lab_number"]].dropna()
    groups = [g[var].values for _, g in x.groupby("lab_number")]
    if named is None:
        named = "kruskal" if ss.normaltest(x[var]).pvalue < 0.05 else "anova"
    p = ss.kruskal(*groups).pvalue if named == "kruskal" else ss.f_oneway(*groups).pvalue
    return named, p


def fdr(p):
    """Benjamini-Hochberg FDR (statsmodels multipletests 'fdr_bh', as in the code)."""
    from statsmodels.stats.multitest import multipletests
    return multipletests(p, method="fdr_bh")[1]


# ---------------------------------------------------------------------------------------------
# Lab classifier (Methods, Classification of laboratory membership; claims header)

def gnb_loo_accuracy(X, y):
    """Leave-one-out accuracy of scikit-learn's GaussianNB (default settings: class priors from the
    training counts, var_smoothing 1e-9 of the largest feature variance), computed in closed form
    for every held-out mouse at once. X: (n, d); y: (n,) integer labels. Returns the predicted
    label of each held-out mouse."""
    X = np.asarray(X, float)
    n, d = X.shape
    classes = np.unique(y)
    onehot = (y[:, None] == classes[None, :]).astype(float)          # (n, C)
    cnt = onehot.sum(0)                                               # (C,)
    S = onehot.T @ X                                                  # (C, d)
    SS = onehot.T @ X ** 2
    # per held-out i: class sums without i
    cnt_i = cnt[None, :] - onehot                                     # (n, C)
    S_i = S[None] - onehot[:, :, None] * X[:, None, :]                # (n, C, d)
    SS_i = SS[None] - onehot[:, :, None] * X[:, None, :] ** 2
    mean = S_i / cnt_i[:, :, None]
    var = SS_i / cnt_i[:, :, None] - mean ** 2
    tot = X.sum(0)[None] - X
    tot2 = (X ** 2).sum(0)[None] - X ** 2
    allvar = tot2 / (n - 1) - (tot / (n - 1)) ** 2                     # (n, d)
    eps = 1e-9 * allvar.max(1)                                        # (n,)
    var = np.maximum(var, 0) + eps[:, None, None]
    logp = (np.log(cnt_i / (n - 1))
            - 0.5 * np.log(2 * np.pi * var).sum(2)
            - 0.5 * ((X[:, None, :] - mean) ** 2 / var).sum(2))
    return classes[np.argmax(logp, 1)]


def make_classifier(name, seed):
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.linear_model import LogisticRegression
    if name == "rf":
        # code: 100 trees, random_state 424242; the claim's seed is used in its place (protocol)
        return RandomForestClassifier(n_estimators=100, random_state=seed % (2 ** 32))
    if name == "lr":
        # code: solver liblinear, which in the scikit-learn of the paper fitted one class against
        # the rest; current versions need the explicit wrapper for the same model
        from sklearn.multiclass import OneVsRestClassifier
        return OneVsRestClassifier(LogisticRegression(solver="liblinear"))
    raise ValueError(name)


def loo_predict(name, X, y, seed):
    """Leave-one-out predictions (the same as scikit-learn's cross_val_predict with LeaveOneOut,
    without its overhead)."""
    if name == "gnb":
        return gnb_loo_accuracy(X, y)
    import warnings
    from sklearn.base import clone
    model = make_classifier(name, seed)
    pred = np.empty_like(y)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")   # liblinear's deprecation notice
        for i in range(len(y)):
            keep = np.arange(len(y)) != i
            pred[i] = clone(model).fit(X[keep], y[keep]).predict(X[i:i + 1])[0]
    return pred


def lab_classifier(X, labs, n_mice, iterations, seed, name="gnb", with_confusion=False):
    """Claims header, "Lab classifier": n_mice drawn at random from each lab without replacement,
    `iterations` times; leave-one-out accuracy; the null shuffles the lab labels within each
    subsample. Features are passed unscaled, as in the code.
    Returns accuracies, null accuracies and, if asked, the mean confusion matrix (rows true lab)."""
    rng = np.random.default_rng(seed)
    X = np.asarray(X, float)
    labs = np.asarray(labs)
    names = np.unique(labs)
    idx_by = [np.flatnonzero(labs == l) for l in names]
    acc, null = np.empty(iterations), np.empty(iterations)
    conf = np.zeros((len(names), len(names)))
    for it in range(iterations):
        idx = np.concatenate([rng.choice(ix, n_mice, replace=False) for ix in idx_by])
        y = np.repeat(np.arange(len(names)), n_mice)
        pred = loo_predict(name, X[idx], y, seed + it)
        acc[it] = np.mean(pred == y)
        ys = rng.permutation(y)
        null[it] = np.mean(loo_predict(name, X[idx], ys, seed + it) == ys)
        if with_confusion:
            for a, b in zip(y, pred):
                conf[a, b] += 1
    if with_confusion:
        conf /= conf.sum(1, keepdims=True)
        return acc, null, pd.DataFrame(conf, index=names, columns=names)
    return acc, null


def _classify_draws(name, X, draws, seed0):
    out = []
    for it, idx, y, ys in draws:
        out.append((it, np.mean(loo_predict(name, X[idx], y, seed0 + it) == y),
                    np.mean(loo_predict(name, X[idx], ys, seed0 + it) == ys)))
    return out


def lab_classifier_parallel(X, labs, n_mice, iterations, seed, name, n_jobs=4):
    """As lab_classifier (the same draws from the same seed, so the same result), with the
    subsamples fitted in n_jobs processes; for the slower Random Forest and Logistic Regression."""
    from joblib import Parallel, delayed
    rng = np.random.default_rng(seed)
    X = np.asarray(X, float)
    labs = np.asarray(labs)
    idx_by = [np.flatnonzero(labs == l) for l in np.unique(labs)]
    y = np.repeat(np.arange(len(idx_by)), n_mice)
    draws = []
    for it in range(iterations):
        idx = np.concatenate([rng.choice(ix, n_mice, replace=False) for ix in idx_by])
        draws.append((it, idx, y, rng.permutation(y)))
    chunks = [draws[i::n_jobs] for i in range(n_jobs)]
    res = sorted(r for part in Parallel(n_jobs=n_jobs)(delayed(_classify_draws)(name, X, c, seed) for c in chunks)
                 for r in part)
    return np.array([r[1] for r in res]), np.array([r[2] for r in res])
