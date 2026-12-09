"""Loading and window measures for the fiber photometry data the paper deposited on GitHub.

Sylwestrak, Jo et al. (2022), Cell 185, 3568-3587, doi:10.1016/j.cell.2022.08.019. The
processed photometry of Figures 2 to 4 is in github.com/SylwestrakLab/HbRewardCellTypes at
commit `COMMIT` (folder FP), with the figure code read for this attempt. Each .mat file holds a
struct array `T`, one element per session: `subject`, `outcome` per trial (1 correct, 2
incorrect, 3 omitted, 4 premature), `rewardDur` (in the withheld reward task 0 light and no
reward, 1 light and reward, 2 no light and no reward, 3 no light and reward; the repository's
README), `rewLat` (nose poke to reward port entry), and per behavioural sync (`Start`, `Cue`,
`Poke`, `Reward`, `HeadIn`) a trials x 284 matrix of z scores and, with `_df`, of %dF/F, from 7 s
before to 7 s after the sync. Files are read into memory from the repository at the pinned
commit; nothing is written to disk.

Where the parameters come from:

- `SR = 1017 / 50` samples per second and `TIME_WIN = 7` s, as every figure script sets them.
- Windows: `window(a, b)` gives the samples MATLAB's `round((TIME_WIN + a) * sr):round((TIME_WIN + b)
  * sr)` selects (1-based, both ends included), the indexing of Fig2_FPplots.m, Fig3_FPplots.m and
  Fig3_TacLHB_FPplots.m; `window_vec(a, b)` gives Fig4_FPplots.m's
  `round((TIME_WIN + a) * sr:(TIME_WIN + b) * sr)`, which rounds each element of the range.
- Per-mouse traces: the trials of all a mouse's sessions are pooled and averaged (`vertcat` then
  `nanmean`, Fig2_FPplots.m and Fig3_FPplots.m). Fig2_FPplots.m drops the Reward sync for
  non-correct outcomes, the Cue sync for premature trials and the HeadIn sync for correct trials.
- `convert_old` reproduces utils/convertoldMPCstruct.m for the files that keep their traces in
  `data.Zscore.<sync>.FP` with trial numbers in `data.Raw.<sync>.trialNumb` (z scores only;
  their %dF/F is not needed here).
"""

from __future__ import annotations

import io

import numpy as np
import pandas as pd
import requests
import scipy.io as sio

COMMIT = "a4e5ad1ca37fd33f1c3c2cdc993e9cef8e68f442"
RAW = f"https://raw.githubusercontent.com/SylwestrakLab/HbRewardCellTypes/{COMMIT}/FP"
SR = 1017 / 50
TIME_WIN = 7

STANDARD = {"Th": "Th6", "Tac1": "Tac6", "ChAT": "chat6", "Calb1": "calb6", "LHb": "LHbCombo6",
            "Tac1 LHb": "Int-LHb26"}
WITHHELD = {"Th": "ThRewLight", "Tac1": "TacRewLight", "ChAT": "chatRewLight", "Calb1": "calbRewLight",
            "LHb": "LHbCombo10", "Tac1 LHb": "Int-LHb27", "Tac1 LHb (2 mice)": "TacLHbRewLight"}
REWARD_TYPES = {1: "L+R", 0: "L+NoR", 2: "NoL+NoR", 3: "NoL+R"}


def load(folder: str, name: str) -> list:
    r = requests.get(f"{RAW}/{folder}/{name}.mat", timeout=300)
    r.raise_for_status()
    m = sio.loadmat(io.BytesIO(r.content), squeeze_me=True, struct_as_record=False)
    return list(np.atleast_1d(m["T"]))


def window(a: float, b: float) -> slice:
    """0-based slice of round((7 + a) * sr):round((7 + b) * sr), 1-based and inclusive."""
    return slice(int(np.floor((TIME_WIN + a) * SR + 0.5)) - 1, int(np.floor((TIME_WIN + b) * SR + 0.5)))


def window_vec(a: float, b: float) -> np.ndarray:
    """0-based indices of round((7 + a) * sr:(7 + b) * sr) (Fig4_FPplots.m)."""
    v = np.arange((TIME_WIN + a) * SR, (TIME_WIN + b) * SR + 1e-9, 1.0)
    return np.floor(v + 0.5).astype(int) - 1


def field(t, name, n=None):
    v = np.atleast_1d(getattr(t, name)).astype(float)
    return v if n is None else v[:n]


def session_trials(t) -> int:
    return int(min(int(t.ntrials), len(np.atleast_1d(t.outcome))))


def convert_old(t, sync: str) -> np.ndarray:
    """z-score traces trials x 284 from data.Zscore.<sync>.FP (convertoldMPCstruct.m)."""
    n = session_trials(t)
    out = np.full((n, 284), np.nan)
    fp = [np.atleast_2d(x) for x in np.atleast_1d(getattr(t.data.Zscore, sync).FP) if np.size(x)]
    idx = [np.atleast_1d(x) for x in np.atleast_1d(getattr(t.data.Raw, sync).trialNumb) if np.size(x)]
    if not fp:
        return out
    z = np.hstack(fp)
    ids = np.concatenate(idx).astype(int)
    for j, k in enumerate(ids):
        if k - 1 < n and j < z.shape[1]:
            out[k - 1] = z[:, j]
    return out


def traces(T: list, sync: str, df: bool) -> list[np.ndarray]:
    key = sync + ("_df" if df else "")
    out = []
    for t in T:
        n = session_trials(t)
        if hasattr(t, key):
            out.append(np.atleast_2d(getattr(t, key))[:n])
        else:
            out.append(convert_old(t, sync))
    return out


def per_mouse(T: list, sync: str, df: bool, select) -> dict[str, np.ndarray]:
    """Mean trace per mouse over the pooled trials of its sessions that `select(t, n)` keeps."""
    tr = traces(T, sync, df)
    by = {}
    for t, x in zip(T, tr):
        n = session_trials(t)
        keep = select(t, n)[: len(x)]
        by.setdefault(str(t.subject), []).append(x[: len(keep)][keep])
    return {m: np.nanmean(np.vstack(v), axis=0) if sum(len(a) for a in v) else np.full(284, np.nan)
            for m, v in sorted(by.items())}


def outcome_is(o):
    return lambda t, n: field(t, "outcome", n) == o


def reward_type_is(r, o=1):
    def f(t, n):
        rd = field(t, "rewardDur") if np.size(getattr(t, "rewardDur")) else np.full(n, np.nan)
        rd = rd[:n] if len(rd) >= n else np.concatenate([rd, np.full(n - len(rd), np.nan)])
        return (field(t, "outcome", n) == o) & (rd == r)
    return f


def wmean(trace: np.ndarray, w) -> float:
    return float(np.nanmean(trace[w]))
