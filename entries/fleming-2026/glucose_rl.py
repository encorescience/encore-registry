"""Loading and measures for OSF:b9z5v, the data and code of Fleming, Sharma, Lewis, Whalley & Nord
(2026), "Metabolism and the Mind: Investigating the Link Between Glucose Control and
Reinforcement Learning in Humans", Biological Psychiatry GOS, doi:10.1016/j.bpsgos.2025.100645.

The project holds one data file, "Data and code.zip" (OSF Storage, version 1), with the raw task
files (jsPsych CSV, one per participant), the questionnaire files, the Freestyle Libre export
(cgm_glucose_main.csv), a participant key (cgm_ids_main.csv) and the authors' R and Stan code. The
zip is read into memory at its pinned version and its SHA-256 checked; nothing is written to disk.
The validation analyses also read "for OSF.zip" of the later study, OSF:rcusg (version 1), which
the paper names for its combined sample (Methods, CGM Validation Dataset and Analyses).

Where the parameters come from (claims file header, "Methods fixed by the paper" and O1 to O8;
"code" means the authors' scripts in the zip, CGM study/code/analysis/):

- Exclusions: the participant key's `exclude` column (code, 03_build_data.R, exclusions_list).
- iAUC: Methods, Oral Glucose Tolerance Test (trapezoids above the baseline, the positive part
  only where a reading is below it, in mmol/L x h). Glucose per time point is the historic reading,
  or the scan reading where there is no historic one, averaged over duplicates; time zero and the
  baseline are the first reading of the participant's day (code, 03_build_data.R, 2.3, "initial").
  The end of the window: the paper says 2 h (Methods); the code keeps samples up to the second one
  at or after 2 h. Three readings are computed (`window="paper"` keeps readings at most 2 h after
  the first; `window="code"` follows the code; `window="interp"` ends at exactly 2 h with the
  glucose there interpolated between the readings either side).
- Fasting glucose: the first CGM reading (Methods, Oral Glucose Tolerance Test, last paragraph).
- Choice coding: f = left (1), j = right (2), no response = 3; outcome 1 for 25 points, else 0;
  A..F coded 1..6 (code, 03_build_data.R, 4.1). "Correct" is choosing the symbol with the
  higher reward probability, the code's rule (A, C, E chosen; B, D, F avoided).
- Questionnaire scoring is the code's (03_build_data.R, 2.2): GAD-7, BAI and PHQ-9 sums of items
  scored 0 to 3; SHAPS items 0 to 3 recoded 1 when below 2 (claims O8 reading a, the original 0/1
  scoring); I-8 total with items 3 to 6 reversed (claims O8 reading a is the item mean, the same
  ordering up to a linear change); AES as the code reverses its items. O8 reading (b) for SHAPS
  (1 to 4 per item, higher is more anhedonia) is in `shaps_14`.
- RL model: the authors' Stan files (pst_base.stan, pst_base2lr.stan), transcribed to NumPyro.
  Initial Q is 0 in the 2 learning rate model and 0.5 in the 1 learning rate model, as each file
  has it (claims O1 readings a and b respectively); outcomes 1 and 0; no-response trials update
  nothing; Q fixed in the test phase; beta has no link; priors as in the files.
- Sampler: NUTS, 4 chains of 1000 warmup and 1000 draws, maximum tree depth 10 and target
  acceptance 0.8 (Stan's defaults, which the code uses). NumPyro replaces Stan (deviation).
- rstanarm regressions are not available in Python. `bayes_lm` fits a Gaussian linear model in
  NumPyro with rstanarm's default stan_glm priors (claims O3): intercept normal(mean y, 2.5 sd y),
  slopes normal(0, 2.5 sd y / sd x), sigma exponential(1 / sd y). `flat_lm` gives the posterior
  under flat priors in closed form, as a variant.
"""
from __future__ import annotations

import hashlib
import io
import json
import zipfile
from functools import lru_cache

import fsspec
import numpy as np
import pandas as pd

OSF_ID = "b9z5v"
PUBLISHED_VERSION = "2025-11-06T17:10:33.571722"
ZIP = {"name": "Data and code.zip", "url": "https://osf.io/download/kugc9/", "version": 1,
       "size": 5858107,
       "sha256": "98750deb28557856df0e97331c57c87b6bb52428f20eb12a1ddf1e2f76ba56dc"}
# The later study named by the paper for the combined validation sample (OSF:rcusg).
RCUSG_ZIP = {"name": "for OSF.zip", "url": "https://osf.io/download/4prm6/", "version": 1,
             "size": 72452653,
             "sha256": "df3c61f24a7505b8768907748b7ab1af4faca7686965d047ed7c7a3264c03412"}
ROOT = "CGM study/data/raw/"
LETTERS = "ABCDEF"


def _read(spec):
    fs = fsspec.filesystem("http")
    with fs.open(f"{spec['url']}?version={spec['version']}", block_size=2**20,
                 size=spec["size"]) as f:
        b = f.read()
    digest = hashlib.sha256(b).hexdigest()
    if digest != spec["sha256"]:
        raise ValueError(f"{spec['name']}: sha256 {digest} differs from the target list")
    return b


@lru_cache(maxsize=None)
def zip_file():
    """The project's zip, read into memory at version 1 and checked against its SHA-256."""
    return zipfile.ZipFile(io.BytesIO(_read(ZIP)))


@lru_cache(maxsize=None)
def rcusg_zip():
    return zipfile.ZipFile(io.BytesIO(_read(RCUSG_ZIP)))


def raw_names():
    return sorted(n for n in zip_file().namelist() if n.startswith(ROOT) and not n.endswith("/"))


def read_csv(name, **kw):
    return pd.read_csv(io.BytesIO(zip_file().read(ROOT + name)), **kw)


# --------------------------------------------------------------------------- participants

def id_key():
    k = read_csv("cgm_ids_main.csv")
    k["date"] = pd.to_datetime(k["date"], format="%d/%m/%Y")
    return k


def task_ids():
    return sorted(int(n[-7:-4]) for n in raw_names() if "cgm_frank_task_main_" in n)


def qaire_ids():
    return sorted(int(n[-7:-4]) for n in raw_names() if "cgm_qaires_main_" in n)


# --------------------------------------------------------------------------- task

def task_raw(pid):
    return read_csv(f"cgm_frank_task_main_{pid:03d}.csv", na_values=["", "NA", "null"],
                    keep_default_na=False, low_memory=False)


def choices(pid, df=None):
    """Choice trials (training then test) of one participant, coded as in 03_build_data.R."""
    df = task_raw(pid) if df is None else df
    c = df[df.test_part == "choice"].copy()
    out = pd.DataFrame({
        "participant_id": pid,
        "phase": c.phase.values,
        "left": [LETTERS.index(s[0]) + 1 for s in c.stimulus_order],
        "right": [LETTERS.index(s[1]) + 1 for s in c.stimulus_order],
        "key": c.response.values,
        "points": c.points.values,
        "correct_file": c.correct.values,
        "rt": c.rt.values,
    })
    out["response"] = out.key.map({"f": 1, "j": 2}).fillna(3).astype(int)
    out["outcome"] = (out.points == 25).astype(int)
    out["trial"] = out.groupby("phase").cumcount() + 1
    lo = np.minimum(out.left, out.right)
    hi = np.maximum(out.left, out.right)
    out["pair"] = [f"{LETTERS[a-1]}/{LETTERS[b-1]}" for a, b in zip(lo, hi)]
    out["chosen"] = np.where(out.response == 1, out.left, np.where(out.response == 2, out.right, 0))
    out["correct"] = [_correct(l, r, resp) for l, r, resp in zip(out.left, out.right, out.response)]
    return out


def _correct(left, right, response):
    """The code's rule: A, C, E are chosen and B, D, F avoided, in that order of priority."""
    for sym, choose in ((1, True), (2, False), (3, True), (4, False), (5, True), (6, False)):
        if left == sym:
            return response == (1 if choose else 2)
        if right == sym:
            return response == (2 if choose else 1)
    raise ValueError


def ratings(pid, df=None):
    """Affect ratings of the training phase: one row per rating, with its type and its index
    among that type's ratings (the code's trial_no) and the training trial it followed."""
    df = task_raw(pid) if df is None else df
    rows = df[(df.test_part.isin(["ratings", "choice"])) & (df.phase == "training")]
    out, trial = [], 0
    for _, r in rows.iterrows():
        if r.test_part == "choice":
            trial += 1
            continue
        s = str(r.stimulus)
        kind = "happy" if "happy" in s else "confident" if "confident" in s else \
            "engaged" if "engaged" in s else None
        out.append({"participant_id": pid, "rating": kind, "value": float(r.response),
                    "training_trial": trial})
    out = pd.DataFrame(out)
    out["rank"] = out.groupby("rating").cumcount() + 1
    return out


def fatigue(df):
    return df[df.test_part == "fatigue_question"]


# --------------------------------------------------------------------------- questionnaires

def qaire_items(pid):
    """All key/value answers in one participant's questionnaire file, as one dict."""
    q = read_csv(f"cgm_qaires_main_{pid:03d}.csv", keep_default_na=False)
    d = {}
    for resp in q.response:
        if not resp:
            continue
        try:
            v = json.loads(resp)
        except json.JSONDecodeError:
            continue
        if isinstance(v, dict):
            d.update(v)
        elif isinstance(v, list):
            for item in v:
                if isinstance(item, dict) and "name" in item:
                    d[item["name"]] = item.get("value")
    return d


def scores(d):
    n = lambda k: float(d[k])
    s = {
        "age": n("demographics_age"), "sex": d["demographics_sex"],
        "height_m": float(str(d["Height"]).replace("cm", "")) / 100,
        "weight_kg": float(str(d["Weight"]).replace("kg", "")),
        "GAD7": sum(n(f"gad7_{i}") for i in range(1, 8)),
        "BAI": sum(n(f"BAI_{i}") for i in range(1, 22)),
        "PHQ9": sum(n(f"PHQ9_{i}") for i in range(1, 10)),
        "SHAPS": sum(n(f"SHAPS_{i}") < 2 for i in range(1, 15)),
        "shaps_14": sum(4 - n(f"SHAPS_{i}") for i in range(1, 15)),
        "impulsiveness": ((1 + n("Impulse_1")) + (1 + n("Impulse_2")) + (5 - n("Impulse_3"))
                          + (5 - n("Impulse_4")) + (5 - n("Impulse_5")) + (5 - n("Impulse_6"))
                          + (1 + n("Impulse_7")) + (1 + n("Impulse_8"))),
        "AES": sum((1 + n(f"Apathy_{i}")) if i in (6, 10, 11) else (4 - n(f"Apathy_{i}"))
                   for i in range(1, 19)),
        "fast": d.get("fast"),
        "reported_cgm_time": d.get("CGM_time"),
    }
    for i in range(1, 5):
        s[f"Attention_{i}"] = float(d[f"Attention_{i}"]) if f"Attention_{i}" in d else np.nan
    s["attention_fail"] = bool(s["Attention_1"] != 0 or s["Attention_2"] != 3
                               or (s["Attention_3"] != 0 and s["Attention_4"] != 0))
    s["BMI"] = s["weight_kg"] / s["height_m"] ** 2
    return s


# --------------------------------------------------------------------------- glucose

def glucose_raw():
    g = read_csv("cgm_glucose_main.csv", skiprows=2)
    return g


def glucose_series(g, date_col="Device Timestamp", fmt="%d/%m/%Y %H:%M"):
    """Glucose per day: the historic reading, or the scan where there is none, averaged over
    readings at the same minute (code, 03_build_data.R, 2.3)."""
    g = g.copy()
    g["ts"] = pd.to_datetime(g[date_col], format=fmt)
    g["glucose"] = g["Historic Glucose mmol/L"].where(g["Historic Glucose mmol/L"].notna(),
                                                      g["Scan Glucose mmol/L"])
    g = g[g.glucose.notna()]
    g["date"] = g.ts.dt.normalize()
    return g.groupby(["date", "ts"], as_index=False).glucose.mean().sort_values("ts")


def window(day, which="paper"):
    """Readings of one day from the first (time 0, baseline) to the end of the 2 h window."""
    day = day.sort_values("ts").reset_index(drop=True)
    t = (day.ts - day.ts.iloc[0]).dt.total_seconds().to_numpy() / 3600
    y = day.glucose.to_numpy()
    if which == "paper":
        keep = t <= 2 + 1e-9
    elif which == "code":
        after = np.flatnonzero(t >= 2)
        keep = np.arange(len(t)) <= (after[1] if len(after) > 1 else len(t) - 1)
    elif which == "interp":
        # readings before 2 h, then the glucose at exactly 2 h, linearly interpolated between the
        # readings either side (a third reading of the Methods' 2 h, asked for by the verifier);
        # a series that ends before 2 h is kept whole
        if t[-1] < 2:
            return t, y
        j = int(np.flatnonzero(t >= 2)[0])
        y2h = y[j] if t[j] == 2 else y[j - 1] + (y[j] - y[j - 1]) * (2 - t[j - 1]) / (t[j] - t[j - 1])
        return np.r_[t[:j], 2.0], np.r_[y[:j], y2h]
    else:
        raise ValueError(which)
    return t[keep], y[keep]


def iauc(t, y, fixed=True):
    """Incremental area above the first reading (mmol/L x h), as in the Methods and the code
    (03_build_data.R, 4.3). Where a segment crosses the baseline, the positive part is the first
    triangle when the segment falls and the second when it rises, as the code chooses by the sign
    of the gradient. `fixed=False` gives this module's round-1 version, which took the second
    triangle for a segment that starts exactly at baseline and falls, adding a negative area
    (kept to show the size of that error)."""
    d = y - y[0]
    total = 0.0
    for i in range(1, len(t)):
        x1, x2, y1, y2 = t[i - 1], t[i], d[i - 1], d[i]
        if y1 >= 0 and y2 >= 0:
            total += (x2 - x1) * (y1 + y2) / 2
        elif (y1 < 0) != (y2 < 0):
            x0 = x1 + (x2 - x1) * (-y1) / (y2 - y1)
            falls = y1 >= 0 if fixed else y1 > 0
            total += (x0 - x1) * y1 / 2 if falls else (x2 - x0) * y2 / 2
    return total


def baseline_falls(t, y):
    """Segments that start exactly at baseline and fall below it (where `fixed` matters)."""
    d = y - y[0]
    return int(sum(d[i - 1] == 0 and d[i] < 0 for i in range(1, len(t))))


def glucose_measures(series, key, which="paper"):
    """iAUC, fasting glucose and window facts per participant, matched to the key by date."""
    rows = []
    for _, k in key.iterrows():
        day = series[series.date == k.date]
        if day.empty:
            rows.append({"participant_id": k.participant_id, "n_readings": 0})
            continue
        t, y = window(day, which)
        rows.append({"participant_id": k.participant_id, "n_readings": len(day),
                     "n_window": len(t), "first_time": day.ts.iloc[0].strftime("%H:%M"),
                     "duration_h": (day.ts.iloc[-1] - day.ts.iloc[0]).total_seconds() / 3600,
                     "window_end_h": t[-1], "fasting": y[0], "iAUC": iauc(t, y),
                     "iAUC_round1": iauc(t, y, fixed=False),
                     "baseline_falls": baseline_falls(t, y), "peak": y.max()})
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------- statistics

def hdi(x, prob=0.9):
    """Shortest interval holding `prob` of the draws (standard choice; the code's tidybayes
    mean_hdi gives the same for a unimodal posterior)."""
    x = np.sort(np.asarray(x))
    n = len(x)
    k = int(np.floor(prob * n))
    widths = x[k:] - x[: n - k]
    i = int(np.argmin(widths))
    return float(x[i]), float(x[i + k])


def zscore(x):
    x = np.asarray(x, float)
    return (x - x.mean()) / x.std(ddof=1)


def flat_lm(y, X):
    """Posterior of the slopes of y ~ 1 + X under flat priors: a multivariate t. Returns means,
    and a function giving draws."""
    y = np.asarray(y, float)
    X = np.column_stack([np.ones(len(y)), np.asarray(X, float).reshape(len(y), -1)])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    dof = len(y) - X.shape[1]
    s2 = resid @ resid / dof
    cov = s2 * np.linalg.inv(X.T @ X)

    def draws(rng, n=4000):
        z = rng.multivariate_normal(np.zeros(len(beta)), cov, size=n)
        w = np.sqrt(dof / rng.chisquare(dof, size=n))
        return beta + z * w[:, None]
    return beta, cov, dof, draws


def bayes_lm(y, X, names, seed, num_warmup=1000, num_samples=1000, num_chains=4):
    """Gaussian linear regression with rstanarm's default stan_glm priors (autoscaled; claims O3):
    intercept normal(mean y, 2.5 sd y) on centred predictors, slopes normal(0, 2.5 sd y / sd x),
    sigma exponential(1 / sd y). Sampled by Gibbs: the coefficients from their conditional normal,
    log sigma by slice sampling; 4 chains of 1000 warmup and 1000 draws. (Stan's NUTS is replaced;
    both sample the same posterior.) Returns a DataFrame of 4000 draws of the slopes."""
    rng = np.random.default_rng(seed)
    y = np.asarray(y, float)
    X = np.asarray(X, float).reshape(len(y), -1)
    n, k = X.shape
    sy = y.std(ddof=1)
    sx = X.std(axis=0, ddof=1)
    Z = np.column_stack([np.ones(n), X - X.mean(axis=0)])
    m0 = np.r_[y.mean(), np.zeros(k)]
    prec0 = np.diag(1 / np.r_[2.5 * sy, 2.5 * sy / sx] ** 2)
    ZtZ, Zty = Z.T @ Z, Z.T @ y
    rate = 1 / sy

    def logp_ls(ls, rss):        # log density of log sigma given the coefficients
        return -n * ls - rss * np.exp(-2 * ls) / 2 - rate * np.exp(ls) + ls

    out = []
    for c in range(num_chains):
        ls = np.log(sy) + rng.normal(0, 0.5)
        for it in range(num_warmup + num_samples):
            prec = ZtZ * np.exp(-2 * ls) + prec0
            L = np.linalg.cholesky(prec)
            mean = np.linalg.solve(prec, Zty * np.exp(-2 * ls) + prec0 @ m0)
            b = mean + np.linalg.solve(L.T, rng.standard_normal(k + 1))
            r = y - Z @ b
            rss = r @ r
            # slice sampler on log sigma (stepping out, width 0.5)
            h = logp_ls(ls, rss) + np.log(rng.random())
            lo = ls - 0.5 * rng.random()
            hi = lo + 0.5
            while logp_ls(lo, rss) > h:
                lo -= 0.5
            while logp_ls(hi, rss) > h:
                hi += 0.5
            while True:
                new = rng.uniform(lo, hi)
                if logp_ls(new, rss) > h:
                    ls = new
                    break
                if new < ls:
                    lo = new
                else:
                    hi = new
            if it >= num_warmup:
                out.append(b[1:])
    return pd.DataFrame(np.array(out), columns=names)


def summarise(draws, probs=(0.9, 0.66)):
    out = {"mean": float(np.mean(draws))}
    for p in probs:
        lo, hi = hdi(draws, p)
        out[f"hdi{int(p*100)}_lo"], out[f"hdi{int(p*100)}_hi"] = lo, hi
    out["p_gt_0"] = float(np.mean(np.asarray(draws) > 0))
    return out


# --------------------------------------------------------------------------- RL model

def model_data(ch):
    """Arrays of the Stan files' data block from the choice table of the included participants,
    ordered by participant id (the code's dense_rank)."""
    ids = sorted(ch.participant_id.unique())
    tr = ch[ch.phase == "training"].sort_values(["participant_id", "trial"])
    te = ch[ch.phase == "test"].sort_values(["participant_id", "trial"])
    n = len(ids)
    shape = lambda d, k: d[k].to_numpy().reshape(n, -1)
    return {"ids": ids,
            "train_left": shape(tr, "left") - 1, "train_right": shape(tr, "right") - 1,
            "train_response": shape(tr, "response") - 1, "train_outcome": shape(tr, "outcome"),
            "test_left": shape(te, "left") - 1, "test_right": shape(te, "right") - 1,
            "test_response": shape(te, "response") - 1}


def _q_trajectory(alpha_pos, alpha_neg, left, right, response, outcome, q0):
    """Q values before each training trial, and after training, for every participant
    (vectorised over participants; Stan files' transformed parameters block)."""
    import jax
    import jax.numpy as jnp
    n = left.shape[0]
    rows = jnp.arange(n)

    def step(q, x):
        l, r, resp, out = x
        chosen = jnp.where(resp == 0, l, r)
        valid = resp != 2
        qc = q[rows, chosen]
        a = jnp.where(out == 1, alpha_pos, alpha_neg)
        new = qc + a * (out - qc)
        q = q.at[rows, chosen].set(jnp.where(valid, new, qc))
        return q, None

    def scan_step(q, x):
        l, r, resp, out = x
        dq = q[rows, l] - q[rows, r]
        q, _ = step(q, x)
        return q, dq

    q_init = jnp.full((n, 6), q0)
    xs = (left.T, right.T, response.T, outcome.T)
    q_end, dq_train = jax.lax.scan(scan_step, q_init, xs)
    return dq_train.T, q_end


def pst_model(d, two_lr=True, q0=None):
    """The Stan model (pst_base2lr.stan when two_lr, else pst_base.stan), non-centred."""
    import jax.numpy as jnp
    import numpyro
    import numpyro.distributions as dist
    from jax.nn import sigmoid

    n = d["train_left"].shape[0]
    if q0 is None:
        q0 = 0.0 if two_lr else 0.5   # as each Stan file sets it
    if two_lr:
        names = [("alpha_pos", 0.0, 1.0), ("alpha_neg", 0.0, 1.0)]
    else:
        names = [("alpha", 0.0, 1.0)]
    names += [("beta", 0.0, 2.0), ("ignore", -2.0, 1.0)]
    vals = {}
    for name, mu_loc, mu_scale in names:
        mu = numpyro.sample(f"{name}_mu", dist.Normal(mu_loc, mu_scale))
        sigma = numpyro.sample(f"{name}_sigma", dist.Exponential(1.0))
        z = numpyro.sample(f"{name}_z", dist.Normal(0, 1).expand([n]))
        vals[name] = mu + sigma * z
    if two_lr:
        a_pos = numpyro.deterministic("alpha_pos", sigmoid(vals["alpha_pos"]))
        a_neg = numpyro.deterministic("alpha_neg", sigmoid(vals["alpha_neg"]))
    else:
        a_pos = a_neg = numpyro.deterministic("alpha", sigmoid(vals["alpha"]))
    beta = numpyro.deterministic("beta", vals["beta"])
    p_ign = numpyro.deterministic("pIgnore", sigmoid(vals["ignore"]))

    dq_train, q_end = _q_trajectory(a_pos, a_neg,
                                    jnp.asarray(d["train_left"]), jnp.asarray(d["train_right"]),
                                    jnp.asarray(d["train_response"]),
                                    jnp.asarray(d["train_outcome"]), q0)
    rows = jnp.arange(n)[:, None]
    dq_test = q_end[rows, jnp.asarray(d["test_left"])] - q_end[rows, jnp.asarray(d["test_right"])]
    dq = jnp.concatenate([dq_train, dq_test], axis=1)
    resp = jnp.concatenate([jnp.asarray(d["train_response"]), jnp.asarray(d["test_response"])], 1)
    p_left = sigmoid(beta[:, None] * dq)
    logp = jnp.stack([jnp.log1p(-p_ign)[:, None] + jnp.log(p_left),
                      jnp.log1p(-p_ign)[:, None] + jnp.log1p(-p_left),
                      jnp.broadcast_to(jnp.log(p_ign)[:, None], p_left.shape)], -1)
    ll = jnp.take_along_axis(logp, resp[..., None], -1)[..., 0]
    numpyro.factor("loglik", ll.sum())
    return ll


def fit_pst(d, two_lr, seed, num_warmup=1000, num_samples=1000, num_chains=4, chain_method="parallel",
            q0=None):
    """NUTS fit; returns the MCMC object (draws grouped by chain) and the run time. q0 None is the
    initial Q of each Stan file (0 for 2LR, 0.5 for 1LR); 0 or 0.5 sets it (claims O1 readings)."""
    import time
    import jax
    import numpyro
    from numpyro.infer import MCMC, NUTS
    t0 = time.time()
    kernel = NUTS(lambda: pst_model(d, two_lr, q0), max_tree_depth=10, target_accept_prob=0.8)
    mcmc = MCMC(kernel, num_warmup=num_warmup, num_samples=num_samples, num_chains=num_chains,
                chain_method=chain_method, progress_bar=False)
    mcmc.run(jax.random.PRNGKey(seed), extra_fields=("diverging", "num_steps", "energy"))
    return mcmc, time.time() - t0


def pointwise_loglik(mcmc, d, two_lr, q0=None):
    """Per-draw, per-trial log likelihood (draws x participants x 420), as the Stan files'
    generated quantities, in float32 to save memory."""
    import jax
    from numpyro.infer.util import log_density  # noqa: F401
    from numpyro import handlers
    samples = mcmc.get_samples()
    keys = [k for k in samples if k.endswith(("_mu", "_sigma", "_z"))]

    def one(params):
        with handlers.seed(rng_seed=0), handlers.substitute(data=params):
            return pst_model(d, two_lr, q0)
    f = jax.jit(jax.vmap(one))
    n = len(samples[keys[0]])
    out = []
    for i in range(0, n, 250):
        out.append(np.asarray(f({k: samples[k][i:i + 250] for k in keys}), dtype=np.float32))
    return np.concatenate(out)


def diagnostics(mcmc):
    """Divergences, split-Rhat (largest over parameters; NumPyro's classic split-Rhat, and the
    rank-normalised split-Rhat of Vehtari et al. 2021 that Stan reports, from arviz), E-BFMI per
    chain and draws at the maximum tree depth (2**10 - 1 leapfrog steps)."""
    import arviz as az
    from numpyro.diagnostics import split_gelman_rubin
    s = mcmc.get_samples(group_by_chain=True)
    ex = mcmc.get_extra_fields(group_by_chain=True)
    rhat = {k: float(np.nanmax(split_gelman_rubin(np.asarray(v)))) for k, v in s.items()}
    e = np.asarray(ex["energy"])
    bfmi = (np.diff(e, axis=1) ** 2).mean(1) / e.var(1)
    rank = az.rhat(az.convert_to_dataset({k: np.asarray(v) for k, v in s.items()}), method="rank")
    rank = {k: float(np.nanmax(rank[k].values)) for k in rank.data_vars}
    return {"divergences": int(np.asarray(ex["diverging"]).sum()),
            "max_rhat": max(rhat.values()), "rhat_param": max(rhat, key=rhat.get),
            "max_rank_rhat": max(rank.values()), "rank_rhat_param": max(rank, key=rank.get),
            "min_ebfmi": float(bfmi.min()), "ebfmi": bfmi.round(3).tolist(),
            "max_treedepth_hits": int((np.asarray(ex["num_steps"]) >= 1023).sum()),
            "mean_steps": float(np.asarray(ex["num_steps"]).mean())}


def psis_loo(ll):
    """PSIS-LOO (Vehtari, Gelman & Gabry 2017; the paper cites the loo package) for a draws x
    observations log likelihood, with arviz's Pareto smoothing (psislw). Returns the pointwise
    elpd and the Pareto k values."""
    import arviz as az
    from scipy.special import logsumexp
    elpd, ks = [], []
    for i in range(0, ll.shape[1], 2000):     # in blocks of observations, to bound memory
        block = ll[:, i:i + 2000].T.astype(np.float64)   # observations x draws, as psislw expects
        lw, k = az.psislw(-block)
        elpd.append(logsumexp(lw + block, axis=1))
        ks.append(np.asarray(k))
    return np.concatenate(elpd), np.concatenate(ks)


def loo_compare(elpd_a, elpd_b):
    """ELPD difference (a minus b), its standard error, and their ratio, as loo_compare."""
    diff = elpd_a - elpd_b
    d = float(diff.sum())
    se = float(np.sqrt(len(diff) * diff.var(ddof=1)))
    return {"elpd_diff": d, "se_diff": se, "z": d / se}


# --------------------------------------------------------------------------- behaviour

REWARD_P = {1: 0.8, 2: 0.2, 3: 0.7, 4: 0.3, 5: 0.6, 6: 0.4}   # Methods, PST: 80-20, 70-30, 60-40


def accuracy(ch, phase, no_response="error"):
    """Share of choices of the symbol with the higher reward probability (claims O5): no-response
    trials counted as errors ("error", reading b, the code's) or left out ("drop", reading a)."""
    c = ch[ch.phase == phase]
    if no_response == "drop":
        c = c[c.response != 3]
    return c.groupby("participant_id").correct.mean()


def win_stay(ch, reading):
    """Win-stay per participant over training trials, by pair type (claims O4).
    "a": after a rewarded trial, the next trial of the same pair, no-response trials skipped;
    "b": the same, a no-response next trial counted as not staying;
    "code": 03_build_data.R, pst_win_stay_lose_shift: by pair type, a "win" is a correct choice
    on the previous trial (the better symbol), the choice of a no-response trial is taken as the
    right-hand symbol, as the code's if_else does."""
    tr = ch[ch.phase == "training"].sort_values(["participant_id", "trial"])
    out = {}
    for pid, d in tr.groupby("participant_id"):
        stays = wins = 0
        for _, p in d.groupby("pair"):
            if reading == "code":
                choice = np.where(p.response == 1, p.left, p.right)
                win = p.correct.to_numpy()
                prev_win, same = win[:-1], choice[:-1] == choice[1:]
                stays += int((prev_win & same).sum())
                wins += int(prev_win.sum())
                continue
            ch_ = p.chosen.to_numpy()
            rew = (p.outcome.to_numpy() == 1) & (ch_ > 0)
            for i in np.flatnonzero(rew[:-1]):
                nxt = ch_[i + 1]
                if nxt == 0:
                    if reading == "a":
                        continue
                    wins += 1
                    continue
                wins += 1
                stays += int(nxt == ch_[i])
        out[pid] = stays / wins
    return pd.Series(out, name="win_stay")


def rm_anova(df, dv, subject, within):
    """Repeated-measures ANOVA without sphericity correction for a balanced design with one or
    two within factors; returns F, degrees of freedom, p and partial eta squared per effect."""
    from itertools import combinations
    from scipy import stats
    d = df.groupby([subject] + within, as_index=False)[dv].mean()
    y = d.pivot_table(index=subject, columns=within, values=dv)
    arr = y.to_numpy().reshape([len(y)] + [d[w].nunique() for w in within])
    n = arr.shape[0]
    grand = arr.mean()
    res = {}
    axes = list(range(1, arr.ndim))

    def ss_effect(keep):
        # sum of squares of the marginal means over factors in `keep` (with or without subject)
        drop = tuple(a for a in range(arr.ndim) if a not in keep)
        m = arr.mean(axis=drop, keepdims=True)
        return ((np.broadcast_to(m, arr.shape) - grand) ** 2).sum()
    ss = {}
    for r in range(1, len(axes) + 1):
        for comb in combinations(axes, r):
            ss[comb] = ss_effect(comb)
            ss[(0,) + comb] = ss_effect((0,) + comb)
    ss[(0,)] = ss_effect((0,))
    for r in range(1, len(axes) + 1):
        for comb in combinations(axes, r):
            # effect SS: inclusion-exclusion over lower-order terms
            eff = sum((-1) ** (len(comb) - len(c)) * ss[c] for k in range(1, len(comb) + 1)
                      for c in combinations(comb, k))
            err_terms = (0,) + comb
            err = sum((-1) ** (len(err_terms) - len(c)) * ss[c]
                      for k in range(1, len(err_terms) + 1) for c in combinations(err_terms, k)
                      if True)
            df1 = int(np.prod([arr.shape[a] - 1 for a in comb]))
            df2 = df1 * (n - 1)
            F = (eff / df1) / (err / df2)
            res[" x ".join(within[a - 1] for a in comb)] = {
                "F": F, "df1": df1, "df2": df2, "p": float(stats.f.sf(F, df1, df2)),
                "pes": eff / (eff + err)}
    return pd.DataFrame(res).T


def simulate_choices(d, params, rng, q0=0.0):
    """New choices from the 2 learning rate model on each participant's own trial sequence
    (pairs and sides as presented), with outcomes drawn from the task's reward probabilities.
    params: dict of arrays alpha_pos, alpha_neg, beta, pIgnore (one value per participant)."""
    n, T = d["train_left"].shape
    probs = np.array([REWARD_P[i] for i in range(1, 7)])
    tr_resp = np.zeros((n, T), int)
    tr_out = np.zeros((n, T), int)
    te_resp = np.zeros_like(d["test_left"])
    for s in range(n):
        q = np.full(6, q0)
        a_p, a_n, b, pi = (params[k][s] for k in ("alpha_pos", "alpha_neg", "beta", "pIgnore"))
        for t in range(T):
            l, r = d["train_left"][s, t], d["train_right"][s, t]
            if rng.random() < pi:
                tr_resp[s, t] = 2
                continue
            pl = 1 / (1 + np.exp(-b * (q[l] - q[r])))
            resp = 0 if rng.random() < pl else 1
            c = l if resp == 0 else r
            out = int(rng.random() < probs[c])
            tr_resp[s, t], tr_out[s, t] = resp, out
            q[c] += (a_p if out == 1 else a_n) * (out - q[c])
        for t in range(d["test_left"].shape[1]):
            l, r = d["test_left"][s, t], d["test_right"][s, t]
            if rng.random() < pi:
                te_resp[s, t] = 2
                continue
            pl = 1 / (1 + np.exp(-b * (q[l] - q[r])))
            te_resp[s, t] = 0 if rng.random() < pl else 1
    out = dict(d)
    out.update(train_response=tr_resp, train_outcome=tr_out, test_response=te_resp)
    return out


def mixed_model(df, y, t, moderators=(), slope_re=True, seed=0, num_warmup=1000,
                num_samples=1000, num_chains=4):
    """Bayesian linear mixed model y ~ t * moderators + (1 + t | participant) (or (1 | participant)
    when slope_re is False) in NumPyro, standing in for rstanarm's stan_lmer (code, 04_analysis.R,
    section 4). Priors follow rstanarm's autoscaled defaults for the fixed effects and sigma
    (normal(0, 2.5 sd y / sd x), exponential(1 / sd y)); the random effects have an LKJ(1)
    correlation and exponential scales of rate 1 / sd y (intercept) and sd t / sd y (slope), an
    approximation of rstanarm's decov(1, 1, 1, 1) prior (assumption, standard choice)."""
    import jax
    import jax.numpy as jnp
    import numpyro
    import numpyro.distributions as dist
    from numpyro.infer import MCMC, NUTS

    d = df.dropna(subset=[y]).copy()
    ids, g = np.unique(d.participant_id, return_inverse=True)
    yv = d[y].to_numpy(float)
    tv = d[t].to_numpy(float)
    cols = [t]
    X = [tv]
    for m in moderators:
        X.append(d[m].to_numpy(float))
        cols.append(m)
    for m in moderators:
        X.append(tv * d[m].to_numpy(float))
        cols.append(f"{t}:{m}")
    X = np.column_stack(X)
    xbar, sx, sy = X.mean(0), X.std(0, ddof=1), yv.std(ddof=1)
    J = len(ids)

    def model():
        a = numpyro.sample("a_c", dist.Normal(yv.mean(), 2.5 * sy))
        b = numpyro.sample("b", dist.Normal(jnp.zeros(X.shape[1]), 2.5 * sy / sx))
        sigma = numpyro.sample("sigma", dist.Exponential(1 / sy))
        tau0 = numpyro.sample("tau0", dist.Exponential(1 / sy))
        z0 = numpyro.sample("z0", dist.Normal(0, 1).expand([J]))
        mu = a + (X - xbar) @ b + tau0 * z0[g]
        if slope_re:
            tau1 = numpyro.sample("tau1", dist.Exponential(sx[0] / sy))
            L = numpyro.sample("L", dist.LKJCholesky(2, 1.0))
            z1 = numpyro.sample("z1", dist.Normal(0, 1).expand([J]))
            u1 = tau1 * (L[1, 0] * z0 + L[1, 1] * z1)
            mu = mu + u1[g] * tv
        numpyro.sample("y", dist.Normal(mu, sigma), obs=yv)

    mcmc = MCMC(NUTS(model), num_warmup=num_warmup, num_samples=num_samples,
                num_chains=num_chains, chain_method="parallel", progress_bar=False)
    mcmc.run(jax.random.PRNGKey(seed), extra_fields=("diverging",))
    s = mcmc.get_samples()
    div = int(np.asarray(mcmc.get_extra_fields()["diverging"]).sum())
    del mcmc
    jax.clear_caches()
    b = np.asarray(s["b"])
    draws = pd.DataFrame(b, columns=cols)
    draws["(Intercept)"] = np.asarray(s["a_c"]) - b @ xbar   # at t = 0 and moderators = 0
    return draws, div


_R2_MCMC = {}


def r2_lm(y, x, seed, num_warmup=1000, num_samples=1000, num_chains=4):
    """Slope of z-scored y on z-scored x under rstanarm's stan_lm with prior R2(location = 0.5,
    what = "mean"), the code's regressions of questionnaires, accuracy and win-stay on iAUC
    (04_analysis.R, 2 and 3.2). Transcribed from rstanarm's stan_lm parameterisation for one
    predictor: R2 ~ beta(K / 2, eta) with K = 1 and eta = 0.5 (mean 0.5), u = +1 or -1 with equal
    probability, the slope sqrt(R2) * u * sigma_y and the residual sd sigma_y * sqrt(1 - R2), with
    Jeffreys' prior on sigma_y (flat on its log) and a flat intercept. Then r = sqrt(R2) * u has
    density proportional to (1 - r^2)^(-1/2), the density of sin(phi) for phi uniform on
    (-pi/2, pi/2), which is how it is sampled. NUTS, 4 chains of 1000 warmup and 1000 draws, as
    rstanarm's defaults. Returns 4000 draws of the slope."""
    import jax
    import jax.numpy as jnp
    import numpyro
    import numpyro.distributions as dist
    from numpyro.distributions import constraints
    from numpyro.infer import MCMC, NUTS

    def model(x, y):
        phi = numpyro.sample("phi", dist.Uniform(-jnp.pi / 2, jnp.pi / 2))
        log_sy = numpyro.sample("log_sy", dist.ImproperUniform(constraints.real, (), ()))
        a = numpyro.sample("a", dist.ImproperUniform(constraints.real, (), ()))
        sy = jnp.exp(log_sy)
        numpyro.deterministic("slope", jnp.sin(phi) * sy)
        numpyro.sample("y", dist.Normal(a + jnp.sin(phi) * sy * x, sy * jnp.cos(phi)), obs=y)

    k = (num_warmup, num_samples, num_chains)
    if k not in _R2_MCMC:
        _R2_MCMC[k] = MCMC(NUTS(model), num_warmup=num_warmup, num_samples=num_samples,
                           num_chains=num_chains, chain_method="parallel", progress_bar=False,
                           jit_model_args=True)
    mcmc = _R2_MCMC[k]
    mcmc.run(jax.random.PRNGKey(seed), jnp.asarray(zscore(x)), jnp.asarray(zscore(y)))
    return np.asarray(mcmc.get_samples()["slope"])


def r2_eta(K, location=0.5, what="mean"):
    """eta of rstanarm's R2(location, what) prior, R2 ~ beta(K / 2, eta) (rstanarm make_eta).
    rstanarm gives no mode for K <= 2."""
    h = K / 2
    if what == "mode":
        if K <= 2:
            raise ValueError("R2 has no mode with K <= 2")
        return (h - 1 - location * h + location * 2) / location
    return (h - location * h) / location


_R2M_MCMC = {}


def r2_lm_multi(y, X, names, seed, what="mean", location=0.5, num_warmup=1000, num_samples=1000,
                num_chains=4):
    """Slopes of y ~ 1 + X under rstanarm's stan_lm with prior R2(location, what), for any number K
    of predictors (the code's validation model, 04_analysis.R 1.1, is stan_lm(iAUC ~ age +
    height * weight, prior = R2(location = 0.5)), whose `what` defaults to "mode"). rstanarm's
    parameterisation: with the centred predictors written as Q* R* (QR, Q*'Q* = (N - 1) I),
    theta = sqrt(R2) u sigma_y with u uniform on the unit sphere and R2 ~ beta(K / 2, eta), the
    residual sd sigma_y sqrt(1 - R2), Jeffreys' prior on sigma_y and a flat intercept; the slopes
    are R*^-1 theta. The vector r = sqrt(R2) u then has density proportional to
    (1 - |r|^2)^(eta - 1) on the unit ball; it is sampled as r = v / sqrt(1 + |v|^2), under which v
    has density proportional to (1 + |v|^2)^-(eta + K / 2). For K = 1 this is r2_lm's model. Fitted
    on z-scored y and predictors (the model is invariant to their scale) and returned on the
    original scale; NUTS, 4 chains of 1000 warmup and 1000 draws. Returns a DataFrame of draws."""
    import jax
    import jax.numpy as jnp
    import numpyro
    import numpyro.distributions as dist
    from numpyro.distributions import constraints
    from numpyro.infer import MCMC, NUTS

    y = np.asarray(y, float)
    X = np.asarray(X, float).reshape(len(y), -1)
    n, K = X.shape
    sy, sx = y.std(ddof=1), X.std(axis=0, ddof=1)
    Xs = (X - X.mean(axis=0)) / sx
    Q, R = np.linalg.qr(Xs)
    Qs, Rs = Q * np.sqrt(n - 1), R / np.sqrt(n - 1)
    eta = r2_eta(K, location, what)

    def model(Qs, yz, eta):
        v = numpyro.sample("v", dist.ImproperUniform(constraints.real_vector, (), (K,)))
        s2 = 1 + jnp.sum(v ** 2)
        numpyro.factor("prior_v", -(eta + K / 2) * jnp.log(s2))
        log_sy = numpyro.sample("log_sy", dist.ImproperUniform(constraints.real, (), ()))
        a = numpyro.sample("a", dist.ImproperUniform(constraints.real, (), ()))
        s = jnp.exp(log_sy)
        theta = v / jnp.sqrt(s2) * s
        numpyro.deterministic("theta", theta)
        numpyro.sample("y", dist.Normal(a + Qs @ theta, s / jnp.sqrt(s2)), obs=yz)

    key = (n, K, num_warmup, num_samples, num_chains)
    if key not in _R2M_MCMC:
        _R2M_MCMC[key] = MCMC(NUTS(model), num_warmup=num_warmup, num_samples=num_samples,
                              num_chains=num_chains, chain_method="parallel", progress_bar=False,
                              jit_model_args=True)
    mcmc = _R2M_MCMC[key]
    mcmc.run(jax.random.PRNGKey(seed), jnp.asarray(Qs), jnp.asarray(zscore(y)), float(eta))
    theta = np.asarray(mcmc.get_samples()["theta"])
    slopes = np.linalg.solve(Rs, theta.T).T * sy / sx
    return pd.DataFrame(slopes, columns=names)
