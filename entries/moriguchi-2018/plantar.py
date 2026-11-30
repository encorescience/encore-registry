"""Loading and measures for PhysioNet "Modulation of Plantar Pressure and Muscle During Gait".

Moriguchi et al. (2018), PLoS ONE 13(5): e0195309, doi:10.1371/journal.pone.0195309. The data
are PhysioNet project `plantar`, version 1.0.0 (doi:10.13026/c20q1q), the only published version.
Files are read from https://physionet.org/files/plantar/1.0.0/ into memory, and each is checked
against the version's SHA256SUMS.txt; nothing is written to disk.

The project holds three kinds of files (project page, "Files"):

- `P_<id>_<pre|post><n>.txt`: one 10 m walk. For each foot area (rear foot, midfoot, forefoot,
  total plantar surface) one row per contact: Start, End, Contact duration (s), Peak pressure
  (kPa) and Pressure time integral (kPa s). The areas and the PP and PTI were computed by the
  authors, so the region boundaries (claims header, O3) and the PTI definition (O4) are the
  authors' own and are taken as they are.
- `E_<id>_<pre|post><n>.txt`: raw EMG of the right tibialis anterior and gastrocnemius medialis
  at 1000 Hz for one walk. No heel strike or foot switch channel and no maximum isometric
  contraction recordings are deposited.
- `Summary-sheet.txt`: per subject, age, height, weight, the gait parameters of Table 2
  (walking speed, number of steps, stride length, stance and swing time) before and after ES,
  and the ankle dorsiflexion ROM of Table 1.

Where the parameters come from:

- Gait events (Methods, Gait parameters): heel strike is the start of the rear foot contact,
  foot-flat runs from the start of the forefoot contact to the end of the rear foot contact,
  toe-off is the end of the forefoot contact. So HS-FF = fore start - rear start,
  FF = rear end - fore start, FF-TO = fore end - rear end, rear contact = HS-FF + FF and
  forefoot contact = FF + FF-TO. The P files' Start and End are defined in the same words on
  the project page.
- Which contacts (claims header, O2): `CYCLE_READINGS`. "middle" is the one contact at the
  middle of the walk (index n // 2 of the total-surface contacts); "complete" is the mean over
  all contacts except the first and the last of the walk, which are cut by the start of the
  recording (many start at 0.00 s) or are the stopping step; "all" (a variant) uses every
  contact as deposited. The paper says "calculated per one gait cycle, and the average of four
  trials" (Methods, Plantar pressure measurement).
- Contacts of the rear foot and forefoot are paired with a total-surface contact by time
  overlap. A standard choice that cannot change a result, as contacts of one foot are about a
  second apart.
- Duplicated and inconsistent files (`file_problems`): a total-surface contact's peak pressure
  must equal the peak pressure of one of the area contacts it overlaps, since the total surface
  is the union of the areas. Files where fewer than half of the total-surface contacts pass are
  flagged as inconsistent (a choice; the notebook prints every file's fraction: the flagged files
  have 0 or 2 of 7 passing, every other file 75 to 100%). Area tables that are identical between
  two files are flagged as duplicated. The cleaned reading drops both. A milder reading drops
  only the walks deposited under two subjects (`DUPLICATE_SUBJECT_WALKS`).
- Stance time is HS to TO (rear foot start to forefoot end) and swing time is TO to the next HS
  (claims file, table2-gait-parameters-unchanged criterion, from the event definitions in
  Methods, Gait parameters), to compare with the Summary sheet's values.
- EMG onsets without heel strike (`gm_onset_in_ta`): the paper's threshold is 10% of the
  per-cycle maximum of the RMS envelope (Electromyography). With no heel strike to cut cycles,
  the threshold here is a fraction of the walk's 99th percentile of the envelope (a choice; the
  notebook shows 5, 10 and 20%). A GM onset is an upward crossing of its threshold that stays
  above for 100 ms after at least 100 ms below (a choice).
"""

from __future__ import annotations

import hashlib
import io
import re
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
from scipy import stats

SLUG = "plantar"
VERSION = "1.0.0"
DOI = "10.13026/c20q1q"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"
REGIONS = ["rear", "mid", "fore", "total"]
CYCLE_READINGS = ["middle", "complete", "all"]
PP_MATCH_MIN = 0.5  # fraction of total-surface contacts whose PP matches an area; see docstring
# Subject 007's post-ES and subject 009's pre-ES walks are the same files (notebook,
# finding-duplicate-subjects); which subject they belong to cannot be told, so both are dropped.
DUPLICATE_SUBJECT_WALKS = frozenset({f"P_007_post{i}.txt" for i in range(1, 5)}
                                    | {f"P_009_pre{i}.txt" for i in range(1, 5)})


def read_bytes(path: str) -> bytes:
    with fsspec.open(BASE + path, "rb", block_size=2**20) as f:
        return f.read()


def checksums() -> tuple[str, dict[str, str]]:
    """The version's SHA256SUMS.txt: its own SHA-256 and {path: sha256}."""
    raw = read_bytes("SHA256SUMS.txt")
    sums = {}
    for line in raw.decode().splitlines():
        if line.strip():
            digest, path = line.split(maxsplit=1)
            sums[path.strip()] = digest
    return hashlib.sha256(raw).hexdigest(), sums


def read_checked(paths, sums, workers=8) -> dict[str, bytes]:
    """Read files whole, checking each against SHA256SUMS.txt."""
    def one(p):
        data = read_bytes(p)
        if hashlib.sha256(data).hexdigest() != sums[p]:
            raise ValueError(f"SHA-256 mismatch for {p}")
        return p, data
    with ThreadPoolExecutor(workers) as ex:
        return dict(ex.map(one, paths))


def parse_name(path: str):
    """P_001_pre1.txt -> ('P', '001', 'pre', 1)."""
    m = re.match(r"^([PE])_(\d{3})_(pre|post)(\d)\.txt$", path)
    return m.group(1), m.group(2), m.group(3), int(m.group(4))


def canon_region(label: str) -> str:
    """Area labels as deposited ('Fore  foot', 'Forefoot', 'Total plantar surafce', ...)."""
    s = re.sub(r"\s+", "", label).lower()
    if s.startswith("total"):
        return "total"
    return {"rearfoot": "rear", "midfoot": "mid", "forefoot": "fore"}[s]


def parse_pressure(data: bytes) -> pd.DataFrame:
    """One P file as rows (label, region, k, start, end, dur, pp, pti)."""
    rows, label = [], None
    for line in data.decode("latin1").splitlines():
        cells = line.rstrip("\r\n").split("\t")
        first = cells[0].strip()
        if not first:
            continue
        if not re.match(r"^-?[0-9.]", first):
            if first != "Start":
                label, k = first, 0
            continue
        rows.append([label, canon_region(label), k] + [float(x) for x in cells[:5]])
        k += 1
    return pd.DataFrame(rows, columns=["label", "region", "k", "start", "end", "dur", "pp", "pti"])


def parse_emg(data: bytes) -> pd.DataFrame:
    """One E file. A few Time cells hold "]" in place of a number; they are read as NaN (the
    samples are 1 ms apart, so the analysis uses the row index where it needs time)."""
    e = pd.read_csv(io.BytesIO(data), sep="\t", encoding="latin1")
    e[e.columns[0]] = pd.to_numeric(e[e.columns[0]], errors="coerce")
    return e


def parse_summary(data: bytes) -> pd.DataFrame:
    """Summary-sheet.txt; its header is the row that starts with 'Subject ID'."""
    lines = data.decode("latin1").splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("Subject ID"))
    df = pd.read_csv(io.StringIO("\n".join(lines[start:])), sep="\t", na_values=["NAN"])
    df = df.dropna(axis=1, how="all")
    df["subject"] = df["Subject ID"].str.extract(r"(\d{3})")[0]
    return df


def pp_match_fraction(p: pd.DataFrame) -> float:
    """Fraction of total-surface contacts whose PP equals the PP of an overlapping area contact."""
    tot = p[p.region == "total"]
    areas = p[p.region != "total"]
    ok = 0
    for _, t in tot.iterrows():
        ov = areas[(areas.start < t.end) & (areas.end > t.start)]
        ok += bool((np.abs(ov.pp - t.pp) < 0.05).any())
    return ok / len(tot) if len(tot) else np.nan


def identical_tables(P: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """Pairs of files with an identical table for some area (start, end, PP, PTI)."""
    keys = sorted(P)
    rows = []
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            same = []
            for r in REGIONS:
                A = P[a].loc[P[a].region == r, ["start", "end", "pp", "pti"]].values
                B = P[b].loc[P[b].region == r, ["start", "end", "pp", "pti"]].values
                same.append(len(A) > 0 and A.shape == B.shape and np.allclose(A, B))
            if any(same):
                rows.append([a, b] + same)
    return pd.DataFrame(rows, columns=["file_a", "file_b"] + REGIONS)


def file_problems(P: dict[str, pd.DataFrame]) -> tuple[pd.DataFrame, set]:
    """The per-file PP-match fraction, and the set of files the cleaned reading drops."""
    frac = pd.Series({k: pp_match_fraction(v) for k, v in P.items()}, name="pp_match")
    ident = identical_tables(P)
    drop = set(frac[frac < PP_MATCH_MIN].index) | set(ident.file_a) | set(ident.file_b)
    return frac.to_frame(), drop


def steps(p: pd.DataFrame) -> pd.DataFrame:
    """One row per total-surface contact, with each area's contact paired by overlap."""
    tot = p[p.region == "total"].sort_values("start").reset_index(drop=True)
    out = []
    for i, t in tot.iterrows():
        row = {"k": i, "n": len(tot), "t_start": t.start, "t_end": t.end,
               "total_pp": t.pp, "total_pti": t.pti, "total_dur": t.dur}
        for r in ["rear", "mid", "fore"]:
            a = p[(p.region == r) & (p.start < t.end) & (p.end > t.start)]
            if len(a) == 1:
                a = a.iloc[0]
                row.update({f"{r}_pp": a.pp, f"{r}_pti": a.pti, f"{r}_start": a.start,
                            f"{r}_end": a.end, f"{r}_dur": a.dur})
            else:
                row.update({f"{r}_{c}": np.nan for c in ["pp", "pti", "start", "end", "dur"]})
        out.append(row)
    s = pd.DataFrame(out)
    s["hs_ff"] = s.fore_start - s.rear_start
    s["ff"] = s.rear_end - s.fore_start
    s["ff_to"] = s.fore_end - s.rear_end
    s["rear_contact"] = s.hs_ff + s.ff
    s["fore_contact"] = s.ff + s.ff_to
    s["stance"] = s.fore_end - s.rear_start
    s["swing"] = s.rear_start.shift(-1) - s.fore_end
    return s


def select_cycles(s: pd.DataFrame, reading: str) -> pd.DataFrame:
    """Contacts of one walk under a reading of O2 (see the module docstring)."""
    if reading == "middle":
        return s.iloc[[len(s) // 2]]
    if reading == "complete":
        return s.iloc[1:-1]
    if reading == "all":
        return s
    raise ValueError(reading)


DURATIONS = ["hs_ff", "ff", "ff_to", "rear_contact", "fore_contact"]
MEASURES = [f"{r}_{m}" for r in REGIONS for m in ["pp", "pti"]] + DURATIONS + ["stance", "swing"]


def trial_means(P: dict[str, pd.DataFrame], reading: str, drop=frozenset()) -> pd.DataFrame:
    """Per walk, the mean of each measure over the contacts a reading selects.

    Durations are also given as a percentage of the stance time of the same contact
    (claims header, O9), with the suffix `_pct`.
    """
    rows = []
    for path, p in sorted(P.items()):
        if path in drop:
            continue
        _, subj, cond, trial = parse_name(path)
        s = select_cycles(steps(p), reading).copy()
        for d in DURATIONS:
            s[d + "_pct"] = 100 * s[d] / s.stance
        row = {"file": path, "subject": subj, "cond": cond, "trial": trial, "n_contacts": len(s)}
        row.update(s[MEASURES + [d + "_pct" for d in DURATIONS]].mean().to_dict())
        rows.append(row)
    return pd.DataFrame(rows)


def subject_means(trials: pd.DataFrame) -> pd.DataFrame:
    """Average over the walks of each subject and condition, then pair pre with post."""
    cols = [c for c in trials.columns if c not in ("file", "subject", "cond", "trial")]
    m = trials.groupby(["subject", "cond"])[cols].mean().unstack("cond")
    return m.dropna(how="any", subset=[(c, k) for c in ["total_pp"] for k in ["pre", "post"]])


def paired(pre, post) -> dict:
    """Paired t-test and Wilcoxon signed-rank test, with Shapiro-Wilk on the differences
    (claims header, O5). `o5_p` is the variant of O5: the t-test when Shapiro-Wilk gives
    P >= 0.05, the Wilcoxon test otherwise."""
    pre, post = np.asarray(pre, float), np.asarray(post, float)
    ok = ~(np.isnan(pre) | np.isnan(post))
    pre, post = pre[ok], post[ok]
    d = post - pre
    out = {
        "n": int(ok.sum()),
        "pre_mean": pre.mean(), "pre_sd": pre.std(ddof=1),
        "post_mean": post.mean(), "post_sd": post.std(ddof=1),
        "pre_median": np.median(pre), "post_median": np.median(post),
        "mean_diff": d.mean(),
        "t_p": stats.ttest_rel(post, pre).pvalue,
        "wilcoxon_p": stats.wilcoxon(post, pre).pvalue if np.any(d != 0) else 1.0,
        "shapiro_p": stats.shapiro(d).pvalue if len(d) >= 3 else np.nan,
    }
    out["o5_p"] = out["t_p"] if out["shapiro_p"] >= 0.05 else out["wilcoxon_p"]
    return out


def emg_envelope(x: np.ndarray, window: int = 50) -> np.ndarray:
    """RMS over a moving 50-sample (50 ms at 1000 Hz) window, after removing the mean
    (Methods, Electromyography; filtering and step are a standard choice, claims header O6)."""
    x = x - x.mean()
    return np.sqrt(np.convolve(x**2, np.ones(window) / window, mode="same"))


def stance_lag_scan(emg: pd.DataFrame, p: pd.DataFrame, lags=np.arange(-6, 6.001, 0.02)):
    """Mean GM and TA RMS inside the total-surface contacts of the P file, shifted by each lag,
    relative to the walk's mean. A shared clock would put the GM maximum near lag 0."""
    t = np.arange(len(emg)) / 1000.0
    ta = emg_envelope(emg.iloc[:, 1].to_numpy())
    gm = emg_envelope(emg.iloc[:, 2].to_numpy())
    tot = p[p.region == "total"][["start", "end"]].to_numpy()
    rows = []
    for lag in lags:
        inside = np.zeros(len(t), bool)
        for s, e in tot:
            inside |= (t >= s + lag) & (t < e + lag)
        if inside.sum() < 100 or (~inside).sum() < 100:
            continue
        rows.append((lag, gm[inside].mean() / gm.mean(), ta[inside].mean() / ta.mean()))
    return pd.DataFrame(rows, columns=["lag", "gm_ratio", "ta_ratio"])


def emg_period(emg: pd.DataFrame, lo=0.6, hi=2.0) -> float:
    """Stride period (s) of the GM envelope, from its autocorrelation, at 100 Hz."""
    g = emg_envelope(emg.iloc[:, 2].to_numpy())[::10]
    g = g - g.mean()
    ac = np.correlate(g, g, "full")[len(g) - 1:]
    i0, i1 = int(lo * 100), int(hi * 100)
    return (np.argmax(ac[i0:i1]) + i0) / 100


def lag_phase(emg: pd.DataFrame, p: pd.DataFrame) -> dict:
    """The lag of `stance_lag_scan` with the highest GM ratio within half a stride of 0, and that
    lag as a fraction of the stride (the phase). On a shared clock the GM, whose timing within
    stance is stable, would give about the same phase in every walk."""
    tot = p[p.region == "total"].sort_values("start")
    stride = np.diff(tot.start).mean()
    scan = stance_lag_scan(emg, p)
    at0 = scan.iloc[scan.lag.abs().argmin()]
    w = scan[scan.lag.abs() <= stride / 2]
    best = w.iloc[w.gm_ratio.argmax()]
    return {"emg_s": len(emg) / 1000, "p_first_start": tot.start.min(), "p_last_end": tot.end.max(),
            "stride": stride, "gm_ratio_lag0": at0.gm_ratio, "best_lag": best.lag,
            "gm_ratio_best": best.gm_ratio, "phase": best.lag / stride}


def onsets(env: np.ndarray, thr: float, min_on: int = 100, min_off: int = 100) -> np.ndarray:
    """Upward crossings of `thr` that stay above for `min_on` samples after `min_off` below."""
    above = env > thr
    up = np.flatnonzero(np.diff(above.astype(int)) == 1) + 1
    return np.array([j for j in up if j >= min_off and not above[j - min_off:j].any()
                     and above[j:j + min_on].all()], int)


def gm_onset_in_ta(emg: pd.DataFrame, frac: float = 0.1) -> dict:
    """GM onsets in one walk and the fraction that fall while TA is above its threshold, with
    the fraction of all samples where TA is above it (the reference for a random time)."""
    ta = emg_envelope(emg.iloc[:, 1].to_numpy())
    gm = emg_envelope(emg.iloc[:, 2].to_numpy())
    ta_on = ta > frac * np.percentile(ta, 99)
    on = onsets(gm, frac * np.percentile(gm, 99))
    return {"n_gm_onsets": len(on), "in_ta": ta_on[on].mean() if len(on) else np.nan,
            "ta_active": ta_on.mean()}
