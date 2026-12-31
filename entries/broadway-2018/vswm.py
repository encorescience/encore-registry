"""Loading and measures for the visuospatial working memory task of OPENNEURO:ds003519.

Reads snapshot 1.1.0 from OpenNeuro into memory (nothing is written to disk). Methods are those of
Broadway et al. (2018), cited through the letters M1 to M8 and O1 to O5 of the claims file
(claims/broadway-2018.yaml).

What the task's own code (stimuli/McNabb WM/WM.m, in the dataset) fixes and is used here:
- `lptwrite(888, type)`: trigger 1 = Condition 3, 2 = Condition 3+2, 3 = Condition 5.
- `lptwrite(888, 100+in)`: 101 = probe on a target, 100 = probe elsewhere.
- `201` stands for a correct answer and `200` for an error, by the trigger lines of WM.m, which are
  commented out in the deposited copy; nothing is sent without an answer.
- `T=Shuffle([1:150])` orders the trial list (SequenceWM.mat) and the onset jitter (DELAY) alike.
"""
import io

import numba
import numpy as np
import pandas as pd
import requests
import scipy.io as sio
from scipy import stats

DATASET, TAG = "ds003519", "1.1.0"
API = "https://openneuro.org/crn/graphql"
CONDS = {1: "3", 2: "3+2", 3: "5"}
N_TARGETS = {1: 3, 2: 3, 3: 5}  # M2
DRUGS = ("P", "C")
CELLS = [(c, d) for c in (1, 2, 3) for d in DRUGS]


# ---------------------------------------------------------------- loading
def list_files(tag=TAG):
    """Files of a snapshot (the pinned one unless told otherwise), by name."""
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }' % (DATASET, tag)
    for _ in range(4):
        r = requests.post(API, json={"query": q}, timeout=60)
        if r.ok:
            return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if f["urls"]}
    r.raise_for_status()


def read(files, name):
    """Content of one file, from the address pinned to the snapshot."""
    for _ in range(4):
        r = requests.get(files[name]["urls"][0], timeout=60)
        if r.ok:
            return r.content
    r.raise_for_status()


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(read(files, name)), sep="\t")


def trial_table(events):
    """One row per trial from the trigger codes in `value` (not from the `trial_type` labels)."""
    rows, cur = [], None
    for code, t in zip(events["value"].astype(str).str.replace(" ", ""), events["onset"]):
        if code in ("S1", "S2", "S3"):
            cur = dict(type=int(code[1]), stim=t, target=np.nan, probe=np.nan, correct=np.nan, rt=np.nan)
            rows.append(cur)
        elif code in ("S100", "S101"):
            if cur is None or not np.isnan(cur["target"]):  # the array's trigger is missing
                cur = dict(type=np.nan, stim=np.nan, correct=np.nan, rt=np.nan)
                rows.append(cur)
            cur["target"], cur["probe"] = int(code[1:]) - 100, t
        elif code in ("S200", "S201"):
            cur["correct"], cur["rt"] = int(code[1:]) - 200, t - cur["probe"]
    return pd.DataFrame(rows)[["type", "stim", "target", "probe", "correct", "rt"]]


def load_sequence(files):
    """The task's trial list before shuffling: condition, probe type, probe on a distractor, jitter."""
    d = sio.loadmat(io.BytesIO(read(files, "stimuli/McNabb WM/SequenceWM.mat")), simplify_cells=True)["data"]
    s = pd.DataFrame(np.asarray(d["StimSeq"], int), columns=["t1", "t2", "t3", "x4", "x5", "probe"])
    s["type"] = np.asarray(d["TypeSeq"], int)
    s["target"] = np.asarray(d["InSeq"], int)
    s["on_distractor"] = np.asarray(d["InSeqDistracteur"], int)
    s["delay"] = np.tile(np.arange(1, 51) / 100, 3)  # WM.m: DELAY=.01:.01:.50; DELAY=[DELAY,DELAY,DELAY]
    return s


# ---------------------------------------------------------------- the shuffle of each session
@numba.njit
def _scan(r, code, V, n_off, out, seed):
    """Offsets a at which sorting r[a:a+150] orders `code` as an observed session (rows of V)."""
    for a in range(n_off):
        last, alive = -1.0, (1 << len(V)) - 1
        for k in range(8):
            b, bi = 2.0, 0
            for q in range(150):
                x = r[a + q]
                if last < x < b:
                    b, bi = x, q
            last = b
            for j in range(len(V)):
                if (alive >> j) & 1 and V[j, k] >= 0 and V[j, k] != code[bi]:
                    alive &= ~(1 << j)
            if alive == 0:
                break
        if alive:
            p = np.argsort(r[a:a + 150])
            for j in range(len(V)):
                if (alive >> j) & 1:
                    bad = 0
                    for k in range(150):
                        bad += V[j, k] >= 0 and V[j, k] != code[p[k]]
                    if bad == 0:
                        out[j, 0] += 1
                        out[j, 1], out[j, 2] = seed, a


@numba.njit(parallel=True)
def _search(seeds, code, V, n_off):
    res = np.zeros((len(seeds), len(V), 3), np.int64)
    for i in numba.prange(len(seeds)):
        np.random.seed(seeds[i])
        r = np.empty(n_off + 150)
        for k in range(len(r)):
            r[k] = np.random.random()
        _scan(r, code, V, n_off, res[i], seeds[i])
    return res


def find_shuffles(trials, seq, clock_seeds=range(201200, 220000), n_off=10_000, n_off_default=20_000):
    """The generator state (seed, draws already used) that gives each session's trial order.

    Psychtoolbox's Shuffle sorts rand(1,150). MATLAB's generator is the Mersenne twister, seeded 5489
    at start-up; the group's scripts reseed it with sum(100*clock) (WM.m), which for a session in
    2012 or 2013 is an integer between 201200 and 220000. Both are searched. A match must agree on
    condition and probe type in every trial whose triggers are present.
    """
    code = (seq.type * 2 + seq.target).to_numpy(np.int64)
    keys = list(trials)
    V = np.array([(t.type * 2 + t.target).fillna(-1).to_numpy() for t in trials.values()]).astype(np.int64)
    found = {}
    for seeds, n in (([5489], n_off_default), (clock_seeds, n_off)):
        todo = [i for i, k in enumerate(keys) if k not in found]
        res = _search(np.array(list(seeds), np.int64), code, V[todo], n)
        for j, i in enumerate(todo):
            for s in np.flatnonzero(res[:, j, 0]):
                m, seed, off = res[s, j]
                f = found.setdefault(keys[i], dict(seed=int(seed), offset=int(off), matches=0))
                f["matches"] += int(m)
    return found


def shuffle_order(seed, offset):
    return np.argsort(np.random.RandomState(seed).rand(offset + 150)[offset:])


# ---------------------------------------------------------------- measures
O1 = {
    "a": "no answer stays in the denominator, not a yes",
    "b": "no answer counts as an error for both probe types",
    "c": "no answer left out of the rates",
}


def rates(t, o1="a", correction=None):
    """Hit and false alarm rate of one condition in one session, under a reading of O1.

    `correction` (for d' only, O4): "2n" replaces 0 by 1/(2n) and 1 by 1-1/(2n); "loglinear" adds 0.5
    to the counts and 1 to the trials. `o1="task"` is the formula in WM.m, which sums a score of -1
    for each unanswered target probe into the hits; it is a variant, not a reading of the paper.
    """
    out = []
    for target in (1, 0):
        x = t[t.target == target]
        none = x.correct.isna()
        yes = (x.correct == target)  # correct on a target probe, or an error on another probe, is "yes"
        n, k = len(x), int(yes.sum())
        if o1 == "b" and target == 0:
            k += int(none.sum())
        elif o1 == "c":
            n -= int(none.sum())
        elif o1 == "task" and target == 1:
            k -= int(none.sum())
        if correction == "loglinear":
            r = (k + 0.5) / (n + 1)
        else:
            r = k / n
            if correction == "2n":
                r = min(max(r, 1 / (2 * n)), 1 - 1 / (2 * n))
        out.append(r)
    return out


def capacity_table(sessions, o1="a", measure="K", correction="2n"):
    """People by (condition, drug): K = N x (hit - false alarm) (M2), or d' = z(hit) - z(false alarm)."""
    rows = {}
    for (sub, drug), t in sessions.items():
        for c in CONDS:
            x = t[t.type == c]
            if measure == "K":
                h, f = rates(x, o1)
                val = N_TARGETS[c] * (h - f)
            else:
                h, f = rates(x, o1, correction)
                val = stats.norm.ppf(h) - stats.norm.ppf(f)
            rows.setdefault(sub, {})[(c, drug)] = val
    return pd.DataFrame(rows).T.sort_index()[CELLS]


def decrement(K):
    """K-delta (Condition 3+2 minus 3) per drug, and its drug difference, cabergoline minus placebo (M3)."""
    d = pd.DataFrame({"P": K[(2, "P")] - K[(1, "P")], "C": K[(2, "C")] - K[(1, "C")]})
    d["DD"] = d.C - d.P
    return d


# ---------------------------------------------------------------- statistics
def within_test(Y, L, X):
    """Multivariate test of repeated measures (M8): are the contrasts L of Y zero for a column of X?

    Y people x cells, L contrasts x cells, X the design (intercept first). Returns, for each column of
    X, (F, df1, df2, p, partial eta squared). One dependent contrast gives the usual F(1, n - k).
    """
    Z = np.asarray(Y, float) @ np.atleast_2d(L).T
    X = np.asarray(X, float)
    n, k = X.shape
    q = Z.shape[1]
    XtXi = np.linalg.inv(X.T @ X)
    B = XtXi @ X.T @ Z
    R = Z - X @ B
    E = R.T @ R
    out = []
    for j in range(k):
        T2 = float(B[j] @ np.linalg.solve(E, B[j]) / XtXi[j, j])
        d2 = n - k - q + 1
        F = T2 * d2 / q
        out.append((F, q, d2, float(stats.f.sf(F, q, d2)), F * q / (F * q + d2)))
    return out


def rm_anova(K, conds=(1, 2, 3), cov=None):
    """Condition x drug repeated-measures AN(C)OVA. Rows: terms; with `cov`, also the terms x covariate."""
    Y = K[[(c, d) for c in conds for d in DRUGS]].to_numpy()
    k = len(conds)
    c = np.array([np.eye(k)[i] - np.eye(k)[0] for i in range(1, k)])
    m, d, s = np.ones((1, k)) / k, np.array([[-1.0, 1.0]]), np.array([[0.5, 0.5]])
    X = np.ones((len(Y), 1))
    if cov is not None:
        X = np.c_[X, np.asarray(cov, float)]
    rows = {}
    for name, L in (("condition", np.kron(c, s)), ("drug", np.kron(m, d)), ("condition x drug", np.kron(c, d))):
        r = within_test(Y, L, X)
        rows[name] = r[0]
        if cov is not None:
            rows[name + " x Ospan"] = r[1]
    if cov is not None:
        rows["Ospan"] = within_test(Y, np.ones((1, Y.shape[1])) / Y.shape[1], X)[1]
    return pd.DataFrame(rows, index=["F", "df1", "df2", "p", "eta2p"]).T


def pearson(x, y):
    r, p = stats.pearsonr(x, y)
    return float(r), float(p)


def partial_r(x, y, z):
    """Correlation of x and y with z held constant, and its two-sided p on n - 3 degrees of freedom."""
    a, b, c = (np.corrcoef(u, v)[0, 1] for u, v in ((x, y), (x, z), (y, z)))
    r = (a - b * c) / np.sqrt((1 - b**2) * (1 - c**2))
    df = len(x) - 3
    return float(r), float(2 * stats.t.sf(abs(r) * np.sqrt(df / (1 - r**2)), df))


def _meng_h(r, rx):
    r2 = np.mean(np.square(r))
    f = min((1 - rx) / (2 * (1 - r2)), 1.0)
    return (1 - f * r2) / (1 - r2)


def meng_z(r1, r2, rx, n):
    """Meng, Rosenthal & Rubin (1992): Z, two-sided p and 95% interval for z(r1) - z(r2), where rx is
    the correlation of the two measures that are each correlated with the common one."""
    h = _meng_h([r1, r2], rx)
    diff = np.arctanh(r1) - np.arctanh(r2)
    se = np.sqrt(2 * (1 - rx) * h / (n - 3))
    z = diff / se
    return float(z), float(2 * stats.norm.sf(abs(z))), float(diff - 1.96 * se), float(diff + 1.96 * se)


def meng_chi2(r, rx, n):
    """Meng et al. (1992): heterogeneity of k correlated correlations, chi-squared on k - 1."""
    z = np.arctanh(np.asarray(r))
    x2 = (n - 3) * np.sum((z - z.mean()) ** 2) / ((1 - rx) * _meng_h(r, rx))
    return float(x2), float(stats.chi2.sf(x2, len(r) - 1))


def ols(y, *xs):
    """R squared and residual df of a regression of y on xs with an intercept."""
    X = np.column_stack([np.ones(len(y)), *xs])
    y = np.asarray(y, float)
    e = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    return 1 - e @ e / np.sum((y - y.mean()) ** 2), len(y) - X.shape[1]


def r2_change(y, base, new):
    """Change in R squared when `new` is added to `base`, with its F and p."""
    r0, _ = ols(y, *base)
    r1, df = ols(y, *base, new)
    F = (r1 - r0) * df / (1 - r1)
    return float(r1 - r0), float(F), 1, df, float(stats.f.sf(F, 1, df))


# ---------------------------------------------------------------- probes on a distractor (M5)
def gaps(t):
    """Seconds from each trial's probe to the next trial's array; WM.m adds that trial's jitter to it."""
    return np.r_[np.nan, t.stim.to_numpy()[1:] - t.probe.to_numpy()[:-1]]


def distractor_posterior(t, seq, residuals):
    """For a session whose shuffle was not found: the probability, for each negative Condition 3+2
    probe, that it lay on a distractor, from the onset jitter alone.

    `residuals` are (gap - jitter) of the sessions whose shuffle is known; their histogram is the
    likelihood. Each of the 25 listed trials is used once, so the sum runs over all one-to-one
    assignments of the 25 trials (dynamic programming over the listed trials already used).
    """
    cand = seq[(seq.type == 2) & (seq.target == 0)]
    idx = t.index[(t.type == 2) & (t.target == 0)]
    edges = np.arange(5.16, 5.32, 0.004)
    h = np.histogram(residuals, bins=edges)[0] + 0.01
    h = h / h.sum()
    g = gaps(t)[idx]
    L = np.full((len(idx), len(cand)), 1.0)
    for i, x in enumerate(g):
        if not np.isnan(x):
            b = np.digitize(x - cand.delay.to_numpy(), edges) - 1
            L[i] = np.where((b >= 0) & (b < len(h)), h[np.clip(b, 0, len(h) - 1)], 0)
    flag = cand.on_distractor.to_numpy() == 1

    def total(M):
        states = {0: 1.0}
        for i in np.argsort((M > 0).sum(1)):
            new = {}
            for used, w in states.items():
                for j in np.flatnonzero(M[i]):
                    if not used >> int(j) & 1:
                        u = used | 1 << int(j)
                        new[u] = new.get(u, 0.0) + w * M[i, j]
            states = new
        return sum(states.values())

    whole, out = total(L), {}
    for i, k in enumerate(idx):
        if t.correct[k] != 1:  # only answers that are errors, or missing, matter
            M = L.copy()
            M[i, ~flag] = 0
            out[int(k)] = total(M) / whole
    return out


def fa_counts(t, on_distractor):
    """Yes answers and missing answers to negative Condition 3+2 probes, on and off a distractor."""
    neg = (t.type == 2) & (t.target == 0)
    on = np.asarray(on_distractor) == 1
    yes, none = t.correct == 0, t.correct.isna()
    return dict(in_yes=int((neg & on & yes).sum()), in_none=int((neg & on & none).sum()), in_n=int((neg & on).sum()),
                out_yes=int((neg & ~on & yes).sum()), out_none=int((neg & ~on & none).sum()), out_n=int((neg & ~on).sum()))


def fa_table(counts, o1="a", o3="a", where="in"):
    """FA-in errors and rates per person and drug, under readings of O1 and O3.

    counts: DataFrame indexed by (person, drug) with the columns of fa_counts. O3: "a" the person's own
    number of such probes, "b" 13, "c" 25. o1="task" scores a missing answer as -1, so that one minus
    the mean score counts it as two errors (WM.m's `Cor`); a variant only.
    """
    c = counts
    err = c[f"{where}_yes"].astype(float)
    n = c[f"{where}_n"].astype(float)
    if o1 == "b":
        err = err + c[f"{where}_none"]
    elif o1 == "task":
        err = err + 2 * c[f"{where}_none"]
    elif o1 == "c" and o3 == "a":
        n = n - c[f"{where}_none"]
    if o3 == "b":
        n = 13.0
    elif o3 == "c":
        n = 25.0
    e, r = err.unstack()[list(DRUGS)], (err / n).unstack()[list(DRUGS)]
    keep = e.sum(axis=1) > 0
    return e[keep], r[keep]
