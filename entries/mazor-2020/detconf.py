"""Loading and behavioural measures for OpenNeuro ds003669 (Mazor, Friston and Fleming 2020).

Every file is read from the snapshot 1.0.0 (doi:10.18112/openneuro.ds003669.v1.0.0) at the address the
archive's API gives for that snapshot, into memory. "M1", "O1" and so on are the numbered methods and open
details in the opening comment of claims/mazor-2020.yaml, which cites the paper and its code.
"""
import io
import re
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy import integrate, optimize, stats

DATASET = "ds003669"
VERSION = "1.0.0"
API = "https://openneuro.org/crn/graphql"
TR = 3.36           # s; Methods, Scanning parameters, and task-detectdiscrim_bold.json
N_DUMMY = 5         # volumes discarded; Methods, fMRI data preprocessing
RESPONSES = ["yes", "no", "clockwise", "anticlockwise"]


def get(url, tries=5):
    """Bytes at a URL, retrying on a dropped connection."""
    for k in range(tries):
        try:
            r = requests.get(url, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def code_text(url):
    """The lines of a MATLAB script, or of the code in a live script (.mlx, a zip archive)."""
    b = get(url)
    if url.endswith(".mlx"):
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            b = "\n".join(re.findall(r"<!\[CDATA\[(.*?)\]\]>", z.read("matlab/document.xml").decode(), re.S)).encode()
    return b.decode().splitlines()


def list_files():
    """The snapshot's files, by name, each with its size, id and version-pinned URL."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size directory id urls } } }' % (DATASET, VERSION))
    r = requests.post(API, json={"query": query}, timeout=120)
    r.raise_for_status()
    files = r.json()["data"]["snapshot"]["files"]
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0]}
            for f in files if not f["directory"]}


def load_events(files):
    """Every events file, as one table of rows with the subject and run."""
    names = sorted(n for n in files if n.endswith("_events.tsv"))
    with ThreadPoolExecutor(12) as pool:
        blobs = list(pool.map(lambda n: get(files[n]["url"]), names))
    out = []
    for n, b in zip(names, blobs):
        d = pd.read_csv(io.BytesIO(b), sep="\t", na_values=["n/a"])
        d.insert(0, "run", int(n.split("run-")[1][:2]))
        d.insert(0, "subject", n.split("/")[0][4:])
        out.append(d)
    return pd.concat(out, ignore_index=True)


def trials_of(events):
    """One row per trial, with the task, block, signal, correctness and response named."""
    t = events[events.trial_type != "button press"].copy()
    t["task"] = np.where(t.detection == 1, "detection", "discrimination")
    t["missed"] = t.trial_type == "missed_trial"
    t["trial"] = t.groupby(["subject", "run"]).cumcount()
    t["block"] = t.trial // 40
    det = t.detection == 1
    # stimulus: 0 none, 1 clockwise, 3 anticlockwise; response: 0 no and 1 yes, or 1 clockwise and 3 anticlockwise
    t["signal"] = np.where(det, t.stimulus > 0, t.stimulus == 1).astype(int)
    t["said"] = np.where(t.response.isna(), np.nan, (t.response == 1).astype(float))
    t["correct"] = np.where(t.missed, np.nan, (t.said == t.signal).astype(float))
    t["resp"] = np.select([t.missed, det & (t.response == 1), det & (t.response == 0),
                           ~det & (t.response == 1), ~det & (t.response == 3)],
                          ["missed", "yes", "no", "clockwise", "anticlockwise"], "?")
    return t.reset_index(drop=True)


def run_exclusions(t, per="task"):
    """M1 for each run, all rules but motion. `per` is reading (a) "task" or (b) "run" of O1.

    The bias rule is excludeSubjects.m's comparison, abs(rate - 0.5) > 0.3 with the rate of "anticlockwise" or "yes".
    Four runs lie exactly on the limit, and there floating point decides: 0.8 is out and 0.2 is not. Of the two in
    participants who are kept, MP02332 run 4 (80% anticlockwise) is therefore dropped and MP02333 run 3 kept, which the paper's counts of usable runs, and the
    runs in the authors' design files, both need.
    """
    rows = []
    for (s, r), g in t.groupby(["subject", "run"]):
        by = g.groupby("task")
        parts = by if per == "task" else [("run", g)]
        missed = max(x.missed.mean() for _, x in parts)
        acc = min(x.correct.mean() for _, x in parts)
        rates = [float((x[~x.missed].response == (1 if task == "detection" else 3)).mean()) for task, x in by]
        bias = max(max(p, 1 - p) for p in rates)
        ok = g[~g.missed]
        share = [x.confidence.value_counts(normalize=True).max() for _, x in ok.groupby("resp")]
        share.append(ok.confidence.value_counts(normalize=True).max())
        rows.append({"subject": s, "run": r, "missed": missed, "accuracy": acc, "bias": bias,
                     "same_confidence": max(share), "x_missed": missed > .20, "x_accuracy": acc < .60,
                     "x_bias": any(abs(p - .5) > .3 for p in rates), "x_confidence": max(share) > .95})
    out = pd.DataFrame(rows)
    out["excluded"] = out[[c for c in out if c.startswith("x_")]].any(axis=1)
    return out


def subject_exclusions(t, per="task", last_run_only=False):
    """M1 for each participant, all rules but motion, over all of the participant's runs.

    `last_run_only` gives the variant of O1: the 80% confidence rule on the last run, as excludeSubjects.m has it
    in a block that is commented out there.
    """
    rows = []
    for s, g in t.groupby("subject"):
        by = g.groupby("task")
        parts = by if per == "task" else [("all", g)]
        missed = max(x.missed.mean() for _, x in parts)
        # the code averages the runs' accuracies and response rates, each run counting once
        acc = min(x.groupby("run").correct.mean().mean() for _, x in parts)
        bias = max(abs(x.groupby("run").said.mean().mean() - .5) for _, x in by)
        ok = g[~g.missed]
        if last_run_only:
            ok = ok[ok.run == ok.run.max()]
        share = [x.confidence.value_counts(normalize=True).max() for _, x in ok.groupby("resp")]
        share.append(ok.confidence.value_counts(normalize=True).max())
        rows.append({"subject": s, "runs": g.run.nunique(), "missed": missed, "accuracy": acc, "bias": .5 + bias,
                     "same_confidence": max(share), "x_missed": missed > .20, "x_accuracy": acc < .60,
                     "x_bias": bias > .25, "x_confidence": max(share) > .80})
    out = pd.DataFrame(rows)
    out["excluded"] = out[[c for c in out if c.startswith("x_")]].any(axis=1)
    return out


def sample(t, motion=None, per="task", last_run_only=True, limit=4.0):
    """The participants kept and their usable runs under M1, {subject: [runs]}.

    `last_run_only` is the 80% confidence rule as the commented-out lines of the paper's code have it, which gives the paper's 35
    participants; False gives the rule as the Methods state it. `motion` is {(subject, run): mm}. sub-MP02340
    repeats the events of sub-MP02319 and has no images, so it is left out.
    """
    runs = run_exclusions(t, per).set_index(["subject", "run"])
    people = subject_exclusions(t, per, last_run_only).set_index("subject")
    out = {}
    for s in people.index[~people.excluded]:
        if s == "MP02340":
            continue
        moved = {r: (motion or {}).get((s, r), 0.0) > limit for r in runs.loc[s].index}
        good = [int(r) for r in runs.loc[s].index if not runs.loc[(s, r), "excluded"] and not moved[r]]
        if sum(moved.values()) <= 2 and len(good) >= 2:
            out[s] = good
    return out


# ---------------------------------------------------------------- statistics

def paired(a, b=None, against=0.0):
    """Two-tailed t-test over participants of a minus b (or of a against a value), with the JZS Bayes factor BF01."""
    d = np.asarray(a, float) - (against if b is None else np.asarray(b, float))
    d = d[~np.isnan(d)]
    n = len(d)
    t = d.mean() / (d.std(ddof=1) / np.sqrt(n))
    return {"mean": d.mean(), "t": t, "df": n - 1, "p": 2 * stats.t.sf(abs(t), n - 1), "d": t / np.sqrt(n),
            "BF01": jzs_bf01(t, n)}


def jzs_bf01(t, n):
    """Rouder et al. (2009), unit prior scale (Methods, Statistical inference)."""
    v = n - 1

    def f(g):
        return ((1 + n * g) ** -.5 * (1 + t * t / ((1 + n * g) * v)) ** (-(v + 1) / 2)
                * (2 * np.pi) ** -.5 * g ** -1.5 * np.exp(-1 / (2 * g)))
    return (1 + t * t / v) ** (-(v + 1) / 2) / integrate.quad(f, 0, np.inf)[0]


def show(name, r):
    return (f"{name:46s} mean {r['mean']:8.4f}  t({r['df']}) = {r['t']:6.2f}  p = {r['p']:.3g}  d = {r['d']:.2f}"
            f"  BF01 = {r['BF01']:.3g}")


# ---------------------------------------------------------------- behaviour, one row per participant (M2, M3)

def auroc2(conf, correct):
    """Area under the response-conditional type-II ROC, from confidence 6 down to 1 (M3)."""
    c, i = conf[correct == 1], conf[correct == 0]
    if not len(c) or not len(i):
        return np.nan
    x = [0] + [np.mean(i >= k) for k in range(6, 0, -1)]
    y = [0] + [np.mean(c >= k) for k in range(6, 0, -1)]
    return np.trapezoid(y, x)


def behaviour(t, chosen):
    """The measures of M2 and M3 for {subject: runs}, over their usable runs and answered trials."""
    rows = []
    for s, runs in chosen.items():
        g = t[(t.subject == s) & t.run.isin(runs) & ~t.missed]
        r = {"subject": s, "runs": len(runs), "trials": len(g)}
        for task, x in g.groupby("task"):
            r[f"accuracy {task}"] = x.correct.mean()
            r[f"dprime {task}"] = (stats.norm.ppf(x[x.signal == 1].said.mean())
                                   - stats.norm.ppf(x[x.signal == 0].said.mean()))
            r[f"rate {task}"] = x.said.mean()
            r[f"auroc {task}"] = auroc2(x.confidence.to_numpy(), x.correct.to_numpy())
        for resp, x in g.groupby("resp"):
            r[f"confidence {resp}"] = x.confidence.mean()
            r[f"top {resp}"] = (x.confidence == 6).mean()
            r[f"confidence below 6 {resp}"] = x[x.confidence < 6].confidence.mean()
            r[f"auroc {resp}"] = auroc2(x.confidence.to_numpy(), x.correct.to_numpy())
            for k in range(1, 7):
                r[f"count {resp} {k}"] = int((x.confidence == k).sum())
        sets = {"correct": g[g.correct == 1], "incorrect": g[g.correct == 0], "yes": g[g.resp == "yes"],
                "no": g[g.resp == "no"]}
        for k, x in sets.items():
            r[f"rt {k}"] = 1000 * x.response_time.mean()
            r[f"logrt {k}"] = np.log(x.response_time).mean()
        rows.append(r)
    return pd.DataFrame(rows).set_index("subject")


def presses(events, t, chosen):
    """Mean number of left-hand presses (keys 54 and 55) per participant, task and confidence level."""
    rows = []
    for s, runs in chosen.items():
        for r in runs:
            g = t[(t.subject == s) & (t.run == r)]
            k = events[(events.subject == s) & (events.run == r) & events.key_id.isin([54, 55])].onset.to_numpy()
            at = np.searchsorted(g.onset.to_numpy(), k, side="right") - 1
            rows.append(g.assign(presses=np.bincount(at[at >= 0], minlength=len(g))))
    g = pd.concat(rows)
    return g[~g.missed].groupby(["subject", "task", "confidence"]).presses.mean().unstack(["task", "confidence"])


def scale_counts(t, s, runs, task):
    """Trials of a task on the 12-step scale from the surest "no" to the surest "yes", noise and signal rows."""
    g = t[(t.subject == s) & t.run.isin(runs) & ~t.missed & (t.task == task)]
    step = np.where(g.said == 1, 5 + g.confidence, 6 - g.confidence).astype(int)   # 0 to 11
    return np.stack([np.bincount(step[g.signal == k], minlength=12) for k in (0, 1)])


def zroc(counts, pad=0.0):
    """z(false alarm rate) and z(hit rate) at the 11 criteria; points at rates of 0 or 1 are missing."""
    c = counts + pad
    rate = np.cumsum(c[:, ::-1], 1)[:, :-1] / c.sum(1, keepdims=True)
    z = stats.norm.ppf(np.where((rate <= 0) | (rate >= 1), np.nan, rate))
    z[:, np.isnan(z).any(0)] = np.nan
    return z


def line(x, y):
    ok = ~(np.isnan(x) | np.isnan(y))
    if ok.sum() < 3:
        return np.nan, np.nan
    b, a = np.polyfit(x[ok], y[ok], 1)
    return b, 1 - ((y[ok] - a - b * x[ok]) ** 2).sum() / ((y[ok] - y[ok].mean()) ** 2).sum()


def meta_d(counts, pad=0.1):
    """meta-d'/d' by the maximum-likelihood fit of Maniscalco and Lau (2012), 0.1 added to every count (the code)."""
    n = counts + pad
    z = stats.norm.ppf(n[:, 6:].sum(1) / n.sum(1))
    d, c = z[1] - z[0], -z.sum() / 2

    def nll(q):
        m = q[0]
        c1 = m * c / d                                    # the criterion keeps its place relative to the means
        up = c1 + np.cumsum(np.exp(q[1:6]))
        lo = c1 - np.cumsum(np.exp(q[6:11]))
        edges = np.concatenate([[-np.inf], lo[::-1], [c1], up, [np.inf]])
        out = 0
        for k, mu in enumerate((-m / 2, m / 2)):
            p = np.maximum(np.diff(stats.norm.cdf(edges, mu)), 1e-12)
            out -= (n[k, :6] * np.log(p[:6] / p[:6].sum())).sum() + (n[k, 6:] * np.log(p[6:] / p[6:].sum())).sum()
        return out
    best = min((optimize.minimize(nll, np.r_[m, np.full(10, np.log(.3))], method="L-BFGS-B",
                                  bounds=[(-5, 8)] + [(-8, 3)] * 10) for m in (.3, 1., 2.)), key=lambda r: r.fun)
    return best.x[0] / d, d


def quadratic(curve):
    """Linear and quadratic coefficients of six values against confidence (M10); missing when three or fewer."""
    y = np.asarray(curve, float)
    ok = ~np.isnan(y)
    if ok.sum() <= 3:
        return np.array([np.nan, np.nan])
    x = np.arange(1, 7)[ok]
    p = np.polyfit(x - x.mean(), y[ok] - y[ok].mean(), 2)
    return np.array([p[1], p[0]])
