"""Load PhysioNet sgamp 1.0.0 (squid giant axons) and take spike-triggered averages of its stimulus current.

Where each choice comes from:
- units: the project's page (membrane potential x 0.1; 1 V = 5 uA/cm2; the current with the stimulus off is zero);
- a spike is a peak above 0 mV, aligned at that peak, 20 msec window, W1/W2, 0.05 to 1 Hz: the claims file;
- upstroke (W2): the maximum second derivative of voltage in the 5 msec before the peak (claims file);
- samples are averaged in tens, 125 to 12.5 kHz: a standard choice (0.08 msec, against currents that rise in 0.25);
- which spikes count (`triggers`): an assumption, explained there.
"""
import hashlib
import io
import re
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy.linalg import toeplitz
from scipy.signal import find_peaks

DATASET, VERSION = "sgamp", "1.0.0"
URL = f"https://physionet.org/files/{DATASET}/{VERSION}/"
SUMS_SHA256 = "2aef9d09de84c7a662289e2dba66ea63bd9cd574ad1b268354a006897d75a40f"   # of SHA256SUMS.txt, target list
FS = 12500.0           # Hz, after averaging samples in tens
W = 250                # samples in the 20 msec window
MS = 1000 / FS
QUIET = 50.0           # msec without a spike before a spike that counts as elicited (see `triggers`)
SUMS = {}


def fetch(path):
    """One file of the pinned version, checked against its published SHA-256."""
    for wait in (1, 3, 9, 27, 0):
        try:
            r = requests.get(URL + path, timeout=120)
            if r.ok: break
        except requests.RequestException:
            if not wait: raise
        time.sleep(wait)
    r.raise_for_status()
    digest = hashlib.sha256(r.content).hexdigest()
    expected = SUMS_SHA256 if path == "SHA256SUMS.txt" else SUMS[path]
    if digest != expected: raise ValueError(f"{path}: SHA-256 differs")
    return r.content


def load_sums():
    for line in fetch("SHA256SUMS.txt").decode().splitlines():
        digest, path = line.split(None, 1); SUMS[path.strip()] = digest
    return SUMS


def read_trial(name):
    """Both channels of raw/<name> in mV and uA/cm2, with the stimulus period and the spikes."""
    header = fetch(f"raw/{name}.hea").decode()
    x = np.frombuffer(fetch(f"raw/{name}.dat"), "<i2").reshape(-1, 2)
    fs = int(header.split()[2]); gains = re.findall(r"16 ([\d.]+)\((-?\d+)\)/(\S+)", header)
    q = len(x) // 10 * 10
    v, i = [((x[:q, k] - float(g[1])) / float(g[0])).reshape(-1, 10).mean(1) for k, g in enumerate(gains)]
    t = dict(name=name, axon=int(name[1]), trial=int(name[3:]), fs=fs, seconds=len(x) / fs, units=gains[0][2],
             v=(v * 100).astype("f4"), raw_i=(i * 5).astype("f4"))
    t["spikes"] = find_peaks(t["v"], height=0, distance=int(0.003 * FS), prominence=30)[0]
    sd = t["raw_i"][:len(t["raw_i"]) // W * W].reshape(-1, W).std(1)       # stimulus on: 20 msec blocks that vary
    on = np.flatnonzero(sd > max(0.25 * np.median(sd[sd > 0.02]) if (sd > 0.02).any() else 0.02, 0.012))
    a, b = on[0] * W, (on[-1] + 1) * W
    t["a"], t["b"] = int(a), int(b)
    t["zero"] = float(np.median(t["raw_i"][:a - 125]))
    t["i"] = t["raw_i"] - t["zero"]
    return t


def load_all(workers=6):
    names = sorted(p[4:-4] for p in SUMS if p.startswith("raw/") and p.endswith(".hea"))
    with ThreadPoolExecutor(workers) as pool:
        return {t["name"]: t for t in pool.map(read_trial, names)}


def tables():
    """Irms.txt and the trial table of Recording-Info.ods, one row a trial."""
    irms = {}
    for line in fetch("Irms.txt").decode().split("\n"):
        if line.strip():
            k, val = line.split(); a, n = k.split("."); irms[f"a{a}t{n}"] = val
    raw = pd.read_excel(io.BytesIO(fetch("Recording-Info.ods")), engine="odf", header=None, dtype=str)
    start = next(r for r in range(len(raw)) if str(raw.iloc[r, 0]).startswith("AXON 1")) + 2
    rows = []
    for ax in range(8):
        n = 0
        for r in range(start, len(raw)):
            c = [str(x) for x in raw.iloc[r, ax * 5:ax * 5 + 4]]
            if c[0] == "nan": continue
            n += 1; rows.append(dict(name=f"a{ax + 1}t{n:02d}", label=c[0], decay=c[1].strip(), interval=c[2], vrms=c[3]))
    return irms, pd.DataFrame(rows).set_index("name")


def decay_time(x):
    """Lag in msec at which the autocorrelation of the stimulus falls to 1/e, and to 0.1."""
    x = x - x.mean(); f = np.fft.rfft(x, 2 * len(x)); c = np.fft.irfft(np.abs(f)**2)[:1500]; c /= c[0]
    return [float(np.flatnonzero(c < q)[0] * MS) for q in (np.exp(-1), 0.1)]


def in_stimulus(t):
    s = t["spikes"]; return s[(s >= t["a"]) & (s <= t["b"])]


def silence_before(t):
    """msec since the previous spike of the record, for each spike during the stimulus."""
    s = t["spikes"]
    return np.array([(p - s[s < p].max()) * MS if (s < p).any() else np.inf for p in in_stimulus(t)])


def elicited(t, quiet=QUIET):
    s = in_stimulus(t)
    return s[(silence_before(t) > quiet) & (s - W >= t["a"])] if len(s) else s


def rate(t, spikes):
    return len(spikes) / ((t["b"] - t["a"]) / FS)


def upstroke(t, p):
    """Sample of the largest second derivative of voltage (3-point mean) from 5 msec before the peak up to the peak."""
    n = int(round(5 / MS)); d2 = np.convolve(np.diff(t["v"][p - n - 4:p + 4], 2), np.ones(3) / 3, "same")
    return p - n - 3 + int(np.argmax(d2[:n + 4]))      # d2[k] is centred on sample p - n - 3 + k


def respike(t, height=0, prominence=30, distance=3.0):
    """The trial with its spikes found again at other settings: height and prominence in mV, distance in msec."""
    return dict(t, spikes=find_peaks(t["v"], height=height, prominence=prominence, distance=max(1, int(distance / 1000 * FS)))[0])


def triggers(trials, axon, rule="elicited", end="W1", quiet=QUIET):
    """Window ends (trial name, sample) of the spikes that enter one axon's average.

    The paper says that the intensity was set "so that spikes were elicited infrequently (0.05-1 Hz)" and that
    trials had "rare action potentials (<1 Hz)" (Results, Optimization using noisy perturbations, paragraph 1;
    Figure 3 legend). It describes axons that rest between spikes. Axons of this dataset also fire on their own,
    so the rule for which spikes count has readings the paper does not foresee:
      'all'      trials with 0.05 to 1 Hz counting every spike during the stimulus, and all those spikes;
      'elicited' the same trials, and only spikes after `quiet` msec of silence whose 20 msec window lies in the
                 stimulus: the noise cannot have elicited a spike of a train already running (the main analysis);
      'relaxed'  as 'elicited', but the rate of 0.05 to 1 Hz counts elicited spikes only. It admits trials that fire
                 at tens of Hz, which the legend excludes, and is a variant.
    """
    out = []
    for t in trials:
        if t["axon"] != axon: continue
        every, some = in_stimulus(t), elicited(t, quiet)
        r = rate(t, some if rule == "relaxed" else every)
        if not 0.05 <= r <= 1: continue
        for p in every if rule == "all" else some:
            q = int(p) if end == "W1" else upstroke(t, int(p))
            if q >= W: out.append((t["name"], q))
    return out


def segments(T, ends):
    return np.array([T[n]["i"][q - W:q] for n, q in ends], float)


def phases(X, se=None):
    """Average, its SEM (unless one is given), and the two-phase test: a minimum below -2 SEM, then a maximum above 2 SEM."""
    m = X.mean(0); se = X.std(0, ddof=1) / np.sqrt(len(X)) if se is None else se
    lo = int(np.argmin(m)); hi = lo + int(np.argmax(m[lo:])); g = int(np.argmax(m))
    return dict(mean=m, sem=se, tmin=(W - lo) * MS, tmax=(W - hi) * MS, tglobal=(W - g) * MS, min=m[lo], max=m[hi],
                zmin=m[lo] / se[lo], zmax=m[hi] / se[hi], ratio=-m[lo] / m[hi],
                two=bool(hi > lo and m[lo] < -2 * se[lo] and m[hi] > 2 * se[hi]))


def last_trough(r, before=8.0):
    """Sample of the deepest point in the last `before` msec of an average (a result of `phases`) up to its maximum there:
    the hyperpolarization that directly precedes the spike's depolarizing phase. The claims file looks for the early
    phase 8 to 14 msec before the end, so the hyperpolarization that follows it lies in the last 8."""
    k = W - int(before / MS); hi = k + int(np.argmax(r["mean"][k:]))
    return k + int(np.argmin(r["mean"][k:hi + 1]))


def distinct(X):
    """Groups of segments that are the same stretch of repeated noise (correlation above 0.95), as lists of rows."""
    left, groups = list(range(len(X))), []
    while left:
        g = [k for k in left if np.corrcoef(X[left[0]], X[k])[0, 1] > 0.95]; groups.append(g); left = [k for k in left if k not in g]
    return groups


def once(X):
    """The segments with each stretch of repeated noise counted once: the mean of the segments that share it."""
    return np.array([X[g].mean(0) for g in distinct(X)])


def clustered_sem(X):
    """SEM of the plain average of all segments when those on one stretch are taken as one cluster."""
    m, g = X.mean(0), distinct(X)
    return np.sqrt(len(g) / (len(g) - 1) * sum((X[k] - m).sum(0)**2 for k in g)) / len(X)


def unit(s):
    return s / np.sqrt(s @ s)


def cosine(a, b):
    return float(unit(a) @ unit(b))


def index(t, s):
    """d . s for the 20 msec before every time point whose window lies in the stimulus (s has unit norm)."""
    return np.convolve(t["i"][t["a"]:t["b"]].astype(float), s[::-1], "valid")


def scores(T, ends, X, leave_out=False):
    """Similarity index of each spike in SD from its trial's mean. With leave_out, the average omits the spike and
    any other spike on the same stretch of repeated noise (correlation above 0.95)."""
    out = []
    for j, (n, q) in enumerate(ends):
        Y = X
        if leave_out:
            keep = [k for k in range(len(X)) if k != j and np.corrcoef(X[k], X[j])[0, 1] < 0.95]
            if not keep: continue
            Y = X[keep]
        s = unit(Y.mean(0)); y = index(T[n], s); out.append((X[j] @ s - y.mean()) / y.std())
    return np.array(out)


def null(T, ends, rng, repeats=300, count="each"):
    """The same two tests with random times in the same trials: how often each is passed by chance. One random time is
    drawn for each distinct stretch of noise, and its segment enters as often as the spikes shared that stretch
    (count 'each', or 'cluster' to use `clustered_sem`), or a single time ('once')."""
    groups = distinct(segments(T, ends)); names = [ends[g[0]][0] for g in groups]; times = [1 if count == "once" else len(g) for g in groups]
    cov = {}
    for n in set(names):
        x = T[n]["i"][T[n]["a"]:T[n]["b"]].astype(float); x = x - x.mean()
        cov[n] = toeplitz(np.fft.irfft(np.abs(np.fft.rfft(x, 2 * len(x)))**2)[:W] / len(x))
    two = above = 0
    for _ in range(repeats):
        X = segments(T, [(n, int(rng.integers(T[n]["a"] + W, T[n]["b"]))) for n in names]); Y = np.repeat(X, times, 0)
        two += phases(Y, clustered_sem(Y) if count == "cluster" else None)["two"]; s = unit(Y.mean(0))
        above += all(x @ s > 2 * np.sqrt(s @ cov[n] @ s) for n, x in zip(names, X))
    return two / repeats, above / repeats
