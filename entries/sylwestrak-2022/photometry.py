"""Loading and measures for the fiber photometry data of Sylwestrak, Jo, Vesuna et al. (2022).

The processed photometry data of the paper's Figures 2 to 4 are not in DANDI:000302; the paper
links them with its figure code at github.com/SylwestrakLab/HbRewardCellTypes ("Photometry code",
Data and code availability). They are read here, in memory, from the repository at commit
a4e5ad1ca37fd33f1c3c2cdc993e9cef8e68f442 (the commit the claims file cites).

Each .mat file holds a struct array `T`, one element per session (the repository's README.md):
the trial outcome (1 correct, 2 incorrect, 3 omission, 4 premature), `rewardDur` (in the withheld
reward task 0 light and no reward, 1 light and reward, 2 no light and no reward, 3 no light and
reward), `rewLat` (nose poke to reward port entry), the subject, and for each behavioural sync
(Start, Cue, Poke, Reward, HeadIn) a trials x 284 matrix of the trace from 7 s before to 7 s after
the sync, z-scored (`<sync>`) and in dF/F (`<sync>_df`).

Where each parameter comes from (the figure scripts of the repository at the same commit):

- Sampling: sr = 1017 / 50 samples per second, 284 samples from -7 to 7 s (Fig2_FPplots.m). A
  window from a to b seconds is MATLAB `round((7 + a) * sr) : round((7 + b) * sr)`, inclusive,
  1-based (`win`), as the scripts index it.
- Per mouse, the mean trace over all trials of the selected kind pooled over the mouse's sessions
  (Fig2_FPplots.m, Fig3_FPplots.m).
- Figure 3 data go through convertoldMPCstruct.m, which rebuilds the sync matrices from the nested
  `data` struct (z-score from data.Zscore, dF/F as data.Raw / (pct(5) - 190) x 100) and takes
  `rewardDel` from `rewardDur` (`convert_old`).
- Figure 4: correct trials in session order, per mouse the mean over sessions of the nth correct
  trial (Fig4_FPplots.m), window 0 to 4 s after the reward sync (`round((7:11) * sr)` in the
  code, a vector rounding, `win_vec`).
- Repeated measures ANOVA (`rm_anova`): the legends give "Two-way ANOVA with repeated measures
  correction" (Figure 2) and "One-way ANOVA with repeated measures and FDR correction" (Figure 3),
  run in Prism (Fig3_FPplots.m: "Export Stats for Prism"). The uncorrected F test and the
  Greenhouse-Geisser corrected one (the sphericity correction Prism offers for repeated measures)
  are both computed. They differ only for factors with more than two levels.
- FDR after the ANOVA: the paper does not name the method. Benjamini-Hochberg (`bh`, as
  Fig2_FPplots.m uses through mafdr 'BHFDR' for Figure 2J and 2K) and the two-stage step-up method
  of Benjamini, Krieger and Yekutieli (`bky`, Prism's default FDR method) are both computed.
"""

from __future__ import annotations

import io
import itertools
import urllib.request

import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import stats
from statsmodels.stats.multitest import multipletests

REPO = "https://raw.githubusercontent.com/SylwestrakLab/HbRewardCellTypes"
COMMIT = "a4e5ad1ca37fd33f1c3c2cdc993e9cef8e68f442"
SR = 1017 / 50
TW = 7
SYNCS = ["Start", "Cue", "Poke", "Reward", "HeadIn"]


def _get(url: str, tries: int = 4) -> bytes:
    last = None
    for _ in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=300) as r:
                return r.read()
        except Exception as e:  # retried, then raised
            last = e
    raise last


def mround(x):
    """MATLAB round: halves away from zero."""
    x = np.asarray(x, float)
    return np.sign(x) * np.floor(np.abs(x) + 0.5)


def win(a: float, b: float) -> slice:
    """0-based slice of MATLAB round((7+a)*sr):round((7+b)*sr), inclusive."""
    i0 = int(mround((TW + a) * SR))
    i1 = int(mround((TW + b) * SR))
    return slice(i0 - 1, i1)


def win_vec(a: float, b: float) -> np.ndarray:
    """0-based indices of MATLAB round((7+a)*sr:(7+b)*sr) (rounding a vector), as Fig4_FPplots.m."""
    v = np.arange((TW + a) * SR, (TW + b) * SR + 1e-9, 1.0)
    return mround(v).astype(int) - 1


def time_axis() -> np.ndarray:
    """MATLAB linspace(-7, 7, 2*sr*7) has floor(2*sr*7) = 284 points."""
    return np.linspace(-TW, TW, int(np.floor(2 * SR * TW)))


def _f(t, name, default=None):
    return getattr(t, name) if name in t._fieldnames else default


def load(path: str) -> list:
    """The sessions of one .mat file of the repository (path below FP/), as mat_struct objects."""
    raw = _get(f"{REPO}/{COMMIT}/FP/{path}")
    m = sio.loadmat(io.BytesIO(raw), squeeze_me=True, struct_as_record=False, variable_names=["T"])
    return list(np.atleast_1d(m["T"]))


def sessions(path: str) -> list:
    """Sessions with the top-level sync matrices as the file stores them (Figures 2 and 4)."""
    out = []
    for t in load(path):
        s = dict(subject=str(t.subject), outcome=np.atleast_1d(t.outcome).astype(int),
                 rewardDur=np.atleast_1d(_f(t, "rewardDur", np.array([]))),
                 rewLat=np.atleast_1d(_f(t, "rewLat", np.array([]))).astype(float),
                 stage=np.atleast_1d(_f(t, "stage", np.array([]))).tolist(),
                 ntrials=int(t.ntrials))
        for k in SYNCS:
            for suffix in ("", "_df"):
                if k + suffix in t._fieldnames:
                    s[k + suffix] = np.atleast_2d(np.asarray(getattr(t, k + suffix), float))
        # trial numbers that have each sync in the nested data struct the top-level matrices come from
        s["nested"] = {}
        if "data" in t._fieldnames:
            for k in t.data.Raw._fieldnames:
                ic = [np.atleast_1d(c).astype(int) for c in np.atleast_1d(getattr(t.data.Raw, k).trialNumb) if np.size(c)]
                s["nested"][k] = np.concatenate(ic) if ic else np.array([], int)
        out.append(s)
    return out


def convert_old(path: str, stage=None) -> list:
    """convertoldMPCstruct.m: rebuild the sync matrices from the nested `data` struct."""
    out = []
    for t in load(path):
        outcome = np.atleast_1d(t.outcome).astype(int)
        n = min(int(t.ntrials), len(outcome))
        rd = _f(t, "rewardDur")
        if rd is None or np.size(rd) == 0:
            rd = _f(t, "rewardDel")
        rl = _f(t, "rewLat")
        if rl is None or np.size(rl) == 0:
            rl = _f(t, "rewardLat")
        st = np.atleast_1d(_f(t, "stage", np.array([]))).tolist() or ([stage] if stage is not None else [])
        s = dict(subject=str(t.subject), ntrials=n, outcome=outcome[:n],
                 rewardDel=np.atleast_1d(rd)[:n].astype(float), rewardLat=np.atleast_1d(rl)[:n].astype(float),
                 stage=st)
        pct = np.atleast_1d(t.pct)
        for k in SYNCS:
            zc = np.atleast_1d(getattr(t.data.Zscore, k).FP)
            rc = np.atleast_1d(getattr(t.data.Raw, k).FP)
            ic = np.atleast_1d(getattr(t.data.Raw, k).trialNumb)
            zs = [np.atleast_2d(c) for c in zc if np.size(c)]
            ncol = zs[0].shape[0] if zs else 284
            Z = np.full((n, ncol), np.nan)
            DF = np.full((n, ncol), np.nan)
            if zs:
                z = np.concatenate([np.asarray(c, float).reshape(ncol, -1) for c in zc if np.size(c)], axis=1)
                r = np.concatenate([np.asarray(c, float).reshape(ncol, -1) for c in rc if np.size(c)], axis=1)
                idx = np.concatenate([np.atleast_1d(c).astype(int) for c in ic if np.size(c)])
                r = r / (pct[4] - 190) * 100
                for j, ti in enumerate(idx):
                    if 1 <= ti <= n:
                        Z[ti - 1] = z[:, j]
                        DF[ti - 1] = r[:, j]
            s[k], s[k + "_df"] = Z, DF
        out.append(s)
    return out


def mouse_means(sess: list, sync: str, select, df: bool = True) -> dict:
    """Per subject, the mean trace over the selected trials of all its sessions.

    select(session) gives a boolean mask over the session's trials. Subjects with no selected
    trial are left out.
    """
    key = sync + ("_df" if df else "")
    out = {}
    for subj in sorted({s["subject"] for s in sess}):
        rows = []
        for s in sess:
            if s["subject"] != subj or key not in s:
                continue
            m = select(s)
            X = s[key][: len(m)][m[: len(s[key])]]
            rows.append(X)
        if rows:
            X = np.concatenate(rows)
            X = X[~np.all(np.isnan(X), axis=1)]
            if len(X):
                out[subj] = np.nanmean(X, axis=0)
    return out


def bh(p) -> np.ndarray:
    """Benjamini-Hochberg adjusted p-values (MATLAB mafdr with 'BHFDR')."""
    p = np.asarray(p, float)
    n = len(p)
    o = np.argsort(p)
    adj = np.empty(n)
    prev = 1.0
    for rank in range(n, 0, -1):
        i = o[rank - 1]
        prev = min(prev, p[i] * n / rank)
        adj[i] = prev
    return adj


def bky(p, q: float = 0.05) -> np.ndarray:
    """Two-stage step-up FDR of Benjamini, Krieger and Yekutieli (2006): True where significant at q."""
    return multipletests(np.asarray(p, float), alpha=q, method="fdr_tsbky")[0]


def rm_anova(df, dv: str, subject: str, within: list):
    """Repeated measures ANOVA on one value per subject and cell, with the Greenhouse-Geisser correction.

    Each effect is tested on its orthonormal contrasts of the cell means; epsilon is
    tr(S)^2 / (k tr(S^2)) for S the covariance of the k contrasts across subjects. Returns, per effect,
    F, the degrees of freedom, the uncorrected p, epsilon and the corrected p.
    """
    levels = [sorted(df[f].unique()) for f in within]
    wide = df.pivot_table(index=subject, columns=within, values=dv).dropna()
    cols = list(itertools.product(*levels))
    Y = wide[cols if len(within) > 1 else [c[0] for c in cols]].to_numpy()
    n = Y.shape[0]

    def helmert(a):
        C = np.zeros((a, a - 1))
        for j in range(1, a):
            C[:j, j - 1] = 1
            C[j, j - 1] = -j
        return C / np.linalg.norm(C, axis=0)

    rows = {}
    for r in range(1, len(within) + 1):
        for eff in itertools.combinations(range(len(within)), r):
            C = np.ones((1, 1))
            for i, lv in enumerate(levels):
                m = helmert(len(lv)) if i in eff else np.ones((len(lv), 1)) / np.sqrt(len(lv))
                C = np.kron(C, m)
            Z = Y @ C
            k = Z.shape[1]
            zm = Z.mean(0)
            ss_eff = n * (zm ** 2).sum()
            ss_err = ((Z - zm) ** 2).sum()
            d1, d2 = k, k * (n - 1)
            F = (ss_eff / d1) / (ss_err / d2)
            S = np.atleast_2d(np.cov(Z, rowvar=False))
            eps = min(1.0, np.trace(S) ** 2 / (k * np.trace(S @ S)))
            rows[":".join(within[i] for i in eff)] = dict(F=F, df1=d1, df2=d2, p=stats.f.sf(F, d1, d2), eps_gg=eps,
                                                         p_gg=stats.f.sf(F, eps * d1, eps * d2))
    return pd.DataFrame(rows).T


def holm_sidak(p) -> np.ndarray:
    """Holm-Sidak adjusted p-values over one family."""
    p = np.asarray(p, float)
    n = len(p)
    o = np.argsort(p)
    adj = np.empty(n)
    prev = 0.0
    for k, i in enumerate(o):
        a = 1 - (1 - p[i]) ** (n - k)
        prev = max(prev, a)
        adj[i] = min(prev, 1.0)
    return adj
