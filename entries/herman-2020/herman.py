"""Loading and measures for Herman, Arcizet and Krauzlis (2020), eLife 9, e53998, on Dryad
doi:10.5061/dryad.xd2547dcx, version 79965 (the only published version).

Dryad needs a token to download a file, which an entry's commands cannot hold (docs/archives/dryad.md),
so the files of the pinned version are staged before the run in /tmp/dryad/xd2547dcx/79965/ and read
there, in place, into memory. `check_dryad_files` checks each file read against the SHA-256 that
Dryad's public file list gives.

The deposit holds the source data of the paper's figures, numbered as in the bioRxiv preprint
(10.1101/843235v1) that the Dryad record cites for its methods, not as in the eLife version:

- figure1_panelsCD.mat: behavioral counts (paper Figure 1C to 1G);
- figure2_panels*.mat: the two example neurons (paper Figure 2);
- figure3_panel*.mat: independent subpopulations, per-epoch significance and ROC areas (paper Figure 4);
- figure4_panel*.mat: pairwise spike-count correlations (paper Figure 5);
- figure5_panel*.mat: classifier confusion matrices and per-session rates (paper Figure 6).

Where each parameter comes from is said next to it: the claims file (`claims/herman-2020.yaml`), a
passage of the paper (Author, step 1.6), an assumption (said what and why), or a standard choice
for a detail that cannot change a result.
"""
from __future__ import annotations

import hashlib
import json
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import stats
from scipy.optimize import minimize

DRYAD_ID = "xd2547dcx"
DRYAD_VERSION = "79965"
DRYAD_DOI = "10.5061/dryad.xd2547dcx"
# Staged copy of the pinned version (docs/archives/dryad.md): root / "dryad" / id / version.
STAGED = Path("/tmp")
DRYAD_DIR = STAGED / "dryad" / DRYAD_ID / DRYAD_VERSION
DRYAD_FILES_API = f"https://datadryad.org/api/v2/versions/{DRYAD_VERSION}/files"

EPOCHS = ["pre-cue", "post-cue", "visual", "delay", "pre-change"]


# --- files -------------------------------------------------------------------------------------

def dryad_file_list() -> dict:
    """Name -> (size, sha256) from Dryad's public file list of the pinned version."""
    out, url = {}, DRYAD_FILES_API
    while url:
        with urllib.request.urlopen(url, timeout=60) as r:
            page = json.load(r)
        for f in page["_embedded"]["stash:files"]:
            out[f["path"]] = (f["size"], f["digest"])
        nxt = page.get("_links", {}).get("next")
        url = "https://datadryad.org" + nxt["href"] if nxt else None
    return out


def check_dryad_files() -> pd.DataFrame:
    """Every listed file, its size and SHA-256 as listed, and whether the staged copy matches."""
    rows = []
    for name, (size, digest) in sorted(dryad_file_list().items()):
        p = DRYAD_DIR / name
        data = p.read_bytes() if p.is_file() else b""
        rows.append(dict(file=name, size=size, sha256=digest,
                         matches=p.is_file() and len(data) == size and hashlib.sha256(data).hexdigest() == digest))
    return pd.DataFrame(rows)


def mat(name: str) -> dict:
    """The variables of one .mat file of the deposit (MATLAB 5 format)."""
    d = sio.loadmat(DRYAD_DIR / name)
    return {k: v for k, v in d.items() if not k.startswith("__")}


def readme(name: str) -> str:
    return (DRYAD_DIR / name).read_text(errors="replace")


# --- behavior (figure1_panelsCD.mat, paper Figure 1) ---------------------------------------------

BEHAVIOR_COLUMNS = ["x", "y", "cue_in", "cue_chg", "during", "side", "monkey"]


def behavior_raw() -> pd.DataFrame:
    """The 104 x 7 array with the readme's column names, and a session index.

    The file has no session column. Its rows come in 8 groups (cue in x cue changed x phase) per
    inactivation side, each group listing the sessions in the same order (monkey P first). The
    session index is the row's position within its group; that the k-th row of every group is the
    same session is an assumption, supported by the monkey column agreeing across all 8 groups and
    by the balanced cue-in and cue-out trial counts within each phase (shown in the notebook).
    """
    d = pd.DataFrame(mat("figure1_panelsCD.mat")["data"].astype(int), columns=BEHAVIOR_COLUMNS)
    d["k"] = d.groupby(["cue_in", "cue_chg", "during", "side"]).cumcount()
    d["session"] = d["k"] + (d["side"] == 2) * 9 + 1
    return d


# The readings of the behavioral labels (see the notebook's data check):
# - "as_labelled": column 5 is 1 during inactivation, column 3 is 1 for the cue inside the deficit
#   area, x counts releases (hits on cued changes, false alarms on foil changes), as the readme says.
# - "phase_swapped": column 5 is 1 before inactivation, and x counts the correct responses (hits on
#   cued changes, correct rejects on foil changes). Assumed, because the phase labelled "before" has
#   more completed trials in 11 of 13 sessions (648 in session 13, above the 544-trial maximum of the
#   before phase), where the Methods (Neuronal recordings and
#   inactivation, paragraph 2) give 6 to 8 blocks before and 8 to 14 during; because the trials per
#   session behind the classifier's before and during outputs (class_sizes) follow the trial totals
#   only with the phases swapped; and because x / y on
#   foil changes is 0.48 to 1.0, which as a false-alarm rate is implausible.
# - "cue_swapped": column 3 is 1 for the cue outside the deficit area, x counts correct responses.
# - "response_swapped": phases and cue as labelled, x counts trials without release on every row. It
#   gives the same chi-squares and directions as "phase_swapped" for hit rate and the opposite
#   direction for false alarms; the trial totals above speak against its phase labels.
READINGS = ("as_labelled", "phase_swapped", "cue_swapped", "response_swapped")


def behavior_rates(reading: str) -> pd.DataFrame:
    """Per session and phase: hit rate and false-alarm rate, cue-contra and cue-ipsi to the inactivated
    SC (Figure 1 legend: cue-contra is inside the deficit area), with the counts behind them.

    Hit rate is hits / (hits + misses) on cued-change trials; false-alarm rate is false alarms /
    (false alarms + correct rejects) on foil-change trials (claims file, fig1d and fig1e criteria;
    Methods, Tasks and stimuli)."""
    d = behavior_raw()
    if reading not in READINGS:
        raise ValueError(reading)
    during = d["during"] == 1 if reading != "phase_swapped" else d["during"] == 0
    contra = d["cue_in"] == 1 if reading != "cue_swapped" else d["cue_in"] == 0
    rows = []
    for (s, ph, cc, chg), g in d.assign(ph=np.where(during, "during", "before"),
                                        cue=np.where(contra, "contra", "ipsi")).groupby(
            ["session", "ph", "cue", "cue_chg"]):
        r = g.iloc[0]
        if chg == 1:
            measure = "hit"                               # releases on cued changes are hits
            k = r.y - r.x if reading == "response_swapped" else r.x
        else:
            measure = "fa"
            k = r.x if reading == "as_labelled" else r.y - r.x       # false alarms
        rows.append(dict(session=s, side=int(r.side), monkey=int(r.monkey), phase=ph, cue=cc,
                         measure=measure, k=int(k), n=int(r.y)))
    out = pd.DataFrame(rows)
    out["rate"] = out.k / out.n
    return out


def chi2_2x2(k1, n1, k2, n2) -> tuple[float, float]:
    """Uncorrected chi-square proportions test of k1/n1 against k2/n2 (claims file, opening comment:
    the paper's 0.6928 is the uncorrected statistic). A table with an empty column (both rates 0 or
    both 1) has no difference to test and gives (0, 1)."""
    t = np.array([[k1, n1 - k1], [k2, n2 - k2]], float)
    if (t.sum(0) == 0).any():
        return 0.0, 1.0
    chi, p, _, _ = stats.chi2_contingency(t, correction=False)
    return float(chi), float(p)


def per_session_tests(rates: pd.DataFrame, measure: str, cue: str) -> pd.DataFrame:
    """Before against during, per session, for one measure and cue side."""
    r = rates[(rates.measure == measure) & (rates.cue == cue)].pivot_table(
        index=["session", "side", "monkey"], columns="phase", values=["k", "n", "rate"])
    out = []
    for (s, side, monkey), v in r.iterrows():
        chi, p = chi2_2x2(v[("k", "before")], v[("n", "before")], v[("k", "during")], v[("n", "during")])
        out.append(dict(session=s, side="same" if side == 1 else "opposite", monkey="P" if monkey == 1 else "R",
                        before=v[("rate", "before")], during=v[("rate", "during")],
                        change=v[("rate", "during")] - v[("rate", "before")], chi2=chi, p=p))
    return pd.DataFrame(out)


# --- independent subpopulations (figure3_panel*.mat, paper Figure 4) ------------------------------

# Panels A to D: neurons x epochs, +1 significant cue-contra, -1 significant cue-ipsi, 0 none. The
# readme of every panel says "recorded before same-side inactivation"; the paper's Figure 4 legend
# gives A before same-side, B during same-side, C before opposite-side, D during opposite-side.
PREF_PANELS = {("same", "before"): "A", ("same", "during"): "B",
               ("opposite", "before"): "C", ("opposite", "during"): "D"}
# Panels E to H: one row per neuron-epoch, ROC area and two flags. Rows are neuron-major (5 epochs per
# neuron in order): rows 40 to 44 of E and F hold the five epoch ROC areas of the Figure 2A to 2D unit.
ROC_PANELS = {("same", "before"): "E", ("same", "during"): "F",
              ("opposite", "before"): "G", ("opposite", "during"): "H"}


def preferences(side: str, phase: str) -> np.ndarray:
    return mat(f"figure3_panel{PREF_PANELS[(side, phase)]}.mat")["data"].astype(int)


def roc_table(side: str, phase: str) -> pd.DataFrame:
    x = mat(f"figure3_panel{ROC_PANELS[(side, phase)]}.mat")["data"]
    n = x.shape[0]
    return pd.DataFrame(dict(neuron=np.arange(n) // 5, epoch=np.arange(n) % 5 + 1, roc=x[:, 0],
                             flag_contra=x[:, 1].astype(bool), flag_ipsi=x[:, 2].astype(bool)))


def proportion_table(side: str) -> pd.DataFrame:
    """Counts of significant neurons per cue side, epoch and state: the 20 observations of the logistic
    regression (Methods, Data analysis, paragraph 8)."""
    rows = []
    for state, phase in ((0, "before"), (1, "during")):
        a = preferences(side, phase)
        for e in range(5):
            for cue, val in (("contra", 1), ("ipsi", -1)):
                k = int((a[:, e] == val).sum())
                rows.append(dict(state=state, epoch=e + 1, cue=cue, k=k, n=a.shape[0], prop=k / a.shape[0]))
    return pd.DataFrame(rows)


LOGISTIC_FORMULAS = {
    # (a) categorical epoch, cue-side, state and the cue-side by state interaction (claims file).
    "a": 'prop ~ C(cue, Treatment("contra")) + C(epoch) + state + C(cue, Treatment("contra")):state',
    # (b) numeric epoch with the full three-way factorial (claims file).
    "b": 'prop ~ C(cue, Treatment("contra")) * epoch * state',
}


def logistic_fit(side: str, reading: str):
    """Binomial GLM (logit) of the proportion significant, weighted by the number of neurons; cue-contra
    and before are the reference levels (claims file, fig4-logistic-same-side)."""
    import statsmodels.api as sm
    import statsmodels.formula.api as smf
    df = proportion_table(side)
    return smf.glm(LOGISTIC_FORMULAS[reading], df, family=sm.families.Binomial(), var_weights=df.n).fit()


def coef_table(fit) -> pd.DataFrame:
    return pd.DataFrame({"coef": fit.params, "tStat": fit.tvalues, "p": fit.pvalues})


def bootstrap_mean_skew(x: np.ndarray, rng: np.random.Generator, n_boot: int = 10000) -> dict:
    """Mean and sample (moment, biased) skewness, MATLAB's default, with 95% percentile intervals from
    10000 resamples with replacement (Methods, Data analysis, paragraph 9; claims file)."""
    x = np.asarray(x, float)
    idx = rng.integers(0, x.size, size=(n_boot, x.size))
    xb = x[idx]
    means = xb.mean(1)
    skews = stats.skew(xb, axis=1, bias=True)
    return dict(n=x.size, mean=x.mean(), mean_ci=np.percentile(means, [2.5, 97.5]),
                skew=stats.skew(x, bias=True), skew_ci=np.percentile(skews, [2.5, 97.5]))


def overlap(ci1, ci2) -> bool:
    return not (ci1[1] < ci2[0] or ci2[1] < ci1[0])


# --- correlations (figure4_panel*.mat, paper Figure 5) ---------------------------------------------

# Panel letters as in the paper's Figure 5 legend (A same-side before, B opposite-side before,
# C same-side during, D opposite-side during); panel D has no readme.
CORR_PANELS = {("same", "before"): "A", ("opposite", "before"): "B",
               ("same", "during"): "C", ("opposite", "during"): "D"}


def correlations(side: str, phase: str) -> np.ndarray:
    return mat(f"figure4_panel{CORR_PANELS[(side, phase)]}.mat")["data"][:, 0]


def pair_layout(x: np.ndarray, n_cond: int, penalty: float = 6.0, n_max: int = 60) -> tuple[float, list]:
    """Recover how the unlabelled correlation values are ordered. The hypothesis is that each session
    is a run of `n_cond` consecutive blocks (one per epoch and cue-side condition), each holding the
    session's N(N-1)/2 neuron pairs in the same order, so that a pair's values correlate across blocks.

    Returns the best score and the N of each session, by dynamic programming over every division of the
    file into such runs. A run's score is the profile log-likelihood gain of one shared correlation
    between blocks (values standardized and clipped at 3 SD) over none; `penalty` per run keeps chance
    runs out (a registry choice: shuffled values then score below 0, as the notebook shows). Neither the
    number of sessions nor of neurons is given to it, so both can be checked against the deposit."""
    y = np.clip((x - x.mean()) / x.std(), -3, 3)
    size = y.size // n_cond
    best, prev = np.full(size + 1, -np.inf), np.zeros(size + 1, int)
    best[0] = 0
    for o in range(size):
        for n_units in range(2, n_max + 1):
            n = n_units * (n_units - 1) // 2
            if o + n > size:
                break
            gain = 0.0
            if n >= 3:
                m = y[o * n_cond:(o + n) * n_cond].reshape(n_cond, n)
                m = m - m.mean(1, keepdims=True)
                v = (m * m).sum()
                r = np.clip(((m.sum(0) ** 2).sum() - v) / (n_cond - 1) / v, 0, 0.95)
                gain = -0.5 * n * ((n_cond - 1) * np.log(1 - r) + np.log(1 + (n_cond - 1) * r))
            if best[o] + gain - penalty > best[o + n]:
                best[o + n], prev[o + n] = best[o] + gain - penalty, n_units
    o, units = size, []
    while o:
        units.append(int(prev[o]))
        o -= prev[o] * (prev[o] - 1) // 2
    return float(best[size]), units[::-1]


def by_condition(x: np.ndarray, units: list, n_cond: int = 10) -> np.ndarray:
    """Conditions x pairs, given the neurons per session from `pair_layout`."""
    out, o = [], 0
    for n_units in units:
        n = n_units * (n_units - 1) // 2
        out.append(x[o:o + n_cond * n].reshape(n_cond, n))
        o += n_cond * n
    return np.concatenate(out, axis=1)


# Stable distribution (S0 parameterization). The density is computed on a grid of standardized values by
# inverting the characteristic function with an FFT and interpolated in log, a standard numerical method
# (the notebook compares it with scipy's levy_stable.pdf). It makes one maximum-likelihood fit take a few
# hundredths of a second, so the 10000 refits of the paper's test use the paper's estimator.
GRID, GRID_REFIT = (2 ** 13, 0.05), (2 ** 11, 0.1)
BIN_REFIT = 0.0005    # the refits use correlations binned at 0.0005 (under 1/100 of the width)


def stable_logpdf_grid(a: float, b: float, grid=GRID) -> np.ndarray:
    """Log density at (k - n/2) * dx for k = 0 .. n-1."""
    n, dx = grid
    t = 2 * np.pi * np.fft.rfftfreq(n, dx)
    phi = np.ones(t.size, complex)
    t = t[1:]
    if abs(a - 1) > 1e-6:
        phi[1:] = np.exp(-t ** a * (1 + 1j * b * np.tan(np.pi * a / 2) * (t ** (1 - a) - 1)))
    else:
        phi[1:] = np.exp(-t * (1 + 1j * b * 2 / np.pi * np.log(t)))
    return np.log(np.maximum(np.fft.fftshift(np.fft.irfft(np.conj(phi), n)) / dx, 1e-12))


def _stable_nll(theta, x, weights=None, grid=GRID) -> float:
    a, b, c, mu = theta
    if not (0.5 < a <= 2 and -1 <= b <= 1 and c > 0):
        return 1e12
    n, dx = grid
    z = (x - mu) / c / dx + n // 2
    if z.min() < 0 or z.max() >= n - 1:
        return 1e12
    lp, i = stable_logpdf_grid(a, b, grid), z.astype(int)
    v = lp[i] + (z - i) * (lp[i + 1] - lp[i]) - np.log(c)
    return -(v.sum() if weights is None else (v * weights).sum())


def stable_mle(x, start=None, weights=None, grid=GRID, tol=1e-5):
    """Maximum-likelihood stable fit (Methods, Data analysis, paragraph 10): scipy's result object, with
    x = (alpha, beta, c, mu), c the width, `success` the convergence flag and `fun` minus the log
    likelihood. `weights` are the counts of binned values; `tol` is the parameter tolerance, with c and mu
    in units of the starting width."""
    x = np.asarray(x, float)
    if start is None:
        q = np.percentile(x, [25, 50, 75])
        start = (1.8, 0.5, (q[2] - q[0]) / 2, q[1])
    start = np.asarray(start, float)
    unit = np.array([1, 1, start[2], start[2]])
    s0, steps = start / unit, np.diag([-0.05, 0.05 if start[1] < 0.9 else -0.05, 0.03, 0.03])
    r = minimize(lambda s: _stable_nll(s * unit, x, weights, grid), s0, method="Nelder-Mead",
                 options=dict(maxiter=800, xatol=tol, fatol=10 * tol, initial_simplex=np.vstack([s0, s0 + steps])))
    r.x = r.x * unit
    return r


def _refit(job) -> tuple[float, bool]:
    centers, counts, start = job
    k = counts > 0
    r = stable_mle(centers[k], start, counts[k], GRID_REFIT, 1e-3)
    return r.x[2], bool(r.success)


def width_refits(xb, xd, start_b, start_d, seed: int, n_boot: int, pool) -> dict:
    """Refitted widths c under both readings of the paper's bootstrap test (claims file,
    fig5-same-side-correlations-narrow): "shuffle" permutes the before and during labels of the pooled
    values, "before" and "during" resample each phase with replacement."""
    lo = np.floor(min(xb.min(), xd.min()) / BIN_REFIT)
    ib, id_ = (np.floor(x / BIN_REFIT).astype(int) - int(lo) for x in (xb, xd))
    n_bins = max(ib.max(), id_.max()) + 1
    centers = (np.arange(n_bins) + lo + 0.5) * BIN_REFIT
    both, mid = np.concatenate([ib, id_]), (np.asarray(start_b) + np.asarray(start_d)) / 2
    rng_b, rng_p = np.random.default_rng(seed), np.random.default_rng(seed + 1)

    def jobs():
        yield centers, np.bincount(ib, minlength=n_bins), start_b
        yield centers, np.bincount(id_, minlength=n_bins), start_d
        for _ in range(n_boot):
            yield centers, np.bincount(ib[rng_b.integers(0, ib.size, ib.size)], minlength=n_bins), start_b
            yield centers, np.bincount(id_[rng_b.integers(0, id_.size, id_.size)], minlength=n_bins), start_d
            p = rng_p.permutation(both)
            yield centers, np.bincount(p[:ib.size], minlength=n_bins), mid
            yield centers, np.bincount(p[ib.size:], minlength=n_bins), mid

    r = np.array(list(pool.map(_refit, jobs(), chunksize=100)))
    c = r[2:, 0].reshape(n_boot, 4)
    return dict(observed=r[:2, 0], before=c[:, 0], during=c[:, 1], shuffle=c[:, 3] - c[:, 2],
                failed=int((r[:, 1] == 0).sum()))


# --- classifier (figure5_panel*.mat, paper Figure 6) ------------------------------------------------

# Per-session category rates (10 true classes x sessions x [correct, epoch error, cue-side error]).
# The readmes give panels F, G, H for same-side before, during and difference, and L, M, N for
# opposite-side; the files' shapes and the stored differences (H = L - F, N = M - G) show that G and L
# are swapped: L holds same-side during (9 sessions) and G opposite-side before (4 sessions).
CLASS_PANELS_AS_LABELLED = {("same", "before"): "F", ("same", "during"): "G", ("same", "diff"): "H",
                            ("opposite", "before"): "L", ("opposite", "during"): "M", ("opposite", "diff"): "N"}
CLASS_PANELS = {("same", "before"): "F", ("same", "during"): "L", ("same", "diff"): "H",
                ("opposite", "before"): "G", ("opposite", "during"): "M", ("opposite", "diff"): "N"}
CONFUSION_PANELS = {("same", "before"): "C", ("same", "during"): "D", ("same", "diff"): "E",
                    ("opposite", "before"): "I", ("opposite", "during"): "J", ("opposite", "diff"): "K"}
CATEGORIES = ["correct", "epoch_error", "cue_side_error"]


def class_rates(side: str, phase: str) -> np.ndarray:
    return mat(f"figure5_panel{CLASS_PANELS[(side, phase)]}.mat")["data"]


def confusion(side: str, phase: str) -> np.ndarray:
    return mat(f"figure5_panel{CONFUSION_PANELS[(side, phase)]}.mat")["data"]


def class_frame(side: str) -> pd.DataFrame:
    rows = []
    for state, phase in ((0, "before"), (1, "during")):
        x = class_rates(side, phase)
        for cls in range(10):
            for s in range(x.shape[1]):
                for j, cat in enumerate(CATEGORIES):
                    rows.append(dict(state=state, cls=cls + 1, session=s + 1, cat=cat, rate=x[cls, s, j]))
    return pd.DataFrame(rows)


def _denominator(rates: np.ndarray, n_max: int = 700) -> int:
    """The smallest whole number that turns all the given rates into whole numbers of vectors."""
    m = np.arange(1, n_max + 1)
    v = m[:, None] * rates[None]
    return int(m[np.argmax((np.abs(v - np.round(v)) < 1e-7).all(1))])


def class_sizes(side: str, phase: str) -> tuple[np.ndarray, list]:
    """The number of classified vectors behind each per-session rate (true classes x sessions), which the
    deposit does not state. Returns the sizes and, per class, how many combinations fit exactly.

    Each rate is a count over a whole number of vectors, so the size is a multiple of the rates' common
    denominator. The aggregated confusion matrix pools the same vectors over sessions, so the sizes of a
    class must also give its pooled correct and epoch-error rates exactly. Multiples are searched near the
    largest denominator of the session's epochs 1 to 4 on that cue side, or near twice it (within a factor
    exp(0.3), and exp(0.45) for epoch 5, which fewer trials reach). Where several combinations fit, the one
    nearest to that size is taken. The search limits are a registry choice; the notebook checks the result
    against the four totals the Methods print (Data analysis, paragraph 13)."""
    x, m = class_rates(side, phase), confusion(side, phase)
    n_s = x.shape[1]
    d = np.array([[_denominator(x[c, s]) for s in range(n_s)] for c in range(10)])
    top = np.array([d[c // 5 * 5:c // 5 * 5 + 4].max(0) for c in range(10)])
    out, n_fit = np.zeros_like(d), []
    for c in range(10):
        own = slice(c // 5 * 5, c // 5 * 5 + 5)
        pooled = np.array([m[c, c], m[own, c].sum() - m[c, c]])
        cand, cost = [], []
        for s in range(n_s):
            v = d[c, s] * np.arange(1, 700 // d[c, s] + 1)
            once, twice = np.abs(np.log(v / top[c, s])), np.abs(np.log(v / top[c, s] / 2))
            keep = np.minimum(once, twice) < (0.45 if c % 5 == 4 else 0.3)
            cand.append(v[keep])
            cost.append(np.minimum(once, twice + 0.05)[keep] ** 2)

        def combine(sessions):
            """Every combination of sizes of some sessions: distance from the pooled rates, sizes, cost."""
            tot, pick, sc = np.zeros((1, 2)), np.zeros((1, 0), int), np.zeros(1)
            for s in sessions:
                v = cand[s]
                tot = (tot[:, None] + (v[:, None] * (x[c, s, :2] - pooled))[None]).reshape(-1, 2)
                pick = np.concatenate([np.repeat(pick, len(v), 0), np.tile(v, len(pick))[:, None]], 1)
                sc = (sc[:, None] + cost[s][None]).ravel()
            return tot, pick, sc

        # Two halves of the sessions are combined apart and matched, to keep the search small.
        order = np.argsort([-len(v) for v in cand])
        a, b = order[::2], order[1::2]
        (ta, pa, sa), (tb, pb, sb) = combine(a), combine(b)
        o = np.argsort(tb[:, 0])
        tb, pb, sb = tb[o], pb[o], sb[o]
        lo, hi = np.searchsorted(tb[:, 0], -ta[:, 0] - 1e-6), np.searchsorted(tb[:, 0], -ta[:, 0] + 1e-6)
        pairs = [(i, j) for i in np.flatnonzero(hi > lo) for j in range(lo[i], hi[i]) if abs(ta[i, 1] + tb[j, 1]) < 1e-6]
        n_fit.append(len(pairs))
        if pairs:
            i, j = min(pairs, key=lambda q: sa[q[0]] + sb[q[1]])
            out[c, a], out[c, b] = pa[i], pb[j]
    return out, n_fit


def class_logistic(side: str, ref: str = "correct", interaction: bool = True, sizes: dict | None = None,
                   scaled: bool = False):
    """Logistic regression on rates with state, session, outcome category and true epoch index as
    categorical predictors (Results, Changes in classifier performance, paragraph 4), and the state by
    category interaction the Results read. The rates are fit as binomial proportions of one trial each,
    as MATLAB's fitglm does for a proportion response with no binomial size; the paper does not give the
    size, so this is an assumption, stated in the record and the notebook. As a variant, `sizes` (phase ->
    class_sizes) gives the numbers of classified vectors as binomial sizes, and `scaled` widens the standard
    errors by the Pearson dispersion, for rates that vary between sessions more than binomial counts do."""
    import statsmodels.api as sm
    import statsmodels.formula.api as smf
    df = class_frame(side)
    cat = f'C(cat, Treatment("{ref}"))'
    f = f"rate ~ state + {cat} + C(session) + C(cls)" + (f" + state:{cat}" if interaction else "")
    w = None
    if sizes is not None:
        w = np.array([sizes["during" if r.state else "before"][r.cls - 1, r.session - 1] for r in df.itertuples()], float)
    return smf.glm(f, df, family=sm.families.Binomial(), var_weights=w).fit(scale="X2" if scaled else None)
