"""Loading and measures for OPENNEURO:ds008610 (snapshot 1.0.0) and the paper's source data
(FIGSHARE:32329938, version 1). Zheng et al. (2026), doi:10.1038/s41467-026-75826-8.

Where the parameters come from.
- Notch at 60 and 120 Hz, band-pass 1 to 150 Hz, trials averaged within a run, one value per run,
  Hann window of 0.25 s, bands, baseline of 500 ms: the criteria of fig2e-tactile-lfp-larger and
  fig3-low-frequency-power-increase, which cite the paper's Methods (Analysis, paragraph 1).
- Trial window -1 to 3 s: the Methods say -1 to 1.5 s. The deposited traces hold 4000 samples and the
  deposited spectra 81 steps of 50 ms, which fit -1 to 3 s. The extra time only adds steps after
  1.5 s, which no claim uses, except as the "all steps" total of one normalisation.
- Two-pass Butterworth filters of order 4 (notch 1 Hz to each side): FieldTrip's default type, a
  standard choice for a detail the paper leaves open.
- 1 Hz frequency grid: reading (b) of the criterion; the deposited spectra have 80 rows (1 to 80 Hz).
- Valley and peak are searched in the 500 ms of stimulation, the peak after the valley (criterion of
  fig2e-tactile-lfp-larger, detail 3). Assumption, for the tactile latencies only: 0 to 50 ms. The
  Results put the tactile peak at about 24 ms, right after the valley, and Figure 2 shows that part in
  an expanded view. Both windows are shown.
- `explain_rows`: which trials the paper averaged is not stated. It is read from the paper's deposited
  traces by least squares; a trial is kept when its weight is above half the largest.
- Assumption: power is that of the run-averaged trace (`evoked_power`), as the Methods average the
  trials first and the deposited powers follow it. `spectra` gives the trial-averaged power instead.
- Half-open windows (`window_mean` with `half_open`) and a baseline that ends before the 0.25 s spectral
  window reaches onset (`CLEAN`): variants added after the first verification round, not the paper's.
- Everything named "reading" is one of the readings the criteria list.
"""
import hashlib
import io
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from functools import partial

import aiohttp
import fsspec
import h5py
import numpy as np
import openpyxl
import pandas as pd
import requests
from scipy import signal, stats

DATASET, TAG = "ds008610", "1.0.0"          # openneuro:ds008610/1.0.0
FIGSHARE, FIGSHARE_VERSION = 32329938, 1    # figshare:32329938/1
FS = 1000                                   # Hz, checked against starting_time.rate in every file
PRE, POST = 1.0, 3.0                        # s around stimulus onset
T = np.arange(int((PRE + POST) * FS)) / FS - PRE
STEPS = np.round(np.arange(-PRE, POST + 0.001, 0.05), 3)   # 81 centres, 50 ms apart
BANDS = {"broadband": (1, 80), "delta": (1, 4), "theta": (5, 8), "alpha": (9, 12), "beta": (13, 30),
         "gamma": (31, 80)}


def patiently(f, tries=5):
    """f(), tried again after a pause when the connection fails."""
    for k in range(tries):
        try:
            return f()
        except (requests.RequestException, OSError, aiohttp.ClientError):
            if k == tries - 1:
                raise
            time.sleep(2 ** (k + 1))


def retried(f, *args):
    """f(*args) with `patiently`, in a form that a process pool can take."""
    return patiently(lambda: f(*args))


def fetch(url, method="GET", **kwargs):
    """A web request, tried again when the connection fails or the server returns an error."""
    def once():
        r = requests.request(method, url, **kwargs)
        r.raise_for_status()
        return r
    return patiently(once)


# ---------------------------------------------------------------- OpenNeuro
def snapshot():
    """The files of the pinned snapshot, by name."""
    q = ('{ snapshot(datasetId:"%s", tag:"%s"){ files(recursive:true)'
         '{filename size annexed directory id urls}}}' % (DATASET, TAG))
    r = fetch("https://openneuro.org/crn/graphql", method="POST", json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def open_nwb(files, name):
    return patiently(lambda: h5py.File(fsspec.open(files[name]["urls"][0], block_size=2**20).open(), "r"))


def read_table(files, name):
    return pd.read_csv(io.StringIO(fetch(files[name]["urls"][0], timeout=120).text), sep="\t")


def describe(files, name):
    """Header of one NWB file, its events table and its JSON sidecar, without the signal."""
    sidecar = fetch(files[name.replace("_ieeg.nwb", "_ieeg.json")]["urls"][0], timeout=120).json()
    ev = read_table(files, name.replace("_ieeg.nwb", "_events.tsv"))
    with open_nwb(files, name) as f:
        d = f["acquisition/lfp/data"]
        objects = []
        f.visititems(lambda k, o: objects.append(k) if isinstance(o, h5py.Dataset)
                     and k.split("/")[0] in ("acquisition", "units", "processing", "analysis", "intervals",
                                             "stimulus", "scratch") else None)
        parts = name.split("/")[-1].split("_")
        return dict(file=name, sub=parts[0], ses=parts[1],
                    kind=ev.trial_type[0], site=ev.stim_site[0], run=parts[-2].replace("run-", ""),
                    start=f["session_start_time"][()].decode()[:19], samples=d.shape[0], channels=d.shape[1],
                    rate=float(f["acquisition/lfp/starting_time"].attrs["rate"]),
                    species_nwb=f["general/subject/species"][()].decode(),
                    trials=len(ev), duration=ev.duration[0], isi=float(np.median(np.diff(ev.onset))),
                    objects=",".join(o for o in objects if not o.endswith(("electrodes", "starting_time"))),
                    sidecar_s=sidecar["RecordingDuration"], md5=files[name]["id"].split("--")[1][:32])


def describe_all(files, workers=12):
    """One row per NWB file. Processes, because h5py lets one thread read at a time."""
    names = sorted(n for n in files if n.endswith(".nwb"))
    with ProcessPoolExecutor(workers) as p:
        return pd.DataFrame(list(p.map(partial(retried, describe, files), names)))


def load_lfp(files, name):
    """The LFP of one run, samples by 32 channels, in microvolts as stored."""
    with open_nwb(files, name) as f:
        d = f["acquisition/lfp/data"]
        offset, shape = d.id.get_offset(), d.shape
    n = shape[0] * shape[1] * 8
    r = fetch(files[name]["urls"][0], headers={"Range": f"bytes={offset}-{offset + n - 1}"}, timeout=600)
    r.raise_for_status()
    return np.frombuffer(r.content, "<f8").reshape(shape)[:, :32].copy()


def lfp_hash(files, name):
    """Shape and MD5 of the whole LFP array of one file, read as a stream."""
    with open_nwb(files, name) as f:
        d = f["acquisition/lfp/data"]
        offset, shape = d.id.get_offset(), d.shape
    n, seen, md5 = shape[0] * shape[1] * 8, 0, hashlib.md5()
    r = fetch(files[name]["urls"][0], headers={"Range": f"bytes={offset}-{offset + n - 1}"}, timeout=600, stream=True)
    for block in r.iter_content(2**20):
        md5.update(block)
        seen += len(block)
    if seen != n:
        raise OSError(f"{name}: {seen} of {n} bytes")
    return shape, md5.hexdigest()


def channels_with_signal(files, name):
    """For each channel of one file, whether any sample differs from zero. The whole array is read, as a stream."""
    with open_nwb(files, name) as f:
        d = f["acquisition/lfp/data"]
        offset, shape = d.id.get_offset(), d.shape

    def scan():
        row, seen, rest, used = shape[1] * 8, 0, b"", np.zeros(shape[1], bool)
        r = fetch(files[name]["urls"][0], headers={"Range": f"bytes={offset}-{offset + shape[0] * row - 1}"}, timeout=600, stream=True)
        for block in r.iter_content(2**22):
            rest += block
            k = len(rest) // row
            used |= (np.frombuffer(rest[:k * row], "<f8").reshape(k, -1) != 0).any(0)
            seen, rest = seen + k, rest[k * row:]
        if seen != shape[0]:
            raise OSError(f"{name}: {seen} of {shape[0]} samples")
        return used
    return patiently(scan)


def hash_all(files, names, workers=6):
    with ThreadPoolExecutor(workers) as p:
        return list(p.map(partial(retried, lfp_hash, files), names))


def filter_lfp(x):
    """Notch 60 and 120 Hz, then band-pass 1 to 150 Hz, both two-pass."""
    for f0 in (60, 120):
        x = signal.sosfiltfilt(signal.butter(4, (f0 - 1, f0 + 1), "bandstop", fs=FS, output="sos"), x, axis=0)
    return signal.sosfiltfilt(signal.butter(4, (1, 150), "bandpass", fs=FS, output="sos"), x, axis=0)


def cut(x, onsets):
    """Trials by samples by channels around each onset; trials that leave the recording are dropped."""
    i = np.round(np.asarray(onsets) * FS).astype(int) - int(PRE * FS)
    i = i[(i >= 0) & (i + len(T) <= len(x))]
    return np.stack([x[k:k + len(T)] for k in i])


def spectra(trials, nfft=1000):
    """Trial-averaged power, channels by frequencies (0 to 80 Hz) by the 81 steps: Hann window of 0.25 s."""
    n = int(0.25 * FS)
    w = np.hanning(n + 2)[1:-1]
    out = np.full((trials.shape[2], int(80 * nfft / FS) + 1, len(STEPS)), np.nan)
    for j, s in enumerate(STEPS):
        a = int(round((s + PRE) * FS)) - n // 2
        if a < 0 or a + n > trials.shape[1]:
            continue
        p = np.abs(np.fft.rfft(trials[:, a:a + n] * w[None, :, None], nfft, axis=1)) ** 2
        out[:, :, j] = p[:, :out.shape[1]].mean(0).T
    return out


def reduce_run(files, row):
    """What the claims need from one run: the run average, the average of z-scored trials, and power."""
    ev = read_table(files, row.file.replace("_ieeg.nwb", "_events.tsv"))
    raw = load_lfp(files, row.file)
    filtered = filter_lfp(raw)
    trials = cut(filtered, ev.onset)
    base = (T >= -0.5) & (T < 0)
    b = trials[:, base]
    z = ((trials - b.mean(1, keepdims=True)) / b.std(1, keepdims=True)).mean(0)
    # Clock check: the 0 to 300 ms range of the run average at the true onsets, against the same with all
    # onsets shifted by a common lag into the rest between trials (1.5 to 4.2 s).
    x = trials.mean(0)[(T >= 0) & (T < 0.3)]
    filtered_shifted = []
    for lag in np.arange(1.5, 4.21, 0.1):
        m = cut(filtered, np.asarray(ev.onset) + lag).mean(0)[(T >= 0) & (T < 0.3)]
        filtered_shifted.append(np.ptp(m, axis=0))
    return dict(n=len(trials), mean=trials.mean(0), ztrial=z, power=spectra(trials), power4=spectra(trials, 250),
                sd=float(np.median(filtered.std(0))), zero=int((raw == 0).all(0).sum()),
                clock=float(np.max(np.ptp(x, axis=0) / np.median(filtered_shifted, 0))),
                clock_rank=float(np.mean(np.max(filtered_shifted, 1) < np.ptp(x, axis=0).max())))


def load_runs(files, runs, workers=4):
    with ProcessPoolExecutor(workers) as p:
        return list(p.map(partial(retried, reduce_run, files), [r for _, r in runs.iterrows()]))


# ---------------------------------------------------------------- source data
def figshare_books():
    """The eight source-data workbooks, by name, with the MD5 of each."""
    meta = fetch(f"https://api.figshare.com/v2/articles/{FIGSHARE}/versions/{FIGSHARE_VERSION}",
                        timeout=120).json()

    def get(f):
        b = fetch(f"https://ndownloader.figshare.com/files/{f['id']}", timeout=300).content
        wb = openpyxl.load_workbook(io.BytesIO(b), data_only=True, read_only=True)
        return f["name"].replace(" source data.xlsx", ""), {
            ws.title: [list(r) for r in ws.iter_rows(values_only=True)] for ws in wb}, f["computed_md5"]
    with ThreadPoolExecutor(4) as p:
        got = list(p.map(get, meta["files"]))
    return {n: b for n, b, _ in got}, {n: m for n, _, m in got}


def num(rows):
    """A block of rows as a float array; text and empty cells become NaN, empty edges are dropped."""
    a = np.array([[float(v) if isinstance(v, (int, float)) else np.nan for v in r] for r in rows])
    return a[:, :np.flatnonzero(np.isfinite(a).any(0)).max() + 1]


# ---------------------------------------------------------------- measures on run averages
BASE = (T >= -0.5) & (T < 0)                 # baseline, 500 ms before onset (Methods, Analysis)
SBASE = (STEPS >= -0.5) & (STEPS < 0)
CLEAN = (STEPS >= -0.5) & (STEPS <= -0.15)    # baseline steps whose 0.25 s spectral window ends before onset
STIM = (STEPS >= 0) & (STEPS <= 0.5)
FREQ = np.arange(81)
WINDOWS = {"1 baseline": (-0.5, 0), "2 early": (0, 0.25), "3 late": (0.25, 0.5), "4 post": (0.5, 1.0)}   # Figure S4


def mw(a, b):
    """Two-tailed Mann-Whitney p, the paper's test."""
    return float(stats.mannwhitneyu(a, b, alternative="two-sided").pvalue)


def superiority(a, b):
    """Probability that a value of a exceeds one of b (ties count half)."""
    return float(stats.mannwhitneyu(a, b).statistic / len(a) / len(b))


def zscore(m):
    """A trace, or samples by channels, against the mean and SD over time of its own baseline."""
    return (m - m[BASE].mean(0)) / m[BASE].std(0, ddof=1)


def valley_peak(z, window=0.5, ordered=True):
    """Valley-to-peak amplitude and the two latencies in ms, per channel (columns), within `window` s of onset.
    ordered: the peak is the maximum after the valley; otherwise the maximum of the window."""
    x = np.asarray(z).reshape(len(T), -1)[(T >= 0) & (T < window)]
    i = x.argmin(0)
    c = np.arange(x.shape[1])
    y = np.where(np.arange(len(x))[:, None] >= i[None], x, -np.inf) if ordered else x
    j = y.argmax(0)
    return np.column_stack([x[j, c] - x[i, c], i * 1000 / FS, j * 1000 / FS])


def strongest(run, window=0.5, ordered=True, n=1):
    """The n channels (0-based) with the largest valley-to-peak amplitude in the run average, in uV."""
    return np.argsort(-valley_peak(run["mean"], window, ordered)[:, 0], kind="stable")[:n]


def match_rows(rows, runs, threshold=0.9):
    """For each deposited trace, the run and channel whose run average correlates best with it."""
    def unit(a):
        a = a - a.mean(-1, keepdims=True)
        return a / np.sqrt((a ** 2).sum(-1, keepdims=True))
    a = np.stack([unit(r["mean"].T) for r in runs])
    out = []
    for i, x in enumerate(unit(rows)):
        c = a @ x
        per_run = np.sort(c.max(1))[::-1]
        k = np.unravel_index(c.argmax(), c.shape)
        out.append(dict(row=i, run=int(k[0]), channel=int(k[1]), r=float(per_run[0]), r_next=float(per_run[1]),
                        scale=float(rows[i].std() / runs[k[0]]["mean"][:, k[1]].std()), matched=per_run[0] > threshold))
    return pd.DataFrame(out)


def explain_rows(files, row, rows):
    """How well one run can give each deposited trace (rows by samples): best r over the 32 channels for the
    unfiltered run average, for any weighted sum of the 32 channel averages, and for any weighted sum of the trials
    of one channel (least squares, so any subset of trials is covered). For the last, also the channel, the weights
    and the average of the trials whose weight is above half the largest."""
    ev = read_table(files, row.file.replace("_ieeg.nwb", "_events.tsv"))
    raw = load_lfp(files, row.file)
    trials = cut(filter_lfp(raw), ev.onset)
    y = rows - rows.mean(1, keepdims=True)
    y /= np.linalg.norm(y, axis=1, keepdims=True)
    u = cut(raw, ev.onset).mean(0)
    u = u - u.mean(0)
    m = trials.mean(0)
    fits = []
    for x in [m - m.mean(0)] + [trials[:, :, c].T - trials[:, :, c].T.mean(0) for c in range(trials.shape[2])]:
        q, r = np.linalg.qr(x)
        fits.append((np.sqrt(((q.T @ y.T) ** 2).sum(0)), q, r))
    by_trials = np.array([f[0] for f in fits[1:]])
    out = []
    for i in range(len(y)):
        c = int(by_trials[:, i].argmax())
        _, q, r = fits[c + 1]
        w = np.linalg.solve(r, q.T @ y[i])
        keep = w > w.max() / 2
        out.append(dict(unfiltered=float((y[i] @ (u / np.linalg.norm(u, axis=0))).max()), channels=float(fits[0][0][i]),
                        trials=float(by_trials[c, i]), channel=c, weights=w / w[keep].mean(), kept=keep,
                        average=trials[keep][:, :, c].mean(0)))
    return out


def explain_all(files, runs, rows, workers=4):
    with ProcessPoolExecutor(workers) as p:
        return list(p.map(partial(retried, explain_rows, files), [r for _, r in runs.iterrows()], [rows] * len(runs)))


def band(power, name, grid=1):
    lo, hi = BANDS[name]
    f = np.arange(power.shape[1]) * grid
    return power[:, (f >= lo) & (f <= hi)].sum(1)


def percent(power, name, grid=1, base=SBASE):
    """Band power as a fraction of change from the mean of the baseline steps (runs by steps)."""
    x = band(power, name, grid)
    return x / x[:, base].mean(1, keepdims=True) - 1


def share_all(power, name, grid=1):
    """Band power over the 1 to 80 Hz total summed over all steps: normalisation (b)."""
    return band(power, name, grid) / np.nansum(power[:, 1:], (1, 2))[:, None]


def share_step(power, name, grid=1):
    """Band power over the 1 to 80 Hz total of the same step: normalisation (a)."""
    return band(power, name, grid) / np.nansum(power[:, 1:], 1)


def evoked_power(traces, nfft=1000):
    """Power of run-averaged traces (runs by samples), runs by frequencies by steps."""
    return spectra(np.asarray(traces).T[None], nfft)


def window_mean(x, lo, hi, half_open=False):
    """Mean over the steps from lo to hi, both ends included; half_open leaves out the step at hi, so that
    neighbouring windows share no step."""
    return np.nanmean(x[:, (STEPS >= lo - 1e-9) & (STEPS < hi - 1e-9 if half_open else STEPS <= hi + 1e-9)], 1)


def chance_of_a_step(x, y, rng, n=200, raised=True):
    """Label permutation. x and y: runs by signals by steps. For n random splits of the pooled runs, whether each
    signal has at least one step at p < 0.05 (with x higher, if raised). Returns the n by signals array."""
    pool, k = np.concatenate([x, y]), len(x)

    def hit(z):
        r = stats.mannwhitneyu(z[:k], z[k:], axis=0)
        return ((r.pvalue < 0.05) & ((r.statistic > k * (len(z) - k) / 2) | (not raised))).any(-1)
    return np.array([hit(rng.permutation(pool)) for _ in range(n)])


def steps_that_differ(x, y, steps=STIM, test=mw):
    """Steps (s) where x is above y, and where it is below, at p < 0.05. The direction is that of the ranks."""
    up, down = [], []
    for j in np.flatnonzero(steps):
        if test(x[:, j], y[:, j]) < 0.05:
            higher = superiority(x[:, j], y[:, j]) > 0.5
            (up if higher else down).append(float(STEPS[j]))
    return up, down


# ---------------------------------------------------------------- deposited unit PSTHs
# Figure 5 sheets: 1250 bins by units. 2-ms bins from -1 to 1.5 s: the response starts at bin 500 and the
# steps in rate equal one spike over 5, 25, 30 or 50 trials and 2 ms (shown in the notebook).
UT = np.arange(1250) * 0.002 - 1
BT = np.round(np.arange(125) * 0.02 - 1, 2)      # left edges of 20-ms bins, the paper's bin size


def rebin20(x):
    return x.reshape(len(x), 125, 10).mean(2)


def rate(x, lo, hi, t=UT):
    return x[:, (t >= lo - 1e-9) & (t < hi - 1e-9)].mean(1)


def bin_tests(p, base, lo, hi):
    """20-ms bins from lo to hi (left edges, s) against each unit's baseline rate, two-tailed Mann-Whitney.
    Returns the bins raised and lowered at p < 0.05 and the number of bins. The direction is that of the ranks, as
    the test compares ranks: with few spikes the mean can be above baseline while most units are below it."""
    up, down, n = [], [], 0
    for j in np.flatnonzero((BT >= lo - 1e-9) & (BT < hi - 1e-9)):
        n += 1
        if mw(p[:, j], base) < 0.05:
            (up if superiority(p[:, j], base) > 0.5 else down).append(float(BT[j]))
    return up, down, n


def bin_table(b, s):
    """Every bin of s against the baseline bins b (both units by bins), by three comparisons, one row per bin:
    unpaired, the bin against each unit's mean baseline (the criterion); paired, the same by Wilcoxon signed-rank;
    pooled, the bin against all baseline bins. `sup` is the probability that a bin value exceeds a baseline one,
    and for the paired test the share of the rank sum of units that rise."""
    m = b.mean(1)
    d = s - m[:, None]
    rank = stats.rankdata(np.abs(d), axis=0)
    out = {"mean": s.mean(0), "baseline": np.full(s.shape[1], m.mean())}
    for name, ref in (("unpaired", m), ("pooled", b.ravel())):
        r = stats.mannwhitneyu(s, np.repeat(ref[:, None], s.shape[1], 1), axis=0)
        out[f"sup_{name}"], out[f"p_{name}"] = r.statistic / len(s) / len(ref), r.pvalue
    out["sup_paired"] = np.where(d > 0, rank, np.where(d == 0, rank / 2, 0)).sum(0) / rank.sum(0)
    out["p_paired"] = stats.wilcoxon(d, axis=0).pvalue
    return pd.DataFrame(out)


def raised(table):
    """Number of bins raised, and lowered, at p < 0.05 by each comparison of `bin_table`."""
    return {k: (int(((table[f"p_{k}"] < .05) & (table[f"sup_{k}"] > .5)).sum()), int(((table[f"p_{k}"] < .05) & (table[f"sup_{k}"] < .5)).sum()))
            for k in ("unpaired", "paired", "pooled")}


def first_bin_above(p, se=False):
    """Left edge (ms) of the first 20-ms bin in 0 to 500 ms above the upper 95% bound of the 250-ms baseline:
    mean + 1.96 SD of its bins, or 1.96 SE. NaN when no bin is."""
    b = p[:, (BT >= -0.25) & (BT < -1e-9)]
    bound = b.mean(1) + 1.96 * b.std(1, ddof=1) / (np.sqrt(b.shape[1]) if se else 1)
    a = p[:, (BT >= 0) & (BT < 0.5)] > bound[:, None]
    return np.where(a.any(1), a.argmax(1) * 20.0, np.nan)
