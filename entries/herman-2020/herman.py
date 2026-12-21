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
#   more completed trials in 11 of 13 sessions, where the Methods (Neuronal recordings and
#   inactivation, paragraph 2) give 6 to 8 blocks before and 8 to 14 during; and because x / y on
#   foil changes is 0.7 to 1.0, which as a false-alarm rate is implausible.
# - "cue_swapped": column 3 is 1 for the cue outside the deficit area, x counts correct responses.
READINGS = ("as_labelled", "phase_swapped", "cue_swapped")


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
    x_is_release = reading == "as_labelled"
    rows = []
    for (s, ph, cc, chg), g in d.assign(ph=np.where(during, "during", "before"),
                                        cue=np.where(contra, "contra", "ipsi")).groupby(
            ["session", "ph", "cue", "cue_chg"]):
        r = g.iloc[0]
        if chg == 1:
            measure, k = "hit", r.x                       # releases on cued changes are hits
        else:
            measure = "fa"
            k = r.x if x_is_release else r.y - r.x       # false alarms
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


def _stable_nll(theta, x, n_grid=300):
    """Negative log-likelihood of a stable distribution (alpha, beta, c, mu), S0 parameterization. The
    density is evaluated on a grid of standardized values and interpolated in log, a standard numerical
    shortcut that cannot change the fit beyond the grid's precision."""
    from scipy.stats import levy_stable
    a, b, c, mu = theta
    if not (0.5 < a <= 2 and -1 <= b <= 1 and c > 0):
        return 1e12
    z = (x - mu) / c
    g = np.linspace(min(z.min(), -1) - 0.1, max(z.max(), 1) + 0.1, n_grid)
    levy_stable.parameterization = "S0"
    lp = np.log(np.maximum(levy_stable.pdf(g, a, b), 1e-300))
    return -(np.interp(z, g, lp) - np.log(c)).sum()


def stable_quantile_fit(x) -> np.ndarray:
    """McCulloch's quantile estimator (scipy's starting values for levy_stable): alpha, beta, c, mu.
    Fast; used for the 10000 bootstrap and shuffle refits, where 10000 maximum-likelihood fits do
    not fit the time limit (a deviation, stated in the record)."""
    from scipy.stats import levy_stable
    a, b, loc, c = levy_stable._fitstart(np.asarray(x, float))
    return np.array([a, b, c, loc])


def stable_mle(x) -> np.ndarray:
    """Maximum-likelihood stable fit (Methods, Data analysis, paragraph 10, fit by maximum likelihood),
    with one set of parameters for the pooled values (the deposit has no epoch or cue-side labels for
    them): alpha, beta, c (width), mu."""
    x = np.asarray(x, float)
    a0, b0, c0, _ = stable_quantile_fit(x)
    r = minimize(_stable_nll, [min(a0, 1.99), np.clip(b0, -0.99, 0.99), c0, np.median(x)], args=(x,),
                 method="Nelder-Mead", options=dict(maxiter=400, xatol=1e-4, fatol=1e-3))
    return r.x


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


def class_logistic(side: str, ref: str = "correct", interaction: bool = True):
    """Logistic regression on rates with state, session, outcome category and true epoch index as
    categorical predictors (Results, Changes in classifier performance, paragraph 4), and the state by
    category interaction the Results read. The rates are fit as binomial proportions of one trial each,
    as MATLAB's fitglm does for a proportion response with no binomial size; the paper does not give the
    size, so this is an assumption, stated in the record."""
    import statsmodels.api as sm
    import statsmodels.formula.api as smf
    df = class_frame(side)
    cat = f'C(cat, Treatment("{ref}"))'
    f = f"rate ~ state + {cat} + C(session) + C(cls)" + (f" + state:{cat}" if interaction else "")
    return smf.glm(f, df, family=sm.families.Binomial()).fit()
