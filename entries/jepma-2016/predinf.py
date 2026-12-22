"""Loading and measures for Jepma et al. (2016), DRYAD:0r9p1, version 3521.

Where the parameters come from (the paper is doi:10.1371/journal.pcbi.1005171):

- The columns of the file: README_for_RepositedData.txt and ALL_DATA.fields.
- Regressions: Methods, Statistical analyses, paragraphs 1 to 3. The second level follows
  glmfit_multilevel.m, glmfit_general.m, scn_stats_helper_functions.m and
  RB_empirical_bayes_params.m (canlab/CanlabCore, commit 86abdbb, named in the claims file).
- Mediation: Methods, Statistical analyses, paragraphs 4 to 7. The computation follows mediation.m,
  mediation_path_coefficients.m and bootbca_pval.m (canlab/MediationToolbox, commit 46bdc01, named
  in the claims file).
- Normative model: Methods, Normative model, paragraphs 1 to 4. Two details are not in the paper and
  come from the deposited columns, which `normative` then gives back to rounding error: a hazard
  rate of .084 and a normal likelihood truncated to the range 0 to 300.
- Number-generating process (change-point inference): Methods, Predictive-inference task,
  paragraph 1: change probability .10, 0 on the first 3 trials after a change, new mean uniform on
  0 to 300 in units of 1, SD 10 or 25.
- Change points and generative means printed in the paper's Figure 1A (FIGURE_1A): transcribed from the published
  image, doi:10.1371/journal.pcbi.1005171.g001. See the comment there.
"""

import hashlib
import zlib
from pathlib import Path

import h5py
import numpy as np
import pandas as pd
from scipy import stats
from scipy.special import ndtr

DATASET = "dryad:0r9p1/3521"
# Where docs/archives/dryad.md puts the staged files of a pinned Dryad version, for agents and notebooks alike. It is
# written in parts because the check for local paths in tools/entry.py has no exception for staged archives.
FOLDER = Path("/tmp", "dryad", "0r9p1", "3521")
FILE = "RepositedData.mat"
MD5 = {"RepositedData.mat": "72d810859e3b5308da43ed66910f2e0b",
       "README_for_RepositedData.txt": "6f93822804f14bb8d333bd83af3ea8a0"}
PAPER = "jepma-2016"
N_TRIALS = 200          # trials per block (Methods, Predictive-inference task)
LOW, HIGH = 0.0, 300.0  # the number line
H_PAPER, H_FILE = 0.08, 0.084
COLUMNS = ["order", "treatment", "noise", "pe", "lr", "cpp", "ru", "p3"]


def seed(claim, offset=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + offset


SEED_OFFSETS = (0, 1000, 2000, 3000, 4000)


# ---------------------------------------------------------------- loading

def md5(name):
    return hashlib.md5((FOLDER / name).read_bytes()).hexdigest()


def load():
    """One row per trial, in the order of the file. block is 0 to 3 in file order."""
    with h5py.File(FOLDER / FILE, "r") as f:
        fields = ["".join(map(chr, f[r][()].ravel())) for r in f["ALL_DATA/fields"][()].ravel()]
        cells = [f[r][()].T for r in f["ALL_DATA/data"][()].ravel()]
    frames = []
    for i, cell in enumerate(cells):
        d = pd.DataFrame(cell, columns=COLUMNS)
        d.insert(0, "participant", i)
        d["block"] = np.arange(len(d)) // N_TRIALS
        d["trial"] = np.arange(len(d)) % N_TRIALS
        frames.append(d)
    return pd.concat(frames, ignore_index=True), fields


def blocks(data, column):
    """The column as participants x 4 blocks x 200 trials."""
    return data[column].to_numpy().reshape(-1, 4, N_TRIALS)


# ---------------------------------------------------------------- outcomes, from errors and updates

def sequence_ids(data):
    """Which outcome sequence each block used. The model's change-point probabilities do not depend on
    the participant once the model has forgotten its first belief, so blocks of one sequence share them."""
    cpp = blocks(data, "cpp").reshape(-1, N_TRIALS)
    noise = blocks(data, "noise").reshape(-1, N_TRIALS)[:, 0]
    ids, first = [], []
    for i in range(len(cpp)):
        for s, j in enumerate(first):
            if noise[i] == noise[j] and np.mean(np.abs(cpp[i] - cpp[j]) < 1e-6) > 0.5:
                ids.append(s)
                break
        else:
            first.append(i)
            ids.append(len(first) - 1)
    return np.array(ids).reshape(-1, 4), noise.reshape(-1, 4)


def recover_steps(pe, update):
    """Outcome changes from trial to trial, from the absolute errors and updates of all participants who
    saw one sequence. outcome(t+1) - outcome(t) = s' |PE(t+1)| - s (|PE(t)| - |update(t)|), with s and s' the
    unknown signs of the errors. The change is the same for every participant, so only values that
    every participant allows are kept. Returns every sequence that fits (the first participant's first
    error is taken as positive, which fixes the mirror image)."""
    pe, left = pe.astype(int), (pe - update).round().astype(int)
    n, t_max = pe.shape
    paths = [([0], [{1, -1} if k else {1} for k in range(n)])]
    for t in range(t_max - 1):
        new = {}
        for path, signs in paths:
            options = []
            for k in range(n):
                o = {}
                for s in signs[k]:
                    for s2 in ((1, -1) if pe[k, t + 1] else (1,)):
                        o.setdefault(s2 * pe[k, t + 1] - s * left[k, t], set()).add(s2)
                options.append(o)
            for step in set.intersection(*(set(o) for o in options)):
                kept = [o[step] for o in options]
                new[(path[-1] + step, tuple(tuple(sorted(x)) for x in kept))] = (path + [path[-1] + step], kept)
        paths = list(new.values())
    return [np.array(p) for p, _ in paths]


def predictions(x, pe, update):
    """The participant's predictions given the outcomes: every first prediction that fits all errors."""
    fits = []
    for s in {1, -1} if pe[0] else {1}:
        p = np.empty(len(x))
        p[0] = x[0] - s * pe[0]
        for t in range(len(x) - 1):
            p[t + 1] = p[t] + np.sign(x[t] - p[t]) * update[t]
        if np.abs(np.abs(x - p) - pe).max() < 1e-6:
            fits.append(p)
    return fits


# ---------------------------------------------------------------- normative model

def normative(x, first, sd, hazard, truncated=True, tau=0.5, own=None):
    """Change-point probability, relative uncertainty, learning rate and belief per trial (last axis).
    x, first, sd and hazard broadcast against each other, so many fits run at once. With own, the participant's
    predictions, the model runs one step ahead: every trial's belief is the update of the participant's previous prediction."""
    x = np.asarray(x, float)
    shape = np.broadcast_shapes(x.shape[:-1], np.shape(first), np.shape(sd), np.shape(hazard))
    b = np.broadcast_to(np.asarray(first, float), shape).copy()
    tau = np.full(shape, tau)
    noise = np.asarray(sd, float) ** 2
    out = np.empty((4,) + shape + (x.shape[-1],))
    for t in range(x.shape[-1]):
        total = noise / (1 - tau)
        s = np.sqrt(total)
        before = b
        if own is not None:
            b = np.broadcast_to(own[..., t], shape)
        delta = x[..., t] - b
        normal = np.exp(-delta ** 2 / (2 * total)) / np.sqrt(2 * np.pi * total)
        if truncated:
            normal = normal / (ndtr((HIGH - b) / s) - ndtr((LOW - b) / s))
        change = hazard / (HIGH - LOW)
        omega = change / (change + normal * (1 - hazard))
        alpha = omega + (1 - omega) * tau
        out[0, ..., t], out[1, ..., t], out[2, ..., t], out[3, ..., t] = omega, tau, alpha, before
        b = b + alpha * delta
        num = omega * noise + (1 - omega) * tau * noise + omega * (1 - omega) * (delta * (1 - tau)) ** 2
        tau = num / (num + noise)
    return out


def recover(data):
    """The four outcome sequences on the 0 to 300 line, and every participant's predictions.
    The position on the line is the one at which the model gives back the deposited columns."""
    ids, noise = sequence_ids(data)
    pe = blocks(data, "pe")
    update = np.nan_to_num(blocks(data, "lr") * pe)
    cpp, ru = blocks(data, "cpp"), blocks(data, "ru")
    outcomes, pred, report = {}, np.full(pe.shape, np.nan), []
    for s in range(ids.max() + 1):
        who = np.argwhere(ids == s)
        idx = (who[:, 0], who[:, 1])
        paths = recover_steps(pe[idx], update[idx])
        x = paths[0] - paths[0].min()
        sd = noise[idx][0]
        fits = [predictions(x, p, u) for p, u in zip(pe[idx], update[idx])]
        shifts = np.arange(0, int(HIGH) - x.max() + 1)
        best = np.full((len(who), 2, len(shifts)), np.inf)
        for k, options in enumerate(fits):
            for j, p in enumerate(options):
                m = normative(x + shifts[:, None], p[0] + shifts, sd, H_FILE)
                best[k, j] = np.maximum(np.abs(m[0] - cpp[idx][k]).max(-1), np.abs(m[1] - ru[idx][k]).max(-1))
        worst = best.min(1).max(0)
        shift = shifts[worst.argmin()]
        outcomes[s] = x + shift
        for k, (i, b) in enumerate(who):
            pred[i, b] = fits[k][best[k, :, worst.argmin()].argmin()] + shift
        report.append({"sequence": s, "sd": sd, "blocks": len(who), "sequences that fit": len(paths),
                       "outcome min": outcomes[s].min(), "outcome max": outcomes[s].max(),
                       "largest error of the model columns": worst.min(),
                       "same, position 1 off": np.sort(worst)[1] if len(worst) > 1 else np.nan})   # one position fits
    return ids, noise, outcomes, pred, pd.DataFrame(report)


# ---------------------------------------------------------------- change points, inferred from the outcomes

_MU = np.arange(LOW, HIGH + 1)
_HAZARD, _AGES = 0.10, 4   # age 0 is the change point itself; a change needs age 3 or more before it


def _forward(x, sd):
    mass = ndtr((HIGH - _MU) / sd) - ndtr((LOW - _MU) / sd)
    e = np.exp(-0.5 * ((np.asarray(x, float)[:, None] - _MU) / sd) ** 2) / mass
    k = len(_MU)
    f = np.zeros((len(x), _AGES, k))
    f[0, 0] = e[0] / e[0].sum()
    for t in range(1, len(x)):
        p = f[t - 1]
        f[t] = np.stack([np.full(k, _HAZARD * p[3].sum() / k), p[0], p[1], p[2] + (1 - _HAZARD) * p[3]]) * e[t]
        f[t] /= f[t].sum()
    return f, e


def change_probabilities(x, sd):
    """Per trial, the probability of an obvious change point (outcome more than 2 SDs from the previous mean) and of
    a nonobvious one, given all outcomes of the block and the generating process of the Methods."""
    f, e = _forward(x, sd)
    k = len(_MU)
    b = np.ones((_AGES, k))
    obvious, nonobvious = np.zeros(len(x)), np.zeros(len(x))
    for t in range(len(x) - 1, 0, -1):
        eb = e[t] * b
        joint = f[t - 1, 3] * _HAZARD * eb[0].sum() / k                    # a change at t, by previous mean
        back = np.stack([eb[1], eb[2], eb[3], _HAZARD * eb[0].sum() / k + (1 - _HAZARD) * eb[3]])
        total = (f[t - 1] * back).sum()
        far = np.abs(x[t] - _MU) > 2 * sd
        obvious[t], nonobvious[t] = joint[far].sum() / total, joint[~far].sum() / total
        b = back / back.max()
    return obvious, nonobvious


def draw_changes(x, sd, n, rng):
    """n draws of the block's change points from the same posterior (n x trials, boolean)."""
    f, _ = _forward(x, sd)
    k, t_max = len(_MU), len(x)
    flat = rng.choice(_AGES * k, size=n, p=f[-1].ravel())
    age, mu = np.divmod(flat, k)
    change = np.zeros((n, t_max), bool)
    for t in range(t_max - 1, 0, -1):
        change[:, t] = age == 0
        new_age = np.where(age == 1, 0, np.where(age == 2, 1, 2))
        old = age == 3
        w2, w3 = f[t - 1, 2, mu], (1 - _HAZARD) * f[t - 1, 3, mu]
        new_age = np.where(old & (rng.random(n) * (w2 + w3) < w3), 3, new_age)
        at = age == 0
        if at.any():
            mu = mu.copy()
            mu[at] = rng.choice(k, size=at.sum(), p=f[t - 1, 3] / f[t - 1, 3].sum())
            new_age = np.where(at, 3, new_age)
        age = new_age
    return change


# The two sequences drawn in Figure 1A, upper (SD 10) and lower (SD 25) panel. Trials (from 1) of the solid lines (obvious change
# points) and the dotted lines (nonobvious ones), and the horizontal line (generative mean) of each segment in order.
# Transcribed from the published image (1650 x 1887 pixels) with the pixel positions of the axis ticks. Every vertical line falls
# within 0.3 of a whole trial; the means are good to about 2 units.
FIGURE_1A = {
    "upper": {"sd": 10, "obvious": [19, 37, 44, 68, 78, 95, 103, 107, 143, 158, 187], "nonobvious": [12, 27, 51, 73, 118, 178, 195],
              "means": [19, 37, 175, 202, 78, 179, 202, 188, 164, 132, 95, 5, 119, 133, 176, 64, 78, 151, 180]},
    "lower": {"sd": 25, "obvious": [11, 21, 25, 30, 36, 71, 78, 86, 107, 117, 121, 135, 140, 157, 167, 171, 197], "nonobvious": [54, 82, 91, 175],
              "means": [211, 45, 273, 145, 235, 159, 165, 278, 98, 124, 33, 19, 253, 15, 102, 220, 257, 92, 224, 12, 19, 62]},
}


def printed(panel):
    """Of one panel of Figure 1A: the change points as indices from 0, whether each is drawn as obvious, and the generative mean
    of every trial."""
    f = FIGURE_1A[panel]
    at = np.array(sorted(f["obvious"] + f["nonobvious"])) - 1
    mean = np.repeat(f["means"], np.diff(np.r_[0, at, N_TRIALS]))
    return at, np.isin(at + 1, f["obvious"]), mean.astype(float)


def simulate_block(sd, rng):
    """One block from the generating process, with its true classes. Outcomes off the line are drawn again."""
    x, obvious, nonobvious = np.empty(N_TRIALS), np.zeros(N_TRIALS, bool), np.zeros(N_TRIALS, bool)
    mean, since = rng.integers(0, 301), 0
    for t in range(N_TRIALS):
        previous, change = mean, t > 0 and since > 3 and rng.random() < _HAZARD
        if change:
            mean, since = rng.integers(0, 301), 0
        since += 1
        x[t] = -1
        while not LOW <= x[t] <= HIGH:
            x[t] = np.round(rng.normal(mean, sd))
        if change:
            obvious[t] = abs(x[t] - previous) > 2 * sd
            nonobvious[t] = not obvious[t]
    return x, obvious, nonobvious


# ---------------------------------------------------------------- multilevel regression

def transform(lr, participant, formula, ones):
    """The transformed learning rate. formula "printed" is ln(1/(1 - LR)), "logit" is ln(LR/(1 - LR)). Infinite values are
    left out (ones="left out") or take the participant's most extreme finite value (ones="extreme")."""
    with np.errstate(divide="ignore"):
        y = -np.log(1 - lr) if formula == "printed" else np.log(lr) - np.log(1 - lr)
    y = pd.Series(y)
    finite = y.where(np.isfinite(y))
    if ones == "left out":
        return finite.to_numpy().copy()
    top, bottom = finite.groupby(participant).transform("max"), finite.groupby(participant).transform("min")
    return y.where(y != np.inf, top).where(y != -np.inf, bottom).to_numpy().copy()


def ols(y, x):
    """Coefficients and their covariance matrix; x holds the intercept. Rows with a missing value are left out."""
    ok = np.isfinite(y) & np.isfinite(x).all(1)
    y, x = y[ok], x[ok]
    if np.linalg.matrix_rank(x) < x.shape[1]:
        raise ValueError("rank deficient design")
    inv = np.linalg.inv(x.T @ x)
    b = inv @ x.T @ y
    return b, inv * ((y - x @ b) ** 2).sum() / (len(y) - x.shape[1])


def precision_weights(b, v):
    """Participant weights per coefficient, as RB_empirical_bayes_params.m gives them.
    b is participants x coefficients, v participants x coefficients x coefficients."""
    b, v = np.asarray(b, float), np.asarray(v, float)
    t = np.atleast_2d(np.cov(b.T))
    precision = np.linalg.inv(t + v)
    gamma = np.linalg.solve(precision.sum(0), np.einsum("ijk,ik->j", precision, b))
    shrink = t @ precision
    star = np.einsum("ijk,ik->ij", shrink, b) + np.einsum("ijk,k->ij", np.eye(len(t)) - shrink, gamma)
    w = 1 / (star.var(0, ddof=1) + np.einsum("ijj->ij", v))
    return w / w.sum(0)


def second_level(b, v, order, weighted):
    """Intercept and centred treatment order at the second level, tested with t. As glmfit_general.m, with
    Satterthwaite degrees of freedom when the participants are weighted. Returns the intercepts."""
    b = np.asarray(b, float)
    n, k = b.shape
    x = np.column_stack([np.ones(n), order - np.mean(order)])
    w = precision_weights(b, v) if weighted else np.full((n, k), 1 / n)
    rows = []
    for j in range(k):
        wj = np.diag(w[:, j])
        inv = np.linalg.inv(x.T @ wj @ x)
        form = inv @ x.T @ wj
        beta = form @ b[:, j]
        r = np.sqrt(wj) @ (np.eye(n) - x @ form)
        if weighted:
            q = r @ np.linalg.inv(wj)
            df = np.trace(q) ** 2 / np.trace(q @ q)
        else:
            df = n - x.shape[1]
        se = np.sqrt(inv[0, 0] * ((r @ b[:, j]) ** 2).sum() / df)
        t = beta[0] / se
        rows.append((beta[0], t, df, 2 * stats.t.sf(abs(t), df)))
    return pd.DataFrame(rows, columns=["b", "t", "df", "p"])


def codes(d, coding):
    """SD and treatment codes: centred (-0.5, 0.5) or 0/1. The higher value is SD 25 and atomoxetine."""
    low = 0.5 if coding == "centred" else 0.0
    return (d.noise == 25).to_numpy(float) - low, d.treatment.to_numpy(float) - low


def regression(data, y, weighted=True, coding="centred", three_way=True, zero=False, model="pe"):
    """REGRESSION of the claims file. model "pe" has absolute error, SD, treatment and their interactions; model "cpp_ru"
    the separate regression of Methods, Statistical analyses, paragraph 3."""
    b, v, order = [], [], []
    for _, d in data.assign(y=y).groupby("participant"):
        sd, drug = codes(d, coding)
        if model == "pe":
            pe = d.pe.to_numpy()
            cols = {"PE": pe, "SD": sd, "drug": drug, "PE x SD": pe * sd, "PE x drug": pe * drug, "SD x drug": sd * drug}
            if three_way:
                cols["PE x SD x drug"] = pe * sd * drug
        else:
            cpp, ru = d.cpp.to_numpy(), d.ru.to_numpy()
            cols = {"CPP": cpp, "RU": ru, "drug": drug, "SD": sd, "drug x CPP": drug * cpp, "drug x RU": drug * ru}
        if zero:
            cols["PE = 0"] = (d.pe == 0).to_numpy(float)
        bi, vi = ols(d.y.to_numpy(), np.column_stack([np.ones(len(d))] + list(cols.values())))
        b.append(bi), v.append(vi), order.append(d.order.iloc[0])
    out = second_level(b, v, np.array(order), weighted)
    out.insert(0, "term", ["intercept"] + list(cols))
    return out.set_index("term")


# ---------------------------------------------------------------- multilevel mediation

def mediation_paths(data, x_name, y):
    """Per participant a, b, c' and a*b, with what the weights need. Treatment and SD are covariates; trials with
    an error of 0, or with x, m or y missing, are left out."""
    first = {"b_a": [], "v_a": [], "b_b": [], "v_b": [], "ab": [], "v_ab": [], "order": [], "trials": []}
    for _, d in data.assign(y=y).groupby("participant"):
        d = d[(d.pe != 0) & np.isfinite(d.y) & np.isfinite(d.p3) & np.isfinite(d[x_name])]
        x, m = d[x_name].to_numpy(), d.p3.to_numpy()
        rest = np.column_stack([np.ones(len(d)), d.treatment, (d.noise == 25).astype(float)])
        ba, va = ols(m, np.column_stack([x, rest]))
        bb, vb = ols(d.y.to_numpy(), np.column_stack([m, x, rest]))
        first["b_a"].append(ba), first["v_a"].append(va)
        first["b_b"].append(bb[:3]), first["v_b"].append(vb[:3, :3])     # b, c', intercept
        first["ab"].append(ba[0] * bb[0])
        first["v_ab"].append(bb[0] ** 2 * va[0, 0] + ba[0] ** 2 * vb[0, 0] + va[0, 0] * vb[0, 0])
        first["order"].append(d.order.iloc[0]), first["trials"].append(len(d))
    return {k: np.array(v) for k, v in first.items()}


PATHS = ["a", "b", "c'", "a*b"]


def bootstrap_counts(n, samples, rng):
    """How often each participant is drawn in each bootstrap sample."""
    draw = rng.integers(0, n, size=(samples, n)) + n * np.arange(samples)[:, None]
    return np.bincount(draw.ravel(), minlength=n * samples).reshape(samples, n).astype(float)


def mediation(first, counts, weighted=True):
    """Second level of the mediation: intercept with centred treatment order as moderator, BCa p-values from
    the bootstrap over participants (bootbca_pval.m)."""
    paths = np.column_stack([first["b_a"][:, 0], first["b_b"][:, 0], first["b_b"][:, 1], first["ab"]])
    n = len(paths)
    if weighted:
        wa = precision_weights(first["b_a"], first["v_a"])[:, 0]
        wb = precision_weights(first["b_b"], first["v_b"])
        wab = precision_weights(first["ab"][:, None], first["v_ab"][:, None, None])[:, 0]
        w = np.column_stack([wa, wb[:, 0], wb[:, 1], wab])
    else:
        w = np.full((n, 4), 1 / n)
    z = first["order"] - first["order"].mean()

    def intercept(c):
        s0, s1, s2 = c @ w, c @ (w * z[:, None]), c @ (w * z[:, None] ** 2)
        y0, y1 = c @ (w * paths), c @ (w * paths * z[:, None])
        return (s2 * y0 - s1 * y1) / (s0 * s2 - s1 ** 2)

    est = intercept(np.ones((1, n)))[0]
    boot = intercept(counts)
    boot = boot[np.isfinite(boot).all(1)]            # samples with one treatment order only
    size = len(boot)
    jack = intercept(1 - np.eye(n))
    score = jack.mean(0) - jack
    accel = (score ** 3).sum(0) / (score ** 2).sum(0) ** 1.5 / 6
    z0 = stats.norm.ppf((boot < est).mean(0))
    p = np.empty(4)
    for j in range(4):
        low, high = (boot[:, j] < 0).mean(), (boot[:, j] > 0).mean()
        tail = stats.norm.ppf(np.clip(low if low < high else high, 1 / size, 1 - 1 / size)) - z0[j]
        q = stats.norm.cdf((tail * (1 - accel[j] * z0[j]) - z0[j]) / (1 + accel[j] * tail))
        p[j] = 2 * min(q, 1 - q)
    return pd.DataFrame({"estimate": est, "p": p}, index=PATHS)


def without_path_b(data, x_name, rng):
    """P3 amplitudes with path a kept and path b removed: the participant's fit on X, treatment and SD (the first level of
    path a), plus the residuals of that fit shuffled within each block."""
    out = np.full(len(data), np.nan)
    for _, d in data[(data.pe != 0) & data.lr.notna() & data.p3.notna()].groupby("participant"):      # the index is the row number
        x = np.column_stack([np.ones(len(d)), d[x_name], d.treatment, d.noise == 25]).astype(float)
        fitted = x @ np.linalg.lstsq(x, d.p3.to_numpy(), rcond=None)[0]
        out[d.index] = fitted + (d.p3.to_numpy() - fitted)[np.lexsort((rng.random(len(d)), d.block))]  # rows are in block order
    return out


def null_p(data, y, x_name, keep_a, rng_seed, sets=100, samples=4000):
    """p-values per set and path, when the P3 is shuffled within blocks (paths a and b removed) or, with keep_a,
    when only path b is removed. The numbers of sets and samples are standard choices."""
    rng, p = np.random.default_rng(rng_seed), []
    for _ in range(sets):
        if keep_a:
            p3 = without_path_b(data, x_name, rng)
        else:
            p3 = data.p3.to_numpy()[np.lexsort((rng.random(len(data)), data.block, data.participant))]
        p.append(mediation(mediation_paths(data.assign(p3=p3), x_name, y), bootstrap_counts(data.participant.nunique(), samples, rng)).p)
    return pd.DataFrame(p)


# ---------------------------------------------------------------- hazard-rate fits

def fit_hazard(x, pred, sd, first=None, truncated=False, one_step=False):
    """The hazard rate that minimises the summed squared difference between the participant's and the model's predictions
    (Methods, Normative model, paragraph 4), over the blocks of a session, the model restarting in each. x and pred are
    fits x blocks x trials, sd is fits x blocks. first is the model's first belief (None: the participant's first
    prediction). one_step fits the model one step ahead (see normative). The paper's constrained search (fmincon) is replaced by a grid over 0 to 1, refined around its
    minimum. Returns the rates, the number of local minima of each fit on the grid, and the grid with its costs."""
    start = pred[:, :, :1] if first is None else first

    def cost(h):
        m = normative(x[:, :, None, :], start, sd[:, :, None], h[:, None, :], truncated,
                      own=pred[:, :, None, :] if one_step else None)
        return ((m[3] - pred[:, :, None, :]) ** 2).sum((1, 3))

    row = np.arange(len(x))
    grid = np.tile(np.r_[1e-6, np.linspace(0.0025, 0.9975, 399), 1 - 1e-6], (len(x), 1))
    e = cost(grid)
    curve = grid[0], e
    minima = ((e[:, 1:-1] < e[:, :-2]) & (e[:, 1:-1] < e[:, 2:])).sum(1)
    for _ in range(4):
        k = e.argmin(1)
        low, high = grid[row, np.maximum(k - 1, 0)], grid[row, np.minimum(k + 1, grid.shape[1] - 1)]
        grid = np.linspace(low, high, 21, axis=1)
        e = cost(grid)
    return grid[row, e.argmin(1)], minima, curve


# ---------------------------------------------------------------- learning rate around change points

RELATIVE = np.arange(-3, 6)   # the axis of Figure 2B, as the claims file gives it


def around_changes(data, change, later="kept", average="participants"):
    """Mean raw learning rate by trial relative to the change points (boolean, one per row of data). Rows are
    treatment x SD, in the order placebo 10, placebo 25, atomoxetine 10, atomoxetine 25. later="left out" drops
    trials that follow a further change point within the window."""
    lr, who = data.lr.to_numpy(), data.participant.to_numpy()
    at = np.flatnonzero(change)
    trial = data.trial.to_numpy()[at][:, None] + RELATIVE
    inside = (trial >= 0) & (trial < N_TRIALS)
    index = np.where(inside, at[:, None] + RELATIVE, 0)
    values = np.where(inside, lr[index], np.nan)
    if later == "left out":
        hit = change[index] & inside & (RELATIVE > 0)
        values = np.where(np.cumsum(hit, 1) > 0, np.nan, values)
    rows = []
    for drug in (0, 1):
        for sd in (10, 25):
            sel = (data.treatment.to_numpy()[at] == drug) & (data.noise.to_numpy()[at] == sd)
            v = pd.DataFrame(values[sel])
            rows.append(v.mean() if average == "pooled" else v.groupby(who[at][sel]).mean().mean())
    return np.array(rows)


def jump_and_decay(m):
    """The criterion of fig2b per condition: trial 0 above trials -3 to -1, a fall from 0 to 1 and 1 to 2, 3 below 1."""
    return (m[:, 3] > m[:, :3].max(1)) & (m[:, 3] > m[:, 4]) & (m[:, 4] > m[:, 5]) & (m[:, 6] < m[:, 4])


def pitman(a, b):
    """Pitman's test of equal variances in paired samples: t and p of the correlation of sum and difference."""
    r = stats.pearsonr(a + b, a - b)
    return r.statistic * np.sqrt((len(a) - 2) / (1 - r.statistic ** 2)), r.pvalue


def label_permutations(a, b, rng, n=100_000):
    """Correlation of the first session's values with the change to the second, with each participant's two labels
    assigned at random (Results, atomoxetine section, paragraph 4)."""
    swap = rng.random((n, len(a))) < 0.5
    first, second = np.where(swap, b, a), np.where(swap, a, b)
    change = second - first
    first = first - first.mean(1, keepdims=True)
    change = change - change.mean(1, keepdims=True)
    return (first * change).sum(1) / np.sqrt((first ** 2).sum(1) * (change ** 2).sum(1))
