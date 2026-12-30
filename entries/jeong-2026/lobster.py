"""Loading and measures for DRYAD:v9s4mw78c, the recordings of Jeong & Choi (eLife, doi:10.7554/elife.93994).

The files are read in place from /tmp/dryad/v9s4mw78c/418976/ (docs/archives/dryad.md), into memory;
nothing is copied or written.

Where the parameters come from. "Methods" is the paper's; "code" is https://github.com/knowblesse/Lobster
at commit 2b74d2c, and three functions deleted from it, read at the parent of commit aae953e. Every one is
in the header of claims/jeong-2026.yaml, which cites the same places.

- Valid beam release (head withdrawal), beam break leading to the first lick, avoidance and escape:
  getTimepointFromParsedData.m and analyticValueExtractor.m.
- Zones: LocationRegressionHelper.py (loadData). N-zone, column below 225 px; E-zone, inside a beam block;
  F-zone, the rest. As in that code, the class is (not N) + (in a beam block), so a bin that is both in a
  beam block and below 225 px gets class 1.
- Centre of the E-zone at row 280, column 640 px (LocationRegressor.py); 0.169 cm per px
  (AnalyzeFineDistanceData.m).
- Gaussian kernel, SD 100 ms, length 1000 ms, on spikes at 1000 Hz (Methods, Spatial decoding data
  preparation); MATLAB's gausswin(999, 4.995), as generateWholeSessionUnitdata.m calls it.
- Event vectors: 80 bins of 50 ms, 2 s either side (Methods, Behavior-responsive unit analysis; AlignEvent.m).
"""
from __future__ import annotations

import io
import re
import zipfile
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.io import loadmat
from scipy.signal import fftconvolve, oaconvolve

# Where the registry stages an archive's files, <staged>/<archive>/<id>/<version>/ (tools/archives, STAGED; docs/archives/dryad.md,
# "Staged, not streamed"). Dryad gives files only to a token that a notebook does not have.
STAGED = Path("/tmp")
ROOT = str(STAGED / "dryad" / "v9s4mw78c" / "418976") + "/"
PAPER = "jeong-2026"
PX2CM = 0.169
CENTRE_RC = (280.0, 640.0)
NEST_COL = 225.0
RATE = 20                 # bins per second
SKIP_S = 10               # the deposited vectors start 10 s into the session (code, Batch_generateWholeSessionUnitdata.m)


def seed(claim: str, extra: int = 0) -> int:
    """The seed the protocol fixes for a claim."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + extra


def gausswin(n: int = 999, alpha: float = 999 / 200) -> np.ndarray:
    k = np.arange(n) - (n - 1) / 2
    return np.exp(-0.5 * (alpha * k / ((n - 1) / 2)) ** 2)


KERNEL = gausswin()


def _zip(name):
    return zipfile.ZipFile(ROOT + name)


def session_names() -> tuple[list[str], list[str]]:
    """(40 Lobsterbot recording sessions, 9 control sessions), by the names in BehaviorData.zip."""
    with _zip("BehaviorData.zip") as z:
        names = sorted(n[:-4] for n in z.namelist() if n.endswith(".mat"))
    lob = [n for n in names if re.search(r"_[PI]L$", n)]
    return lob, [n for n in names if n not in lob]


def rat(name: str) -> str:
    return name[1:].split("-")[0]


def region(name: str) -> str:
    return name[-2:]


def load_behavior(name: str) -> dict:
    """One session's events. `trials` lists dicts with times in s; `on`, `off` absolute, `ir`, `lick`,
    `attack` absolute too (the file holds them relative to the trial's onset in ParsedData)."""
    with _zip("BehaviorData.zip") as z:
        m = loadmat(io.BytesIO(z.read(name + ".mat")))
    trials = []
    for row in m["ParsedData"]:
        on, off = row[0].ravel()
        ir, lick, attack = (np.asarray(x, float).reshape(-1, 2) + on if np.size(x) else np.zeros((0, 2)) for x in row[1:4])
        trials.append(dict(on=on, off=off, ir=ir, lick=lick, attack=attack))
    return dict(name=name, trials=trials, Trials=m["Trials"], IRs=m["IRs"], Licks=m["Licks"], Attacks=m["Attacks"])


def event_times(beh: dict) -> pd.DataFrame:
    """Per trial, absolute times (s): gate opening and closing, first beam break, first lick, the beam break that
    leads to it, the attack (or for a session without a robot, gate closure 6 s after the first lick), the valid
    beam release, and the outcome A (release before the attack) or E (at or after it)."""
    rows = []
    for t in beh["trials"]:
        lick = t["lick"][0, 0]
        robot = len(t["attack"]) > 0
        attack = t["attack"][0, 0] if robot else lick + 6.0
        before = t["ir"][t["ir"][:, 0] < attack]
        rows.append(dict(on=t["on"], off=t["off"], first_ir=t["ir"][0, 0], lick=lick,
                         valid_ir=t["ir"][t["ir"][:, 0] < lick][-1, 0], attack=attack, hw=before[-1, 1],
                         last_ir_off=t["ir"].max(), n_lick=len(t["lick"]), robot=robot))
    e = pd.DataFrame(rows)
    e["outcome"] = np.where(e.hw >= e.attack, "E", "A")
    e["delay"] = np.where(e.attack - e.lick > 4.5, 6, 3)     # getAttackSeconds.m
    return e


def _spikes(name: str) -> list[tuple[str, np.ndarray, int, int]]:
    with _zip("raw.zip") as z:
        files = sorted(n for n in z.namelist() if n.startswith(name + "/recording/") and n.endswith(".mat"))
        out = []
        for f in files:
            su = loadmat(io.BytesIO(z.read(f)))["SU"]
            out.append((f.split("/")[-1], su[:, 0].copy(), int(su[0, 1]), int(su[0, 2])))
    return out


def load_spikes(names: list[str], workers: int = 4) -> dict[str, list]:
    """Per session, (file, spike times in s, tetrode, cell) of every sorted unit, in file-name order."""
    with ProcessPoolExecutor(workers) as ex:
        return dict(zip(names, ex.map(_spikes, names)))


def _fine(name: str) -> dict:
    with _zip("FineDistanceDataset.zip") as z:
        files = {n.split("/")[-1]: n for n in z.namelist() if n.startswith(name + "/") and not n.endswith("/")}
        def get(end):
            return z.read(next(v for k, v in files.items() if k.endswith(end)))
        X = pd.read_csv(io.BytesIO(get("_wholeSessionUnitData.csv")), header=None).to_numpy(float)
        track = pd.read_csv(io.BytesIO(get("_buttered.csv")), header=None, sep="\t").to_numpy(float)
        frame = loadmat(io.BytesIO(get("_frameInfo.mat")))
        rank = np.loadtxt(io.BytesIO(get("FI_rank.csv")), dtype=int, ndmin=1)
        nnb = np.loadtxt(io.BytesIO(get("bool_distracted.csv"))) if "bool_distracted.csv" in files else None
        fps = float(get("FPS.txt"))
    n_zero = int((np.diff(track[:, 0]) < 0).any() and (track[1:, 0] == 0).sum())   # rows with frame number 0 after the last label
    track = track[np.r_[True, track[1:, 0] > 0]]
    number, ftime = frame["frameNumber"].ravel().astype(float), frame["frameTime"].ravel()
    bad = np.where(np.diff(number) < 0)[0]                   # loadData, "cure weird frame number"
    number[bad] = (number[bad - 1] + number[bad + 1]) / 2
    t = SKIP_S + (np.arange(len(X)) + 0.5) / RATE
    f = np.interp(t, ftime, number)
    r, c = np.interp(f, track[:, 0], track[:, 1]), np.interp(f, track[:, 0], track[:, 2])
    return dict(name=name, X=X, t=t, r=r, c=c, frame=f, rank=rank, nnb=nnb, fps=fps, n_bad=len(bad), n_zero=n_zero,
                track=track, ftime=ftime, number=number, t_outside=(t < ftime[0]).sum() + (t > ftime[-1]).sum(),
                f_outside=int((f > track[-1, 0]).sum()))


def load_fine(names: list[str], workers: int = 4) -> dict[str, dict]:
    """Per session: the deposited 50 ms vectors X (z-scored, not clipped), the bin centres t (s), the head's row
    and column (px), distance to the E-zone's centre (cm) and zone (0 N, 1 F, 2 E)."""
    with ProcessPoolExecutor(workers) as ex:
        out = dict(zip(names, ex.map(_fine, names)))
    for n, d in out.items():
        beh = load_behavior(n)
        ir = np.vstack([x["ir"] for x in beh["trials"]])
        in_ir = np.zeros(len(d["t"]), bool)
        for a, b in ir:
            in_ir |= (a < d["t"]) & (d["t"] < b)
        nest = d["c"] < NEST_COL
        d["zone"] = (~nest).astype(int) + in_ir.astype(int)
        d["nest_and_beam"] = int((nest & in_ir).sum())
        d["dist"] = PX2CM * np.hypot(d["r"] - CENTRE_RC[0], d["c"] - CENTRE_RC[1])
        gate = np.zeros(len(d["t"]), bool)
        for k, x in enumerate(beh["trials"]):
            gate |= (x["on"] < d["t"]) & (d["t"] < x["off"])
        first = beh["trials"][0]
        d["gate_open"] = gate
        d["gate_open_but_first"] = gate & ~((first["on"] < d["t"]) & (d["t"] < first["off"]))
    return out


# --- event vectors and clustering ---------------------------------------------

def peri_event(spk: np.ndarray, events: np.ndarray, half: float = 2.0, nbin: int = 80) -> np.ndarray:
    """Spike counts per event and 50 ms bin (AlignEvent.m)."""
    edges = np.linspace(-half, half, nbin + 1)
    idx = np.searchsorted(spk, (np.asarray(events)[:, None] + edges[None]).ravel()).reshape(len(events), nbin + 1)
    return np.diff(idx, axis=1)


def event_vector(spk, events, base_events) -> np.ndarray:
    """Trial-averaged counts, normalised by mean and SD over the 80 bins around gate opening."""
    base = peri_event(spk, base_events).mean(0)
    return (peri_event(spk, events).mean(0) - base.mean()) / base.std(ddof=1)


def cluster_merge(V: np.ndarray, k: int = 8, weighted: bool = True, history: tuple = ()) -> np.ndarray:
    """The Methods' clustering: the most correlated pair is merged into a pseudo-unit with the average response,
    weighted by the number of units (`weighted`) or the plain mean of the two, until k remain. Labels 0..k-1."""
    n = len(V)
    W = V.astype(float).copy()
    size = np.ones(n)
    alive = np.ones(n, bool)
    lab = np.arange(n)
    def unit(x):
        x = x - x.mean(-1, keepdims=True)
        return x / np.linalg.norm(x, axis=-1, keepdims=True)
    U = unit(W)
    R = U @ U.T
    np.fill_diagonal(R, -np.inf)
    for _ in range(n - k):
        i, j = np.unravel_index(np.argmax(R), R.shape)
        a, b = (size[i], size[j]) if weighted else (1.0, 1.0)
        W[i] = (a * W[i] + b * W[j]) / (a + b)
        size[i] += size[j]
        alive[j] = False
        lab[lab == j] = i
        U[i] = unit(W[i])
        r = U @ U[i]
        r[~alive] = -np.inf
        r[i] = -np.inf
        R[i], R[:, i] = r, r
        R[j], R[:, j] = -np.inf, -np.inf
    return np.unique(lab, return_inverse=True)[1]


def cluster_code(V: np.ndarray, k: int = 8) -> np.ndarray:
    """groupUnits.m: average linkage on correlation distance, cut at k clusters."""
    from scipy.cluster.hierarchy import fcluster, linkage
    return fcluster(linkage(V, "average", metric="correlation"), k, "maxclust") - 1


def valid_groups(lab: np.ndarray, cutoff: int = 50) -> np.ndarray:
    """Groups with `cutoff` units or more, numbered 1, 2, ... by size; 0 for the rest."""
    n = np.bincount(lab)
    out = np.zeros(len(lab), int)
    for g, i in enumerate([i for i in np.argsort(-n, kind="stable") if n[i] >= cutoff], 1):
        out[lab == i] = g
    return out


def unit_vectors(spikes: dict, ev: dict) -> tuple[dict, np.ndarray, np.ndarray]:
    """Event vectors of every unit, in session and file order, around the first lick, the beam break leading to it
    and the valid beam release; the session name and the unit's number in it, per unit."""
    V = {k: [] for k in ("lick", "valid_ir", "hw")}
    names, number = [], []
    for n, units in spikes.items():
        for i, u in enumerate(units):
            for k in V:
                V[k].append(event_vector(u[1], ev[n][k], ev[n].on))
            names.append(n)
            number.append(i)
    return {k: np.array(v) for k, v in V.items()}, np.array(names), np.array(number)


METHODS = {"methods, weighted": lambda v, k=8: cluster_merge(v, k, True),
           "methods, unweighted": lambda v, k=8: cluster_merge(v, k, False),
           "code": lambda v, k=8: cluster_code(v, k)}


def unit_types(he: np.ndarray, hw: np.ndarray) -> np.ndarray:
    """1 for units of HE1 and HW1, 2 for HE2 and HW2, 0 for the others."""
    return np.where((he == 1) & (hw == 1), 1, np.where((he == 2) & (hw == 2), 2, 0))


# --- classifier data ----------------------------------------------------------

def _vectors(args) -> list[tuple[np.ndarray, np.ndarray]]:
    spikes, ev, windows, whole = args
    hw, avoid = ev.hw.to_numpy() * 1000, (ev.outcome == "A").to_numpy()
    end = (int(np.ceil(ev.off.iloc[-1])) + 10) * 1000
    trains = []
    for _, s, *_ in spikes:
        ms = np.round(s * 1000).astype(int)
        train = np.zeros(max(ms[-1] + 10000, end))
        train[ms[ms > 0] - 1] = 1
        smooth = oaconvolve(train, KERNEL, "same")
        trains.append((train, smooth, smooth.mean(), smooth.std(ddof=1)))
    nmax = min(len(t[0]) for t in trains)
    out = []
    for a, b in windows:
        lo, width = np.round(hw + a * 1000).astype(int), int(round((b - a) * 1000))
        ok = (lo >= 1) & (lo + width <= nmax)
        order = np.r_[np.where(ok & avoid)[0], np.where(ok & ~avoid)[0]]
        take = lo[order][:, None] + np.arange(width)
        X = np.zeros((len(order), len(trains), width // 50))
        for u, (train, smooth, m, sd) in enumerate(trains):
            seg = smooth[take] if whole else fftconvolve(train[take], KERNEL[None], "same", axes=1)
            X[:, u] = ((seg - m) / sd).reshape(len(order), -1, 50).mean(2)
        out.append((X.reshape(len(order), -1), avoid[order].astype(int)))
    return out


def classifier_vectors(spikes: dict, ev: dict, windows: list, whole: bool = False, workers: int = 4) -> dict:
    """Per session, for each 2 s window (s, relative to the valid beam release), X (trials by 40 bins per unit) and y
    (1 avoidance, 0 escape), as the Methods (Naive Bayes classifier) and generateEventClassifierDataset.m make them:
    the kernel is applied to the window's own spikes, and the result normalised by the mean and SD of the whole
    smoothed train. `whole` cuts the window out of the smoothed train instead, so spikes just outside it count, which
    is how the deposited vectors were made (the notebook shows it). Trials whose window leaves the recording are
    dropped. Avoidance trials come first, as in the code."""
    with ProcessPoolExecutor(workers) as ex:
        return dict(zip(spikes, ex.map(_vectors, [(spikes[n], ev[n], windows, whole) for n in spikes])))


# --- naive Bayes --------------------------------------------------------------

def balanced(y, pred) -> float:
    return 0.5 * ((pred[y == 1] == 1).mean() + (pred[y == 0] == 0).mean())


def folds(y, k: int = 5):
    from sklearn.model_selection import StratifiedKFold
    return list(StratifiedKFold(k, shuffle=True, random_state=622).split(np.zeros(len(y)), y))   # random_state: code


def _bnb(B, y):
    """Bernoulli naive Bayes, uniform prior, alpha 1: log P(active | class) for classes 0 and 1."""
    lp = np.stack([np.log(B[y == c].sum(0) + 1.0) - np.log((y == c).sum() + 2.0) for c in (0, 1)])
    lq = np.log1p(-np.exp(lp))
    return lp, (lp[1] - lq[1]) - (lp[0] - lq[0]), (lq[1] - lq[0]).sum()


def classify(X, y, rng, repeats: int = 0, per_bin: bool = False, nbin: int = 40) -> dict:
    """Stratified fivefold classification of avoidance (1) against escape (0) as HierarchicalEventClassifier.py does it:
    values above 0 count as active, the control is trained on shuffled labels. With `repeats`, the accuracy lost when
    one unit's bins are shuffled over trials, together or (`per_bin`) each on its own."""
    B = (X > 0).astype(float)
    n, nu = len(y), B.shape[1] // nbin
    pred, fake = np.zeros(n, int), np.zeros(n, int)
    logp = np.zeros((5, 2, nu))
    pfi = np.zeros((n, nu, repeats), np.int8)
    ce, pfi_ce = np.zeros(n), np.zeros((nu, repeats))
    for k, (tr, te) in enumerate(folds(y)):
        lp, w, c = _bnb(B[tr], y[tr])
        s = B[te] @ w + c
        pred[te] = s >= 0
        ce[te] = np.logaddexp(0, -s * (2 * y[te] - 1))
        _, wf, cf = _bnb(B[tr], rng.permutation(y[tr]))
        fake[te] = B[te] @ wf + cf >= 0
        logp[k] = lp.reshape(2, nu, nbin).sum(2)
        if repeats:
            part = (B * w).reshape(n, nu, nbin)
            tot = part.sum(2)
            for r in range(repeats):
                for u in range(nu):
                    if per_bin:
                        new = sum(part[rng.permutation(n)[te], u, b] for b in range(nbin))
                    else:
                        new = tot[rng.permutation(n)[te], u]
                    s2 = s - tot[te, u] + new
                    pfi[te, u, r] = s2 >= 0
                    pfi_ce[u, r] += np.logaddexp(0, -s2 * (2 * y[te] - 1)).sum() / n
    out = dict(acc=balanced(y, pred), fake=balanced(y, fake), logp=logp.mean(0), ce=ce.mean())
    if repeats:
        drop = np.array([[out["acc"] - balanced(y, pfi[:, u, r]) for r in range(repeats)] for u in range(nu)]).mean(1)
        out["pfi_raw"] = drop
        out["pfi_ce"] = pfi_ce.mean(1) - out["ce"]      # the code's cross-entropy score
        out["pfi"] = drop if out["acc"] > out["fake"] else np.zeros(nu)     # permutation_feature_importance.m
    return out


def log_odds(logp: np.ndarray, code: bool = False) -> np.ndarray:
    """Log odds ratio of the Methods, avoidance (row 1) over escape (row 0); `code` multiplies by 1 - P(unit | AW)
    where the Methods divide (oddRatio.m)."""
    e, a = logp
    s = -1 if code else 1
    return a - e + np.log1p(-np.exp(e)) - s * np.log1p(-np.exp(a))


def rout(x: np.ndarray, q: float = 0.01) -> np.ndarray:
    """Outliers of one column by ROUT (Motulsky & Brown 2006, the method in Prism): a robust (Lorentzian) centre, the
    68.27th percentile of the absolute residuals as the robust SD, and a false discovery rate q on the largest 30%."""
    from scipy.stats import t
    n = len(x)
    m = np.median(x)
    for _ in range(100):
        s = np.percentile(np.abs(x - m), 68.27) * n / (n - 1)
        w = 1 / (1 + ((x - m) / s) ** 2)
        m = (w * x).sum() / w.sum()
    r = np.abs(x - m)
    s = np.percentile(r, 68.27) * n / (n - 1)
    order = np.argsort(r)
    out = np.zeros(n, bool)
    for i in range(int(0.7 * n), n):
        if 2 * t.sf(r[order[i]] / s, n - 1) < q * (n - i) / n:
            out[order[i:]] = True
            break
    return out
