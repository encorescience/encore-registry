"""Loading and measures for DRYAD:8kprr4xpv, the data of Martinez et al. (2022), eLife, doi:10.7554/elife.74929.

The files of the pinned version are read in place, in memory, from the directory where the registry stages
Dryad files (docs/archives/dryad.md). Nothing is written.

What the deposit holds, and what was worked out here because no file describes it (each point is shown in the
notebook's data check):

- `NeuronsMatFiles.zip` has one .mat per sorted cluster, with trial-averaged, z-scored histograms and no spike
  times. `MiPSTH` (400 bins x 3 events) averages all port entries, `MiPSTH_TR`, `MiPSTH_TnR` and `MiPSTH_uTnR` the
  timely rewarded, timely unrewarded and premature 8-lick trials. The events are port entry, eighth lick, port exit.
- A bin is 80 ms (the known number of rewarded trials gives 0.0800 s), so 400 bins span 16 s on each side. Bin 200
  is labelled 0; the authors' own response matrix is reproduced with windows of these labels.
- `PSTHbyITI_*` (13 x 400 x 3) groups trials by the waiting time before the trial. Index 1 is below 451 ms and indices
  2 to 11 are the ten intervals of the Methods (0 and 12 are empty). `_entrada` is aligned to port entry and `_salida`
  to port exit. The last dimension is all trials (divided by the session's number of trials, and not by the
  interval's), 8-lick trials and other trials. In `PSTHbyITIp_*` only the 8-lick layer is grouped by the wait before
  the next trial; its other two layers are grouped by the trial's own wait (notebook, finding-iti-histograms).
- The neuron IDs of `Ephys_data_Revised.xlsx` are positions in the list of .mat files, and not the `Neuron ID` column
  of neuronID.xlsx, which counts 14 rows that have no file.

- The recordings of rat 31 number its sessions 1 to 6, and so do the second block of its waiting times and the names of its
  .mat files. They are sessions 11 to 16 of the session table (notebook, finding-rat31-sessions). `waits` returns the
  session table's numbers; `Units.meta` keeps the files' numbers in `session` and has the table's in `table_session`.

The authors' MATLAB scripts are not in the deposit. Dryad links them as related software, doi:10.5281/zenodo.5649232
(17 files, one version). They were read and not run. `code_histogram` follows histfinalITIdraft_SC.m and
seleccionsesion.m, which make the same histogram; the second finds its highest bin and sums areas.

Where the parameters come from:

- Windows, thresholds, waiting time intervals: Methods, "Neural recording and data analysis", as the claims file
  gives them. A window from a to b ms takes the bins labelled a to b, both included, as the authors' matrix does for
  port exit (-240 to +320 ms).
- Histograms of waiting time (100 ms bins, 4-bin span, peak 1): Methods, "Behavioral analysis".
- Logistic function: Methods, "Statistical analysis".
- Greenhouse-Geisser correction and Tukey's test with each pair's own SD and n - 1 degrees of freedom: the fractional
  degrees of freedom and the q(n - 1) the paper prints. Main effects with unequal groups use unweighted means
  (type III), a standard choice.
"""

from __future__ import annotations

import hashlib
import io
import re
import warnings
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import stats
from scipy.optimize import curve_fit

np.set_printoptions(legacy="1.25")     # lists print plain numbers, without their type

DATASET_ID, DATASET_VERSION = "8kprr4xpv", "196259"
ROOT = Path("/tmp") / "dryad" / DATASET_ID / DATASET_VERSION

BIN = 0.08                      # s
N_BINS, ZERO = 400, 200
INTERVALS = [(451, 1915), (1916, 2499), (2500, 3131), (3132, 3803), (3804, 4999), (5000, 6084), (6085, 8421),
             (8422, 12621), (12622, 22013), (22014, 1710755)]          # ms, Methods
ADULT_2_5 = (7, 11, 12, 19, 29)
ADOLESCENT = (21, 25, 26, 45, 47, 49)
ADULT_5 = (31, 33, 34)
ADULT_CUTOFF = (35, 37, 41)


def digests() -> pd.Series:
    return pd.Series({p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(ROOT.iterdir())})


def sheets(name: str, header=None) -> dict[str, pd.DataFrame]:
    return pd.read_excel(ROOT / name, sheet_name=None, header=header, engine="calamine")


def number(x):
    return pd.to_numeric(x, errors="coerce")


# ---------------------------------------------------------------- behaviour

def sessions(name: str = "Session_Data_Revised.xlsx") -> pd.DataFrame:
    """One row per training session, with trial counts by type and the shares computed from them."""
    raw = pd.read_excel(ROOT / name, sheet_name="Session data", header=None, engine="calamine", keep_default_na=False)
    h = raw.index[raw[0] == "Age"][0]
    d = raw.iloc[h + 1:].reset_index(drop=True)
    d.columns = [str(c) for c in raw.iloc[h]]
    d = d[number(d["Rat"]).notna()].copy()
    out = pd.DataFrame({"age": d["Age"], "lower": number(d["WT lower"]), "upper": number(d["WT upper"]),
                        "rat": number(d["Rat"]).astype(int), "session": number(d["Session"]).astype(int)})
    for k in (1, 2, 3, 4, 5, 6, 9, 10, 11):
        out[f"n{k}"] = number(d[f"Trial Type {k}"])
    out["minutes"] = number(d["Session time (min)"])
    out["reward_rate_listed"] = number(d["Rewards/min"])
    out["premature_pct_listed"] = number(d["Premature trials/ Total trials (%)"])
    out["label"] = d["Session type"].astype(str).str.strip()
    counts = out[[f"n{k}" for k in (1, 2, 3, 4, 5, 6, 9, 10, 11)]]
    out["total"] = counts.sum(axis=1)
    out = out[(out.session > 0) & (out.total > 0)].copy()        # rows numbered 0 are placeholders without trials
    timely, prem = out.n1 + out.n2 + out.n3, out.n4 + out.n5 + out.n6
    out["premature_pct"] = 100 * prem / out.total
    out["timely8_pct"] = 100 * (out.n1 + out.n2) / timely
    out["premature8_pct"] = 100 * out.n4 / prem
    out["correct_pct"] = 100 * (out.n1 + out.n2) / out.total
    out["reward_rate"] = out.n1 / out.minutes                    # rewards per minute of session, reading (a)
    out["prem_per_reward"] = prem / out.n1
    out["prem8_per_reward"] = out.n4 / out.n1
    return out.reset_index(drop=True)


# Two labels of the deposit contradict its other files (notebook, finding-stage-labels); None leaves a session out.
LABEL_FIXES = {(29, 1): "Early", (16, 16): None}


def stage_pairs(s: pd.DataFrame, rats, rule: str = "labels") -> pd.DataFrame:
    """Early and late sessions of each rat, paired in order (a standard choice; the paper does not say).

    rule: `labels` (the deposit's labels, with LABEL_FIXES), `labels as deposited`, or a rule of the paper:
    `80% of timely` / `80% of all` (Methods, two consecutive days) and `70% correct` (Results, three consecutive
    sessions), each followed by `, incl` (the sessions that meet the rule are late) or `, after`. For the rules the
    late stage runs from there to the last session, and early is as many sessions from the first day; where the two
    would overlap, both are cut to half of the rat's sessions."""
    rows = []
    for rat in rats:
        d = s[(s.rat == rat) & ~s.label.str.startswith("These")].sort_values("session")
        if rule.startswith("labels"):
            lab = {(r.rat, r.session): r.label for r in d.itertuples()}
            if rule == "labels":
                lab.update({k: v for k, v in LABEL_FIXES.items() if k in lab})
            early = [k[1] for k, v in lab.items() if v == "Early"]
            late = [k[1] for k, v in lab.items() if v == "Late"]
            n = min(len(early), len(late))
            early, late = early[:n], late[:n]
        else:
            d = d[d.label != "NA"]
            name, place = rule.split(", ")
            value, need, run = {"80% of timely": (d.timely8_pct, 80, 2), "80% of all": (d.correct_pct, 80, 2),
                                "70% correct": (d.correct_pct, 70, 3)}[name]
            ok = (value > need if run == 3 else value >= need).to_numpy()
            hit = [i for i in range(len(ok) - run + 1) if ok[i:i + run].all()]
            if not hit:
                continue
            start = hit[0] + (0 if place == "incl" else run)
            n = min(len(d) - start, len(d) // 2)
            early, late = d.session.tolist()[:n], d.session.tolist()[len(d) - n:]
        rows += [{"rat": rat, "early": e, "late": l} for e, l in zip(early, late)]
    return pd.DataFrame(rows, columns=["rat", "early", "late"])


RULES = ["labels", "labels as deposited"] + [f"{a}, {b}" for a in ("80% of timely", "80% of all", "70% correct")
                                              for b in ("incl", "after")]


def paired(s: pd.DataFrame, pairs: pd.DataFrame, column: str) -> np.ndarray:
    """n pairs x (early, late) of one column of the session table."""
    v = s.set_index(["rat", "session"])[column]
    return np.array([[v[(r.rat, r.early)], v[(r.rat, r.late)]] for r in pairs.itertuples()], float).reshape(-1, 2)


def measure(name: str) -> pd.DataFrame:
    """A sheet of session means (rat, session, trial type), with a `block` that numbers repeated rows."""
    d = sheets("Session_Data_Revised.xlsx")[name].iloc[1:, :6].copy()
    d.columns = ["mean", "sem", "n", "rat", "session", "type"]
    d = d.apply(number).dropna().astype({"rat": int, "session": int, "type": int})
    d["block"] = d.groupby(["rat", "session", "type"]).cumcount()
    return d.reset_index(drop=True)


def cells(m: pd.DataFrame, pairs: pd.DataFrame, types) -> np.ndarray:
    """n pairs x (early, late) x types of a measure sheet. `types` holds, per level, the type codes to accept."""
    v = m.set_index(["rat", "session", "type"])["mean"]

    def one(rat, ses, codes):
        for c in codes:
            if (rat, ses, c) in v.index:
                return float(v[(rat, ses, c)])
        return np.nan
    return np.array([[[one(r.rat, x, c) for c in types] for x in (r.early, r.late)] for r in pairs.itertuples()])


def waits(as_deposited: bool = False) -> pd.DataFrame:
    """Every trial of WT_Histograms.xlsx: type, waiting time (s), rat, session, training block, sheet. The second block of
    rat 31, numbered 1 to 6 in the file, gets the session table's numbers, 11 to 16, unless `as_deposited`."""
    out = []
    for name, d in sheets("WT_Histograms.xlsx", header=0).items():
        d = d.iloc[:, :5].apply(number)
        d.columns = ["type", "wait", "rat", "session", "block"]
        out.append(d.dropna(subset=["rat"]).assign(sheet=name))
    out = pd.concat(out, ignore_index=True)
    out["eight"] = out.type.isin([1, 2, 4, 9])
    out = out.astype({"rat": int, "session": int, "block": int})
    if not as_deposited:
        out.loc[(out.rat == 31) & (out.block == 2), "session"] += 10
    return out


def smooth(y, span: int = 4):
    return np.convolve(y, np.ones(span) / span, "same")


def wait_histogram(w, top: float = 12.0, span: int = 4):
    """Smoothed histogram of waiting times in 100 ms bins, peak 1. Returns bin centres and heights."""
    edges = np.arange(0, top + 0.05, 0.1)
    h = smooth(np.histogram(w, edges)[0].astype(float), span)
    return edges[:-1] + 0.05, h / h.max()


def code_histogram(w, top: float = 12.0, span: int = 4):
    """The histogram of waiting times as the authors' scripts make it: 100 ms bins centred on 0.5, 0.6 ... 30 s, of
    which the first and the last also take everything beyond them, divided by the highest bin (the last one left out),
    and then smoothed. Returns centres and heights, smoothed and not, without the first bin and up to `top`."""
    x = np.round(np.arange(0.5, 30.01, 0.1), 1)
    h = np.histogram(w, np.r_[-np.inf, (x[:-1] + x[1:]) / 2, np.inf])[0].astype(float)
    h = h / h[:-1].max()
    k = (x > 0.55) & (x < top)
    return x[k], smooth(h, span)[k], h[k]


def wait_share(w, eight, top: float = 12.0, span: int = 4):
    """Percentage of trials with 8 licks per 100 ms bin, from smoothed counts, peak 1."""
    edges = np.arange(0, top + 0.05, 0.1)
    a = smooth(np.histogram(w[eight], edges)[0].astype(float), span)
    b = smooth(np.histogram(w, edges)[0].astype(float), span)
    p = np.where(b > 0, a / np.maximum(b, 1e-9), np.nan)
    return edges[:-1] + 0.05, p / np.nanmax(p)


def between(x, y, lo, hi) -> float:
    return float(np.nanmean(y[(x > lo) & (x < hi)]))


def curves(which: int) -> tuple[np.ndarray, pd.DataFrame]:
    """The deposited cumulative curves of waiting time, as shares: x (s), one column per late session.
    which 0: implanted rats, 1: rats without implants. Columns are (age, position)."""
    d = list(sheets("WaitingTimeLogisticData.xlsx").values())[which]
    d = d.iloc[:, which:].reset_index(drop=True)
    v = d.iloc[1:].apply(number).reset_index(drop=True)
    x = np.round(0.5 + 0.1 * np.arange(len(v)), 1)
    gap = [j for j in range(1, v.shape[1]) if v.iloc[:, j].notna().sum() == 0][0]
    cols = {("adolescent", j - 1): v.iloc[:, j] / 100 for j in range(1, gap)}
    cols.update({("adult", j - gap - 1): v.iloc[:, j] / 100 for j in range(gap + 1, v.shape[1])})
    return x, pd.DataFrame(cols)


# ---------------------------------------------------------------- units

class Units:
    """All clusters with a file, in file order. `meta` has one row per cluster; `id` is the ID of the ephys tables."""

    def __init__(self):
        ids = pd.read_excel(ROOT / "neuronID.xlsx", engine="calamine")
        ids.columns = ["listed_id", "rat", "session", "electrode", "cluster", "single", "lower", "upper", "adolescent"]
        self.listed = ids
        rows, data, names, last = [], [], [], ("MiPSTH", "MiPSTH_TR", "MiPSTH_TnR", "MiPSTH_uTnR")
        iti = ("PSTHbyITI_entrada", "PSTHbyITI_salida", "PSTHbyITIp_entrada", "PSTHbyITIp_salida")
        position = {}
        with zipfile.ZipFile(ROOT / "NeuronsMatFiles.zip") as z:
            present = {tuple(map(int, m.groups())): m.string for m in
                       (re.search(r"R(\d+)_S(\d+)_E(\d+)_C(\d+)\.mat$", n) for n in z.namelist()) if m}
            self.n_files = len(present)
            self.matrix = sio.loadmat(io.BytesIO(z.read("NeuronsMatFiles/MatrizRespuestas.mat")))["MatrizRespuestas"]
            self.stored, self.intervals = set(), set()
            for r in ids.dropna().itertuples(index=False):
                key = tuple(int(x) for x in (r.rat, r.session, r.electrode, r.cluster))
                if key not in present:
                    continue
                group = (int(r.adolescent), key[0])
                k = position[group] = position.get(group, -1) + 1
                rows.append({"listed_id": int(r.listed_id), "rat": key[0], "session": key[1], "single": int(r.single),
                             "lower": r.lower, "upper": r.upper, "adolescent": int(r.adolescent), "file": present[key]})
                if not int(r.single):
                    data.append(None)
                    continue
                m = sio.loadmat(io.BytesIO(z.read(present[key])))
                self.stored.add((int(m["MiBIN"][0, 0]), int(m["tiempoPSTH"][0, 0]), tuple(m["miEVENTO"].ravel().tolist())))
                self.intervals.add(tuple(map(tuple, m["MisIntervalos"].tolist())))
                data.append(([m[n].astype("f4") for n in last], [m[n][1:12].astype("f4") for n in iti],
                             float(m["MiM"].ravel()[k]), float(m["MiSTD"].ravel()[k])))
        self.meta = pd.DataFrame(rows)
        self.meta["id"] = np.arange(1, len(self.meta) + 1)
        self.meta = self.meta.assign(entry_m=self.matrix[:, 0], exit_m=self.matrix[:, 1], lick_m=self.matrix[:, 2])
        self.meta["table_session"] = self.meta.session + 10 * (self.meta.rat == 31)      # the session table's numbers
        self.every = self.meta                                    # all 3592 clusters; the rest of the class holds single units
        su = self.meta.single.to_numpy() == 1
        self.meta = self.meta[su].reset_index(drop=True)          # single units only from here on (README, column 6)
        data = [d for d in data if d is not None]
        self.all, self.rewarded, self.unrewarded, self.premature = (np.stack([d[0][i] for d in data]) for i in range(4))
        self.iti = {n[6:]: np.stack([d[1][i] for d in data]) for i, n in enumerate(iti)}
        self.mean, self.sd = np.array([d[2] for d in data]), np.array([d[3] for d in data])
        # Correct trials, z-scored again over the 400 bins. The two count alike whatever their trial numbers; weighting
        # them by trials leaves 99.7% of the adult classes as they are (notebook, data check).
        both = (self.rewarded + self.unrewarded) / 2
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            self.correct = (both - np.nanmean(both, 1, keepdims=True)) / np.nanstd(both, 1, ddof=1, keepdims=True)
        self._groups()

    def _groups(self):
        """All-trials histograms per waiting time interval, from the deposit's first layer.

        That layer is (spikes / (N x bin) - mean) / SD with N the session's trials; the interval's share of the
        session's trials is the sum of the weights with which layers 2 and 3 make up layer 1 (exact for `ITI_entrada`)."""
        zero = (-self.mean / np.where(self.sd > 0, self.sd, np.nan))[:, None, None]
        e = self.iti["ITI_entrada"].astype(float)
        y, a, b = (np.nan_to_num(e[..., i] - zero) for i in range(3))
        aa, bb, ab, ya, yb = ((p * q).sum(2) for p, q in ((a, a), (b, b), (a, b), (y, a), (y, b)))
        det = aa * bb - ab ** 2
        ok = det > 1e-6
        with np.errstate(divide="ignore", invalid="ignore"):
            f1 = np.where(ok, (ya * bb - yb * ab) / det, np.where(aa > 0, ya / aa, 0.0))
            f2 = np.where(ok, (yb * aa - ya * ab) / det, np.where((aa <= 0) & (bb > 0), yb / bb, 0.0))
            self.residual = np.sqrt(((y - f1[..., None] * a - f2[..., None] * b) ** 2).sum(2) / (y * y).sum(2))
        self.share = np.where(f1 + f2 > 1e-4, f1 + f2, np.nan)      # intervals 0 (< 451 ms) to 10
        self.zero = zero[:, 0, 0]

    def by_wait(self, event: str, groups=None, trials: str = "all") -> np.ndarray:
        """Units x groups x bins by the trial's own waiting time. `groups` lists interval indices to pool, weighted by
        trials. `trials` is `all` (first layer) or `8-lick` (second layer, as deposited)."""
        if trials == "8-lick":
            e, n = self.iti[f"ITI_{event}"][:, 1:, :, 1].astype(float), self.counts(f"ITI_{event}", 1)
            return e if groups is None else np.stack([pool(e[:, [i - 1 for i in g]], n[:, [i - 1 for i in g]]) for g in groups], 1)
        x = self.iti[f"ITI_{event}"][..., 0].astype(float) - self.zero[:, None, None]
        groups = groups or [[k] for k in range(1, 11)]
        out = []
        for g in groups:
            w = np.nansum(self.share[:, g], 1)
            out.append(np.nansum(x[:, g], 1) / np.where(w > 0, w, np.nan)[:, None] + self.zero[:, None])
        return np.stack(out, 1)

    def counts(self, name: str, layer: int) -> np.ndarray:
        """Trials per unit and interval (ten) in layer 1 (8-lick) or 2 (other), read from the size of one spike."""
        e = self.iti[name][:, 1:, :, layer].astype(float)
        n = np.zeros((len(e), 10))
        for _, idx in self.meta.groupby(["rat", "session"]).groups.items():
            use = [i for i in idx if 0.05 < self.mean[i] < 4][:8] or list(idx)[:8]
            for k in range(10):
                n[list(idx), k] = max([trials_from_step(e[i, k], self.sd[i]) for i in use] + [0])
        return n

    def by_next_wait(self, event: str = "entrada") -> np.ndarray:
        """Units x 10 x bins, 8-lick trials by the waiting time before the next trial. No other layer of the deposit is
        grouped by the next wait (notebook, finding-iti-histograms)."""
        return self.iti[f"ITIp_{event}"][:, 1:, :, 1].astype(float)

    def by_sequence(self, event: str) -> tuple[np.ndarray, np.ndarray]:
        """Units x bins, 8-lick and other trials, each pooled over the ten intervals, weighted by trials. In
        `PSTHbyITIp_*`, unlike in `PSTHbyITI_*`, the 8-lick layer holds 8-lick trials (finding-iti-histograms)."""
        name = f"ITIp_{event}"
        return tuple(pool(self.iti[name][:, 1:, :, j].astype(float), self.counts(name, j)) for j in (1, 2))

    # populations
    def pop(self, name: str) -> np.ndarray:
        m = self.meta
        standard = (m.lower == 2.5) & (m.upper == 2.5)
        cut = (m.lower == 2.5) & (m.upper == 5)
        adult = m.adolescent == 0
        return {"adults": adult & (m.upper != 10),                         # the 867 of the Results
                "adults, every file": adult,
                "legend": adult & ((standard & m.rat.isin(ADULT_2_5)) | cut),   # the rats Figures 3 and 5 name
                "adults 2.5 s": adult & standard & m.rat.isin(ADULT_2_5),
                "adults 2.5 s and rat 33": adult & standard,
                "adults 5 s": adult & (m.lower == 5),
                "adults 2.5-5 s": adult & cut,
                "adults 2.5 s and 2.5-5 s": adult & ((standard & m.rat.isin(ADULT_2_5)) | cut),
                "adolescents": m.adolescent == 1}[name].to_numpy()

    def classes(self, trials="correct") -> pd.DataFrame:
        """The Methods' rules for port entry, port exit and inside port, on `correct` or `all` trials, or on the
        histograms (units x bins x events) given."""
        x = {"correct": self.correct, "all": self.all}[trials] if isinstance(trials, str) else trials
        d = pd.DataFrame({"entry": window(x[..., 0], -640, -80) > 1, "exit": window(x[..., 2], -240, 320) > 1,
                          "inside": window(x[..., 0], 400, 1520) > 1})
        d["cls"] = np.select([d.entry & d.exit, d.entry, d.exit, d.inside], ["both", "entry only", "exit only", "inside"], "none")
        return d


def pool(x: np.ndarray, n: np.ndarray) -> np.ndarray:
    """Mean of units x groups x bins over groups, weighted by trials n (units x groups), without the empty groups."""
    n = np.where(np.isfinite(x).any(2), n, 0)
    s = n.sum(1)
    return np.nansum(np.nan_to_num(x) * n[..., None], 1) / np.where(s > 0, s, np.nan)[:, None]


def trials_from_step(x, sd) -> float:
    """Trials averaged into a z-scored histogram, from the smallest step between its values (one spike)."""
    u = np.diff(np.unique(np.round(x[np.isfinite(x)], 3)))
    u = u[u > 0.01]
    return round(1 / (u.min() * sd * BIN)) if len(u) and sd > 0 else 0


def bins(lo_ms: float, hi_ms: float) -> slice:
    """The bins labelled lo to hi, both included."""
    return slice(ZERO + int(np.ceil(lo_ms / 80 - 1e-9)), ZERO + int(np.floor(hi_ms / 80 + 1e-9)) + 1)


def window(x: np.ndarray, lo_ms: float, hi_ms: float) -> np.ndarray:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return np.nanmean(x[..., bins(lo_ms, hi_ms)], -1)


def interval_tables() -> dict[str, np.ndarray]:
    """The authors' tables of activity by waiting time ("Ant Act" sheets): neurons x ten columns, by table."""
    d = sheets("Ephys_data_Revised.xlsx")
    out = {}
    for name, sheet, c in (("adults, 2.5 s", "Ant Act 2.5 vs WT Adults", 26), ("adults, 2.5 to 5 s", "Ant Act 2.5-5 vs WT Adults", 25),
                           ("adolescents", "Ant Act 2.5 vs. WT Adults and A", 1), ("adolescents, NEW DATA", "Ant Act 2.5 vs. WT Adults and A", 41)):
        b = d[sheet].iloc[2:, c:c + 10].apply(number)
        out[name] = b[b.notna().sum(axis=1) > 5].to_numpy(float)
    return out


def interval_header() -> list[float]:
    """The waiting times (s) those tables give their ten columns."""
    return sheets("Ephys_data_Revised.xlsx")["Ant Act 2.5 vs WT Adults"].iloc[1, 26:36].astype(float).round(2).tolist()


def interval_rows(u: "Units") -> tuple[np.ndarray, pd.DataFrame]:
    """Mean z from -640 to 0 ms before port entry in the 8-lick layer of PSTHbyITI_entrada, for every cluster (single
    or not) that the authors' response matrix has as port entry: clusters x 13 rows, and the clusters."""
    who = u.every[u.every.entry_m == 1].reset_index(drop=True)
    with zipfile.ZipFile(ROOT / "NeuronsMatFiles.zip") as z:
        x = [window(sio.loadmat(io.BytesIO(z.read(f)), variable_names=["PSTHbyITI_entrada"])["PSTHbyITI_entrada"][..., 1], -640, 0) for f in who.file]
    return np.stack(x), who


def match_rows(table: np.ndarray, x: np.ndarray, first: int = 1) -> tuple[np.ndarray, np.ndarray]:
    """For each row of a table of ten columns, the cluster whose array rows `first` to `first` + 9 are nearest, and the
    largest difference over the columns both have."""
    d = np.abs(table[:, None] - x[None, :, first:first + 10])
    d = np.where(np.isfinite(d).sum(2) > 5, np.nanmax(np.nan_to_num(d, nan=0.0), 2), np.inf)
    return d.argmin(1), d.min(1)


def entry_exit_table(as_labelled: bool = False) -> pd.DataFrame:
    """The authors' table of activity per neuron in the four trial types (sheet "Entry and Exit All").

    `timing` is 1 for timely and 2 for premature trials. The sheet's header gives its codes the other way round to
    what its values are, as the same units' histograms show (notebook, finding-timing-code), so they are exchanged
    here; `as_labelled` leaves them."""
    d = pd.read_excel(ROOT / "Ephys_data_Revised.xlsx", sheet_name="Entry and Exit All", engine="calamine")
    d.columns = ["id", "entry", "exit", "response", "sequence", "timing", "adolescent"]
    return d if as_labelled else d.assign(timing=3 - d.timing)


def four_types(table: pd.DataFrame, value: str, ids) -> tuple[np.ndarray, np.ndarray]:
    """n x sequence (8 licks, fewer) x timing (timely, premature), for units with all four values."""
    d = table[table.id.isin(ids)].drop_duplicates(["id", "sequence", "timing"])
    p = d.pivot(index="id", columns=["sequence", "timing"], values=value).reindex(columns=[(2, 1), (2, 2), (3, 1), (3, 2)]).dropna()
    return p.to_numpy().reshape(-1, 2, 2), p.index.to_numpy()


def outcome_groups(u: Units, sel: np.ndarray, assign: int = 1, z_min: float = 2.0, hi_ms: float = 560) -> dict:
    """Outcome units after the eighth lick (Methods), given to groups by one of the two readings of the claims file.

    Returns, per group, the unit indices, and `post`, units x (rewarded, unrewarded, premature) in the window."""
    x = np.stack([u.rewarded[..., 1], u.unrewarded[..., 1], u.premature[..., 1]], 1)
    post, pre = window(x, 160, hi_ms), window(x, -640, -160)
    ok = (post - pre > 0.5) & (post > z_min)
    split = (np.abs(post[:, 0] - post[:, 1]) > 1.5) | (np.abs(post[:, 0] - post[:, 2]) > 1.5)
    if assign == 1:
        g = np.select([ok[:, 0] & (post[:, 0] > post[:, 1]) & (post[:, 0] > post[:, 2]),
                       ok[:, 1] & (post[:, 1] > post[:, 0]), ok[:, 2] & ~ok[:, 1]], [1, 2, 3], 0)
    else:
        g = np.where(ok.any(1), np.nanargmax(np.nan_to_num(post, nan=-99), 1) + 1, 0)
    g = np.where(split & sel & np.isfinite(post).all(1), g, 0)
    return {"reward": np.where(g == 1)[0], "no reward": np.where(g == 2)[0], "expected no reward": np.where(g == 3)[0], "post": post}


# ---------------------------------------------------------------- statistics

def rm2x2(y: np.ndarray) -> dict:
    """Two-way repeated-measures ANOVA of n x 2 x 2 values: F(1, n - 1) and p of factor A (axis 1), B and A x B."""
    y = y[np.isfinite(y).all((1, 2))]
    c = {"A": y[:, 1].mean(1) - y[:, 0].mean(1), "B": y[:, :, 1].mean(1) - y[:, :, 0].mean(1),
         "AB": (y[:, 1, 1] - y[:, 1, 0]) - (y[:, 0, 1] - y[:, 0, 0])}
    out = {"n": len(y), "cells": y.mean(0)}
    for k, d in c.items():
        t = stats.ttest_1samp(d, 0)
        out[k] = (t.statistic ** 2, t.pvalue, d.mean())
    return out


def mixed(y: np.ndarray, group: np.ndarray) -> dict:
    """ANOVA with one factor of two groups between and k levels within (type III, Greenhouse-Geisser).
    Returns (F, df1, df2, p) for group, within and interaction; p of the last two is corrected."""
    ok = np.isfinite(y).all(1)
    y, g = y[ok], np.asarray(group)[ok].astype(bool)
    n, k = y.shape
    basis = np.linalg.qr(np.column_stack([np.ones(k), np.eye(k)[:, :k - 1]]))[0]
    n1, n0 = g.sum(), (~g).sum()

    def parts(v):
        m1, m0 = v[g].mean(0), v[~g].mean(0)
        r = np.where(g[:, None], v - m1, v - m0)
        return m1, m0, r
    m1, m0, r = parts(y @ basis[:, :1])
    f = float((m1 - m0)[0] ** 2 / (1 / n1 + 1 / n0) / ((r ** 2).sum() / (n - 2)))
    out = {"n": (int(n1), int(n0)), "group": (f, 1, n - 2, stats.f.sf(f, 1, n - 2)),
           "means": (y[g].mean(0), y[~g].mean(0))}
    m1, m0, r = parts(y @ basis[:, 1:])
    s = r.T @ r / (n - 2)
    eps = np.trace(s) ** 2 / ((k - 1) * (s ** 2).sum())
    err = np.trace(s) / (k - 1)
    for name, d, w in (("within", (m1 + m0) / 2, (1 / n1 + 1 / n0) / 4), ("interaction", m1 - m0, 1 / n1 + 1 / n0)):
        f = float((d ** 2).sum() / w / (k - 1) / err)
        out[name] = (f, eps * (k - 1), eps * (k - 1) * (n - 2), stats.f.sf(f, eps * (k - 1), eps * (k - 1) * (n - 2)))
    return out


def rm1(y: np.ndarray) -> dict:
    """One-way repeated-measures ANOVA of n x k values with the Greenhouse-Geisser correction."""
    y = y[np.isfinite(y).all(1)]
    n, k = y.shape
    s = np.cov(y, rowvar=False)
    c = np.eye(k) - 1 / k
    sc = c @ s @ c
    eps = np.trace(sc) ** 2 / ((k - 1) * (sc ** 2).sum())
    m = y.mean(0)
    f = n * ((m - m.mean()) ** 2).sum() / (k - 1) / (np.trace(sc) / (k - 1))
    df = eps * (k - 1), eps * (k - 1) * (n - 1)
    return {"n": n, "F": f, "df": df, "p": stats.f.sf(f, *df), "p_uncorrected": stats.f.sf(f, k - 1, (k - 1) * (n - 1)),
            "means": m, "y": y}


def tukey(y: np.ndarray, i: int, j: int) -> tuple[float, float, float]:
    """Tukey's test of columns i and j after rm1: difference j - i, q(n - 1) and p."""
    y = y[np.isfinite(y).all(1)]
    n, k = y.shape
    d = y[:, j] - y[:, i]
    q = np.sqrt(2) * abs(d.mean()) / (d.std(ddof=1) / np.sqrt(n))
    return d.mean(), q, float(stats.studentized_range.sf(q, k, n - 1))


def logistic(x, p1, p2, p3):
    return p1 / (1 + np.exp(np.clip(-p2 * (x - p3), -60, 60)))


def fit_logistic(x, y):
    """Least-squares fit; the best of several starts (fixed, so nothing is random). None when none converges."""
    best = None
    for p2 in (0.3, 1.0, 3.0):
        for p3 in (0.0, 2.0, 4.0):
            try:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    p, _ = curve_fit(logistic, x, y, p0=(np.max(y), p2, p3), maxfev=5000)
            except RuntimeError:
                continue
            r = float(((y - logistic(x, *p)) ** 2).sum())
            if best is None or r < best[1]:
                best = (p, r)
    return best


def compare_slopes(x1, y1, x0, y0) -> dict:
    """F test of separate against shared p2 for two logistic curves (1 = adolescents, 0 = adults)."""
    a, b = fit_logistic(x1, y1), fit_logistic(x0, y0)
    x, y = np.concatenate([x1, x0]), np.concatenate([y1, y0])
    g = np.r_[np.ones(len(x1), bool), np.zeros(len(x0), bool)]

    def shared(_, p1a, p3a, p1b, p3b, p2):
        return np.where(g, logistic(x, p1a, p2, p3a), logistic(x, p1b, p2, p3b))
    rs = []
    for p2 in (a[0][1], b[0][1], (a[0][1] + b[0][1]) / 2):
        try:
            p, _ = curve_fit(shared, x, y, p0=(a[0][0], a[0][2], b[0][0], b[0][2], p2), maxfev=20000)
            rs.append(float(((y - shared(x, *p)) ** 2).sum()))
        except RuntimeError:
            pass
    df = len(x) - 6
    f = (min(rs) - a[1] - b[1]) / ((a[1] + b[1]) / df) if rs else np.nan
    r2 = [1 - r / ((v - v.mean()) ** 2).sum() for r, v in ((a[1], y1), (b[1], y0))]
    return {"p2": (a[0][1], b[0][1]), "p3": (a[0][2], b[0][2]), "r2": r2, "F": f, "df": df, "p": stats.f.sf(f, 1, df)}


def within(value: float, target: float, tolerance: float) -> bool:
    return abs(value - target) <= tolerance + 1e-9
