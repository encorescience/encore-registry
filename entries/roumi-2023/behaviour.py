"""The deviant detection task of the fMRI participants of Al Roumi et al. (2023), OpenNeuro ds004482.

The task is scored from the button presses in the events tables. The measures follow the claims file
(claims/roumi-2023.yaml), which cites the paper's Methods, "Behavioral data analysis". The metrics of
sequence complexity follow Planton et al. (2021), doi:10.1371/journal.pcbi.1008598, which the paper
cites for them.
"""

import io
import itertools
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy import optimize, stats

from abseq import fetch, list_files, surprise

DATASET, TAG = "ds004482", "1.0.0"
# Figure 1A: pattern (A = 0) and LoT complexity
SEQUENCES = {
    "Repeat": ("0" * 16, 4), "Alternate": ("01" * 8, 6), "Pairs": ("0011" * 4, 6),
    "Quadruplets": ("00001111" * 2, 6), "Pairs&Alt.1": ("00110101" * 2, 12),
    "Shrinking": ("0000111100110101", 15), "Pairs&Alt.2": ("0100110101001101", 16),
    "ThreeTwo": ("0001101100011011", 18), "CenterMirror": ("0000110101001111", 21),
    "Complex": ("0100011110110001", 28),
}
ORDER = list(SEQUENCES)
HIT = (0.2, 2.5)  # s after the deviant (Methods, Behavioral data analysis)


def load(files=None):
    """Every row of the 115 events tables of the deviant detection task."""
    files = files or list_files(DATASET, TAG)
    names = [n for n in sorted(files) if "task-abseq" in n and n.endswith("_events.tsv")]

    def read(name):
        t = pd.read_csv(io.BytesIO(fetch(files[name])), sep="\t", dtype={"Presented_sequence": str},
                        encoding="utf-8-sig")
        t["subject"], t["session"] = name[:6], int(name[-12:-11])
        return t

    with ThreadPoolExecutor(8) as pool:
        return pd.concat(pool.map(read, names), ignore_index=True)


def name_of(pattern):
    """The sequence a pattern of 0 and 1 is, whichever sound it starts with."""
    base = "".join("0" if c == pattern[0] else "1" for c in pattern)
    return next((k for k, (p, _) in SEQUENCES.items() if p == base), None)


def score(table):
    """One row per trial of the test phase: sequence, deviant, hit, response time, false alarms.

    A press 0.2 to 2.5 s after a deviant is a hit, the first one gives the response time, and any
    other press, a second one after the same deviant included (`again`), is a false alarm of the
    trial during or after which it falls. The surprise of the
    deviant is that of an observer that has heard the mini-session so far.
    """
    rows = []
    for (sub, ses), t in table.groupby(["subject", "session"]):
        presses = t.onset[t.event_type == "ButtonPress"].to_numpy()
        stim = t[t.event_type == "Stimulus"].sort_values("onset")
        used, extra = np.zeros(len(presses), bool), np.zeros(len(presses), bool)
        part = []
        for (_, mini), m in stim.groupby(["run", "semirun"]):
            standard = m.Presented_sequence[m.Position_Violation == 0].iloc[0]
            sounds = np.array([int(c) for s in m.Presented_sequence for c in s])
            values = {k: surprise(sounds, np.ones(len(sounds), bool), decay=d) for k, d in (("decay", 100), ("none", None))}
            for k, (_, r) in enumerate(m.iterrows()):
                d = int(r.Position_Violation)
                row = {"subject": sub, "session": ses, "mini": int(mini), "seq": name_of(standard),
                       "trial": int(r.trialnum), "pos": d, "onset": r.onset, "hit": np.nan, "rt": np.nan,
                       "rt_file": r.RT, "fa": 0, "again": 0}
                if d:
                    on = r.onset + 0.25 * (d - 1)
                    at = np.where((presses >= on + HIT[0]) & (presses <= on + HIT[1]) & ~used)[0]
                    row["hit"] = float(len(at) > 0)
                    if len(at):
                        row["rt"] = (presses[at[0]] - on) * 1000
                        used[at[0]] = True
                        extra[at[1:]] = True
                    for key, v in values.items():
                        row["sur_" + key] = v[16 * k + d - 1]
                part.append(row)
        starts = np.array([p["onset"] for p in part])
        for q, second in zip(presses[~used], extra[~used]):
            k = np.searchsorted(starts, q, side="right") - 1
            if k >= 0:
                part[k]["fa"] += 1
                part[k]["again"] += int(second)
        rows += part
    out = pd.DataFrame(rows)
    out["test"] = out.trial > 10
    return out


def dprime(hits, n_dev, fas, n_std):
    """Sensitivity with the log-linear correction of Hautus (1995): 0.5 added to counts, 1 to totals."""
    return stats.norm.ppf((hits + 0.5) / (n_dev + 1)) - stats.norm.ppf((fas + 0.5) / (n_std + 1))


# False alarms over the test trials without a deviant, their number and place read in two ways. The
# paper calls a press outside the 0.2 to 2.5 s after a deviant a false alarm (Methods, Behavioral data
# analysis) and sets hits against the "false-alarm rate on standard no-violation trials" (Results).
# "every": all presses of the sequence that are not a hit (assumption; the first press in the
# interval is the hit, so a second one counts). "outside": the same without those second presses, which
# is the Methods' wording. "standard": those in trials without a deviant.
READINGS = {"d_a_every": ("fa_every", "subject"), "d_b_every": ("fa_every", "seq"),
            "d_a_outside": ("fa_outside", "subject"), "d_b_outside": ("fa_outside", "seq"),
            "d_a_standard": ("fa_standard", "subject"), "d_b_standard": ("fa_standard", "seq")}


def sensitivity(hits, n_dev, table, reading):
    """d' of rows whose `table` holds the false alarms of their participant and sequence."""
    count, unit = READINGS[reading]
    if unit == "seq":
        return dprime(hits, n_dev, table[count], table.n_std)
    return dprime(hits, n_dev, table[count + "_whole"], table.n_std_whole)


def cells(trials, table):
    """d' of each participant for each sequence and deviant position, under each reading."""
    dev = trials[trials.test & (trials.pos > 0)]
    out = dev.groupby(["subject", "seq", "pos"]).hit.agg(["sum", "size"]).reset_index()
    out = out.merge(table.drop(columns=[c for c in table if c.startswith("d_")]), on=["subject", "seq"])
    for reading in READINGS:
        out[reading] = sensitivity(out["sum"], out["size"], out, reading)
    return out


def summarise(trials):
    """Per participant and sequence: d' under each reading of the false-alarm rate, response time."""
    test = trials[trials.test]
    dev, std = test[test.pos > 0], test[test.pos == 0]
    keys = ["subject", "seq"]
    out = dev.groupby(keys).agg(hits=("hit", "sum"), n_dev=("hit", "size"), rt=("rt", "mean"),
                                sur_decay=("sur_decay", "mean"), sur_none=("sur_none", "mean"))
    seen = dev[dev.hit == 1].groupby(keys)[["sur_decay", "sur_none"]].mean()
    out = out.join(seen.rename(columns=lambda c: c + "_hit"))
    out = out.join(std.groupby(keys).fa.agg(fa_standard="sum", n_std="size"))
    out = out.join(trials.groupby(keys).fa.sum().rename("fa_every"))
    out["fa_outside"] = out.fa_every - trials.groupby(keys).again.sum()
    out = out.join(std.assign(any=std.fa > 0).groupby(keys)["any"].mean().mul(100).rename("fa_percent")).reset_index()
    for c in ("fa_standard", "fa_every", "fa_outside", "n_std"):
        out[c + "_whole"] = out.groupby("subject")[c].transform("sum")
    for reading in READINGS:
        out[reading] = sensitivity(out.hits, out.n_dev, out, reading)
    out["lot"] = [SEQUENCES[s][1] for s in out.seq]
    for k, f in METRICS.items():
        out[k] = [f(SEQUENCES[s][0]) for s in out.seq]
    return out


# ---------------------------------------------------------------- metrics (Planton et al., 2021)


def entropy(s):
    """Shannon entropy of the pairs of successive items, p(X, Y) = p(X) p(Y | X)."""
    pairs = [s[i : i + 2] for i in range(len(s) - 1)]
    p = {x: s.count(x) / len(s) for x in "01"}
    total = 0.0
    for x, y in itertools.product("01", repeat=2):
        first = sum(q[0] == x for q in pairs)
        joint = p[x] * pairs.count(x + y) / first if first else 0
        if joint > 0:
            total -= joint * np.log2(joint)
    return total


def lempel_ziv(s):
    """Size of the vocabulary when each new substring met in a left-to-right scan is added to it."""
    words, current = set(), ""
    for c in s:
        current += c
        if current not in words:
            words.add(current)
            current = ""
    return len(words)


def subsymmetries(s):
    """Number of symmetric substrings of two items or more."""
    n = len(s)
    return sum(s[i:j] == s[i:j][::-1] for i in range(n) for j in range(i + 2, n + 1))


def chunk(s):
    """Sum over runs of log2(1 + length)."""
    return sum(np.log2(1 + len(list(g))) for _, g in itertools.groupby(s))


def change(s):
    """Change complexity of Aksentijevic and Gibson (2012), as in the R package acss."""
    row, total, n = np.array([int(c) for c in s]), 0.0, len(s)
    for k in range(1, n):
        row = row[1:] ^ row[:-1]
        # column i of the triangle of successive differences, counted from 1, has weight 1/(n - i)
        total += sum(v / (n - 1 - i) for i, v in enumerate(row[: n - k]))
    return total


METRICS = {"entropy": entropy, "lz": lempel_ziv, "subsym": subsymmetries, "chunk": chunk, "change": change}


# ---------------------------------------------------------------- mixed models


class Mixed:
    """A linear mixed model with a random intercept per participant and no random slope (Methods).

    The likelihood is profiled over the ratio of the participant variance to the residual variance,
    the only parameter left once the fixed effects and the residual variance have their closed form.
    """

    def __init__(self, data, y, terms, reml=False):
        d = data.dropna(subset=[y, *terms])
        self.terms, self.n = ["intercept", *terms], len(d)
        target = d[y].to_numpy(float)
        x = np.column_stack([np.ones(len(d)), *[d[t].to_numpy(float) for t in terms]])
        scale = np.abs(x).max(0)  # conditioning only
        x = x / scale
        groups = [np.where(d.subject == s)[0] for s in d.subject.unique()]
        k = x.shape[1]

        def solve(log_ratio):
            ratio = np.exp(log_ratio)
            a, b, c, logdet = np.zeros((k, k)), np.zeros(k), 0.0, 0.0
            for g in groups:
                shrink = ratio / (1 + ratio * len(g))
                xg, yg = x[g], target[g]
                a += xg.T @ xg - shrink * np.outer(xg.sum(0), xg.sum(0))
                b += xg.T @ yg - shrink * xg.sum(0) * yg.sum()
                c += yg @ yg - shrink * yg.sum() ** 2
                logdet += np.log1p(ratio * len(g))
            beta = np.linalg.solve(a, b)
            dof = self.n - (k if reml else 0)
            var = (c - b @ beta) / dof
            ll = -0.5 * (dof * (np.log(2 * np.pi * var) + 1) + logdet)
            if reml:
                ll -= 0.5 * (np.linalg.slogdet(a)[1] + 2 * np.log(scale).sum())
            return ll, beta, var * np.linalg.inv(a)

        best = optimize.minimize_scalar(lambda v: -solve(v)[0], bounds=(-15, 10), method="bounded",
                                        options={"xatol": 1e-8})
        self.llf, beta, cov = solve(best.x)
        self.beta = dict(zip(self.terms, beta / scale))
        self.se = dict(zip(self.terms, np.sqrt(np.diag(cov)) / scale))
        self.t = {t: self.beta[t] / self.se[t] for t in self.terms}
        self.aic = -2 * self.llf + 2 * (k + 2)


def compare(small, large):
    """Likelihood ratio test of nested models fitted by maximum likelihood: chi2(1) and p."""
    chi = max(2 * (large.llf - small.llf), 0)
    return chi, stats.chi2.sf(chi, 1)
