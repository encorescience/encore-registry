"""Probabilistic selection task with EEG, OpenNeuro ds003474: loading and measures.

Everything is read into memory from the pinned snapshot; nothing is written to disk. Where a
parameter comes from is said beside it: "criterion" is the claim's criterion in
claims/cavanagh-2019.yaml (which cites the paper or its code), "code" is a script in the
dataset's own code/ folder (STEP1_PREPROC.m, APPLE_Dep.m, STEP2_PROCESS.m, STEP3_FIGURES.m),
"FASTER" is the toolbox those scripts call (github.com/sccn/FASTER), and "standard choice" is a
detail that neither gives and that is not expected to change a result.
"""
import io
import json
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy import signal, stats
from scipy.special import eval_legendre

DATASET, TAG = "ds003474", "1.1.0"
FS = 500
TIMES = np.arange(-2000, 2000, 2)                  # ms, epoch of -2 to 2 s (criterion)
KEEP = (TIMES >= -500) & (TIMES <= 1000)           # the 751 samples the code keeps
T = TIMES[KEEP]
FREX = np.logspace(0.01, 1.7, 50)                  # Hz (criterion, STEP2_PROCESS.m)
WIDTH = np.logspace(np.log10(3), np.log10(10), 50) / (2 * np.pi * FREX)
THETA = (FREX >= 4) & (FREX <= 8)                  # punishment region (Methods)
DELTA = (FREX >= 2) & (FREX <= 3)                  # reward region (Methods)
THETA_CODE, DELTA_CODE = slice(18, 27), slice(7, 14)     # the code's bins 19:27 and 8:14
ROI_T = (T >= 200) & (T <= 400)
BASELINES = {"methods": (-200, 0), "code": (-300, -200)}  # ERP baselines (criterion)
RULES = ("apple", "eye", "template", "list", "usable")
FLAT_EYE = 20                                      # microvolts, median range within an epoch
# Channels the code interpolates by hand (APPLE_Dep.m), by the original participant number
HAND_BAD = {543: ["FC1"], 548: ["FC1"], 558: ["FC1"], 561: ["F2"], 562: ["FC1", "F2"]}
NON_EEG = ("CB1", "CB2", "HEOG", "VEOG", "EKG")

_files = {}


def files(tag=TAG):
    """File name to its record (size, id, version-pinned URL) in a snapshot, 1.1.0 by default."""
    if tag not in _files:
        query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
                 '{ filename size annexed directory id urls } } }' % (DATASET, tag))
        request = urllib.request.Request(
            "https://openneuro.org/crn/graphql", data=json.dumps({"query": query}).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(request, timeout=60) as r:
            listing = json.load(r)["data"]["snapshot"]["files"]
        _files[tag] = {f["filename"]: f for f in listing if not f["directory"]}
    return _files[tag]


def read(name, tries=5):
    """The bytes of one file of the snapshot, in memory."""
    f = files()[name]
    for k in range(tries):
        try:
            with urllib.request.urlopen(f["urls"][0], timeout=120) as r:
                data = r.read()
            if len(data) == f["size"]:
                return data
        except OSError:
            if k == tries - 1:
                raise
        time.sleep(2 * (k + 1))
    raise OSError(f"{name}: incomplete after {tries} tries")


def path(sub, suffix):
    return f"{sub}/eeg/{sub}_task-ProbabilisticSelection_{suffix}"


def participants():
    """participants.tsv with the paper's groups: CTL BDI < 8, DEP BDI > 8 (STEP3_FIGURES.m)."""
    p = pd.read_csv(io.BytesIO(read("participants.tsv")), sep="\t").set_index("participant_id")
    p["group"] = np.where(p.BDI > 8, "DEP", np.where(p.BDI < 8, "CTL", "none"))
    return p


def all_events(subs):
    def one(s):
        return pd.read_csv(io.BytesIO(read(path(s, "events.tsv"))), sep="\t",
                           dtype={"value": str})
    files()
    with ThreadPoolExecutor(12) as ex:
        return dict(zip(subs, ex.map(one, subs)))


# ---------------------------------------------------------------- behaviour
def _is_stim(v):
    return v.isdigit() and (10 <= int(v) <= 21 or 200 <= int(v) <= 229)


def training_trials(ev):
    """One row per feedback, paired as STEP1_PREPROC.m does: the event before the feedback is the
    response, and the stimulus is the first stimulus code in the four events before that.
    The left stimulus is the better one for codes 10, 11, 14, 15, 18, 19; keypad2 is left."""
    v, t, rows = ev.value.tolist(), ev.onset.values, []
    for i, x in enumerate(v):
        if x not in ("94", "104"):
            continue
        hand = code = rt = np.nan
        if i and v[i - 1] in ("keypad1", "keypad2"):
            hand = int(v[i - 1][-1])
            for k in range(i - 2, max(i - 6, -1), -1):
                if _is_stim(v[k]):
                    code, rt = int(v[k]), (t[i - 1] - t[k]) * 1000
                    break
        acc = np.nan
        if not np.isnan(code):
            left_better = (code - 10) % 4 < 2 if code < 200 else code % 2 == 0
            acc = float((hand == 2) == left_better)
        rows.append((int(round(t[i] * FS)), code, hand, rt, acc, float(x == "94")))
    return pd.DataFrame(rows, columns=["sample", "code", "hand", "rt", "acc", "correct"])


def test_trials(ev):
    """One row per test stimulus (200 to 229). The response is the first key press before the next
    stimulus; one later than 4,000 ms, the task's limit, counts as none."""
    v, t, rows = ev.value.tolist(), ev.onset.values, []
    for i, x in enumerate(v):
        if not (_is_stim(x) and int(x) >= 200):
            continue
        hand = rt = np.nan
        for k in range(i + 1, len(v)):
            if _is_stim(v[k]):
                break
            if v[k] in ("keypad1", "keypad2"):
                hand, rt = int(v[k][-1]), (t[k] - t[i]) * 1000
                break
        answered = rt <= 4000
        better = answered and ((hand == 2) == (int(x) % 2 == 0))
        rows.append((int(x), hand, rt, answered, float(better)))
    return pd.DataFrame(rows, columns=["code", "hand", "rt", "answered", "better"])


PAIRS = {"test": (200, 229), "ab": (200, 201), "go": (202, 209), "nogo": (210, 217)}


def behaviour(events):
    """Accuracies under both readings of unanswered trials ("a" left out, "b" counted as not
    choosing the better stimulus) and the RT readings, one row per participant."""
    out = {}
    for s, ev in events.items():
        r, tr, te = {}, training_trials(ev), test_trials(ev)
        r["n_trials"], r["train"] = len(tr), tr.acc.mean()
        r["unanswered"] = int((~te.answered).sum())
        for name, (lo, hi) in PAIRS.items():
            q = te[te.code.between(lo, hi)]
            r[name + "_a"], r[name + "_b"] = q.better[q.answered].mean(), q.better.mean()
        for name in ("go", "nogo"):
            q = te[te.code.between(*PAIRS[name]) & te.answered]
            for which, z in (("all", q), ("better", q[q.better == 1])):
                r[f"rt_{name}_mean_{which}"] = z.rt.mean()
                r[f"rt_{name}_median_{which}"] = z.rt.median()
        for k in "ab":
            r["bias_" + k] = r["go_" + k] - r["nogo_" + k]
        out[s] = r
    return pd.DataFrame(out).T


# ---------------------------------------------------------------- statistics
def spearman(x, y):
    """Two-tailed Spearman correlation over complete pairs: rho, p, n."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    r = stats.spearmanr(x[ok], y[ok])
    return float(r.statistic), float(r.pvalue), int(ok.sum())


def spearman_map(X, y):
    """Spearman correlation of y with every column of X (n x ...), with the t approximation of the
    p-value that Matlab's corr and scipy use."""
    n = len(y)
    a = stats.rankdata(X.reshape(n, -1), axis=0)
    b = stats.rankdata(y)
    a -= a.mean(0)
    b = b - b.mean()
    with np.errstate(invalid="ignore", divide="ignore"):
        r = (a * b[:, None]).sum(0) / np.sqrt((a ** 2).sum(0) * (b ** 2).sum())
        p = 2 * stats.t.sf(np.abs(r) * np.sqrt((n - 2) / (1 - r ** 2)), n - 2)
    return r.reshape(X.shape[1:]), p.reshape(X.shape[1:])


def meng(r1, r2, rx, n):
    """mengz_JFC.m: absolute z and one-tailed p for two correlations sharing a variable."""
    m = (r1 ** 2 + r2 ** 2) / 2
    f = min(1, (1 - rx) / (2 * (1 - m)))
    h = (1 - f * m) / (1 - m)
    z = abs((np.arctanh(r1) - np.arctanh(r2)) * np.sqrt((n - 3) / (2 * (1 - rx) * h)))
    return float(z), float(stats.norm.sf(z))


# ---------------------------------------------------------------- reinforcement learning model
def _make_nll():
    from numba import njit

    @njit(cache=False)
    def nll(par, pair, better, correct, two):
        """Negative log likelihood. Equations 1 to 4; Q starts at 0.5; learning rates through a
        logistic and the gain through an exponential transform (criterion model-comparison)."""
        a_gain = 1 / (1 + np.exp(-par[0]))
        a_loss = 1 / (1 + np.exp(-par[1])) if two else a_gain
        beta = np.exp(par[2] if two else par[1])
        q = np.full((3, 2), 0.5)
        total = 0.0
        for i in range(len(pair)):
            c = 0 if better[i] == 1 else 1
            d = beta * (q[pair[i], 1 - c] - q[pair[i], c])
            total += np.log1p(np.exp(d)) if d < 30 else d
            pe = correct[i] - q[pair[i], c]
            q[pair[i], c] += (a_gain if correct[i] == 1 else a_loss) * pe
        return total
    return nll


_nll = None


def fit_model(tr, rng, starts=10):
    """Both models on one participant's training trials with a recorded choice. Nelder-Mead from 10
    starting points, the best kept (criterion). The spread of the starting points (learning rates
    logit uniform in -4 to 4, log gain uniform in -1 to 3) is a standard choice."""
    global _nll
    from scipy.optimize import minimize
    if _nll is None:
        _nll = _make_nll()
    k = tr[tr.acc.notna()]
    pair = ((k.code.values.astype(int) - 10) // 4).astype(np.int64)
    better, correct = k.acc.values.astype(np.int64), k.correct.values.astype(np.int64)
    out = {"n": len(k), "chance": len(k) * np.log(2)}
    for name, two in (("one", False), ("two", True)):
        best = None
        for _ in range(starts):
            x0 = np.r_[rng.uniform(-4, 4, 2 if two else 1), rng.uniform(-1, 3)]
            r = minimize(_nll, x0, args=(pair, better, correct, two), method="Nelder-Mead",
                         options=dict(maxiter=2000, maxfev=2000))
            if best is None or r.fun < best.fun:
                best = r
        out[name] = float(best.fun)
        out[name + "_converged"] = bool(best.success)
        x = best.x
        if two:
            out["gain"], out["loss"] = 1 / (1 + np.exp(-x[0])), 1 / (1 + np.exp(-x[1]))
            out["beta"] = np.exp(x[2])
    return out


def prediction_errors(tr, gain, loss):
    """Prediction error of every training trial under the two-rate model; NaN without a choice."""
    q, pe = np.full((3, 2), 0.5), np.full(len(tr), np.nan)
    for i, (code, acc, r) in enumerate(zip(tr.code, tr.acc, tr.correct)):
        if np.isnan(acc):
            continue
        p, c = int(code - 10) // 4, int(1 - acc)
        pe[i] = r - q[p, c]
        q[p, c] += (gain if r == 1 else loss) * pe[i]
    return pe


# ---------------------------------------------------------------- EEG
def load_eeg(sub):
    """Channel names and the continuous recording (channels x samples, float32, microvolts)."""
    ch = pd.read_csv(io.BytesIO(read(path(sub, "channels.tsv"))), sep="\t").name.tolist()
    raw = np.frombuffer(read(path(sub, "eeg.fdt")), dtype="<f4").reshape(-1, len(ch)).T
    return ch, raw


def electrode_positions(sub="sub-001"):
    e = pd.read_csv(io.BytesIO(read(path(sub, "electrodes.tsv"))), sep="\t", na_values="n/a")
    return {n: np.array(xyz, float) for n, *xyz in e[["name", "x", "y", "z"]].values}


def hurst(x):
    """FASTER's hurst_exponent.m."""
    size, xs, ys = 1, [], []
    while len(x) > 4:
        xs.append(size)
        ys.append(size * x.std(ddof=1))
        n = len(x) // 2
        x = (x[1:2 * n:2] + x[0:2 * n:2]) * 0.5
        size *= 2
    if min(ys) <= 0:
        return np.nan
    return np.polyfit(np.log(xs), np.log(ys), 1)[0]


def outliers(v, z=3):
    """min_z_JFC.m: beyond 3 SD of the mean, after FASTER's median subtraction (no effect)."""
    v = np.where(np.isfinite(v), v, np.nanmean(v))
    s = v.std(ddof=1)
    return np.abs(v - v.mean()) > z * s if s > 0 else np.zeros(len(v), bool)


def distances(xyz, ref, kind="polar"):
    """Distance of every electrode from the reference. "polar" is FASTER's (distancematrix.m): the
    distance in EEGLAB's flat polar map, whose radius is 0.5 at the equator of the head sphere.
    "straight" is the straight line in space, which is not FASTER's and is kept for comparison."""
    if kind == "straight":
        return np.linalg.norm(xyz - xyz[ref], axis=1)
    elevation = np.degrees(np.arctan2(xyz[:, 2], np.hypot(xyz[:, 0], xyz[:, 1])))
    azimuth = np.arctan2(xyz[:, 1], xyz[:, 0])
    flat = (0.5 - elevation / 180)[:, None] * np.c_[np.cos(azimuth), np.sin(azimuth)]
    return np.linalg.norm(flat - flat[ref], axis=1)


def bad_channels(flat, xyz, ref):
    """FASTER's variance (channel_properties.m, with its quadratic correction for the distance from
    the reference) and Hurst exponent, the two channel measures APPLE_Dep.m uses. Returns the
    channels flagged with each kind of distance."""
    var = flat.var(1, ddof=1)
    by_hurst = outliers(np.array([hurst(c) for c in flat]))
    out = {}
    for kind in ("polar", "straight"):
        dist = distances(xyz, ref, kind)
        out[kind] = by_hurst | outliers(var - np.polyval(np.polyfit(dist, var, 2), dist))
    return out


def rank(flat):
    """Number of independent channels: eigenvalues of the covariance above 1e-7, EEGLAB's own
    threshold for the rank of a recording (getrank in pop_runica.m)."""
    return int((np.linalg.eigvalsh(np.cov(flat[:, ::20].astype(float))) > 1e-7).sum())


def bad_epochs(X):
    """FASTER's epoch deviation, variance and amplitude range (channels x epochs x samples)."""
    channel_mean = X.mean((1, 2))
    deviation = np.abs(X.mean(2) - channel_mean[:, None]).mean(0)
    variance = X.var(2, ddof=1).mean(0)
    spread = (X.max(2) - X.min(2)).mean(0)
    return outliers(deviation) | outliers(variance) | outliers(spread)


def spline_weights(xyz, bad):
    """Weights of the good channels for each bad one: EEGLAB's spherical spline (spheric_spline in
    eeg_interp.m, which pop_interp calls), with its g function of one minus the chord length, order
    4 and 7 terms. The textbook form (g of the cosine) with 7 terms is close to singular for this
    montage and must not be used without regularisation."""
    u = xyz / np.linalg.norm(xyz, axis=1, keepdims=True)
    x = 1 - np.linalg.norm(u[:, None] - u[None], axis=2)
    g = sum((2 * n + 1) / (n * (n + 1)) ** 4 * eval_legendre(n, x) for n in range(1, 8))
    g /= 4 * np.pi
    good = ~bad
    k = good.sum()
    inv = np.linalg.pinv(np.vstack([g[np.ix_(good, good)], np.ones(k)]))[:, :k]
    return g[np.ix_(bad, good)] @ inv @ (np.eye(k) - 1 / k) + 1 / k


ICA_SAMPLES = 100_000


def ica(flat, n_comp, tol=1e-3, runica_seed=None):
    """Infomax ICA after PCA to n_comp dimensions. runica (APPLE_Dep.m) maximises the infomax
    likelihood by stochastic steps; Picard (Ablin et al. 2018) maximises the same likelihood with a
    quasi-Newton method, which is faster. It starts from the identity, as runica does, so nothing
    is random. Fitted on every k-th sample, k the largest that keeps 100,000 samples (instantaneous
    mixing does not depend on the sampling rate); that is about 30 samples per weight, above the 25
    APPLE_Dep.m asks for. Returns unmixing and mixing
    matrices, components ordered by the variance they explain, as runica orders them. With
    runica_seed, the same samples are given to runica's own steps instead (runica_steps)."""
    from picard import picard
    Y = flat[:, ::max(1, flat.shape[1] // ICA_SAMPLES)].astype(float)
    Y -= Y.mean(1, keepdims=True)
    val, vec = np.linalg.eigh(Y @ Y.T / Y.shape[1])
    val, vec = val[::-1][:n_comp], vec[:, ::-1][:, :n_comp]
    white = (vec / np.sqrt(val)).T
    if runica_seed is None:
        _, W, _, n_iter = picard(white @ Y, ortho=False, extended=False, whiten=False,
                                 centering=False, max_iter=300, tol=tol, w_init=np.eye(n_comp),
                                 return_n_iter=True)
    else:
        W, n_iter = runica_steps(white @ Y, np.random.default_rng(runica_seed))
    unmix, mix = W @ white, (vec * np.sqrt(val)) @ np.linalg.inv(W)
    power = (mix ** 2).sum(0) * ((unmix @ Y) ** 2).mean(1)
    order = np.argsort(power)[::-1]
    return unmix[order], mix[:, order], n_iter


def runica_steps(Z, rng, max_steps=512):
    """EEGLAB's runica.m with its default settings (logistic infomax with bias, natural gradient on
    blocks in random order, learning rate annealed by 0.9 when the direction of the weight change
    turns by more than 60 degrees), on whitened data (components x samples)."""
    n, frames = Z.shape
    Z = np.ascontiguousarray((2 * Z).T, "f4")      # samples x components; runica's sphere is twice the inverse root
    block = int(np.ceil(min(5 * np.log(frames), 0.3 * frames)))
    half = np.float32(0.5)
    lrate, stop = 0.00065 / np.log(n), 1e-6 if n <= 32 else 1e-7
    W, bias, eye = np.eye(n, dtype="f4"), np.zeros(n, "f4"), block * np.eye(n, dtype="f4")
    previous, old_delta, old_change, step = W.copy(), None, 0.0, 0
    while step < max_steps:
        order, rate = rng.permutation(frames), np.float32(lrate)
        for k in range(0, frames - block + 1, block):
            u = Z[order[k:k + block]] @ W.T
            u += bias
            y = np.tanh(u * half)                  # minus runica's 1 - 2 / (1 + exp(-u))
            W += rate * ((eye - y.T @ u) @ W)
            bias -= rate * y.sum(0)
        if not np.isfinite(W).all() or np.abs(W).max() > 1e8:          # blow-up: restart slower
            lrate *= 0.8
            W, bias = np.eye(n, dtype="f4"), np.zeros(n, "f4")
            previous, old_delta, old_change, step = W.copy(), None, 0.0, 0
            continue
        step += 1
        delta = (W - previous).ravel().astype(float)
        previous, change = W.copy(), float(delta @ delta)
        if step > 2:
            turn = np.degrees(np.arccos(np.clip(delta @ old_delta / np.sqrt(change * old_change), -1, 1)))
            if turn > 60:
                lrate *= 0.9
                old_delta, old_change = delta, change
        else:
            old_delta, old_change = delta, change
        if step > 2 and change < stop:
            break
    return W.astype(float), step


def pick(r):
    """APPLE_Dep.m: values beyond 3 SD of all components' values, or the largest one if none."""
    z = np.abs((r - r.mean()) / r.std(ddof=1)) > 3
    return np.flatnonzero(z) if z.any() else np.array([np.argmax(np.abs(r))])


def blink_components(mix, act, eye, xyz):
    """The two lists of candidates of APPLE_Dep.m: components correlated with the eye channel, and
    components whose map resembles a Gaussian (30 mm) around the most frontal electrode(s)."""
    e = eye.ravel().astype(float)
    e = (e - e.mean()) / e.std()
    r_eye = np.array([abs(float(np.mean((a - a.mean()) * e))) / a.std()
                      for a in (row.astype(float) for row in act)])
    front = np.flatnonzero(xyz[:, 0] == xyz[:, 0].max())
    template = np.mean([np.exp(-((xyz - xyz[f]) ** 2).sum(1) / (2 * 30 ** 2)) for f in front], 0)
    r_map = np.array([np.corrcoef(m, template)[0, 1] for m in mix.T])
    return pick(r_eye), pick(r_map), r_eye


_taps = signal.firls(77, [0, 20, 23, FS / 2], [1, 1, 0, 0], fs=FS)
_kernel = np.convolve(_taps, _taps[::-1])           # forwards and backwards in one pass


def erp_filter(X):
    """0.1 to 20 Hz (Methods), built as in STEP2_PROCESS.m over the joined epochs (channels x
    epochs x samples): eegfilt's least-squares FIR (3 cycles, 15% transition) forwards and
    backwards, then eegfiltfft's removal of the Fourier components up to 0.1 Hz."""
    from scipy import fft
    out = np.empty(X.shape, "f4")
    for i, x in enumerate(X):
        y = signal.oaconvolve(x.ravel().astype(float), _kernel, mode="same")
        F = fft.rfft(y)
        F[fft.rfftfreq(len(y), 1 / FS) <= 0.1] = 0
        out[i] = fft.irfft(F, len(y)).reshape(x.shape)
    return out


def single_trial_power(x):
    """Morlet power of one channel (epochs x samples) by convolution over the joined epochs, as
    STEP2_PROCESS.m does; yields one frequency at a time."""
    from scipy import fft
    tw = np.arange(-2 * FS, 2 * FS + 1) / FS
    n = x.size + len(tw) - 1
    nf = fft.next_fast_len(n)
    F, half = fft.fft(x.ravel().astype(float), nf), (len(tw) - 1) // 2
    for f, s in zip(FREX, WIDTH):
        w = np.exp(2j * np.pi * f * tw) * np.exp(-tw ** 2 / (2 * s ** 2))
        y = fft.ifft(F * fft.fft(w, nf))[half:half + x.size]
        yield (y.real ** 2 + y.imag ** 2).reshape(x.shape)


def _coupling(X, pe):
    """Spearman correlation over trials (rows of X) with the prediction error, per sample."""
    return spearman_map(X, pe)[0]


def fcz_measures(x, correct, pe, tf):
    """All FCz measures of one cleaned data set (epochs x samples, mastoid reference). pe holds one
    row of prediction errors per set of model fits; the first is the one the claims use, and the
    others only enter the coupling and the split by prediction error."""
    out = {}
    pes, pe = pe, pe[0]
    E = erp_filter(x[None])[0].astype(float)
    sets = [correct == c for c in (0, 1)]                 # incorrect, correct feedback
    for name, (b0, b1) in BASELINES.items():
        B = (E - E[:, (TIMES >= b0) & (TIMES <= b1)].mean(1, keepdims=True))[:, KEEP]
        out["erp", name] = np.stack([B[k].mean(0) for k in sets])
        coupling, splits = [], []
        for q in pes:
            coupling.append([_coupling(B[k], q[k]) for k in sets])
            split = []
            for k in sets:
                a = np.abs(q[k])
                lo, hi = np.quantile(a, [0.33, 0.66], method="hazen")     # Matlab's quantile
                split.append([B[k][a <= lo].mean(0), B[k][a >= hi].mean(0)])
            splits.append(split)
        out["pe", name], out["split", name] = np.array(coupling), np.array(splits)
    if tf:
        power, pc = np.zeros((2, 50, KEEP.sum())), np.full((2, 50, ROI_T.sum()), np.nan)
        base = (TIMES >= -300) & (TIMES <= -200)
        roi = np.flatnonzero(KEEP)[ROI_T]
        bins = np.arange(1, 51)
        wanted = [THETA | ((bins >= 19) & (bins <= 27)), DELTA | ((bins >= 8) & (bins <= 14))]
        for i, P in enumerate(single_trial_power(x)):
            b = P[:, base].mean()
            for c, k in enumerate(sets):
                power[c, i] = 10 * np.log10(P[k][:, KEEP].mean(0) / b)
                if wanted[c][i]:
                    pc[c, i] = _coupling(P[k][:, roi], pe[k])
        out["power"], out["power_pe"] = power, pc
    return out


VARIANTS_TF = (("methods", "apple"), ("methods", "list"), ("code", "apple"))


def process(sub, original_id, tr, pe, list_component, distance="polar", only=None,
            at_most_rank=False, runica_seed=None):
    """Preprocess one recording and return its FCz measures under every variant.

    Order: "methods" takes the mastoid reference after the ICA (Methods), "code" before epoch
    rejection and the ICA (APPLE_Dep.m). RULES: "apple" removes both of the code's candidate lists
    (reading b of the criterion), "eye" and "template" one of them, and "list" the component at the
    place the authors' hand-made list gives, applied to this decomposition (none where the list has
    no entry, as in STEP2_PROCESS.m). "usable" is "apple" without the eye rule where the eye channel
    is flat. distance is the distance of the bad channel rule (distances), and only=(order, rule)
    computes one variant. at_most_rank=True caps the number of components at the rank of the data
    (APPLE_Dep.m subtracts only the channels it interpolates itself, not those interpolated before
    the files were deposited), and runica_seed fits the ICA by runica_steps.
    pe has one row per set of model fits (fcz_measures).
    """
    ch, raw = load_eeg(sub)
    info = {"n_channels": len(ch), "n_samples": raw.shape[1], "n_feedback": len(tr)}
    ok = ((tr["sample"] >= 1000) & (tr["sample"] + 1000 <= raw.shape[1])).values
    tr, pe = tr[ok], pe[:, ok]
    names = [c for c in ch if c not in NON_EEG]
    window = tr["sample"].values[:, None] + np.arange(-1000, 1000)
    X = np.empty((len(names), *window.shape), "f4")
    for i, c in enumerate(names):
        x = raw[ch.index(c)][window]
        X[i] = x - x.mean(1, keepdims=True, dtype=float)              # pop_rmbase, whole epoch
    eye = raw[ch.index("HEOG")][window]
    info["eye_range"] = {c: float(np.median(np.ptp(raw[ch.index(c)][window], axis=1)))
                         for c in ("HEOG", "VEOG")}
    del raw
    info["eye_flat"] = info["eye_range"]["HEOG"] < FLAT_EYE
    pos = electrode_positions()
    xyz = np.array([pos[c] for c in names])
    ref, mast = names.index("FCZ"), [names.index("M1"), names.index("M2")]
    scalp = [i for i in range(len(names)) if i not in mast]

    X -= X[ref].copy()                                                # reference to FCz
    info["rank_before"] = rank(X.reshape(len(X), -1))
    flagged = bad_channels(X.reshape(len(X), -1).astype(float), xyz, ref)
    info["flagged"] = {k: [names[i] for i in np.flatnonzero(v)] for k, v in flagged.items()}
    bad = flagged[distance].copy()
    info["fcz_flagged"] = bool(bad[ref])
    for c in HAND_BAD.get(original_id, []):
        bad[names.index(c)] = True
    info["bad_channels"] = [names[i] for i in np.flatnonzero(bad)]
    if bad.any():
        X[bad] = np.tensordot(spline_weights(xyz, bad).astype("f4"), X[~bad], 1)

    out = {}
    for order in ("methods", "code") if only is None else (only[0],):
        if order == "code":
            X = (X - X[mast].mean(0))[scalp]
            pos_x, kept = xyz[scalp], [names[i] for i in scalp]
            n_comp = len(X) - int(bad.sum())
        else:
            pos_x, kept = xyz, names
            n_comp = len(X) - 1 - int(bad[np.arange(len(bad)) != ref].sum())
        rejected = bad_epochs(X)
        Y, eye_y, t_y, pe_y = X[:, ~rejected], eye[~rejected], tr[~rejected], pe[:, ~rejected]
        flat = Y.reshape(len(Y), -1)
        full = rank(flat)
        if at_most_rank:
            n_comp = min(n_comp, full)
        unmix, mix, n_iter = ica(flat, n_comp, runica_seed=runica_seed)
        act = unmix.astype("f4") @ flat
        by_eye, by_map, r_eye = blink_components(mix, act, eye_y, pos_x)
        chosen = {"eye": by_eye, "template": by_map, "apple": np.union1d(by_eye, by_map),
                  "list": np.array([], int) if np.isnan(list_component) else np.array([int(list_component) - 1])}
        chosen["usable"] = by_map if info["eye_flat"] else chosen["apple"]
        used = t_y.acc.notna().values                   # trials with a recorded choice (criterion)
        correct = t_y.correct.values[used].astype(int)
        info[order] = {"rejected": int(rejected.sum()), "iterations": int(n_iter),
                       "components": n_comp, "rank": full, "r_eye": float(r_eye.max()),
                       "trials": [int((correct == c).sum()) for c in (0, 1)],
                       **{k: v.tolist() for k, v in chosen.items()}}
        f = kept.index("FCZ")
        for rule in RULES if only is None else (only[1],):
            if rule == "usable" and not info["eye_flat"]:
                out[order, rule] = {k: v for k, v in out[order, "apple"].items()
                                    if k[0] in ("erp", "pe", "split")}
                continue
            k = chosen[rule]

            def clean(i):
                return Y[i] - np.tensordot(mix[i, k].astype("f4"), act[k], 1).reshape(Y[i].shape)
            m = (clean(kept.index("M1")) + clean(kept.index("M2"))) / 2 if order == "methods" else 0
            q = pe_y[:, used] if (order, rule) == ("methods", "apple") else pe_y[:1, used]
            out[order, rule] = fcz_measures((clean(f) - m)[used], correct, q,
                                            (order, rule) in VARIANTS_TF)
        del act, flat, Y
    return {"info": info, "measures": out}


def hand_list():
    """The authors' hand-made list of components (code/Bad_ICAs.xlsx), by participant number."""
    b = pd.read_excel(io.BytesIO(read("code/Bad_ICAs.xlsx")), header=None)
    return dict(zip(b[0].astype(int), b[1]))


def _job(args):
    args, options = (args[:-1], args[-1]) if isinstance(args[-1], dict) else (args, {})
    return args[0], process(*args, **options)


def process_all(jobs, workers=4, done=None):
    """process() for every job, the longest recordings first, in `workers` processes. A job is the
    arguments of process(), with a dictionary of its options last where it has any."""
    from concurrent.futures import ProcessPoolExecutor, as_completed
    jobs = sorted(jobs, key=lambda j: -files()[path(j[0], "eeg.fdt")]["size"])
    out = {}
    with ProcessPoolExecutor(workers) as ex:
        for f in as_completed([ex.submit(_job, j) for j in jobs]):
            sub, result = f.result()
            out[sub] = result
            if done:
                done(sub, result)
    return dict(sorted(out.items()))


# ---------------------------------------------------------------- tables over participants
def _w(lo, hi):
    return (T >= lo) & (T <= hi)


def erp_table(results, order="methods", rule="apple", base="methods", fit=0):
    """Per participant: FRN (376 minus 276 ms, incorrect), Rew-P (250 to 350 ms, correct), their
    coupling with the prediction error (punishment coupling times -1, for the absolute value), and
    the high minus low third of the absolute prediction error for both ERP measures."""
    rows = {}
    for s, r in results.items():
        m = r["measures"][order, rule]
        e, c, d = m["erp", base], m["pe", base][fit], m["split", base][fit]
        d = d[:, 1] - d[:, 0]
        rows[s] = {"frn": (e[0][T == 376] - e[0][T == 276])[0], "rew": e[1][_w(250, 350)].mean(),
                   "frn_pe": -c[0][_w(276, 376)].mean(), "rew_pe": c[1][_w(250, 350)].mean(),
                   "split_frn": (d[0][T == 376] - d[0][T == 276])[0],
                   "split_rew": d[1][_w(250, 350)].mean()}
    return pd.DataFrame(rows).T


def power_table(results, order="methods", rule="apple", bins="methods"):
    """Per participant: mean dB power and power coupling with the prediction error in the
    punishment (theta) and reward (delta) regions, bins from the Methods or from the code."""
    n = np.arange(50)
    th, de = (THETA, DELTA) if bins == "methods" else (np.isin(n, n[THETA_CODE]), np.isin(n, n[DELTA_CODE]))
    rows = {}
    for s, r in results.items():
        m = r["measures"][order, rule]
        p, c = m["power"][:, :, ROI_T], m["power_pe"]
        rows[s] = {"theta": p[0][th].mean(), "delta": p[1][de].mean(),
                   "theta_after_reward": p[1][th].mean(), "delta_after_punishment": p[0][de].mean(),
                   "theta_pe": -c[0][th].mean(), "delta_pe": c[1][de].mean()}
    return pd.DataFrame(rows).T


def clusters(X, y, region, alpha=0.05, smallest=500):
    """Clusters (8 neighbours) of pixels with p <= alpha in the map of Spearman correlations of y
    with power (participants x frequencies x samples), larger than `smallest` pixels."""
    from scipy import ndimage
    r, p = spearman_map(X, y)
    lab, n = ndimage.label(p <= alpha, np.ones((3, 3)))
    box = np.zeros_like(p, bool)
    box[np.ix_(region, ROI_T)] = True
    rows = []
    for i in range(1, n + 1):
        z = lab == i
        if z.sum() > smallest:
            f, t = np.where(z)
            rows.append({"pixels": int(z.sum()), "mean_rho": r[z].mean(), "hz_low": FREX[f.min()],
                         "hz_high": FREX[f.max()], "ms_from": T[t.min()], "ms_to": T[t.max()],
                         "in_region": int((z & box).sum()), "region_pixels": int(box.sum())})
    cols = ["pixels", "mean_rho", "hz_low", "hz_high", "ms_from", "ms_to", "in_region", "region_pixels"]
    return pd.DataFrame(rows, columns=cols), r, p
