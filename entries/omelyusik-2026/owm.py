"""Loading and measures for OPENNEURO:ds006136 (Omelyusik et al. 2026), snapshot 1.0.1.

Where each parameter comes from. "Criterion" is claims/omelyusik-2026.yaml, whose opening comment
defines POWER, BURSTS, PERIODS, CLUSTER-FIX, CLUSTER-PERF, N-a, N-b, GLME, PBC and the readings, and
cites the paper or its code for each. "Code" is github.com/V-Marco/FT-bursting-WM at ba9ab09 and the
package it requires, github.com/V-Marco/burst_toolbox at bc43e00.

- Bands 12-30 and 70-140 Hz, filter order 5 (criterion POWER; Methods, Detection of
  broadband-modulated channels). Order 6 is the toolbox's (dsp.py), a variant.
- Burst threshold, baseline trials, durations and extension: criterion BURSTS; the steps are those
  of toolbox bursts.py, detect_bursts. One detail differs. In the toolbox a run above threshold that
  touches the first or last sample of a trial is never tested for duration, so short ones stay. The
  Methods ask for "at least 3 cycles" of every burst, so the main result tests those runs too
  (`edge=False`); the variants "toolbox edges" keep them (`edge=True`), with order 5 and with order 6.
- Phase: Hilbert angle after an order 6 band-pass (criterion PBC; coupling.py).
- Cluster tests: criterion CLUSTER-FIX and CLUSTER-PERF. Swapping the members of a pair flips the
  sign of their difference, so permutations are sign flips. When all 2^n flips number fewer than the
  permutations asked for they are all used, as scipy's permutation_test does (the function the code
  calls). A permutation without a cluster counts as a largest cluster of 0 in N-a (Maris and
  Oostenveld 2007, cited by the Methods); the code drops it, as N-b does here.
- Standard choices that cannot change a result: float32 storage, bits for mutual information.
"""
import io
import json
import re
import urllib.request
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy import ndimage, optimize, signal, stats

DATASET, TAG = "ds006136", "1.0.1"
FS, T = 1000, 6498
BETA, GAMMA, BROAD = (12, 30), (70, 140), (30, 140)
PERIODS = {"F": (100, 1000), "E": (1000, 2500), "D": (2500, 6000)}
UTAH = [f"P{i}" for i in range(1, 8)]
MISSOURI = ["MU1", "MU2-s1", "MU2-s2", "MU3", "MU4", "MU5", "MU6"]
ROIS = ["LMFG", "RMFG", "LMTG", "RMTG"]
E_, D_ = (1000, 2500), (2500, 6500)  # encoding and delay of the PERIOD RULE


def seed(claim, extra=0):
    return zlib.crc32(f"omelyusik-2026/{claim}".encode()) + extra


# ---------------------------------------------------------------- reading the archive
def list_files(tag=TAG):
    """{filename: {size, id, url}} of one snapshot, from OpenNeuro's GraphQL API."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (DATASET, tag))
    r = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                               {"Content-Type": "application/json"})
    files = json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"]
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0]) for f in files if f["size"]}


def fetch(url):
    for attempt in range(4):
        try:
            return urllib.request.urlopen(url, timeout=300).read()
        except OSError:
            if attempt == 3:
                raise


def tsv(files, name):
    return pd.read_csv(io.BytesIO(fetch(files[name]["url"])), sep="\t")


def paths(rec):
    """File names of one recording: P1 to P7, MU1, MU2-s1 and so on."""
    m = re.match(r"(MU2)-s(\d)", rec)
    stem = f"sub-{m[1]}/ses-0{m[2]}/ieeg/sub-{m[1]}_ses-0{m[2]}" if m else f"sub-{rec}/ieeg/sub-{rec}"
    return dict(edf=f"{stem}_task-OWM_ieeg.edf", channels=f"{stem}_task-OWM_channels.tsv",
                electrodes=f"{stem}_electrodes.tsv", json=f"{stem}_task-OWM_ieeg.json",
                perf=f"sourcedata/sub-{rec}_task-OWM_performance.tsv",
                ids=f"sourcedata/sub-{rec}_task-OWM_trialids.tsv")


def edf_header(buf):
    n = int(buf[252:256])
    h = dict(n_signals=n, header_bytes=int(buf[184:192]), n_records=int(buf[236:244]),
             record_s=float(buf[244:252]))
    pos = 256
    for key, width in [("label", 16), ("transducer", 80), ("unit", 8), ("pmin", 8), ("pmax", 8),
                       ("dmin", 8), ("dmax", 8), ("prefilter", 80), ("spr", 8), ("reserved", 32)]:
        h[key] = [buf[pos + i * width: pos + (i + 1) * width].decode("latin1").strip() for i in range(n)]
        pos += n * width
    return h


def read_edf(buf):
    """Every signal of an EDF file (one common rate) as float32 in its physical unit, and the header."""
    h = edf_header(buf)
    spr = np.array(h["spr"], int)
    raw = np.frombuffer(buf, "<i2", offset=h["header_bytes"]).reshape(h["n_records"], spr.sum())
    edge = np.r_[0, np.cumsum(spr)]
    out = {}
    for i, lab in enumerate(h["label"]):
        if "Annotations" in lab:
            continue
        pmin, pmax, dmin, dmax = (float(h[k][i]) for k in ("pmin", "pmax", "dmin", "dmax"))
        x = raw[:, edge[i]:edge[i + 1]].ravel().astype(np.float32)
        out[lab] = (x - dmin) * ((pmax - pmin) / (dmax - dmin)) + pmin
    return out, h


def load_recording(files, rec):
    """One recording: a list of channels, each with its trials (n_trials, 6498), trial numbers and items."""
    p = paths(rec)
    files = files or list_files()
    sig, h = read_edf(fetch(files[p["edf"]]["url"]))
    ch, perf, ids = tsv(files, p["channels"]), tsv(files, p["perf"]), tsv(files, p["ids"])
    chans = []
    for i, row in ch.iterrows():
        region, number = row["name"].split("-")
        x = sig[number]  # EDF labels hold the number of the channel, without its region
        items = perf.loc[perf.channel == int(number), ["perf1", "perf2", "perf3"]].to_numpy()
        tid = ids.loc[(ids.channel == int(number)) & (ids.region == region), "trial_idx"].to_numpy()
        n = int(row["n_trials"])
        assert len(items) == n == len(tid), (rec, row["name"], n, len(items), len(tid))
        chans.append(dict(rec=rec, subject=rec.split("-")[0], region=region, number=int(number),
                          name=f"{rec}:{row['name']}", modulated=bool(row["modulated"]),
                          lfp=x[: n * T].reshape(n, T).astype(np.float32), tail=np.abs(x[n * T:]).max(initial=0),
                          padding=int(row["padding"]), n_samples=len(x), trial=tid, items=items,
                          nc=items.sum(1)))
    return chans, h


# ---------------------------------------------------------------- power, bursts, phase
def bandpass(x, band, order):
    sos = signal.butter(order, np.array(band) * 2 / FS, "bandpass", output="sos")
    return signal.sosfiltfilt(sos, np.asarray(x, float), axis=-1)


def power_of(x, band, order=5):
    return np.abs(signal.hilbert(bandpass(x, band, order))) ** 2


def runs(mask):
    d = np.diff(np.r_[0, mask.astype(np.int8), 0])
    return np.where(d == 1)[0], np.where(d == -1)[0]  # first sample, one past the last


def detect_bursts(power, band, edge=False, n_ref=10, n_sd=2, ext=20, scale=0.5):
    """0/1 bursts per trial; see the module's docstring."""
    min_dur = 3 * 1000 / np.mean(band)
    out = np.zeros(power.shape, bool)
    for k, p in enumerate(power):
        lo = 0 if k < n_ref - 1 else k - (n_ref - 1)
        ref = power[lo: lo + n_ref, 1:1000].mean(0)
        b = p > ref.mean() + n_sd * ref.std()
        new = np.zeros_like(b)
        for s, e in zip(*runs(b)):
            at_edge = s == 0 or e == len(b)
            if e - s < min_dur:
                if edge and at_edge:
                    new[s:e] = True
                continue
            new[s:e] = True
            if edge and at_edge:
                continue
            lim = scale * p[s:e].max()
            for t in range(e, min(e + ext, len(b))):
                if p[t] <= lim:
                    break
                new[t] = True
            for t in range(s - 1, max(s - ext, 0) - 1, -1):
                if p[t] <= lim:
                    break
                new[t] = True
        out[k] = new
    return out


def process(c):
    """Adds to a channel its bursts, trial-averaged power, broadband summaries and beta phase."""
    x, ok = c["lfp"], c["nc"] == 3
    out = dict(bursts={}, bursts_edge={}, bursts_code={}, power={}, power_code={})
    for name, band in (("beta", BETA), ("gamma", GAMMA)):
        p5, p6 = power_of(x, band, 5), power_of(x, band, 6)
        out["bursts"][name], out["bursts_edge"][name] = detect_bursts(p5, band), detect_bursts(p5, band, True)
        out["bursts_code"][name] = detect_bursts(p6, band, True)
        out["power"][name], out["power_code"][name] = p5[ok].mean(0), p6[ok].mean(0)
    p = power_of(x, BROAD, 5)
    out["broad_mean"] = p.mean(0)
    out["broad_fix"], out["broad_stim"] = p[:, 0:1000].mean(1), p[:, 1000:1500].mean(1)
    out["phase"] = np.angle(signal.hilbert(bandpass(x, BETA, 6))).astype(np.float32)
    return out


def load_all(files, recs, workers=4):
    """All recordings, streamed and processed; channels in file order. Returns (channels, headers)."""
    with ThreadPoolExecutor(4) as ex:
        loaded = list(ex.map(lambda r: load_recording(files, r), recs))
    chans = [c for cs, _ in loaded for c in cs]
    with ProcessPoolExecutor(workers) as ex:
        for c, o in zip(chans, ex.map(process, chans)):
            c.update(o)
    return chans, {r: h for r, (_, h) in zip(recs, loaded)}


# ---------------------------------------------------------------- selections and rates
def select(chans, region, recs=UTAH, modulated=True):
    return [c for c in chans if c["region"] == region and c["rec"] in recs and (c["modulated"] or not modulated)]


def cond(c, perf):
    """Trials of a condition: 3 of 3 correct; 0 or 1 ("incorrect"); 0 to 2 ("under3", Figure S16)."""
    return {"correct": c["nc"] == 3, "incorrect": c["nc"] <= 1, "under3": c["nc"] <= 2}[perf]


def rate(chs, band, perf="correct", kind="bursts"):
    """1/trial burst rate, channels by time."""
    return np.stack([c[kind][band][cond(c, perf)].mean(0) for c in chs])


def less_base(x, a, b):
    return x - np.nanmean(x[:, a:b], axis=1, keepdims=True)


def period_means(x, periods=PERIODS):
    return np.stack([np.nanmean(x[:, a:b], axis=1) for a, b in periods.values()], 1)


def bursts_per_s(mask, a, b, cut):
    """Bursts per second in samples a to b of each trial. cut "out" leaves out bursts that cross the
    segment's border (toolbox, extract_burst_bounds on the segment); "in" counts them."""
    d = np.diff(np.pad(mask[:, a:b].astype(np.int8), ((0, 0), (1, 1))), axis=1)
    n = (d == 1).sum(1).astype(float)
    if cut == "out":
        n -= mask[:, a].astype(int) + mask[:, b - 1] - mask[:, a:b].all(1)
    return n / ((b - a) / FS)


def trial_rates(chs, band, perf, periods, cut, kind="bursts"):
    return np.stack([[bursts_per_s(c[kind][band][cond(c, perf)], a, min(b, T), cut).mean()
                      for a, b in periods.values()] for c in chs])


# ---------------------------------------------------------------- cluster tests
def flips(n, n_perm, rng):
    if 2 ** n <= n_perm:
        return 1.0 - 2.0 * ((np.arange(2 ** n)[:, None] >> np.arange(n)) & 1)
    return rng.choice([-1.0, 1.0], size=(n_perm, n))


def t_flipped(d, f):
    """Paired t of sign-flipped differences d (n, ...) for flips f (perms, n); pairs with nan are left out."""
    shape = d.shape[1:]
    d = d.reshape(len(d), -1)
    good = np.isfinite(d)
    d = np.where(good, d, 0)
    n = good.sum(0)
    with np.errstate(all="ignore"):
        m = f @ d / n
        sd = np.sqrt(np.maximum((d ** 2).sum(0) - n * m ** 2, 0) / (n - 1))
        t = m / (sd / np.sqrt(n))
    t[:, (d ** 2).sum(0) < 1e-20] = 0
    return np.where(np.isfinite(t), t, 0).reshape((len(f),) + shape)


def clusters_of(t, thr=1.96):
    """[(sign, summed |t|, index array)] with neighbours along time, or 8-connected in two dimensions."""
    st = np.ones((3,) * t.ndim)
    out = []
    for sign in (1, -1):
        lab, n = ndimage.label(sign * t > thr, structure=st)
        for i in range(1, n + 1):
            m = lab == i
            out.append((sign, float(np.abs(t[m]).sum()), m))
    return out


def largest(t):
    return max((c[1] for c in clusters_of(t)), default=0.0)


def largest_1d(tt, thr=1.96):
    """Largest summed |t| over runs of one sign, for each row; equals `largest` row by row."""
    best = np.zeros(len(tt))
    for sign in (1, -1):
        run = np.zeros(len(tt))
        for j in range(tt.shape[1]):
            v = sign * tt[:, j]
            run = np.where(v > thr, run + v, 0)
            best = np.maximum(best, run)
    return best


def starts_for(step=100, to_end=False):
    """Window starts: 100 to 6100 ms (6150 with step 50) as the code reads them, or to the trial's end."""
    return np.arange(100, (T - 200 if to_end else 6199) + 1, step)


def window_means(x, starts, size=200):
    return np.stack([np.nanmean(x[:, s:s + size], axis=1) for s in starts], 1)


def cluster_test(d, s, null="a", q=0.95, n_perm=1000):
    """Significant clusters of paired differences d (pairs, windows). Returns (list, t, threshold).
    N-a: each sign flip applied to all windows; the null is each permutation's largest cluster.
    N-b: the code's null, clusters formed across permutations within a window."""
    rng = np.random.default_rng(s)
    t = t_flipped(d, np.ones((1, len(d))))[0]
    if null == "a":
        tt = t_flipped(d, flips(len(d), n_perm, rng))
        big = largest_1d(tt) if t.ndim == 1 else np.array([largest(x) for x in tt])
    else:
        rows = np.stack([t_flipped(d[:, [w]], flips(len(d), n_perm, rng))[:, 0] for w in range(d.shape[1])])
        big = largest_1d(rows)
        big = big[big > 0]
    crit = np.quantile(big, q) if len(big) else np.inf
    return [c for c in clusters_of(t) if c[1] > crit], t, crit


def fine_test(d, s, q=0.95, n_perm=10000):
    """N-a with a finer null than the criterion's 1000 permutations, to see what random draws leave open: every
    sign flip where there are at most 2^15 (15 pairs or fewer), else n_perm random ones. Returns the significant
    clusters, as cluster_test, and [(sign, summed |t|, windows, p)] of all clusters, the number of flips and
    whether they are all there are."""
    exact = len(d) <= 15
    f = flips(len(d), 2 ** 15 if exact else n_perm, np.random.default_rng(s))
    big = largest_1d(t_flipped(d, f))
    crit = np.quantile(big, q)
    cl = clusters_of(t_flipped(d, np.ones((1, len(d))))[0])
    ps = [(g, v, m, (np.sum(big >= v - 1e-9) + (not exact)) / (len(big) + (not exact))) for g, v, m in cl]
    return [c for c in cl if c[1] > crit], sorted(ps, key=lambda c: -c[1]), len(f), exact


def fix_diff(x, starts, base=(400, 600)):
    return window_means(x, starts) - np.nanmean(x[:, base[0]:base[1]], axis=1)[:, None]


def spans(sig, starts, size=200):
    """[(sign, first ms, last ms, [window starts])] of significant clusters."""
    return [(c[0], int(starts[c[2]][0]), int(starts[c[2]][-1] + size), starts[c[2]]) for c in sig]


def has(sp, sign, a, b, size=200):
    """Is there a cluster of this sign with a window lying within a to b ms? sign 0 is either."""
    return any((sign in (0, s)) and np.any((w >= a) & (w + size <= b)) for s, _, _, w in sp)


def show(sp):
    return ", ".join(f"{'+' if s > 0 else '-'}[{a}-{b}]" for s, a, b, _ in sorted(sp, key=lambda z: z[1])) or "none"


# ---------------------------------------------------------------- GLME, ANOVA, Tukey
def lme_fit(y, X, g):
    """Random-intercept model by maximum likelihood (fitglme's default for a normal response).
    Returns the coefficients, their covariance and the ratio of variances."""
    g = pd.factorize(np.asarray(g))[0]
    n = np.bincount(g).astype(float)
    Xs = np.stack([np.bincount(g, X[:, j]) for j in range(X.shape[1])], 1)
    ys, XX, Xy, yy = np.bincount(g, y), X.T @ X, X.T @ y, y @ y

    def solve(lam):
        w = lam / (1 + lam * n)
        A, b = XX - (Xs * w[:, None]).T @ Xs, Xy - (Xs * w[:, None]).T @ ys
        beta = np.linalg.solve(A, b)
        s2 = (yy - (w * ys ** 2).sum() - beta @ b) / len(y)
        return beta, A, s2, len(y) * np.log(s2) + np.log1p(lam * n).sum()

    grid = np.r_[0, np.logspace(-6, 4, 81)]
    dev = [solve(v)[3] for v in grid]
    i = int(np.argmin(dev))
    lam = grid[i]
    if i > 0:
        lo, hi = np.log(grid[max(i - 1, 1)]), np.log(grid[min(i + 1, len(grid) - 1)])
        lam = np.exp(optimize.minimize_scalar(lambda v: solve(np.exp(v))[3], bounds=(lo, hi), method="bounded").x)
        if solve(lam)[3] > dev[i]:
            lam = grid[i]
    beta, A, s2, _ = solve(lam)
    return beta, s2 * np.linalg.inv(A), lam


def f_test(beta, cov, cols, df2):
    b = beta[cols]
    F = b @ np.linalg.solve(cov[np.ix_(cols, cols)], b) / len(cols)
    return float(F), float(stats.f.sf(F, len(cols), df2))


def dummies(levels, k, ref):
    """Reference coding with level `ref` as the reference, or effects coding when ref is None."""
    D = np.eye(k)[levels]
    if ref is None:
        return D[:, :-1] - D[:, [-1]]
    return np.delete(D, ref, 1)


def glme(cells, subjects, ref):
    """y ~ period * performance + (1|subject) on cells (channels, periods, 2 performances).
    ref is (period, performance) reference levels, or None for effects coding. {term: (F, p)}."""
    n, kp, kq = cells.shape
    ch, pe, pf = (v.ravel() for v in np.indices(cells.shape))
    P, Q = dummies(pe, kp, None if ref is None else ref[0]), dummies(pf, kq, None if ref is None else ref[1])
    I = np.stack([P[:, i] * Q[:, j] for i in range(P.shape[1]) for j in range(Q.shape[1])], 1)
    X = np.column_stack([np.ones(len(ch)), P, Q, I])
    y = cells.ravel()
    k = float(y.std()) or 1.0
    beta, cov, _ = lme_fit(y / k, X, np.asarray(subjects)[ch])
    a, b = 1 + P.shape[1], 1 + P.shape[1] + Q.shape[1]
    df2 = len(y) - X.shape[1]
    return {name: f_test(beta, cov, list(range(i, j)), df2)
            for name, i, j in (("period", 1, a), ("performance", a, b), ("interaction", b, X.shape[1]))}


def tukey(groups):
    """Tukey's test on equal-sized groups with the within-cell error of the ANOVA. matrix of p."""
    G = [np.asarray(g) for g in groups]
    n, k = len(G[0]), len(G)
    df = k * (n - 1)
    mse = sum(((g - g.mean()) ** 2).sum() for g in G) / df
    m = np.array([g.mean() for g in G])
    return stats.studentized_range.sf(np.abs(m[:, None] - m[None]) / np.sqrt(mse / n), k, df)


# ---------------------------------------------------------------- pairs and coupling
def pairs(chans, a, b, recs=UTAH):
    return [(x, y) for r in recs for x in select(chans, a, [r]) for y in select(chans, b, [r])]


def common(a, b, perf):
    """Row indices, in each channel, of the trials of a condition that both channels kept."""
    _, i, j = np.intersect1d(np.where(cond(a, perf), a["trial"], -1), np.where(cond(b, perf), b["trial"], -2),
                             return_indices=True)
    return i, j


def phase_counts(phase, bursts):
    """Burst samples per time point and phase bin (18 bins of 20 degrees from -180), over trials."""
    k = np.minimum(((np.degrees(phase) + 180) // 20).astype(int), 17)
    _, tt = np.nonzero(bursts)
    return np.bincount(tt * 18 + k[bursts], minlength=T * 18).reshape(T, 18)


def pbc_from_counts(counts, win=150):
    c = np.vstack([np.zeros((1, 18)), np.cumsum(counts, 0)])
    s = c[np.minimum(np.arange(T) + win, T)] - c[:T]
    n = s.sum(1, keepdims=True)
    with np.errstate(all="ignore"):
        p = s / n
        ent = -np.where(p > 0, p * np.log(p), 0).sum(1)
    return np.where(n[:, 0] > 0, (np.log(18) - ent) / np.log(18), np.nan)


def pbc(a, b, perf="correct", kind="bursts"):
    """PBC over time and the counts: beta phase of channel a, high gamma bursts of channel b."""
    i, j = common(a, b, perf)
    cnt = phase_counts(a["phase"][i], b[kind]["gamma"][j])
    return pbc_from_counts(cnt), cnt


def mismatched_pbc(a, b, rng, perf="correct", n=10):
    """Reference for PBC: the phase of one trial with the bursts of another of the same condition, the mean over
    n circular shifts of the trial order. It keeps the number of bursts and whatever is locked to the trial."""
    i, j = common(a, b, perf)
    return np.mean([pbc_from_counts(phase_counts(a["phase"][i], b["bursts"]["gamma"][np.roll(j, k)]))
                    for k in rng.choice(np.arange(1, len(j)), min(n, len(j) - 1), replace=False)], 0)


def balanced_pbc(a, b, rng, kind="bursts", use=None, mismatch=False):
    """Correct trials shuffled and split into n parts of the size of the incorrect set (supplement, PBC
    versus WM performance); trials left over after n whole parts are not used. (parts, incorrect, n_inc).
    `use` limits the correct trials to some positions among the common ones. `mismatch` pairs the phase of each
    trial with the bursts of another trial of its part (5 circular shifts, averaged), which keeps every count."""
    i, j = common(a, b, "correct")
    if use is not None:
        i, j = i[use], j[use]
    k, l = common(a, b, "incorrect")
    m = len(k)
    order = rng.permutation(len(i))
    shifts = rng.choice(np.arange(1, m), min(5, m - 1), replace=False) if mismatch else [0]

    def one(x, y):
        return np.mean([pbc_from_counts(phase_counts(a["phase"][x], b[kind]["gamma"][np.roll(y, h)])) for h in shifts], 0)
    parts = [one(i[o], j[o]) for o in (order[r * m:(r + 1) * m] for r in range(len(i) // m))]
    return np.array(parts), one(k, l), m


def ppl(a, b, perf="correct", win=150):
    """Phase locking within 150 ms from t, averaged over trials (supplement, Phase locking)."""
    i, j = common(a, b, perf)
    z = np.exp(1j * (a["phase"][i] - b["phase"][j]).astype(float))
    c = np.concatenate([np.zeros((len(z), 1)), np.cumsum(z, 1)], 1)
    hi = np.minimum(np.arange(T) + win, T)
    return np.abs((c[:, hi] - c[:, :T]) / (hi - np.arange(T))).mean(0)


def dpli(a, b, perf, wrap):
    """Share of trials with channel a ahead in phase, less 0.5: (f, t, frequency by time)."""
    i, j = common(a, b, perf)
    mode = "angle" if wrap else "phase"
    f, t, A = signal.spectrogram(a["lfp"][i].astype(float), fs=FS, mode=mode)
    _, _, B = signal.spectrogram(b["lfp"][j].astype(float), fs=FS, mode=mode)
    d = A - B
    if wrap:
        d = np.angle(np.exp(1j * d))
    return f, t, (d > 0).mean(0) - 0.5


def mi_bits(tab):
    """Mutual information of tables (..., 2, 2) of counts, in bits; 0 for an empty table."""
    tab = np.asarray(tab, float)
    N = tab.sum((-1, -2), keepdims=True)
    p = tab / np.where(N > 0, N, 1)

    def H(v):
        return -np.where(v > 0, v * np.log2(np.where(v > 0, v, 1)), 0).sum(-1)
    return H(p.sum(-1)) + H(p.sum(-2)) - H(p.reshape(p.shape[:-2] + (4,)))


def mutual_information(a, b, perf, window, kind="bursts"):
    """Mean over trials under readings (a) states over samples and (b) states over bursts."""
    i, j = common(a, b, perf)
    x, y = a[kind]["gamma"][i][:, window[0]:window[1]], b[kind]["gamma"][j][:, window[0]:window[1]]
    n11, n10, n01 = (x & y).sum(1), (x & ~y).sum(1), (~x & y).sum(1)
    t1 = np.stack([np.stack([x.shape[1] - n11 - n10 - n01, n01], -1), np.stack([n10, n11], -1)], -2)
    t2 = []
    for u, v in zip(x, y):
        lab, n = ndimage.label(u | v)
        inx, iny = np.bincount(lab[u], minlength=n + 1)[1:] > 0, np.bincount(lab[v], minlength=n + 1)[1:] > 0
        t2.append([[0, (~inx & iny).sum()], [(inx & ~iny).sum(), (inx & iny).sum()]])
    return mi_bits(t1).mean(), mi_bits(np.array(t2)).mean()


def spearman_rows(x, y):
    """Spearman's r and two-sided p (t approximation, as scipy) for each row; nan where one is constant."""
    rx, ry = stats.rankdata(x, axis=-1), stats.rankdata(y, axis=-1)
    rx, ry = rx - rx.mean(-1, keepdims=True), ry - ry.mean(-1, keepdims=True)
    with np.errstate(all="ignore"):
        r = (rx * ry).sum(-1) / np.sqrt((rx ** 2).sum(-1) * (ry ** 2).sum(-1))
        n = x.shape[-1]
        p = 2 * stats.t.sf(np.abs(r) * np.sqrt((n - 2) / np.maximum(1 - r ** 2, 1e-300)), n - 2)
    return r, np.where(np.isfinite(r), p, np.nan)


# ---------------------------------------------------------------- running a cluster claim with its variants
VARIANTS = {  # name: (kind of bursts, null, quantile, windows to the end of the trial)
    "main (N-a, q 0.95)": ("bursts", "a", 0.95, False),
    "N-a, q 0.975": ("bursts", "a", 0.975, False),
    "N-a, windows to 6498 ms": ("bursts", "a", 0.95, True),
    "N-b, q 0.95": ("bursts", "b", 0.95, False),
    "N-b, q 0.975": ("bursts", "b", 0.975, False),
    "toolbox edges": ("bursts_edge", "a", 0.95, False),
    "toolbox edges, order 6": ("bursts_code", "a", 0.95, False)}
MAIN = "main (N-a, q 0.95)"
SEEDS = (0, 1000, 2000, 3000, 4000)
FINE = "N-a, finer null"


def cluster_runs(claim, make, label, step=100, nth=0, base=(400, 600), kinds=True):
    """Every variant and the five seeds of one cluster test. make(kind) gives one array (channels, time),
    tested against its mean over `base`, or a pair of arrays, tested against each other. `nth` is added to
    the claim's seed for its second, third... test. `kinds` is True for the variants of burst detection, False
    for none, or the one that applies ("bursts_code" for power, which has no bursts). Prints the clusters and the size of the effect."""
    res, cache = {}, {}
    todo = [(v, 0) for v in VARIANTS] + [(MAIN, s) for s in SEEDS[1:]]
    print(f"-- {label}")
    for v, extra in todo:
        kind, null, q, to_end = VARIANTS[v]
        if kind not in ("bursts",) + ((kinds,) if isinstance(kinds, str) else ("bursts_edge", "bursts_code") * kinds):
            continue
        if kind not in cache:
            cache[kind] = make(kind)
        x, st = cache[kind], starts_for(step, to_end)
        d = window_means(x[0], st) - window_means(x[1], st) if isinstance(x, tuple) else fix_diff(x, st, base)
        sig, t, crit = cluster_test(d, seed(claim, nth + extra), null, q)
        res[v if extra == 0 else f"seed +{extra}"] = spans(sig, st)
        if v == MAIN and extra == 0:
            big = sorted(clusters_of(t), key=lambda c: -c[1])[:3]
            print(f"   n = {len(d)}; threshold on summed |t| {crit:.1f}; largest clusters before the threshold: "
                  + (", ".join(f"{'+' if c[0] > 0 else '-'}[{st[c[2]][0]}-{st[c[2]][-1] + 200}] {c[1]:.1f}"
                               for c in big) or "none"))
            print(f"   windows with nan {int((~np.isfinite(d)).sum())} of {d.size}")
            fine, ps, n_f, exact = fine_test(d, seed(claim, nth + 9000))
            res[FINE] = spans(fine, st)
            print(f"   p of the largest clusters from {'all' if exact else 'random'} {n_f} sign flips: " + (", ".join(
                f"{'+' if c[0] > 0 else '-'}[{st[c[2]][0]}-{st[c[2]][-1] + 200}] {c[3]:.4f}" for c in ps[:3]) or "no cluster"))
    for v in (*VARIANTS, FINE):
        if v in res:
            print(f"   {v:28s} {show(res[v])}")
    print(f"   {'main, seeds +1000 to +4000':28s} " + " | ".join(show(res[f'seed +{s}']) for s in SEEDS[1:]))
    return res


def by_subject(chs, x, what, scale=1.0):
    """Period means of a (channels, time) array by subject, and over all channels with their SEM."""
    m = period_means(x) * scale
    sub = np.array([c if isinstance(c, str) else c["rec"] for c in chs])
    rows = [f"{s} (n={int((sub == s).sum())}) " + " ".join(f"{v:+.4g}" for v in m[sub == s].mean(0))
            for s in dict.fromkeys(sub)]
    print(f"   {what}, mean over F E D: all " + " ".join(f"{v:+.4g}±{e:.2g}" for v, e in
          zip(m.mean(0), m.std(0, ddof=1) / np.sqrt(len(m)))) + "; " + "; ".join(rows))


def judge(res, rule):
    """The outcome under each variant and seed. res is a list of results of cluster_runs."""
    names = [v for v in res[0] if all(v in r for r in res)]
    out = {v: rule(*[r[v] for r in res]) for v in names}
    names.sort(key=lambda v: v == FINE)
    print("   outcome by variant: " + "; ".join(f"{v}: {o}" for v, o in out.items()))
    seeds = [out[MAIN]] + [out[f"seed +{s}"] for s in SEEDS[1:]]
    print(f"   OUTCOME {out[MAIN]}; the five seeds {'agree' if len(set(seeds)) == 1 else 'DIFFER ' + str(seeds)}")
    return out[MAIN]


# ---------------------------------------------------------------- behaviour
def trial_table(chans, recs):
    """One row per trial kept on at least one channel, with its items; the channels must agree on them."""
    rows, clash = {}, 0
    for c in chans:
        if c["rec"] in recs:
            for k, it in zip(c["trial"], c["items"]):
                key = (c["rec"], int(k))
                clash += key in rows and rows[key] != tuple(it)
                rows.setdefault(key, tuple(it))
    t = pd.DataFrame([(r, k) + v for (r, k), v in rows.items()], columns=["rec", "trial", "i1", "i2", "i3"])
    t["subject"], t["nc"] = t.rec.str.split("-").str[0], t[["i1", "i2", "i3"]].sum(axis=1)
    return t.sort_values(["rec", "trial"]).reset_index(drop=True), clash


def percent_correct(t):
    return (t.groupby("subject").nc.value_counts(normalize=True).unstack(fill_value=0)
            .reindex(columns=[3, 2, 1, 0], fill_value=0) * 100)


def logit_glmm(y, x, g):
    """Logistic model y ~ x + (1|g) by maximum likelihood (30-point Gauss-Hermite); slope, its z and p."""
    g = pd.factorize(np.asarray(g))[0]
    z, w = np.polynomial.hermite_e.hermegauss(30)
    x = (x - x.mean()) / x.std()

    def nll(p):
        eta = p[0] + p[1] * x[:, None] + np.exp(p[2]) * z
        ll = y[:, None] * eta - np.logaddexp(0, eta)
        s = np.stack([np.bincount(g, ll[:, k]) for k in range(len(z))], 1) + np.log(w / w.sum())
        m = s.max(1, keepdims=True)
        return -(m[:, 0] + np.log(np.exp(s - m).sum(1))).sum()
    r = optimize.minimize(nll, [np.log(y.mean() / (1 - y.mean())), 0, -0.5], method="Nelder-Mead",
                          options=dict(xatol=1e-6, fatol=1e-8, maxiter=4000))
    h, H = 1e-3, np.zeros((3, 3))
    E = np.eye(3) * h
    for i in range(3):
        for j in range(3):
            H[i, j] = (nll(r.x + E[i] + E[j]) - nll(r.x + E[i] - E[j]) - nll(r.x - E[i] + E[j])
                       + nll(r.x - E[i] - E[j])) / (4 * h * h)
    s = r.x[1] / np.sqrt(np.linalg.inv(H)[1, 1])
    return r.x[1], s, 2 * stats.norm.sf(abs(s))


# ---------------------------------------------------------------- GLME claims
CODINGS = {f"G-a, ref {p} {q}": (i, j) for i, p in enumerate("FED") for j, q in enumerate(("correct", "incorrect"))}
CODINGS["G-b, effects"] = None
ADOPTED = "G-a, ref F incorrect"  # an assumption, made in the notebook's section "The coding of the GLMEs"
RATE_PERIODS = {"D to 6000": {"F": (100, 1000), "E": (1000, 2500), "D": (2500, 6000)},
                "D to 6500": {"F": (100, 1000), "E": (1000, 2500), "D": (2500, 6500)}}


def rate_cells(chans, region, band, mode, kind="bursts", periods=PERIODS, cut="out"):
    """Channel by period by performance values, and the subjects. mode "sub": 1/trial rate less its mean over
    200 to 800 ms; "raw": as it is; "trial": trial-by-trial rate in bursts per second."""
    cs = select(chans, region)
    if mode == "trial":
        c = [trial_rates(cs, band, p, periods, cut, kind) for p in ("correct", "incorrect")]
    else:
        c = [period_means(less_base(x, 200, 800) if mode == "sub" else x)
             for x in (rate(cs, band, p, kind) for p in ("correct", "incorrect"))]
    return np.stack(c, 2), [x["subject"] for x in cs]


def glme_table(cells, subjects, label, codings=CODINGS):
    """The three F tests under every coding, printed. Returns {coding: {term: (F, p)}}."""
    out = {k: glme(cells, subjects, r) for k, r in codings.items()}
    n, kp, kq = cells.shape
    print(f"-- {label}: {n} channels or pairs, DF2 = {n * kp * kq - kp * kq}")
    print("   means, correct   " + " ".join(f"{v:.4g}" for v in cells[:, :, 0].mean(0))
          + " | incorrect " + " ".join(f"{v:.4g}" for v in cells[:, :, 1].mean(0)))
    for k, v in out.items():
        print(f"   {k:22s} " + "  ".join(f"{t} F={F:.2f} p={p:.4f}{'*' if p < 0.05 else ' '}" for t, (F, p) in v.items()))
    return out


def by_coding(rule, codings=CODINGS, adopted=ADOPTED, final=True):
    """The outcome under each coding, and under the adopted one; final=False where the criterion takes another rule."""
    out = {k: rule(k) for k in codings}
    print("   outcome by coding: " + "; ".join(f"{k}: {v}" for k, v in out.items()))
    print(f"   {'OUTCOME under' if final else 'under'} the adopted coding ({adopted}): {out[adopted]}; "
          + ("every coding agrees" if len(set(out.values())) == 1 else "the codings DIFFER"))
    return out[adopted]


# ---------------------------------------------------------------- figures (static; blue and orange, one axis each)
BLUE, ORANGE, INK, MUTED = "#257de0", "#f47230", "#1f1f1e", "#8a8984"


def trace(ax, curves, spans_=None, title="", ylabel=""):
    """Mean and SEM over channels, smoothed over 200 ms for display only (legend of Figure 2); significant
    clusters as bars at the top. curves is {label: (array channels by time, colour)}."""
    ax.axvspan(1000, 2500, color="#efeeea", lw=0)
    for lab, (x, col) in curves.items():
        m, e = np.nanmean(x, 0), np.nanstd(x, 0, ddof=1) / np.sqrt(len(x))
        m, e = ndimage.uniform_filter1d(m, 200), ndimage.uniform_filter1d(e, 200)
        ax.fill_between(np.arange(T), m - e, m + e, color=col, alpha=0.2, lw=0)
        ax.plot(m, color=col, lw=2, label=lab)
    ax.axhline(0, color=MUTED, lw=0.8)
    for s, a, b, _ in spans_ or []:
        ax.plot([a, b], [1.0, 1.0], transform=ax.get_xaxis_transform(), color=INK, lw=4, solid_capstyle="butt", clip_on=False)
    ax.set(title=title, ylabel=ylabel, xlabel="time in trial (ms)", xlim=(0, T))
    ax.spines[["top", "right"]].set_visible(False)
    if len(curves) > 1:
        ax.legend(frameon=False, fontsize=8)
