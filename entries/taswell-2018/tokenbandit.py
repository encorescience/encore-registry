"""Loading and measures for the token bandit tasks of dandiset 002098.

Taswell, Costa, Murray & Averbeck (2018), PNAS 115(52):E12398-E12406,
doi:10.1073/pnas.1809833115.

Each NWB file holds one session of one monkey on one task (TkD, TkN, TkS or TkL, the paper's tasks
1 to 4). `/intervals/trials` has one row per attempted trial. Files are streamed from the archive
at the pinned version into memory, reduced to a small trial table, and dropped; nothing is written
to disk.

Where the parameters come from:

- The measures, transformations and ANOVA terms are those of the claims' criteria, which cite the
  Methods (Statistics; Reinforcement Learning Models) and the figure legends.
- Novel and familiar blocks are not labelled in the files. Image sets 1 to 9 are taken as novel and
  10 to 12 as familiar: "Each experimental session was composed of nine novel and three familiar
  blocks" (Methods, Task and Apparatus). In TkD only sets 10 to 12 have the 36-trial blocks that
  the Methods give for familiar blocks. The notebook tests this for the other tasks.
- A novel image set that is shown again later in a session is left out of the novel blocks, because
  "In each novel block, we introduced images the animal had never seen before" (Methods, Task and
  Apparatus). `REPEATS` keeps them as a variant.
- An aborted trial is one where initial fixation was held but the choice was not completed. A choice
  is "a saccade to the image and holding for 500 ms" (Methods, TkD), so an image that was reached
  and not held was not selected. The Results say the same, "the animals broke fixation and did not
  select either image" (Aborted Trials and Reaction Times). Counting only the trials on which no image
  was reached is a variant (`timeout_frac`).
- Reaction time (i), the saccade leaving fixation, is the first sample after image onset at which
  gaze is more than `LEAVE_DEG` from its median over the `BASE_MS` before onset. Both numbers are
  standard choices here (the images are 6.5 degrees out); the paper gives none.
- ANOVA: `anova` follows MATLAB's anovan with random effects (type III sums of squares, expected
  mean squares, synthesized denominators with Satterthwaite degrees of freedom), as the Methods
  name ANOVAN.
- RL models: Eq. 1 to 4 of the Methods. Trials are counted in completed trials within a block, and
  the choice trace starts empty in each block (standard choices). Bounds: see `BOUNDS`.
"""

from __future__ import annotations

import io
import re
import time
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import h5py
import numba as nb
import numpy as np
import pandas as pd
import requests
from scipy import stats
from scipy.linalg import solve_triangular
from scipy.optimize import minimize

DANDISET_ID = "002098"
DANDISET_VERSION = "0.261126.1721"
API = f"https://api.dandiarchive.org/api/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}"
PAPER = "taswell-2018"

TASKS = ["TkD", "TkN", "TkS", "TkL"]          # the paper's tasks 1 to 4
FAMILIAR_FROM = 10                              # image sets 10 to 12
LEAVE_DEG, BASE_MS = 2.0, 50                    # reaction time (i)
MAIN_PAIRS = ["2v1", "1v-1", "2v-1", "1v-2", "2v-2", "-1v-2"]   # Fig. 7 order
LOSS_LOSS = {"TkD": "-1v-2", "TkN": "-1v-2", "TkS": "-1v-2", "TkL": "-1v-4"}


def seed(claim: str, k: int = 0) -> int:
    """The protocol's seed for a claim; k = 0..4 adds 0, 1000, ..., 4000."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + 1000 * k


# ---------------------------------------------------------------- loading

def list_assets() -> pd.DataFrame:
    url, rows = f"{API}/assets/?page_size=1000&metadata=true", []
    while url:
        page = requests.get(url, timeout=60).json()
        for a in page["results"]:
            m = re.match(r"sub-(\w+)/sub-\w+_ses-(\w+)-(\w+)-(\d+)\.nwb", a["path"])
            rows.append(dict(path=a["path"], sub=m[1], task=m[2], group=m[3], date=m[4], size=a["size"],
                             url=[u for u in a["metadata"]["contentUrl"] if "s3" in u][0],
                             sha256=a["metadata"]["digest"]["dandi:sha2-256"]))
        url = page["next"]
    return pd.DataFrame(rows).sort_values("path", ignore_index=True)


_NUM = {"ConditionNumber": "image_set", "BlockNumber": "bhv_block", "TrialError": "error",
        "ReactionTime": "bhv_rt", "cashout_group": "cashout", "choice_marker_latency_ms": "rt_acquire",
        "choice_presentation_time_ms": "t_images", "choice_acquired_time_ms": "t_acquired",
        "choice_is_optimal": "optimal", "chosen_cue_nominal_tokens": "chosen",
        "emitted_outcome_tokens": "emitted", "left_nominal_tokens": "left",
        "right_nominal_tokens": "right", "random_draw": "draw", "start_time": "start",
        "token_change_actual": "change", "tokens_before": "tokens", "clock_epoch": "clock"}


def open_nwb(url: str) -> h5py.File:
    for attempt in range(5):
        try:
            r = requests.get(url, timeout=120)
            r.raise_for_status()
            return h5py.File(io.BytesIO(r.content), "r")
        except (requests.RequestException, OSError):
            if attempt == 4:
                raise
            time.sleep(2 * (attempt + 1))


def _leave_latency(f, t_images, t_acquired) -> np.ndarray:
    """Reaction time (i) in ms from the eye trace, for trials with an acquired image."""
    out = np.full(len(t_images), np.nan)
    seg = f["processing/behavior/SignalSegments"]
    first, count = (seg[k][()].astype(int) for k in ("first_sample_index_zero_based", "sample_count"))
    where = np.array([p.decode() if isinstance(p, bytes) else p for p in seg["nwb_series_path"][()]])
    for name in np.unique(where):
        if name == "no_eye_samples":
            continue
        eye = f[name + "/data"][()]
        for i in np.where((where == name) & np.isfinite(t_acquired))[0]:
            x = eye[first[i]:first[i] + count[i]]
            on, end = int(t_images[i]), int(t_acquired[i])     # 1 kHz, sample 0 at trial-clock 0
            base = x[max(0, on - BASE_MS):on]
            if len(base) == 0 or len(x) <= on:
                continue
            c = np.median(base, axis=0)
            gone = np.hypot(*(x[on:end + 50] - c).T) > LEAVE_DEG
            if gone.any():
                out[i] = gone.argmax()
    return out


def load_session(row: dict) -> pd.DataFrame:
    f = open_nwb(row["url"])
    g = f["intervals/trials"]
    t = pd.DataFrame({new: g[old][()] for old, new in _NUM.items()})
    t["status"] = [s.decode() if isinstance(s, bytes) else s for s in g["trial_status"][()]]
    t["rt_leave"] = _leave_latency(f, t.t_images.values, t.t_acquired.values)
    rate = f["processing/behavior/EyeTracking"]
    par = f["processing/behavior/ParameterChanges"]
    hold = [float(v) for p, v in zip(par["parameter"][()], par["value_json"][()]) if p == b"stim_hold"]
    ts = [k for k in rate][0]
    stamp = rate[ts]["timestamps"][:200]
    t["eye_ms"] = np.median(np.diff(stamp)) * 1000
    t["hold_ms"] = hold[-1] if hold else np.nan
    t["lesion_group"] = f["processing/behavior/SubjectGroup/lesion_group"][()][0].decode()
    for k in ("date", "task", "group", "sub"):
        t.insert(0, k, row[k])
    return t


def _load_many(rows):
    with ThreadPoolExecutor(3) as ex:
        return list(ex.map(load_session, rows))


def load_trials(assets: pd.DataFrame, workers: int = 4) -> pd.DataFrame:
    rows = assets.to_dict("records")
    chunks = [rows[i:i + 6] for i in range(0, len(rows), 6)]
    with ProcessPoolExecutor(workers) as ex:
        parts = [t for c in ex.map(_load_many, chunks) for t in c]
    return annotate(pd.concat(parts, ignore_index=True))


def annotate(t: pd.DataFrame) -> pd.DataFrame:
    """Add session, block, pair, trial position, novelty and abort columns."""
    t["session"] = t["sub"] + "_" + t["task"] + "_" + t["date"]
    new = (t.session != t.session.shift()) | (t.image_set != t.image_set.shift())
    t["block"] = new.cumsum()
    first = t.groupby(["session", "image_set"]).block.transform("min")
    t["repeat"] = t.block != first
    t["familiar"] = t.image_set >= FAMILIAR_FROM
    hi, lo = np.maximum(t.left, t.right).astype(int), np.minimum(t.left, t.right).astype(int)
    t["hi"], t["lo"] = hi, lo
    t["pair"] = hi.astype(str) + "v" + lo.astype(str)
    t["done"] = t.status == "completed"
    t["held"] = np.isfinite(t.t_images)                      # images shown: initial fixation held
    t["abort"] = t.held & ~t.done
    d = t[t.done]
    t.loc[d.index, "pos"] = d.groupby(["block", "pair"]).cumcount() + 1
    return t


def completed(t: pd.DataFrame, familiar: bool, repeats: bool = False) -> pd.DataFrame:
    """Completed trials of the familiar or novel blocks (repeated novel sets left out by default)."""
    keep = t.done & (t.familiar == familiar)
    return t[keep & (repeats | familiar | ~t["repeat"])]


# ---------------------------------------------------------------- accuracy

N_POS = {("TkD", False): 18, ("TkD", True): 6, ("TkN", False): 12, ("TkN", True): 12,
         ("TkS", False): 18, ("TkS", True): 18, ("TkL", False): 18, ("TkL", True): 18}


def accuracy_cells(t, task, familiar, repeats=False, full_blocks=False) -> pd.DataFrame:
    """Fraction correct per session, pair and trial position, averaged over the session's blocks.
    Unfinished blocks count unless `full_blocks`, as the paper states no exclusion."""
    d = completed(t[t.task == task], familiar, repeats)
    if full_blocks:
        n = d.groupby("block").size()
        d = d[d.block.isin(n[n >= N_POS[task, familiar] * d.pair.nunique()].index)]
    d = d[d.pos <= N_POS[task, familiar]]
    c = d.groupby(["group", "sub", "session", "pair", "pos"], as_index=False).optimal.mean()
    c["y"] = np.arcsin(np.sqrt(c.optimal))
    return c


# ---------------------------------------------------------------- ANOVA as MATLAB's anovan

def _sum_code(levels: np.ndarray) -> np.ndarray:
    _, i = np.unique(levels, return_inverse=True)
    k = i.max() + 1
    c = np.vstack([np.eye(k - 1), -np.ones(k - 1)]) if k > 1 else np.zeros((1, 0))
    return c[i]


def _factor_code(d, name, nested):
    """Sum-to-zero coding; a nested factor is coded within each level of the factors it is in."""
    if name not in nested:
        return _sum_code(d[name].values)
    outer = d.groupby(nested[name], sort=True).ngroup().values
    blocks = []
    for o in np.unique(outer):
        m = outer == o
        c = _sum_code(d[name].values[m])
        x = np.zeros((len(d), c.shape[1]))
        x[m] = c
        blocks.append(x)
    return np.hstack(blocks)


def anova(d: pd.DataFrame, y: str, fixed: list[str], random: list[str], nested: dict) -> pd.DataFrame:
    """N-way ANOVA with random effects. Terms are "A" or "A:B"; `nested` maps a factor to the list
    of factors it is nested in. Sums of squares are type III (each term against the model without
    it, sum-to-zero coding). For each term the expected mean square is written in the variance
    components, and the denominator is the combination of random mean squares with the same
    expectation under the null, with Satterthwaite degrees of freedom."""
    terms = fixed + random
    code = {n: _factor_code(d, n, nested) for n in {f for t in terms for f in t.split(":")}}
    X, own = [np.ones((len(d), 1))], [np.array([-1])]
    for i, term in enumerate(terms):
        x = np.ones((len(d), 1))
        for f in term.split(":"):
            x = (x[:, :, None] * code[f][:, None, :]).reshape(len(d), -1)
        X.append(x)
        own.append(np.full(x.shape[1], i))
    X, own = np.hstack(X), np.concatenate(own)
    # drop columns that depend on earlier ones (empty cells), in term order
    G = X.T @ X
    L, keep = np.zeros_like(G), []
    for j in range(G.shape[0]):
        v = solve_triangular(L[:len(keep), :len(keep)], G[keep, j], lower=True, check_finite=False) if keep else np.zeros(0)
        r = G[j, j] - v @ v
        if r > 1e-8 * max(G[j, j], 1e-12):
            k = len(keep)
            L[k, :k], L[k, k] = v, np.sqrt(r)
            keep.append(j)
    X, own = X[:, keep], own[keep]
    Gi = np.linalg.inv(X.T @ X)
    yv = d[y].values.astype(float)
    b = Gi @ (X.T @ yv)
    dfe = len(d) - X.shape[1]
    mse = ((yv - X @ b) ** 2).sum() / dfe
    Z = []
    for term in random:
        cols = sorted({f for g in term.split(":") for f in [g, *nested.get(g, [])]})
        lev = d.groupby(cols, sort=False).ngroup().values
        s = np.zeros((X.shape[1], lev.max() + 1))
        np.add.at(s.T, lev, X)
        Z.append(s)                                           # X'Z for the full indicator matrix
    ms, df, ems = [], [], []
    for i, term in enumerate(terms):
        ix = np.where(own == i)[0]
        V = np.linalg.inv(Gi[np.ix_(ix, ix)])
        df.append(len(ix))
        ms.append(b[ix] @ V @ b[ix] / len(ix))
        ems.append([np.einsum("ij,ik,kj->", Gi[ix] @ z, V, Gi[ix] @ z) / len(ix) for z in Z] + [1.0])
    nf, nr = len(fixed), len(random)
    M = np.array(ems[nf:] + [[0.0] * nr + [1.0]])             # rows: random MS and the error MS
    rms, rdf = np.array(ms[nf:] + [mse]), np.array(df[nf:] + [dfe])
    rows, weights = [], {}
    for i, term in enumerate(terms):
        target = np.array(ems[i])
        if i >= nf:
            target[i - nf] = 0.0
        w = np.linalg.lstsq(M.T, target, rcond=None)[0]
        w[np.abs(w) < 1e-9] = 0
        weights[term] = pd.Series(w, index=random + ["error"])
        den = w @ rms
        ddf = den ** 2 / ((w * rms) ** 2 / rdf).sum()
        F = ms[i] / den if den > 0 else np.nan
        rows.append(dict(term=term, df=df[i], ddf=ddf, MS=ms[i], F=F,
                         p=stats.f.sf(F, df[i], ddf) if den > 0 else np.nan))
    out = pd.DataFrame(rows).set_index("term")
    out.attrs = {"weights": pd.DataFrame(weights).to_dict(), "ems": pd.DataFrame(ems, index=terms, columns=random + ["error"]).T.to_dict(),
                 "random": {k: {"MS": m, "df": f} for k, m, f in zip(random + ["error"], rms, rdf)}}      # plain dictionaries: see `parts`
    return out


def parts(a, name):
    """What `anova` kept of an analysis: "weights" of the random mean squares in each denominator, "ems"
    (coefficients of the variance components, one row per term), or "random" (their MS and df)."""
    return pd.DataFrame(a.attrs[name]).T


NEST = {"sub": ["group"], "session": ["group", "sub"]}


# Random terms of the accuracy ANOVA: the readings (a) and (b) of the criteria, and other sets that are not
# readings, run only to see whether one of them gives the printed degrees of freedom of Group.
RANDOM = {"a": ["sub", "session", "sub:pair", "sub:pos", "sub:pair:pos"], "b": ["sub", "session"],
          "no 3-way": ["sub", "session", "sub:pair", "sub:pos"], "+ session x condition": ["sub", "session", "sub:pair", "sub:pos", "sub:pair:pos", "session:pair"],
          "no monkey": ["session", "sub:pair", "sub:pos", "sub:pair:pos"], "no monkey, no 3-way": ["session", "sub:pair", "sub:pos"],
          "session only": ["session"]}


def accuracy_anova(c, reading="a"):
    """Readings (a) and (b) of the criteria, or another set of random terms in `RANDOM`."""
    fixed = ["group", "pair", "pos", "group:pair", "group:pos", "pair:pos", "group:pair:pos"]
    rnd = RANDOM[reading]
    return anova(c, "y", fixed, rnd, NEST)


def group_on_sessions(a):
    """Variant (c): the Group effect of an ANOVA tested on the variance between an animal's sessions
    in place of the variance between animals."""
    F = a.MS["group"] / a.MS["session"]
    return pd.Series(dict(df=1, ddf=a.df["session"], F=F, p=stats.f.sf(F, 1, a.df["session"])))


def _accuracy_job(job):
    key, c, reading = job
    return key, accuracy_anova(c, reading)


def accuracy_anovas(jobs, workers=4):
    """Run many accuracy ANOVAs, given as (key, cells, reading), in parallel."""
    with ProcessPoolExecutor(workers) as ex:
        return dict(ex.map(_accuracy_job, jobs))


def learning(t, task, pair, familiar=False):
    """The readings of learning, one value per animal: (a) correlation of accuracy with trial
    position on the animal's session-averaged curve, (b) the correlation per session, averaged
    (sessions without variation have none and are left out), (c) mean fraction correct."""
    c = accuracy_cells(t, task, familiar)
    c = c[c.pair == pair]
    k = ["group", "sub"]
    r = lambda d: np.corrcoef(d.pos, d.optimal)[0, 1] if len(d) > 2 and d.optimal.std() > 0 else np.nan
    mean = c.groupby([*k, "pos"], as_index=False).optimal.mean()
    per = c.groupby([*k, "session"]).apply(r, include_groups=False)
    out = pd.DataFrame({"a": mean.groupby(k).apply(r, include_groups=False), "b": per.groupby(k).mean(),
                        "c": animal_means(completed(t[(t.task == task) & (t.pair == pair)], familiar), by=())})
    return out, int(per.isna().sum()), len(per)


def condition_anova(c, pair):
    d = c[c.pair == pair].reset_index(drop=True)
    return anova(d, "y", ["group", "pos", "group:pos"], ["sub", "session"], NEST)


def animal_means(d, by=("pair",), value="optimal"):
    """Mean over trials within a session, then over the animal's sessions."""
    by = list(by)
    s = d.groupby(["group", "sub", "session", *by])[value].mean()
    return s.groupby(["group", "sub", *by]).mean()


def t_against(x, null=0.0):
    x = np.asarray(x, float)
    r = stats.ttest_1samp(x, null)
    return float(x.mean()), float(r.statistic), float(r.pvalue), len(x)


def group_tests(per_animal: pd.Series, null=0.0) -> pd.DataFrame:
    """One-sample t tests over animals: all, controls, VS. `per_animal` is indexed by group, sub."""
    g = per_animal.index.get_level_values("group")
    rows = {k: t_against(per_animal[m], null)
            for k, m in {"all": g == g, "control": g == "control", "VS": g == "VS"}.items()}
    return pd.DataFrame(rows, index=["mean", "t", "p", "n"]).T


# ---------------------------------------------------------------- reinforcement learning models

# Parameters: learning rates, inverse temperature(s), kappa, lambda. Not given by the paper:
# learning rates may be negative (Fig. 6D) and are held to [-1, 1], beta to [0, 50], kappa to
# [-20, 20], lambda (a decay rate) to [0, 20]. The notebook shows wider bounds as a variant.
MODELS = {"VALENCE": dict(n_alpha=2, n_beta=1), "CUE": dict(n_alpha=4, n_beta=1),
          "LOSS_BETA": dict(n_alpha=2, n_beta=2)}
BOUNDS = dict(alpha=(-1.0, 1.0), beta=(0.0, 50.0), kappa=(-20.0, 20.0), lam=(0.0, 20.0))
WIDE = dict(alpha=(-5.0, 5.0), beta=(0.0, 1000.0), kappa=(-1000.0, 1000.0), lam=(0.0, 100.0))


def model_arrays(d: pd.DataFrame, n_alpha: int, n_beta: int):
    """Arrays for one session's completed novel trials, in order. Cue slots 0..4 are +2, +1, 0,
    -1 and the largest loss; alpha index -1 marks the null cue, which has no learning rate."""
    slot = {2: 0, 1: 1, 0: 2, -1: 3, -2: 4, -4: 4}
    L, R = d.left.map(slot).values.astype(np.int64), d.right.map(slot).values.astype(np.int64)
    amap = np.array([0, 1, -1, 2, 3] if n_alpha == 4 else [0, 0, -1, 1, 1], np.int64)
    choice = (d.chosen.values == d.right.values).astype(np.int64)
    new = np.r_[True, d.block.values[1:] != d.block.values[:-1]]
    bidx = ((d.left < 0) & (d.right < 0)).values.astype(np.int64) if n_beta == 2 else np.zeros(len(d), np.int64)
    return L, R, choice, d.change.values.astype(float), new, amap, bidx


@nb.njit(cache=False, fastmath=True)
def _nll(p, na, nbeta, L, R, ch, rew, new, amap, bidx, grad, H, prob, want):
    """Negative log likelihood with gradient and Fisher information. prob: P(choose right)."""
    n, P = len(L), na + nbeta + 2
    v = np.zeros(5); dv = np.zeros(5)                    # value and its derivative by its own alpha
    last = np.full((5, 2), -1)
    kap, lam = p[na + nbeta], p[na + nbeta + 1]
    g = np.zeros(P); nll = 0.0; tb = 0
    grad[:] = 0; H[:] = 0
    for t in range(n):
        if new[t]:
            v[:] = 0; dv[:] = 0; last[:] = -1; tb = 0
        tb += 1
        l, r = L[t], R[t]
        b = p[na + bidx[t]]
        el = er = tl = tr = 0.0
        if last[l, 0] >= 0:
            tl = tb - last[l, 0]; el = np.exp(-lam * tl)
        if last[r, 1] >= 0:
            tr = tb - last[r, 1]; er = np.exp(-lam * tr)
        u = v[r] - v[l] + kap * (er - el)
        x = b * u
        pr = 1.0 / (1.0 + np.exp(-x))
        prob[t] = pr
        nll += np.log1p(np.exp(-x)) if x > -30 else -x
        if ch[t] == 0:
            nll += x
        if want:
            g[:] = 0
            if amap[r] >= 0: g[amap[r]] += b * dv[r]
            if amap[l] >= 0: g[amap[l]] -= b * dv[l]
            g[na + bidx[t]] = u
            g[na + nbeta] = b * (er - el)
            g[na + nbeta + 1] = b * kap * (-tr * er + tl * el)
            e = pr - ch[t]; w = pr * (1 - pr)
            for i in range(P):
                if g[i] != 0.0:
                    grad[i] += e * g[i]
                    for j in range(i + 1):
                        H[i, j] += w * g[i] * g[j]
        c = r if ch[t] else l
        last[c, ch[t]] = tb
        k = amap[c]
        if k >= 0:
            d = rew[t] - v[c]
            dv[c] = dv[c] * (1 - p[k]) + d
            v[c] += p[k] * d
    for i in range(P):
        for j in range(i):
            H[j, i] = H[i, j]
    return nll


@nb.njit(cache=False)
def _descend(p, lo, hi, na, nbeta, L, R, ch, rew, new, amap, bidx, tol, max_iter):
    """Projected, damped Fisher scoring from one start; changes `p` and returns its minimum."""
    P = len(p)
    g = np.zeros(P); H = np.zeros((P, P)); g2 = np.zeros(P); H2 = np.zeros((P, P)); prob = np.zeros(len(L))
    mu = 1e-2; small = 0
    f = _nll(p, na, nbeta, L, R, ch, rew, new, amap, bidx, g, H, prob, True)
    for it in range(max_iter):
        A = np.eye(P); r = np.zeros(P)
        for i in range(P):
            if not ((p[i] <= lo[i] and g[i] > 0) or (p[i] >= hi[i] and g[i] < 0)):
                r[i] = -g[i]
                for j in range(P):
                    if not ((p[j] <= lo[j] and g[j] > 0) or (p[j] >= hi[j] and g[j] < 0)): A[i, j] = H[i, j]
                A[i, i] = H[i, i] * (1 + mu) + 1e-8
        q = np.minimum(np.maximum(p + np.linalg.solve(A, r), lo), hi)
        f2 = _nll(q, na, nbeta, L, R, ch, rew, new, amap, bidx, g2, H2, prob, True)
        if f2 < f:
            small = small + 1 if f - f2 < tol else 0
            p[:] = q; f = f2; g[:] = g2; H[:] = H2; mu = max(mu * 0.3, 1e-7)
            if small >= 3: break
        else:
            mu *= 5
            if mu > 1e9: break
    return f


@nb.njit(cache=False)
def _fit(starts, n_run, n_polish, lo, hi, na, nbeta, L, R, ch, rew, new, amap, bidx):
    """Multi-start fit. All random starts are evaluated, the `n_run` best are descended coarsely and
    the `n_polish` best of those to convergence. Returns parameters, the minima, and P(right)."""
    S, P = starts.shape; n = len(L)
    g = np.zeros(P); H = np.zeros((P, P)); prob = np.zeros(n)
    f0 = np.empty(S)
    for s in range(S):
        f0[s] = _nll(starts[s], na, nbeta, L, R, ch, rew, new, amap, bidx, g, H, prob, False)
    run = starts[np.argsort(f0)[:n_run]].copy()
    f = np.empty(n_run)
    for s in range(n_run):
        f[s] = _descend(run[s], lo, hi, na, nbeta, L, R, ch, rew, new, amap, bidx, 1e-3, 40)
    for s in np.argsort(f)[:n_polish]:
        f[s] = _descend(run[s], lo, hi, na, nbeta, L, R, ch, rew, new, amap, bidx, 1e-6, 300)
    bp = run[np.argmin(f)].copy()
    _nll(bp, na, nbeta, L, R, ch, rew, new, amap, bidx, g, H, prob, False)
    return bp, f, prob


def _bounds(n_alpha, n_beta, B):
    order = ["alpha"] * n_alpha + ["beta"] * n_beta + ["kappa", "lam"]
    return np.array([B[k][0] for k in order]), np.array([B[k][1] for k in order])


def random_starts(rng, n, n_alpha, n_beta):
    """Random starts over the usual range of each parameter (a standard choice)."""
    log = lambda lo, hi, size: np.exp(rng.uniform(np.log(lo), np.log(hi), size))
    return np.column_stack([log(0.003, 0.6, (n, n_alpha)), log(0.3, 30, (n, n_beta)),
                            rng.uniform(-0.5, 1, n), log(0.01, 5, n)])


def fit_session(arr, model, rng, starts=(80, 10, 3), B=BOUNDS):
    na, nbeta = MODELS[model]["n_alpha"], MODELS[model]["n_beta"]
    lo, hi = _bounds(na, nbeta, B)
    return _fit(random_starts(rng, starts[0], na, nbeta), starts[1], starts[2], lo, hi, na, nbeta, *arr)


SIMPLEX_START = dict(alpha=0.1, beta=1.0, kappa=0.1, lam=0.5)


def fit_simplex(arr, model):
    """Variant: one unbounded Nelder-Mead descent from one start, as MATLAB's fminsearch would make
    (the paper names no optimizer). Only lambda is kept from going negative."""
    na, nbeta = MODELS[model]["n_alpha"], MODELS[model]["n_beta"]
    k = SIMPLEX_START
    x0 = np.array([k["alpha"]] * na + [k["beta"]] * nbeta + [k["kappa"], k["lam"]])
    P = len(x0)
    g, H, prob = np.zeros(P), np.zeros((P, P)), np.zeros(len(arr[0]))

    def cost(p):
        if p[-1] < 0 or np.abs(p[:na]).max() > 2:
            return 1e6
        return _nll(p, na, nbeta, *arr, g, H, prob, False)
    r = minimize(cost, x0, method="Nelder-Mead", options=dict(maxiter=200 * P, maxfev=200 * P, xatol=1e-4, fatol=1e-4))
    f = _nll(r.x, na, nbeta, *arr, g, H, prob, False)
    return r.x, np.array([f]), prob


def _fit_chunk(job):
    items, model, sd, starts, B = job
    out = []
    if starts == "simplex":
        return [(i, *fit_simplex(arr, model)) for i, arr in items]
    for i, arr in items:
        p, nlls, prob = fit_session(arr, model, np.random.default_rng([sd, i]), starts, B)
        out.append((i, p, nlls, prob))
    return out


class Fits:
    """Per-session fits of the models to the novel blocks."""

    def __init__(self, t, workers=4):
        self.trials = completed(t, familiar=False)
        self.sessions = self.trials.groupby("session", sort=True)[["group", "sub", "task"]].first().reset_index()
        g = dict(list(self.trials.groupby("session", sort=True)))
        self.data = [g[s] for s in self.sessions.session]
        self.index = np.concatenate([d.index.values for d in self.data])
        self.arrays = {m: [model_arrays(d, **k) for d in self.data] for m, k in MODELS.items()}
        self.pool = ProcessPoolExecutor(workers)
        self.cache = {}

    def fit(self, model, sd, starts=(80, 10, 3), B=BOUNDS):
        if starts == "simplex":                    # no random numbers in this variant
            sd = 0
        key = (model, sd, starts, tuple(sorted(B.items())))
        if key not in self.cache:
            items = list(enumerate(self.arrays[model]))
            jobs = [(items[k::16], model, sd, starts, B) for k in range(16)]
            res = sorted((r for part in self.pool.map(_fit_chunk, jobs) for r in part), key=lambda r: r[0])
            na, nbeta = MODELS[model]["n_alpha"], MODELS[model]["n_beta"]
            names = (["a+2", "a+1", "a-1", "a-2"] if na == 4 else ["a+", "a-"]) + \
                    (["beta"] if nbeta == 1 else ["beta", "beta_ll"]) + ["kappa", "lam"]
            f = pd.concat([self.sessions, pd.DataFrame([r[1] for r in res], columns=names)], axis=1)
            f["n"] = [len(d) for d in self.data]
            f["nll"] = [r[2].min() for r in res]
            f["agree"] = [(r[2] < r[2].min() + 0.01).mean() for r in res]
            f["bic"] = len(names) * np.log(f.n) + 2 * f.nll
            right = pd.Series(np.concatenate([r[3] for r in res]), index=self.index)
            better_right = self.trials.right > self.trials.left
            f.attrs = {}
            self.cache[key] = f, np.where(better_right.loc[self.index], right, 1 - right)
        return self.cache[key]


@nb.njit(cache=False)
def _simulate(p, na, L, R, vals, omit, cash, start, new, amap, uni, ch, change):
    """One simulated session: the recorded pairs, sides, omissions and cash-out times, with choices
    drawn from the model and tokens kept as in the task (never below zero). Returns 1 where the
    better cue is chosen, and writes the side chosen and the change in tokens to `ch` and `change`."""
    n = len(L); v = np.zeros(5); last = np.full((5, 2), -1); tb = 0; tok = start[0]
    b, kap, lam = p[na], p[na + 1], p[na + 2]
    out = np.zeros(n)
    for t in range(n):
        if new[t]:
            v[:] = 0; last[:] = -1; tb = 0
        if t > 0 and cash[t]: tok = start[t]
        tb += 1
        l, r = L[t], R[t]
        el = np.exp(-lam * (tb - last[l, 0])) if last[l, 0] >= 0 else 0.0
        er = np.exp(-lam * (tb - last[r, 1])) if last[r, 1] >= 0 else 0.0
        c = 1 if uni[t] < 1 / (1 + np.exp(-b * (v[r] - v[l] + kap * (er - el)))) else 0
        cue, other = (r, l) if c else (l, r)
        out[t] = cue < other                                    # slots are ordered from best to worst
        gain = 0.0 if omit[t] else vals[cue]
        rew = max(tok + gain, 0.0) - tok
        tok += rew
        ch[t], change[t] = c, rew
        last[cue, c] = tb
        if amap[cue] >= 0: v[cue] += p[amap[cue]] * (rew - v[cue])
    return out


def parameter_names(f):
    return [c for c in f.columns if c.startswith("a") and c != "agree"] + ["beta", "kappa", "lam"]


def simulate_session(fits: Fits, model: str, i: int, p, rng, n_sim=1):
    """Session `i` simulated with parameters `p`: the mean over runs of better-cue choices, and the
    side chosen and change in tokens of the last run."""
    d = fits.data[i]
    L, R, _, _, new, amap, _ = fits.arrays[model][i]
    big = -4.0 if d.task.iloc[0] == "TkL" else -2.0
    vals = np.array([2.0, 1.0, 0.0, -1.0, big])
    omit = (d.draw <= 5).values if d.task.iloc[0] == "TkS" else np.zeros(len(d), bool)
    cash = np.r_[True, (d.cashout.values[1:] != d.cashout.values[:-1])]
    s, ch, change = np.zeros(len(d)), np.zeros(len(d), np.int64), np.zeros(len(d))
    for _ in range(n_sim):
        s += _simulate(np.asarray(p, float), MODELS[model]["n_alpha"], L, R, vals, omit, cash,
                       d.tokens.values.astype(float), new, amap, rng.random(len(d)), ch, change)
    return s / n_sim, ch, change


def simulate(fits: Fits, model: str, sd: int, n_sim=20):
    """Mean over `n_sim` simulated runs of each session, one value per novel trial."""
    f, _ = fits.fit(model, sd)
    P = f[parameter_names(f)].values.astype(float)
    return np.concatenate([simulate_session(fits, model, i, P[i], np.random.default_rng([sd, i, 7]), n_sim)[0]
                           for i in range(len(P))])


def recover(fits: Fits, model: str, params: np.ndarray, sd: int, sessions=None) -> pd.DataFrame:
    """Parameter recovery: simulate one run of each session with the given parameters (token floor,
    omissions and cash-outs as in the task) and fit it again. Returns the fitted parameters."""
    items = []
    for k, i in enumerate(range(len(fits.data)) if sessions is None else sessions):
        L, R, _, _, new, amap, bidx = fits.arrays[model][i]
        _, ch, change = simulate_session(fits, model, i, params[k], np.random.default_rng([sd, i, 11]))
        items.append((k, (L, R, ch, change, new, amap, bidx)))
    res = sorted((r for part in fits.pool.map(_fit_chunk, [(items[k::16], model, sd, (80, 10, 3), BOUNDS) for k in range(16)])
                  for r in part), key=lambda r: r[0])
    return pd.DataFrame([r[1] for r in res], columns=CUES + ["beta", "kappa", "lam"])


CUES = ["a+2", "a+1", "a-1", "a-2"]


def rate_anova(f, cues=CUES, reading="a", task=None):
    """ANOVA of the CUE learning rates per session and cue (session nested in animal and task)."""
    d = f if task is None else f[f.task == task]
    d = d.melt(["group", "sub", "task", "session"], cues, var_name="cue", value_name="y")
    if task is None:
        fixed = ["group", "task", "cue", "group:task", "group:cue", "task:cue", "group:task:cue"]
        rnd = ["sub", "session"] + (["sub:cue", "sub:task"] if reading == "a" else [])
        return anova(d, "y", fixed, rnd, {"sub": ["group"], "session": ["group", "sub", "task"]})
    return anova(d, "y", ["group", "cue", "group:cue"], ["sub", "session"] + (["sub:cue"] if reading == "a" else []), NEST)


def session_anova(f, y, reading="a"):
    """ANOVA of one value per session: Group, Task and their interaction, Monkey (and Monkey by
    Task) random. With one value per session, Session is the error term."""
    return anova(f, y, ["group", "task", "group:task"], ["sub"] + (["sub:task"] if reading == "a" else []),
                 {"sub": ["group"]})


def performance(fits: Fits, better: np.ndarray, pair=None) -> pd.DataFrame:
    """Behaviour and model fraction correct per animal, task, pair and trial position, each averaged
    within session and then over the animal's sessions."""
    d = fits.trials.loc[fits.index, ["group", "sub", "task", "session", "pair", "pos", "optimal"]].copy()
    d["model"] = better
    if pair is not None:
        d = d[d.pair == pair]
    d = d[d.pos <= 18]
    s = d.groupby(["group", "sub", "task", "pair", "pos", "session"])[["optimal", "model"]].mean()
    return s.groupby(["group", "sub", "task", "pair", "pos"]).mean().rename(columns={"optimal": "behavior"})


def model_vs_behavior(m: pd.DataFrame, transform=True, max_pos=18):
    """ANOVA of Model vs. Behavior and Group on per-animal values by trial position. Monkey and its
    interaction with Model vs. Behavior are random. Returns the ANOVA and model minus behaviour."""
    m = m[m.pos <= max_pos]
    d = m.melt(["group", "sub", "pos"], ["behavior", "model"], var_name="mvb", value_name="y")
    if transform:
        d["y"] = np.arcsin(np.sqrt(d.y))
    a = anova(d, "y", ["mvb", "group", "pos", "group:mvb"], ["sub", "sub:mvb"], {"sub": ["group"]})
    diff = m.assign(d=m.model - m.behavior).groupby(["group", "sub"]).d.mean()
    return a, diff


# ---------------------------------------------------------------- aborts and reaction times

FIG7 = {**{p: p for p in MAIN_PAIRS}, "1v-4": "1v-2", "2v-4": "2v-2", "-1v-4": "-1v-2"}
NEST7 = {"sub": ["group"], "session": ["group", "sub", "task"], "cond": ["task"]}


def session_conditions(t: pd.DataFrame) -> pd.DataFrame:
    """Per session, block type and condition: aborted fraction (of trials with fixation held, and of
    all trials started), share of the session's aborts, timeouts, and mean reaction times."""
    k = ["group", "sub", "task", "session", "familiar", "pair"]
    use = t[t.familiar | ~t["repeat"]]
    h = use[use.held]
    s = h.groupby(k).agg(aborted=("abort", "mean"), n_abort=("abort", "sum"), n_held=("abort", "size"))
    s["timeouts"] = h[h.status == "choice_acquisition_timeout"].groupby(k).size().reindex(s.index).fillna(0)
    s["aborted_of_started"] = s.n_abort / use.groupby(k).size().reindex(s.index)
    s["share"] = s.n_abort / s.groupby(["session", "familiar"]).n_abort.transform("sum")
    s["timeout_frac"] = s.timeouts / s.n_held
    s["arcsine"] = np.arcsin(np.sqrt(s.aborted))
    d = h[h.done]
    s = s.join(d.groupby(k)[["rt_leave", "rt_acquire", "bhv_rt"]].mean()).reset_index()
    s["cond"] = s.task + "/" + s.pair
    s["fig7"] = s.pair.map(FIG7)
    return s


def nested_anova(s, y, familiar, reading="a"):
    """Group, Task and Condition within Task, with Monkey and Session random."""
    d = s[(s.familiar == familiar) & np.isfinite(s[y])].reset_index(drop=True)
    return anova(d, y, ["group", "task", "cond", "group:task", "group:cond"],
                 ["sub", "session"] + (["sub:task", "sub:cond"] if reading == "a" else []), NEST7)


def block_type_anova(s, tasks=TASKS, y="aborted"):
    """Loss-loss condition only: novel against familiar, tested against Monkey by block type."""
    d = s[s.fig7.eq("-1v-2") & s.task.isin(tasks)].reset_index(drop=True)
    d["kind"] = np.where(d.familiar, "familiar", "novel")
    a = anova(d, y, ["kind", "group", "task", "group:kind", "kind:task", "group:task"],
              ["sub", "session", "sub:kind"], NEST7)
    return a, d.groupby(["group", "sub", "task", "kind"])[y].mean().groupby(["group", "sub", "kind"]).mean().unstack()


def loss_loss_pairs(s, y, familiar, group, task=None, rcond=1e-9):
    """MATLAB's multcompare (Bonferroni) after an ANOVA of one group's session values with Condition
    and Session (which holds Monkey and Task): the loss-loss condition against each other one.
    As multcompare does, it uses the ANOVA's residual error; p is multiplied by the number of all
    pairs of conditions. `task` None uses the six conditions of Fig. 7 over all tasks. That error does
    not hold the animals' own differences between conditions, so its p values are too small for a
    statement about animals. `p_monkey` is the variant with the Monkey by Condition error of the
    animals' means, multiplied by the same number. `rcond` is the cutoff of the pseudo-inverse; None, the
    default of numpy, is kept only to show the size of an error this function had."""
    d = s[(s.familiar == familiar) & (s.group == group) & np.isfinite(s[y])]
    d = d[d.fig7.notna()] if task is None else d[d.task == task]
    lab = "fig7" if task is None else "pair"
    names = [c for c in d[lab].unique()]
    S = pd.factorize(d.session)[0]
    C = np.column_stack([(d[lab] == c).values.astype(float) for c in names])
    demean = lambda x: x - (np.array([np.bincount(S, w) for w in np.atleast_2d(x.T)]) / np.bincount(S))[:, S].T.reshape(x.shape)
    X, yy = demean(C), demean(d[y].values.astype(float))
    G = np.linalg.pinv(X.T @ X, rcond=rcond, hermitian=True)   # rank k - 1: the default cutoff can keep the null direction
    b = G @ X.T @ yy
    dfe = len(d) - S.max() - len(names)
    mse = ((yy - X @ b) ** 2).sum() / dfe
    ll = names.index("-1v-2" if task is None else LOSS_LOSS[task])
    M = d.groupby(["sub", "task", lab])[y].mean().groupby(["sub", lab]).mean().unstack()[names].values
    res = M - M.mean(axis=0) - M.mean(axis=1, keepdims=True) + M.mean()
    mdf = (M.shape[0] - 1) * (M.shape[1] - 1)
    mse_m = (res ** 2).sum() / mdf
    out, m = {}, len(names) * (len(names) - 1) / 2
    for j, c in enumerate(names):
        if j != ll:
            w = np.zeros(len(names)); w[ll], w[j] = 1, -1
            tt = w @ b / np.sqrt(mse * (w @ G @ w))
            tm = M @ w
            pm = 2 * stats.t.sf(abs(tm.mean()) / np.sqrt(2 * mse_m / len(M)), mdf)
            out[c] = (w @ b, tt, min(1.0, m * 2 * stats.t.sf(abs(tt), dfe)), min(1.0, m * pm))
    return pd.DataFrame(out, index=["difference", "t", "p_bonf", "p_monkey"]).T
