"""Loading and measures for OpenNeuro ds003620 (Liebherr, Corcoran and colleagues 2021), snapshot 1.1.1.

Everything is streamed from the snapshot's pinned addresses into memory. Nothing is written to disk.

Where the parameters come from. "Methods" is the paper; "code" is the authors' own code, deposited in the dataset
under code/ and read as the paper's analysis code (Data availability statement).
- Single-trial window means, epochs, rejection: the deposited derivatives (criterion E1, E2).
- Mixed models, contrasts and corrections: Methods, Data analysis; code/stat_analysis.R (criterion B2, E3, E4, G2).
- Outlier rule for counts: Results, Behavioral data; the code divides by the presented deviants (prop = estim/target).
- Gait: Methods, Accelerometry preprocessing; code/eeg_gait.m (criterion G1).
- ASSUMPTION, used only in the corrected variants: a participant's three environments follow one of the design's
  three cyclic orders (Lab Field Campus, Field Campus Lab, Campus Lab Field), so the place of the seated (Lab)
  condition gives the other two. The paper says only that the order was randomized; participants.tsv has a cyclic
  order for every participant and task but the Count blocks of sub-44 (printed in the notebook).
- Author's own rule, used only in the corrected variants: a participant is left out when the accelerometer spectrum
  contradicts the inferred order in both tasks. The stricter rule, in either task, is shown beside it.
- Standard choices that cannot change a result: the 1 to 4 Hz band and the 30-unit limit that separate sitting from
  walking (the two differ about a hundredfold), and the optimizer.
"""
import io
import re
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy import linalg, optimize, signal, stats
from scipy.io import loadmat

DATASET, VERSION = "ds003620", "1.1.1"
API = "https://openneuro.org/crn/graphql"
FS = 500
SUBJECTS = [f"sub-{i:02d}" for i in range(1, 45)]
ENV = {1: "lab", 2: "field", 3: "campus"}
ENVS = ["lab", "field", "campus"]
CYCLES = {0: ["lab", "field", "campus"], 1: ["campus", "lab", "field"], 2: ["field", "campus", "lab"]}
MIDLINE = ["Cz", "Fz", "Oz", "Pz"]
FILES = {}


# ---------------------------------------------------------------- reading
def list_files(tag=VERSION):
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }' % (DATASET, tag)
    for attempt in range(6):      # the API answers 502 now and then
        try:
            r = requests.post(API, json={"query": q}, timeout=120)
            r.raise_for_status()
            return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}
        except (requests.RequestException, TypeError, KeyError):
            if attempt == 5:
                raise
            time.sleep(5 * (attempt + 1))


def files():
    if not FILES:
        FILES.update(list_files())
    return FILES


def url(name):
    return files()[name]["urls"][0]


def read(name, headers=None):
    for attempt in range(4):
        try:
            r = requests.get(url(name), headers=headers, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if attempt == 3:
                raise
            time.sleep(3)


def tsv(name, **kw):
    return pd.read_csv(io.BytesIO(read(name)), sep="\t", **kw)


# ---------------------------------------------------------------- markers and logs
def markers(name):
    """BrainVision markers: description and position (in samples, from 1)."""
    text = read(name).decode("utf8", "replace")
    rows = re.findall(r"^Mk\d+=([^,]*),([^,]*),(\d+)", text, re.M)
    start = re.search(r"^Mk\d+=New Segment.*?(\d{8})(\d{4})\d*\s*$", text, re.M)
    d = pd.DataFrame(rows, columns=["kind", "type", "pos"])
    d["pos"] = d.pos.astype(int)
    d.attrs["start"] = f"{start[1]} {start[2]}" if start else ""
    return d


def labelled_events(sub):
    """The tone markers the paper's pipeline used: trigger-corrected for sub-01 to 30, else the BIDS events
    (code/eeg_preproc.m). Adds deviant, task and environment read from the label."""
    name = f"derivatives/trigger_corrected/{sub}/eeg/{sub}_task-oddball_desc-trig_events.tsv"
    if name not in files():
        name = f"{sub}/eeg/{sub}_task-oddball_events.tsv"
    e = tsv(name, keep_default_na=False).rename(columns={"onset": "pos"})
    m = e.trial_type.astype(str).str.lower().str.extract(r"^(nt|t_)(count|dontcount)_(lab|oval|campus)$")
    e = e.assign(deviant=m[0].eq("t_"), task=m[1].map({"count": "count", "dontcount": "ignore"}),
                 env=m[2].replace("oval", "field"))[m[0].notna()]
    return e.reset_index(drop=True)


def raw_markers(sub):
    i = int(sub[4:])
    return markers(f"sourcedata/sub-{i}/eeg/runabout{i}.vmrk")


def _log(sub):
    """The OpenSesame log, one row per tone: its time (ms), whether it was a deviant, and the counts typed."""
    i = int(sub[4:])
    name = [n for n in files() if n.startswith(f"sourcedata/sub-{i}/behav/")][0]
    d = pd.read_csv(io.BytesIO(read(name)), low_memory=False,
                    usecols=lambda c: re.match(r"time_(NON_)?TARGET|STIMULI$|target_count$|datetime$", c) is not None)
    t = d.filter(regex="^time_").apply(pd.to_numeric, errors="coerce").max(axis=1)
    return sub, pd.DataFrame({"time": t, "deviant": d.STIMULI.eq("target"), "typed": d.target_count,
                              "datetime": d.datetime})


def logs(subs=SUBJECTS):
    files()
    with ProcessPoolExecutor(3) as pool:
        return dict(pool.map(_log, subs))


def runs(pos, gap=2.5 * FS):
    """Split marker positions into runs with no pause longer than `gap` samples."""
    return np.split(np.asarray(pos), np.where(np.diff(pos) > gap)[0] + 1)


def align(log_ms, pos):
    """Match log times to marker positions by the pauses they share. Returns the fraction of markers within 150 ms
    of a logged tone, and the log row of each marker (-1 when none)."""
    l, m = np.asarray(log_ms, float), np.asarray(pos) * 1000.0 / FS
    near = lambda x: np.where(np.abs(l[np.clip(np.searchsorted(l, x), 0, len(l) - 1)] - x)
                              < np.abs(l[np.clip(np.searchsorted(l, x) - 1, 0, len(l) - 1)] - x),
                              np.clip(np.searchsorted(l, x), 0, len(l) - 1),
                              np.clip(np.searchsorted(l, x) - 1, 0, len(l) - 1))
    dl, dm = np.diff(l), np.diff(m)
    best = (0, None)
    for a in np.where(dl > 2500)[0]:
        for b in np.where((dm > 2500) & (np.abs(dm - dl[a]) < 60))[0]:
            x = m - (m[b + 1] - l[a + 1])
            hit = np.mean(np.abs(l[near(x)] - x) < 150)
            if hit > best[0]:
                best = (hit, x)
    if best[1] is None:
        return 0.0, np.full(len(m), -1)
    k = near(best[1])
    return best[0], np.where(np.abs(l[k] - best[1]) < 150, k, -1)


# ---------------------------------------------------------------- accelerometer and raw EEG
def stream_channels(sub, columns):
    """Some channels of a raw recording (BrainVision, float32, 35 multiplexed channels), read as a stream."""
    i, width = int(sub[4:]), 35 * 4
    name = f"sourcedata/sub-{i}/eeg/runabout{i}.eeg"
    for attempt in range(4):
        try:
            out, rest = [], b""
            with requests.get(url(name), stream=True, timeout=120) as r:
                r.raise_for_status()
                for chunk in r.iter_content(width * 2 ** 15):
                    chunk = rest + chunk
                    n = len(chunk) // width * width
                    rest = chunk[n:]
                    out.append(np.frombuffer(chunk[:n], "<f4").reshape(-1, 35)[:, columns].copy())
            x = np.concatenate(out)
            if len(x) * width == files()[name]["size"]:
                return x
        except requests.RequestException:
            pass
    raise IOError(f"could not read {name}")


def lowpass4(x):
    """pop_eegfiltnew(EEG, 'hicutoff', 4): Hamming sinc FIR, transition 2 Hz (order 826, cutoff 5 Hz), zero phase,
    ends padded with the edge value (Methods; code/eeg_gait.m)."""
    b = signal.firwin(827, 5, fs=FS, window="hamming")
    pad = np.concatenate([np.full(413, x[0]), x, np.full(413, x[-1])])
    return signal.oaconvolve(pad, b, mode="valid")


def step_times(y, first, last, pauses, mad_scale=1.0, drop_pauses=False):
    """Mean step time (ms), variance of step time (ms2) and counts for one segment of filtered vertical acceleration.
    first, last: positions of its first and last tone. A peak dropped for low prominence leaves a gap, so the two
    intervals beside it are lost, as in the code (locs = NaN, then diff)."""
    a, b = int(first) - 1 - FS, int(last) - 1 + FS
    a, b = max(a, 0), min(b, len(y) - 1)
    s = y[a:b + 1]
    peaks, prop = signal.find_peaks(s, distance=int(0.3 * FS) + 1, prominence=(None, None))  # MATLAB drops <= 300 ms
    prom = prop["prominences"]
    low = np.median(prom) - 5 * mad_scale * np.median(np.abs(prom - np.median(prom)))
    loc = np.where(prom < low, np.nan, peaks.astype(float))
    step = np.diff(loc) * 1000 / FS
    if drop_pauses:
        for p, q in pauses:
            step[(loc[:-1] + a + 1 < q) & (loc[1:] + a + 1 > p)] = np.nan
    ok = np.isfinite(step)
    return step[ok].mean(), step[ok].var(ddof=1), int(ok.sum()), int((prom < low).sum()), float(np.nanmax(step))


BANDS = [(0.5, 1.5), (1.5, 4), (4, 8), (8, 15), (15, 30), (30, 48), (52, 98)]


def _movement(job):
    """All that is taken from one participant's accelerometer: for each run of tones of one condition, how much it
    moves, its spectrum, and the gait measures under each reading. job: (sub, {name of the set: [positions, ...]})."""
    sub, sets = job
    x = stream_channels(sub, [32, 33, 34]).astype(float)
    sos = signal.butter(2, [1, 4], "band", fs=FS, output="sos")
    v = signal.sosfiltfilt(sos, x[:, 1])
    rms = np.sqrt(np.clip(signal.oaconvolve(v ** 2, np.ones(1000) / 1000, "same"), 0, None))
    y = lowpass4(x[:, 1])
    seg_rows, gait_rows = [], []
    for name, segments in sets.items():
        for k, pos in enumerate(segments):
            w, p = signal.welch(x[pos[3]:pos[-1]], FS, nperseg=1000, axis=0)
            f = np.array([np.log(p[(w >= lo) & (w < hi)].mean(0) + 1e-3) for lo, hi in BANDS]).ravel()
            r = rms[pos - 1]
            seg_rows.append(dict(sub=sub, set=name, seg=k, tones=len(pos), rms=float(np.median(r)),
                                 moving=float(np.mean(r > 30)), features=f))
            rr = runs(pos)
            pauses = [(a[-1], b[0]) for a, b in zip(rr[:-1], rr[1:])]
            for scale in (1.0, 1.4826):
                for drop in (False, True):
                    m, var, n, removed, longest = step_times(y, pos[0], pos[-1], pauses, scale, drop)
                    gait_rows.append(dict(sub=sub, set=name, seg=k, mad_scale=scale, drop_pauses=drop, mu=m, var=var,
                                          n=n, removed=removed, longest=longest))
    return seg_rows, gait_rows


def movement(jobs):
    files()
    with ProcessPoolExecutor(4) as pool:
        out = list(pool.map(_movement, jobs))
    return pd.DataFrame([r for a, _ in out for r in a]), pd.DataFrame([r for _, b in out for r in b])


def condition_segments(e):
    """Split labelled tones where the label changes: [(task, env), ...] and their marker positions, in time order."""
    lab = (e.task + " " + e.env).values
    cut = np.r_[0, np.where(lab[1:] != lab[:-1])[0] + 1, len(e)]
    return [(e.task[a], e.env[a]) for a in cut[:-1]], [e.pos.values[a:b] for a, b in zip(cut[:-1], cut[1:])]


def sub30_segments():
    """The six conditions of sub-30 from the raw markers: after an aborted start the session has 15 blocks of 150 tones
    (Count) and then three unbroken runs of 750 (Ignore)."""
    pos = raw_markers("sub-30").query("kind == 'Stimulus'").pos.values
    rr = [r for r in runs(pos) if len(r) >= 150][-18:]
    return [np.concatenate(rr[k:k + 5]) for k in (0, 5, 10)] + rr[15:]


def logged_tasks(log, pos):
    """The task of each segment from the participant's log: in a Count condition (750 tones) the typed count changes
    from block to block, in an Ignore condition it does not. None where log and markers do not match."""
    hit, _ = align(log.time, np.concatenate(pos))
    if hit < 0.9:
        return None
    typed = log.typed.groupby(np.arange(len(log)) // 750).nunique()
    rows = np.split(align(log.time, np.concatenate(pos))[1], np.cumsum([len(p) for p in pos])[:-1])
    return ["count" if typed[int(np.median(r[r >= 0] // 750))] >= 3 else "ignore" for r in rows]


def true_labels(tasks, still):
    """(task, environment) of six segments from the task and from which one was seated, by the design's cyclic orders
    (the ASSUMPTION in the module's docstring)."""
    out = [None] * len(tasks)
    for t in TASK:
        k = [i for i, u in enumerate(tasks) if u == t]
        lab = [j for j, i in enumerate(k) if still[i]]
        assert len(k) == 3 and len(lab) == 1
        for i, e in zip(k, CYCLES[lab[0]]):
            out[i] = (t, e)
    return out


def lda(X, ridge=0.3):
    """Direction that separates paired differences X (rows) from their negatives, with ridge shrinkage."""
    s = np.sqrt((X ** 2).mean(0))
    Z = X / s
    return np.linalg.solve(Z.T @ Z + ridge * len(Z) * np.eye(Z.shape[1]), Z.sum(0)) / s


def simple_erp(sub, pos, picks=("Fz", "Cz", "FC1", "FC2")):
    """A quick average from the raw recording, to check triggers: mean of four fronto-central channels against
    TP9/TP10, 0.5 to 40 Hz, epochs -200 to 800 ms around marker minus 200 ms, epochs above 125 uV dropped."""
    names = ["Fp1", "Fz", "F3", "F7", "FT9", "FC5", "FC1", "C3", "T7", "TP9", "CP5", "CP1", "Pz", "P3", "P7", "O1", "Oz",
             "O2", "P4", "P8", "TP10", "CP6", "CP2", "Cz", "C4", "T8", "FT10", "FC6", "FC2"]
    x = stream_channels(sub, [names.index(c) for c in picks] + [names.index("TP9"), names.index("TP10")]).astype(float)
    x = (x[:, :-2].mean(1) - x[:, -2:].mean(1)) * 0.0406901   # resolution from the .vhdr
    x = signal.sosfiltfilt(signal.butter(2, [0.5, 40], "band", fs=FS, output="sos"), x)
    p = np.asarray(pos) - 1 - 100
    p = p[(p > 100) & (p < len(x) - 400)]
    ep = x[p[:, None] + np.arange(-100, 400, 2)]
    ep = ep - ep.mean(1, keepdims=True)
    keep = np.ptp(ep, axis=1) < 125
    return ep[keep].mean(0), int(keep.sum()), len(keep)


# ---------------------------------------------------------------- ERP derivatives
def _windows(sub):
    d = tsv(f"derivatives/erp/{sub}/eeg/{sub}_task-oddball_desc-window_epochs.tsv")
    ep = d.drop_duplicates("epoch")[["epoch", "code"]]
    d = d[d.mmn.notna()]
    p, a, b = d.prestim.values, d.mmn.values, d.p3.values
    s = pd.DataFrame(dict(sub=sub, chan=d.chan_lab.values, code=d.code.values, n=1.0, p=p, pp=p * p, mmn=a, mmn2=a * a,
                          mmnp=a * p, p3=b, p32=b * b, p3p=b * p))
    return s.groupby(["sub", "chan", "code"], as_index=False).sum(), sub, len(ep), ep


def _epoch_windows(job):
    """The deposited window means of one participant against its deposited epochs, and the sums of _windows taken again
    with every window moved later by each of `shifts` ms (for the participants whose responses come late)."""
    sub, shifts = job
    E = loadmat(io.BytesIO(read(f"derivatives/erp/{sub}/eeg/{sub}_task-oddball_desc-extract_epochs.set")), squeeze_me=True,
                struct_as_record=False, variable_names=["EEG", "data", "times", "chanlocs"])
    E = vars(E["EEG"]) if "EEG" in E else E
    t, chans, data = np.asarray(E["times"], float), [c.labels for c in E["chanlocs"]], E["data"]
    d = tsv(f"derivatives/erp/{sub}/eeg/{sub}_task-oddball_desc-window_epochs.tsv")
    table = {w: d.pivot(index="epoch", columns="chan_lab", values=w)[chans] for w in ("prestim", "mmn", "p3")}
    rows, use = table["mmn"].index.values, table["mmn"].notna().values

    def means(a, b):
        return data[:, (t >= a - 1e-6) & (t <= b + 1e-6)].mean(1).T[rows - 1]
    bounds = dict(prestim=(-200, 0), mmn=(100, 250), p3=(248, 500))     # nearest samples, as dsearchn in code/eeg_erps.m
    gap = max(float(np.nanmax(np.abs(table[w].values - means(*bounds[w])))) for w in bounds)
    code = d.drop_duplicates("epoch").set_index("epoch").code[rows].values
    again = {}
    for shift in shifts:
        p, a, b = (means(bounds[w][0] + shift, bounds[w][1] + shift)[use] for w in ("prestim", "mmn", "p3"))
        s = pd.DataFrame(dict(sub=sub, chan=np.broadcast_to(chans, use.shape)[use],
                              code=np.broadcast_to(code[:, None], use.shape)[use], n=1.0, p=p, pp=p * p, mmn=a, mmn2=a * a,
                              mmnp=a * p, p3=b, p32=b * b, p3p=b * p))
        again[shift] = s.groupby(["sub", "chan", "code"], as_index=False).sum()
    return sub, gap, int(use.sum()), again


def epoch_windows(jobs):
    """jobs: {sub: shifts}. Four at a time; each file takes about 0.8 GB of memory."""
    files()
    with ProcessPoolExecutor(4) as pool:
        out = list(pool.map(_epoch_windows, jobs.items()))
    check = pd.DataFrame([o[:3] for o in out], columns=["sub", "largest difference", "values"]).set_index("sub")
    return check, {o[0]: {k: name_codes(v) for k, v in o[3].items()} for o in out}


def name_codes(c):
    """Stimulus, task and environment from the three-digit condition code."""
    c["stim"] = np.where(c.code // 100 == 2, "deviant", "standard")
    c["task"] = np.where(c.code // 10 % 10 == 2, "count", "ignore")
    c["env"] = (c.code % 10).map(ENV)
    return c


def window_sums():
    """Sums and products of the single-trial window means per participant, channel and condition: all that the
    mixed models need of the 4.4 million values."""
    subs = [s for s in SUBJECTS if f"derivatives/erp/{s}/eeg/{s}_task-oddball_desc-window_epochs.tsv" in files()]
    with ProcessPoolExecutor(4) as pool:
        out = list(pool.map(_windows, subs))
    return name_codes(pd.concat([o[0] for o in out], ignore_index=True)), {o[1]: o[3] for o in out}


def erp_averages():
    """The deposited per-participant averages (ERPLAB): arrays participants x channels x times x 18 bins, trials."""
    names = sorted(n for n in files() if n.endswith("desc-erp_average.erp"))

    def one(name):
        return loadmat(io.BytesIO(read(name)), squeeze_me=True, struct_as_record=False)["ERP"]
    with ThreadPoolExecutor(6) as pool:
        erps = list(pool.map(one, names))
    labels = [[c.labels for c in e.chanlocs] for e in erps]
    assert all(l == labels[0] for l in labels)
    ang, rad = np.radians([c.theta for c in erps[0].chanlocs]), np.array([c.radius for c in erps[0].chanlocs], float)
    return dict(subs=[n.split("/")[2] for n in names], channels=labels[0], xy=np.column_stack([rad * np.sin(ang), rad * np.cos(ang)]), times=erps[0].times.astype(float),
                data=np.array([e.bindata for e in erps]), trials=np.array([e.ntrials.accepted for e in erps], float),
                rejected=np.array([e.ntrials.rejected for e in erps], float), bins=[b.strip() for b in erps[0].bindescr])


def relabel(cells, fixes, drop):
    """Condition cells with a participant's (task, environment) labels replaced; `fixes` maps sub to a dict."""
    c = cells[~cells["sub"].isin(drop)].copy()
    new = [fixes.get(s, {}).get((t, e), (t, e)) for s, t, e in zip(c["sub"], c["task"], c["env"])]
    c["task"], c["env"] = [n[0] for n in new], [n[1] for n in new]
    return c


# ---------------------------------------------------------------- linear mixed models
class LMM:
    """Linear mixed model by REML, as lme4 parameterizes it (profiled deviance over the relative covariance factor),
    from cross-products, so that the number of observations does not matter.

    groups: list of (labels per row, matrix of random-effect columns per row). Rows may be sums over observations
    (`w` observations, with the products in `gram`) or single observations."""

    def __init__(self, blocks, names, terms, n):
        # blocks: dict with XX, Xy, yy, ZX, Zy, ZZ, and sizes [(levels, q), ...]
        self.__dict__.update(blocks)
        self.names, self.terms, self.n, self.p = names, terms, n, len(names)
        self._fit()

    def _lambda(self, theta):
        parts, k = [], 0
        for levels, q in self.sizes:
            m = q * (q + 1) // 2
            t = np.zeros((q, q))
            t[np.tril_indices(q)] = theta[k:k + m]
            parts += [t] * levels
            k += m
        return linalg.block_diag(*parts)

    def _solve(self, theta):
        L = self._lambda(theta)
        A = L.T @ self.ZZ @ L
        A[np.diag_indices_from(A)] += 1
        C = linalg.cholesky(A, lower=True, check_finite=False)
        R = linalg.solve_triangular(C, L.T @ np.column_stack([self.ZX, self.Zy]), lower=True, check_finite=False)
        S = self.XX - R[:, :-1].T @ R[:, :-1]
        D = linalg.cholesky(S, lower=True)
        c = linalg.solve_triangular(D, self.Xy - R[:, :-1].T @ R[:, -1], lower=True)
        rss = self.yy - R[:, -1] @ R[:, -1] - c @ c
        dev = 2 * np.log(np.diag(C)).sum() + 2 * np.log(np.diag(D)).sum() \
            + (self.n - self.p) * (1 + np.log(2 * np.pi * rss / (self.n - self.p)))
        return dev, D, c, rss

    def _fit(self):
        start, bounds = [], []
        for _, q in self.sizes:
            i, j = np.tril_indices(q)
            start += list(np.where(i == j, 1.0, 0.0))
            bounds += [(0, None) if a == b else (None, None) for a, b in zip(i, j)]
        # The deviance is near 3e7 for the ERP models, so it is taken relative to its first value and differentiated with a
        # step of 1e-5: a smaller step loses the slope in rounding. Each start is restarted until it stops improving.
        zero = self._solve(np.array(start))[0]
        f = lambda t: self._solve(t)[0] - zero
        opt = dict(maxiter=500, maxfun=10 ** 5, ftol=1e-13, gtol=1e-4, eps=1e-5)
        fits = []
        for scale in (1.0, 0.1):
            r = optimize.minimize(f, np.array(start) * scale, method="L-BFGS-B", bounds=bounds, options=opt)
            for _ in range(10):
                again = optimize.minimize(f, r.x, method="L-BFGS-B", bounds=bounds, options=opt)
                done, r = r.fun - again.fun < 1e-5, min([r, again], key=lambda q: q.fun)
                if done:
                    break
            fits.append(r)
        best = min(fits, key=lambda r: r.fun)
        self.theta, self.deviance, self.start_gap = best.x, best.fun + zero, abs(fits[0].fun - fits[1].fun)
        _, D, c, rss = self._solve(best.x)
        self.sigma2 = rss / (self.n - self.p)
        inv = linalg.solve_triangular(D, np.eye(self.p), lower=True)
        self.cov = self.sigma2 * inv.T @ inv
        self.beta = inv.T @ c
        self.se = np.sqrt(np.diag(self.cov))
        k, self.varcomp = 0, []
        for _, q in self.sizes:
            m = q * (q + 1) // 2
            t = np.zeros((q, q))
            t[np.tril_indices(q)] = best.x[k:k + m]
            self.varcomp.append(self.sigma2 * t @ t.T)
            k += m

    def wald(self, cols):
        b = self.beta[cols]
        return float(b @ np.linalg.solve(self.cov[np.ix_(cols, cols)], b)) if len(cols) else 0.0

    def anova2(self):
        """Type II Wald chi-square tests (car::Anova): each term given all terms that do not contain it."""
        rows = []
        for t in dict.fromkeys(self.terms):
            if t == "(Intercept)":
                continue
            parts = set(t.split(":"))
            above = [i for i, u in enumerate(self.terms) if parts < set(u.split(":"))]
            own = [i for i, u in enumerate(self.terms) if u == t]
            chi = self.wald(own + above) - self.wald(above)
            rows.append(dict(term=t, chi2=chi, df=len(own), p=stats.chi2.sf(chi, len(own))))
        return pd.DataFrame(rows).set_index("term")

    def coefficients(self):
        z = self.beta / self.se
        return pd.DataFrame(dict(estimate=self.beta, se=self.se, t=z, p=2 * stats.norm.sf(np.abs(z))), index=self.names)

    def contrast(self, L):
        L = np.atleast_2d(L)
        est = L @ self.beta
        se = np.sqrt(np.einsum("ij,jk,ik->i", L, self.cov, L))
        return est, se


def sum_code(values, levels):
    """Sum-to-zero columns, the last level coded -1 (contr.Sum)."""
    v = np.asarray(values)
    return np.column_stack([(v == l).astype(float) - (v == levels[-1]) for l in levels[:-1]])


def design(frame, factors, covariates=()):
    """Full factorial design with sum coding. factors: dict name -> levels. Returns X, column names, term names."""
    cols, names, terms = [np.ones(len(frame))], ["(Intercept)"], ["(Intercept)"]
    keys = list(factors)
    coded = {k: sum_code(frame[k], factors[k]) for k in keys}
    subsets = sorted((s for s in range(1, 2 ** len(keys))), key=lambda s: (bin(s).count("1"), [i for i in range(len(keys)) if s >> i & 1]))
    for s in subsets:
        use = [k for i, k in enumerate(keys) if s >> i & 1]
        block, lab = np.ones((len(frame), 1)), [""]
        for k in use:
            block = (block[:, :, None] * coded[k][:, None, :]).reshape(len(frame), -1)
            lab = [a + (":" if a else "") + f"{k}[{l}]" for a in lab for l in factors[k][:-1]]
        cols.append(block)
        names += lab
        terms += [":".join(use)] * len(lab)
    for c in covariates:
        cols.append(np.asarray(frame[c], float))
        names.append(c)
        terms.append(c)
    return np.column_stack(cols), names, terms


def fit_rows(y, X, names, terms, groups):
    """LMM on single observations. groups: list of (labels, random-effect columns)."""
    Zs, sizes = [], []
    for lab, R in groups:
        lev, idx = np.unique(np.asarray(lab), return_inverse=True)
        q = R.shape[1]
        Z = np.zeros((len(y), len(lev) * q))
        for j in range(q):
            Z[np.arange(len(y)), idx * q + j] = R[:, j]
        Zs.append(Z)
        sizes.append((len(lev), q))
    Z = np.column_stack(Zs)
    y = np.asarray(y, float)
    return LMM(dict(XX=X.T @ X, Xy=X.T @ y, yy=y @ y, ZX=Z.T @ X, Zy=Z.T @ y, ZZ=Z.T @ Z, sizes=sizes), names, terms, len(y))


STIM, TASK = ["standard", "deviant"], ["ignore", "count"]


def fit_erp(cells, window, slopes, midline=False):
    """The paper's ERP models from the cell sums. window: 'mmn' or 'p3'. slopes: by-participant random slopes among
    'env', 'stim', 'chan'. The prestimulus covariate is scaled over all observations, as scale() does in the code
    (before the midline channels are taken)."""
    n, p, pp = cells.n.sum(), cells.p.sum(), cells.pp.sum()
    mean, sd = p / n, np.sqrt((pp - p * p / n) / (n - 1))
    c = cells[cells.chan.isin(MIDLINE)] if midline else cells
    c = c.reset_index(drop=True)
    factors = dict(stim=STIM, task=TASK, env=ENVS)
    if midline:
        factors["chan"] = MIDLINE
    X0, names, terms = design(c, factors)
    w = c.n.values
    s1 = (c.p.values - mean * w) / sd                                        # sum of scaled prestim
    s2 = (c.pp.values - 2 * mean * c.p.values + mean ** 2 * w) / sd ** 2      # sum of its square
    y1, y2 = c[window].values, c[window + "2"].values
    sy = (c[window + "p"].values - mean * y1) / sd
    XX = np.block([[X0.T @ (X0 * w[:, None]), (X0.T @ s1)[:, None]], [(X0.T @ s1)[None, :], np.array([[s2.sum()]])]])
    Xy = np.append(X0.T @ y1, sy.sum())
    R = [np.ones((len(c), 1))]
    for k in slopes:
        R.append(sum_code(c[k], factors[k]))
    groups = [(c["sub"].values, np.column_stack(R))]
    if not midline:
        groups.append((c["chan"].values, np.ones((len(c), 1))))
    Zs, sizes = [], []
    for lab, Q in groups:
        lev, idx = np.unique(lab, return_inverse=True)
        q = Q.shape[1]
        Z = np.zeros((len(c), len(lev) * q))
        for j in range(q):
            Z[np.arange(len(c)), idx * q + j] = Q[:, j]
        Zs.append(Z)
        sizes.append((len(lev), q))
    Z = np.column_stack(Zs)
    b = dict(XX=XX, Xy=Xy, yy=y2.sum(), ZX=np.column_stack([Z.T @ (X0 * w[:, None]), Z.T @ s1]), Zy=Z.T @ y1,
             ZZ=Z.T @ (Z * w[:, None]), sizes=sizes)
    m = LMM(b, names + ["prestim"], terms + ["prestim"], w.sum())
    m.factors = factors
    return m


def cell_rows(model, factors=None):
    """One contrast row per cell of the design (estimated marginal means, covariates at their mean)."""
    factors = factors or model.factors
    grid = pd.MultiIndex.from_product(factors.values(), names=factors.keys()).to_frame(index=False)
    X, _, _ = design(grid, factors)
    pad = np.zeros((len(X), model.p - X.shape[1]))
    return grid, np.column_stack([X, pad])


def tukey(z, k, df=np.inf):
    """Tukey-adjusted p for |z| in a family of all pairs of k means."""
    return stats.studentized_range.sf(np.abs(z) * np.sqrt(2), k, df)


def sidak(p, m):
    return -np.expm1(m * np.log1p(-np.minimum(p, 1 - 1e-16)))


# ---------------------------------------------------------------- the paper's models
class Erp:
    """An ERP model with the contrasts of its twelve cells (stimulus, task, environment). p: asymptotic, as the
    models rest on millions of observations."""

    def __init__(self, cells, window, slopes=None):
        self.model = fit_erp(cells, window, slopes or (["env"] if window == "mmn" else ["env", "stim"]))
        self.anova = self.model.anova2()
        grid, L = cell_rows(self.model)
        self.L = {tuple(r): L[k] for k, r in enumerate(grid.values)}

    def estimate(self, row):
        e, se = self.model.contrast(row)
        return e[0], se[0], 2 * stats.norm.sf(abs(e[0] / se[0]))

    def pair(self, a, b, family=12):
        """a minus b, with its standard error, p uncorrected and p Tukey-corrected over a family of `family` means."""
        e, se, p = self.estimate(self.L[a] - self.L[b])
        return dict(diff=e, se=se, lo=e - 1.96 * se, hi=e + 1.96 * se, p_raw=p, p_tukey=float(tukey(e / se, family)))

    def effect(self, task, env):
        """Contrast row of deviant minus standard in one cell."""
        return self.L["deviant", task, env] - self.L["standard", task, env]


def fit_all(samples, windows=("mmn", "p3")):
    """Erp models for every sample and window, in parallel."""
    jobs = [(s, w) for s in samples for w in windows]
    with ProcessPoolExecutor(4) as pool:
        return dict(zip(jobs, pool.map(Erp, [samples[s] for s, _ in jobs], [w for _, w in jobs])))


def _midline(job):
    cells, window = job
    return fit_erp(cells, window, ["env"] if window == "mmn" else ["stim", "env", "chan"], midline=True)


def fit_midline(samples):
    """The models of Supplementary Table S1 for every sample and window, in parallel (criterion of
    tables1-midline-topography; random slopes from the table)."""
    jobs = [(s, w) for s in samples for w in ("mmn", "p3")]
    with ProcessPoolExecutor(4) as pool:
        return dict(zip(jobs, pool.map(_midline, [(samples[s], w) for s, w in jobs])))


def paired(x):
    """A paired test over participants: mean of the differences x, its 95% interval, t-test p, and how many are above 0."""
    x = np.asarray(x.dropna())
    q = stats.t.ppf(0.975, len(x) - 1) * stats.sem(x)
    return {"mean": x.mean(), "low": x.mean() - q, "high": x.mean() + q, "p": stats.ttest_1samp(x, 0).pvalue,
            "above 0": f"{int((x > 0).sum())} of {len(x)}"}


def by_participant(cells, window):
    """Mean voltage of each participant in the twelve cells, over trials and channels."""
    g = cells.groupby(["sub", "stim", "task", "env"])[[window, "n"]].sum()
    return (g[window] / g.n).unstack(["stim", "task", "env"])


DIFF = {("ignore", "lab"): 12, ("count", "lab"): 13, ("ignore", "field"): 14, ("count", "field"): 15,
        ("ignore", "campus"): 16, ("count", "campus"): 17}      # deviant minus standard bins, as deposited (bindescr)


def grand_average(A, fixes={}, drop=()):
    """Difference waves (channels x times) per cell, averaged over participants weighted by trials
    (pop_gaverager, 'Weighted', 'on'; Methods, EEG acquisition and preprocessing, paragraph 4)."""
    out = {}
    for cell in DIFF:
        num, den = 0, 0
        for i, s in enumerate(A["subs"]):
            back = {v: k for k, v in fixes.get(s, {}).items()}
            b = DIFF[back.get(cell, cell)]
            if s not in drop and A["trials"][i, b] > 0:
                num, den = num + A["data"][i, :, :, b] * A["trials"][i, b], den + A["trials"][i, b]
        out[cell] = num / den
    return out


def behaviour(P, targets, orders={}, exclude=(), norm="ratio", keep_out=("sub-40", "sub-41")):
    """Counts per Count block, the outlier rule and the model (criterion B1, B2). orders: replaces the order of
    environments of participants.tsv. P-values of contrasts: Tukey over three means, residual degrees of freedom (a
    standard choice where emmeans uses Kenward-Roger; both are near 500 and cannot change a result)."""
    rows = []
    for _, r in P[P.included == 1].iterrows():
        s = f"sub-{int(r.participant_id[4:]):02d}"
        if s in exclude or s in keep_out:
            continue
        order = orders.get(s, [ENV[r[f"enviro_{k}_count"]] for k in (1, 2, 3)])
        rows += [(s, b, order[(b - 1) // 5], pd.to_numeric(r[f"target_count_block_{b}"], errors="coerce"), targets[b])
                 for b in range(1, 16)]
    d = pd.DataFrame(rows, columns=["sub", "block", "env", "count", "target"]).dropna()
    z = d["count"] / d.target if norm == "ratio" else d["count"] - d.target
    out = (z - z.mean()).abs() > 3 * z.std()
    k = d[~out].reset_index(drop=True)
    X, names, terms = design(k, dict(env=ENVS), ["target"])
    m = fit_rows(k["count"], X, names, terms, [(k["sub"], np.ones((len(k), 1)))])
    grid = design(pd.DataFrame(dict(env=ENVS, target=k.target.mean())), dict(env=ENVS), ["target"])[0]
    df, contrasts = len(k) - k["sub"].nunique() - 3, {}
    for a, b in ((2, 0), (2, 1), (1, 0)):
        e, se = m.contrast(grid[a] - grid[b])
        q = stats.t.ppf(0.975, df) * se[0]
        contrasts[f"{ENVS[a]} - {ENVS[b]}"] = dict(diff=e[0], se=se[0], lo=e[0] - q, hi=e[0] + q,
                                                  p_tukey=float(tukey(e[0] / se[0], 3, df)))
    return dict(rows=k, outliers=int(out.sum()), test=m.anova2().loc["env"], means=dict(zip(ENVS, grid @ m.beta)),
                contrasts=pd.DataFrame(contrasts).T, model=m)


def gait_models(d):
    """The two gait models of criterion G2 on rows of one reading: mean step time and log variance."""
    X, names, terms = design(d, dict(task=["count", "ignore"], env=["campus", "field"]))
    one = np.ones((len(d), 1))
    slope = np.column_stack([one, sum_code(d.env, ["campus", "field"])])
    return (fit_rows(d.mu, X, names, terms, [(d["sub"], slope)]),
            fit_rows(np.log(d["var"]), X, names, terms, [(d["sub"], one)]))
