"""Loading and measures for the attentional blink task in OPENNEURO:ds001810.

Reteig, Newman, Ridderinkhof & Slagter (2022), PLoS ONE, doi:10.1371/journal.pone.0262718.

The dataset holds EEG. Behaviour is in the event codes: each trial's lag (stream onset 23 or 28),
whether T1 was right (T2 question, 60 or 61) and whether T2 was right (post-response cross, 70 or
71), all shifted by 61440 (the dataset's README). Files are read into memory from the URLs that
OpenNeuro gives for the pinned snapshot. Nothing is written to disk.

Where the methods come from (M1 to M6 are in the head of claims/reteig-2022.yaml, which cites the
paper and its code, github.com/lcreteig/AB-tDCS at 0afabfbe0e078c357c4538c9b9f8dc3780ad12d0):

- Accuracy, `cells`: M1. A trial counts when both answers have a code, as the task program writes
  a line once both answers are given (task/mainTask.sce, lines 341 to 408). The shares are those of
  load_data_study2 (src/func/behavioral_analysis.R, lines 62 to 70).
- `anova`: M2. Type III sums of squares, sum-to-zero contrasts, Greenhouse-Geisser correction,
  generalized eta squared with every factor manipulated (the afex defaults).
- `change_scores`, `partial_correlation`, `fisher_ci`: M3 and M4.
- `r_with_power`: the formula of pwr.r.test (R package pwr), two-sided.
- `inferiority_p`: the lower bound of TOSTr (R package TOSTER), Fisher z, one-sided.
- `prediction_interval`, `replication_bf0r`, `meta_analysis`: the claims prediction-interval,
  replication-bayes-factor and meta-analysis. The densities are those of osf.io/v7nux
  (estimationPosteriorU, lines 132 to 137, and repPosteriorU, lines 176 to 182) with its default
  uniform prior (priorRho with alpha = 1, lines 18 to 23).
- `study1_cells`: the columns and codes of the study 1 file, as its codebook gives them (README.md of
  the OSF data folder; src/func/load_data.Rmd, lines 61 to 81) and as format_study2 reads them
  (src/func/behavioral_analysis.R, lines 94 to 107).
- `align`: not from the paper. It serves only the check of the event codes against the task logs.
- Polarity codes of the source files and OSF logs: B anodal and D cathodal up to S21, D anodal and
  I cathodal from S22 (sourcedata/README of the dataset).

Outside data come from the authors' OSF project (doi:10.17605/OSF.IO/Y6HSF, component rju7f), each
file at its version 1: the study 1 accuracies, the side effect questionnaire, and the task logs of
study 2, which serve only to check the event codes and the exclusions.
"""

from __future__ import annotations

import hashlib
import io
import itertools
import re
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy import integrate, optimize, special, stats

DATASET, VERSION = "ds001810", "1.1.0"
OSF = "https://files.osf.io/v1/resources/rju7f/providers/osfstorage/"
OFFSET = 61440
BLOCKS, STIMS, LAGS = ["pre", "tDCS", "post"], ["anodal", "cathodal"], [3, 8]
KEYS = ["sub", "stim", "block"]
LOG_NAME = re.compile(r"AB_S\d+_\d([BDI])_(pre|tDCS|post)\d*\.txt")
_http = requests.Session()


def get(url: str, tries: int = 7, **kwargs) -> requests.Response:
    for attempt in range(tries):
        try:
            r = _http.get(url, timeout=60, **kwargs)
            if r.ok:
                return r
            problem = f"HTTP {r.status_code}"
        except requests.RequestException as error:
            problem = repr(error)
        if attempt < tries - 1:
            time.sleep(min(2 ** attempt, 30))
    raise OSError(f"{url}: {problem}")


# --- the dataset --------------------------------------------------------------

def snapshot_files() -> dict[str, dict]:
    """Every file of the pinned snapshot, by name, with its size, id (checksum) and URL."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, VERSION))
    for attempt in range(6):
        try:
            r = _http.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=120)
            files = r.json()["data"]["snapshot"]["files"]
            return {f["filename"]: f for f in files if not f["directory"]}
        except (requests.RequestException, ValueError, KeyError, TypeError):
            time.sleep(2 ** attempt)
    raise OSError("the snapshot's file list could not be read")


def read_text(files: dict, names: list[str]) -> dict[str, str]:
    with ThreadPoolExecutor(8) as pool:
        return dict(zip(names, pool.map(lambda n: get(files[n]["urls"][0]).text, names)))


def table(text: str) -> pd.DataFrame:
    return pd.read_csv(io.StringIO(text), sep="\t", na_values="n/a").dropna(how="all")


def block_of(name: str) -> tuple[int, str, str]:
    m = re.search(r"sub-(\d+)_ses-(anodal|cathodal)(pre|tDCS|post)_", name)
    return int(m[1]), m[2], m[3]


def codes_of_tsv(text: str) -> tuple[np.ndarray, np.ndarray]:
    """Event codes with the 61440 offset removed, and their onsets in seconds."""
    d = table(text)
    d = d[d.type == "STATUS"]
    return (d.value - OFFSET).round().astype(int).to_numpy(), d.onset.to_numpy()


def bdf_codes(file: dict) -> tuple[np.ndarray, np.ndarray]:
    """Event codes and onsets from the Status channel of a BDF file, read by byte ranges."""
    url = file["urls"][0]

    def part(start, stop):
        return get(url, headers={"Range": f"bytes={start}-{stop - 1}"}).content

    head = part(0, 256)
    header_bytes, n_channels = int(head[184:192]), int(head[252:256])
    fields = part(256, header_bytes)
    labels = [fields[16 * i:16 * (i + 1)].decode().strip() for i in range(n_channels)]
    at = 216 * n_channels
    n_samples = [int(fields[at + 8 * i:at + 8 * (i + 1)]) for i in range(n_channels)]
    status = labels.index("Status")
    record, before, wanted = 3 * sum(n_samples), 3 * sum(n_samples[:status]), 3 * n_samples[status]
    n_records = (file["size"] - header_bytes) // record
    starts = [header_bytes + i * record + before for i in range(n_records)]
    with ThreadPoolExecutor(12) as pool:
        raw = b"".join(pool.map(lambda s: part(s, s + wanted), starts))
    b = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(int)
    code = b[:, 0] + 256 * b[:, 1] - OFFSET
    change = np.flatnonzero(np.diff(code)) + 1
    change = change[code[change] != 0]
    return code[change], change / (n_samples[status] / float(head[244:252]))


def bdf_times(file: dict) -> tuple[pd.Timestamp, float]:
    """Start of a BDF recording and its length in minutes, from the header."""
    head = get(file["urls"][0], headers={"Range": "bytes=0-255"}).content
    return pd.to_datetime(head[168:184].decode(), format="%d.%m.%y%H.%M.%S"), int(head[236:244]) * float(head[244:252]) / 60


def trials(codes: np.ndarray, onsets: np.ndarray, block: tuple[int, str, str]) -> pd.DataFrame:
    """One row per letter stream: its lag, and T1 and T2 correct (missing when there is no code)."""
    start = np.flatnonzero(np.isin(codes, [23, 28]))
    rows = []
    for i, (a, b) in enumerate(zip(start, np.r_[start[1:], len(codes)])):
        window = codes[a:b]
        t1, t2 = window[np.isin(window, [60, 61])], window[np.isin(window, [70, 71])]
        assert len(t1) <= 1 and len(t2) <= 1, "more than one answer code in a trial"
        rows.append((*block, i, int(codes[a]) - 20, t1[0] - 60 if len(t1) else np.nan,
                     t2[0] - 70 if len(t2) else np.nan, onsets[a], i == len(start) - 1))
    return pd.DataFrame(rows, columns=[*KEYS, "trial", "lag", "T1", "T2", "onset", "last"])


def complete(t: pd.DataFrame) -> pd.DataFrame:
    return t[t["T1"].notna() & t["T2"].notna()]


def align(coded: pd.DataFrame, log: pd.DataFrame) -> list[tuple]:
    """Pair the letter streams of a block with the lines of its task log, in order, at least cost.

    A stream or line with no partner costs 10, and so does a pair that differs in lag, T1 or T2. An
    answer without a code differs from nothing. An unlogged stream costs 9 at the start or end of a log
    file, where the task program was started or stopped. This only decides between places that are
    otherwise equal, when neighbouring trials look the same. Returns (stream, line, differs), with None
    for a missing partner.
    """
    a, b = (t[["lag", "T1", "T2"]].to_numpy(float) for t in (coded, log))
    differs = ((a[:, None] != b[None]) & ~np.isnan(a)[:, None]).any(axis=2).astype(int)
    n, m = differs.shape
    file = log["file"].to_numpy()
    skip = np.where(np.r_[True, file[1:] != file[:-1], True], 9, 10)
    cost, steps = np.zeros((n + 1, m + 1), int), 10 * np.arange(m + 1)
    cost[0] = steps
    for i in range(n):
        best = cost[i] + skip
        best[1:] = np.minimum(best[1:], cost[i, :-1] + 10 * differs[i])
        cost[i + 1] = np.minimum.accumulate(best - steps) + steps
    pairs, i, j = [], n, m
    while i or j:
        if i and cost[i, j] == cost[i - 1, j] + skip[j]:
            i -= 1
            pairs.append((i, None, False))
        elif i and j and cost[i, j] == cost[i - 1, j - 1] + 10 * differs[i - 1, j - 1]:
            i, j = i - 1, j - 1
            pairs.append((i, j, bool(differs[i, j])))
        else:
            j -= 1
            pairs.append((None, j, False))
    return pairs[::-1]


# --- the authors' OSF project ---------------------------------------------------

def _osf_folder(path: str, tries: int = 7) -> list[dict]:
    return [x["attributes"] for x in get(OSF + path.lstrip("/") + "?meta=", tries).json()["data"]]


def osf_listing() -> dict[str, dict]:
    """The items at the top of the OSF component's data folder, by name, with sha256 and version."""
    top = [a for a in _osf_folder("") if a["name"] == "data"][0]
    return {a["name"]: a for a in _osf_folder(top["path"])}


def osf_text(item: dict, tries: int = 12) -> str:
    return get(OSF + item["path"].lstrip("/") + "?version=1", tries).text


def _unzip(content: bytes, items: list[dict]) -> dict[str, str]:
    """The files of a zipped OSF folder that are at version 1 and have the listed sha256."""
    archive = zipfile.ZipFile(io.BytesIO(content))
    held = {n.rsplit("/", 1)[-1]: n for n in archive.namelist()}
    out = {}
    for item in items:
        data = archive.read(held[item["name"]]) if item["name"] in held else b""
        if item["extra"]["version"] == 1 and hashlib.sha256(data).hexdigest() == item["extra"]["hashes"]["sha256"]:
            out[item["name"]] = data.decode()
    return out


def osf_logs(listing: dict, subjects, minutes: float = 12) -> tuple[pd.DataFrame, list]:
    """The task logs of study 2, and the blocks whose log could not be fetched.

    Files of one block are joined, as the paper's loader does, and `file` tells them apart. OSF limits
    the rate of requests, so each participant's folder is read as one zip file, whose files are checked
    against the listed sha256. A file that fails the check is asked for on its own, at version 1. A
    refused request is made again, for at most `minutes` in all. The logs only check the dataset, so a
    log that cannot be had does not stop the run.
    """
    deadline = time.time() + minutes * 60

    def patient(function, *args):
        while time.time() < deadline:
            try:
                return function(*args)
            except (OSError, zipfile.BadZipFile):
                time.sleep(4)
        return None

    def folder(s):
        path = listing[f"S{s:02d}"]["path"]
        items = patient(_osf_folder, path, 1)
        if items is None:
            return None
        items = sorted((a for a in items if LOG_NAME.fullmatch(a["name"])), key=lambda a: a["name"])
        texts = patient(lambda: _unzip(get(OSF + path.lstrip("/") + "?zip=", 1).content, items)) or {}
        return [(a["name"], texts.get(a["name"]) or patient(osf_text, a, 1)) for a in items]

    subjects, found, texts, missing = sorted(subjects), [], [], []
    with ThreadPoolExecutor(4) as pool:
        for s, logs in zip(subjects, pool.map(folder, subjects)):
            if logs is None:
                missing += [(s, stim, block) for stim in STIMS for block in BLOCKS]
            for name, text in logs or []:
                m = LOG_NAME.fullmatch(name)
                anodal = "B" if s <= 21 else "D"
                found.append(((s, "anodal" if m[1] == anodal else "cathodal", m[2]), name))
                texts.append(text)
    missing += [block for (block, _), text in zip(found, texts) if text is None]
    parts = []
    for number, ((block, _), text) in enumerate(zip(found, texts)):
        if block in missing:
            continue
        d = pd.read_csv(io.StringIO(text), sep="\t")
        if len(d):
            parts.append(pd.DataFrame({"sub": block[0], "stim": block[1], "block": block[2],
                                       "lag": d.lag.astype(int), "T1": d.T1acc.astype(float),
                                       "T2": d.T2acc.astype(float), "file": number}))
    return pd.concat(parts, ignore_index=True), sorted(set(missing))


def study1_cells(text: str) -> tuple[pd.DataFrame, pd.Series]:
    """Study 1, T2|T1 accuracy per cell on trials without a prime, and the session order.

    Columns are named block, polarity, target, lag, prime. Blocks: v before, t during, n after tDCS.
    Polarity: b anodal, d cathodal. Target NB is T2|T1 accuracy. NP is no prime. First_Session is 1
    for anodal first and 2 for cathodal first. Sources in the head of this file.
    """
    d = pd.read_csv(io.StringIO(text), sep="\t", decimal=",").set_index("fileno")
    parts = [pd.DataFrame({"sub": d.index, "stim": stim, "block": block, "lag": lag,
                           "T2T1": d[f"{b}{s}_NB_{lag}_NP"].to_numpy()})
             for b, block in zip("vtn", BLOCKS) for s, stim in zip("bd", STIMS) for lag in (2, 4, 10)]
    return pd.concat(parts, ignore_index=True), d.First_Session.astype(float)


def with_lag3(cells1: pd.DataFrame) -> pd.DataFrame:
    """M6: study 1 with lag 3 as the mean of lags 2 and 4, and lag 10."""
    w = cells1.pivot(index=KEYS, columns="lag", values="T2T1")
    w[3] = (w[2] + w[4]) / 2
    return w[[3, 10]].stack().rename("T2T1").reset_index()


# --- measures -------------------------------------------------------------------

def cells(t: pd.DataFrame) -> pd.DataFrame:
    """M1: trials, T1 accuracy and T2|T1 accuracy per participant, stimulation, block and lag."""
    by = [*KEYS, "lag"]
    out = t.groupby(by).agg(n=("T1", "size"), T1=("T1", "mean"))
    out["T2T1"] = t[t["T1"] == 1].groupby(by)["T2"].mean()
    return out.reset_index()


def anova(c: pd.DataFrame, order: pd.Series, dv: str) -> pd.DataFrame:
    """M2. `order` gives each participant's first polarity."""
    factors = {"Block": BLOCKS, "Stimulation": STIMS, "Lag": LAGS}
    wide = c.pivot(index="sub", columns=["block", "stim", "lag"], values=dv)
    y = wide[list(itertools.product(*factors.values()))].to_numpy()
    assert np.isfinite(y).all()
    x = np.c_[np.ones(len(y)), np.where(order.loc[wide.index] == "anodal", 1.0, -1.0)]
    inverse, df_error = np.linalg.inv(x.T @ x), len(y) - 2

    def contrasts(k):
        return np.linalg.qr(np.c_[np.ones(k), np.eye(k)[:, :k - 1]])[0][:, 1:]

    rows, total_error = [], 0.0
    for size in range(4):
        for used in itertools.combinations(factors, size):
            m = np.ones((1, 1))
            for name, levels in factors.items():
                k = len(levels)
                m = np.kron(m, contrasts(k) if name in used else np.ones((k, 1)) / np.sqrt(k))
            z = y @ m
            beta = inverse @ x.T @ z
            s = (z - x @ beta).T @ (z - x @ beta)
            q, error = m.shape[1], np.trace(s)
            epsilon = error ** 2 / (q * np.sum(s * s))
            total_error += error
            for j, prefix in enumerate([[], ["Session order"]]):
                if used or j:
                    rows.append((" x ".join(prefix + list(used)), beta[j] @ beta[j] / inverse[j, j],
                                 error, q, epsilon))
    out = []
    for term, effect, error, q, epsilon in rows:
        f, df1, df2 = (effect / q) / (error / (q * df_error)), q * epsilon, q * epsilon * df_error
        out.append((term, f, df1, df2, stats.f.sf(f, df1, df2), effect / (effect + total_error)))
    return pd.DataFrame(out, columns=["term", "F", "df1", "df2", "p", "ges"]).set_index("term")


def ab_magnitude(c: pd.DataFrame, short: int = 3, long: int = 8) -> pd.DataFrame:
    w = c.pivot(index=KEYS, columns="lag", values="T2T1")
    return (w[long] - w[short]).unstack("block")


def change_scores(c: pd.DataFrame, block: str = "tDCS", short: int = 3, long: int = 8) -> pd.DataFrame:
    """M3: AB magnitude in `block` minus baseline, one row per participant."""
    m = ab_magnitude(c, short, long)
    return (m[block] - m["pre"]).unstack("stim")[STIMS]


def partial_correlation(change: pd.DataFrame, order: pd.Series) -> tuple[float, float]:
    """M4: r of anodal with cathodal change scores given session order, and its two-sided p."""
    r = np.corrcoef(np.c_[change.to_numpy(), order.loc[change.index].to_numpy(float)].T)
    partial = (r[0, 1] - r[0, 2] * r[1, 2]) / np.sqrt((1 - r[0, 2] ** 2) * (1 - r[1, 2] ** 2))
    df = len(change) - 3
    return partial, 2 * stats.t.sf(abs(partial) * np.sqrt(df / (1 - partial ** 2)), df)


def fisher_ci(r: float, n: int, level: float = 0.95) -> tuple[float, float]:
    half = stats.norm.ppf(0.5 + level / 2) / np.sqrt(n - 3)
    return np.tanh(np.arctanh(r) - half), np.tanh(np.arctanh(r) + half)


def r_with_power(n: int, power: float = 0.33, alpha: float = 0.05) -> float:
    t = stats.t.isf(alpha / 2, n - 2)
    critical = np.arctanh(np.sqrt(t ** 2 / (t ** 2 + n - 2)))

    def excess(r):
        z = np.arctanh(r) + r / (2 * (n - 1))
        return (stats.norm.cdf((z - critical) * np.sqrt(n - 3))
                + stats.norm.cdf((-z - critical) * np.sqrt(n - 3)) - power)

    return optimize.brentq(excess, 1e-6, 0.99)


def inferiority_p(r: float, n: int, bound: float) -> float:
    """One-sided p that r is above -bound."""
    return stats.norm.sf((np.arctanh(r) + np.arctanh(bound)) * np.sqrt(n - 3))


def prediction_interval(r1: float, n1: int, n2: int) -> tuple[float, float]:
    (l1, u1), (l2, u2) = fisher_ci(r1, n1), fisher_ci(r1, n2)
    return r1 - np.hypot(r1 - l1, u2 - r1), r1 + np.hypot(u1 - r1, r1 - l2)


def replication_bf0r(r1: float, n1: int, r2: float, n2: int) -> float:
    """Density at 0 after both studies over the density at 0 after study 1."""
    def hyper(rho):
        return special.hyp2f1(0.5, 0.5, (2 * n1 - 1) / 2, 0.5 + 0.5 * r1 * rho)

    def after_one(rho):
        return (1 - rho ** 2) ** ((n1 - 1) / 2) / (1 - rho * r1) ** ((2 * n1 - 3) / 2) * hyper(rho)

    def after_both(rho):
        return ((1 - rho ** 2) ** ((n1 + n2 - 2) / 2) * hyper(rho)
                / ((1 - rho * r2) ** ((2 * n2 - 3) / 2) * (1 - rho * r1) ** ((2 * n1 - 3) / 2)))

    def at_zero(density):
        return density(0.0) / integrate.quad(density, -1, 1)[0]

    return at_zero(after_both) / at_zero(after_one)


def meta_analysis(r1: float, n1: int, r2: float, n2: int) -> tuple[float, float, float, float]:
    """Fixed effects on Fisher z with variance 1/(n - 3): r, its 95% CI and two-sided p."""
    weights = np.array([n1 - 3, n2 - 3])
    z, se = np.average(np.arctanh([r1, r2]), weights=weights), weights.sum() ** -0.5
    half = stats.norm.ppf(0.975) * se
    return np.tanh(z), np.tanh(z - half), np.tanh(z + half), 2 * stats.norm.sf(abs(z) / se)
