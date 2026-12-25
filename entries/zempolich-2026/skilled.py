"""Loading and measures for the skilled lever task of dandiset 001259.

Zempolich, Zhou, Holey, Williams & Schneider (2026), bioRxiv, doi:10.64898/2026.08.02.742317.

Files are streamed from the archive at the pinned version; nothing is written to disk. The raw
voltage and the videos are not read.

Where the parameters come from ("Methods" is the paper's):

- Trial start is the `start_time` of the trials table (claims file, open detail T, reading a). The
  data show that the rig starts a trial when the lever passes 11 encoder counts (2023) or 51 (2024)
  and ends it when the lever is back below that.
- Curated units are those with `quality` "good" (Methods, spike curation: units with multi-unit
  contamination were excluded). In A1 they number 1342, and the paper's 379 neurons at 28.2%
  (Results) imply 1344.
- PSTHs: 10 ms bins, Gaussian sigma 20 ms, at least 10 trials in every condition, z-scored per
  neuron over time and conditions (Methods, PCA). Bins are taken 100 ms beyond the window on both
  sides before smoothing, a standard choice to avoid edge effects.
- MM_PER_ZONE = 1.77 (Results, "1.77mm wide"): the files give positions in encoder counts, and
  every zone is 6 counts wide in 2023 and 30 in 2024, so a count is 0.295 or 0.059 mm.
- Apex detection: the paper gives no smoothing and no minimum size. A first apex is the first
  maximum after which the lever falls back by at least `drop` mm; a turn-around is a rise of at
  least `drop` from the following trough before the trial ends. DROP_MM = 0.59 (two encoder counts of
  the coarser 2023 rig, the smallest move that one count of jitter cannot make) is an assumption;
  the notebook shows other values.
"""

from __future__ import annotations

import zlib
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy.ndimage import gaussian_filter1d
from scipy import stats
from threadpoolctl import threadpool_limits

threadpool_limits(1)             # one linear-algebra thread per process: the parallel maps use all CPUs

DANDISET_ID = "001259"
DANDISET_VERSION = "0.261013.2200"
API = f"https://api.dandiarchive.org/api/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/"
MM_PER_ZONE = 1.77
BLOCK = 30                       # trials per block (Results)
DROP_MM = 0.59
DROPS = (0.059, 0.295, 0.59, 0.885, 1.18)    # 0.059 is one encoder count on either rig
BIN, SIGMA, PAD = 0.010, 2, 10   # s, bins, bins
MIN_TRIALS = 10


def seed(claim: str, plus: int = 0) -> int:
    """The seed the protocol gives a claim's generator."""
    return zlib.crc32(f"zempolich-2026/{claim}".encode()) + plus


def rng(claim: str, plus: int = 0) -> np.random.Generator:
    return np.random.default_rng(seed(claim, plus))


# ---------------------------------------------------------------- loading

def assets() -> pd.DataFrame:
    r = requests.get(API, params={"page_size": 1000, "metadata": "false"}, timeout=60)
    r.raise_for_status()
    return pd.DataFrame(r.json()["results"]).sort_values("path").reset_index(drop=True)


def open_nwb(asset_id: str) -> h5py.File:
    url = f"https://api.dandiarchive.org/api/assets/{asset_id}/download/"
    r = requests.head(url, allow_redirects=False, timeout=60)
    r.raise_for_status()
    return h5py.File(remfile.File(r.headers["Location"].split("?")[0]), "r")      # the public blob


def _text(d) -> str:
    v = d[()]
    return v.decode() if isinstance(v, bytes) else str(v)


def _first_event(events, start, end):
    """For each trial the first event in [start, end), or NaN."""
    i = np.searchsorted(events, start)
    e = np.r_[events, np.inf][i]
    return np.where(e < end, e, np.nan)


def apexes(x, t, drop):
    """First apex and turn-around of one press (position x in mm, times t), see the docstring."""
    top = np.maximum.accumulate(x)
    fell = np.flatnonzero(top - x >= drop)
    if len(fell) == 0:
        i = int(np.argmax(x))
        return x[i], t[i], np.nan, np.nan, np.nan
    j = fell[0]
    i = int(np.argmax(x[:j + 1]))
    y = x[j:]
    low = np.minimum.accumulate(y)
    rose = np.flatnonzero(y - low >= drop)
    if len(rose) == 0:
        return x[i], t[i], np.nan, np.nan, np.nan
    r = j + rose[0]
    k = j + int(np.flatnonzero(x[j:r + 1] == x[j:r + 1].min())[-1])      # last sample of the trough
    top2 = np.maximum.accumulate(x[k:])
    fell2 = np.flatnonzero(top2 - x[k:] >= drop)
    end = k + (fell2[0] if len(fell2) else len(x) - k - 1)
    m = k + int(np.argmax(x[k:end + 1]))
    return x[i], t[i], t[k], t[m], x[m]


def load_session(row: dict) -> dict:
    """One NWB file: metadata, a trial table with lever measures, lick onsets, curated spikes."""
    with open_nwb(row["asset_id"]) as f:
        subject = f["general/subject"]
        desc = _text(f["session_description"])
        s = {"path": row["path"], "key": row["path"].split("/")[1][4:18], "mouse": _text(subject["subject_id"]),
             "genotype": _text(subject["genotype"]), "sex": _text(subject["sex"]), "age": _text(subject["age"]),
             "area": "M2" if "(M2)" in desc else "A1", "ephys": "units" in f, "description": desc,
             "started": _text(f["session_start_time"])}
        s["strain"] = _text(subject["strain"]) if "strain" in subject else ""
        s["vgat"] = "(+)" in s["genotype"]        # "VGATChR2-EYFP (+)", "VGATChR2-EYFP (-)" or "C57BL/6"
        raw = {k: f["intervals/trials"][k][:] for k in f["intervals/trials"]}
        b = f["processing/behavior"]
        ev = {k: b[k]["timestamps"][:] for k in ("toneIN", "targetOUT", "toneOUT", "valve")}
        series = b["behavioral_time_series"]
        s["encoder_dtype"] = str(series["encoder/data"].dtype)
        x = np.real(series["encoder/data"][:]).astype(float)
        t = series["encoder/timestamps"][:]
        lick = np.real(series["lick/data"][:]).astype(float)
        s["bad_samples"] = {"encoder NaN": int(np.isnan(x).sum()), "lick NaN": int(np.isnan(lick).sum()),
                            "lick outside 0-3": int((lick > 3).sum())}
        s["dt_ms"], s["max_gap_s"] = 1000 * float(np.median(np.diff(t))), float(np.diff(t).max())
        s["tags"] = [v.decode() for v in f["intervals/epochs/tags"][:]]
        s["epoch_stop"] = f["intervals/epochs/stop_time"][:]
        if "valued_events_table" in b:
            v = b["valued_events_table"]
            when = v["event_times"][:]
            s["tones_t"], s["tones_khz"] = when, v["value"][:len(when)]
        if s["ephys"]:
            u = f["units"]
            quality = np.array([q.decode() for q in u["quality"][:]])
            stop = u["spike_times_index"][:].astype(int)
            begin = np.r_[0, stop[:-1]]
            spikes = u["spike_times"][:]
            good = np.flatnonzero(quality == "good")
            s["quality"], s["contam"] = quality, u["ContamPct"][:][good]
            s["spikes"] = [spikes[begin[i]:stop[i]] for i in good]
            s["raw_s"] = f["acquisition/ElectricalSeries/data"].shape[0] / 30000
            s["location"] = f["general/extracellular_ephys/electrodes/location"][0].decode()
    ok = ~np.isnan(x)
    x, t, lick = x[ok], t[ok], np.nan_to_num(lick[ok])
    n = len(raw["start_time"])
    start, stop_t = raw["start_time"], raw["stop_time"]
    lo, hi = np.real(raw["ThresholdVector"]).astype(float), np.real(raw["endZone_ThresholdVector"]).astype(float)
    mm = MM_PER_ZONE / float(np.median(hi - lo))
    after = np.r_[start[1:], np.inf]
    end = np.minimum(stop_t + 0.06, after)
    d = pd.DataFrame({"start": start, "stop": stop_t, "lo": lo * mm, "hi": hi * mm,
                      "rewarded": raw["rewarded"].astype(bool), "opto": raw["opto_trial"].astype(bool),
                      "iti_ok": raw["ITI_respect"].astype(bool), "opto_on": raw["opto_time"], "opto_off": raw["opto_time_end"],
                      "next_start": np.where(np.isfinite(after), after, np.nan)})
    d["block"], d["pos"] = np.arange(n) // BLOCK, np.arange(n) % BLOCK
    zones = np.unique(lo)
    d["target"] = np.searchsorted(zones, lo) + 1
    s["zones"] = [z * mm for z in zones]
    s["mm"] = mm
    d["t_in"] = _first_event(ev["toneIN"], start - 1e-3, end)
    d["t_out"] = _first_event(ev["targetOUT"], start - 1e-3, end)
    d["t_exit"] = _first_event(ev["toneOUT"], start - 1e-3, np.minimum(stop_t + 0.12, np.inf))
    d.loc[d.t_out.isna(), "t_exit"] = np.nan
    entered, left = d.t_in.notna(), d.t_out.notna()
    d["kind"] = np.select([d.rewarded, entered & left, ~entered], ["correct", "over", "under"], "other")
    a, z = np.searchsorted(t, start), np.searchsorted(t, stop_t)
    grid = np.arange(t[0], t[-1], 0.001)                       # 1 kHz, for the speed only
    speed = np.gradient(gaussian_filter1d(np.interp(grid, t, x * mm), 5), 0.001)   # sigma 5 ms, mm/s
    trace = np.interp(grid, t, x * mm)
    peak = np.full(n, np.nan)
    ap = {q: np.full((n, 5), np.nan) for q in DROPS}
    for i in range(n):
        seg = x[a[i]:max(z[i], a[i] + 1)] * mm
        if len(seg) == 0:
            continue
        peak[i] = seg.max()
        for q in DROPS:
            ap[q][i] = apexes(seg, t[a[i]:a[i] + len(seg)], q - 1e-6)
    d["peak"] = peak
    for q in DROPS:
        for c, name in enumerate(("apex", "t_apex", "t_turn", "t_apex2", "apex2")):
            d[f"{name}_{q}"] = ap[q][:, c]
    for name in ("apex", "t_apex", "t_turn", "t_apex2", "apex2"):
        d[name] = d[f"{name}_{DROP_MM}"]
    g = np.clip(np.round((d.t_in.to_numpy() - grid[0]) / 0.001), 50, len(grid) - 1)
    has = ~np.isnan(g)
    gi = np.where(has, g, 50).astype(int)
    d["v_entry"] = np.where(has, speed[gi], np.nan)
    d["v_before"] = np.where(has, (trace[gi] - trace[gi - 50]) / 0.05, np.nan)
    d["mouse"], d["key"] = s["mouse"], s["key"]
    d["next_kind"] = d.kind.shift(-1)
    d["next_peak"] = d.peak.shift(-1)
    d["prev_kind"] = d.kind.shift(1)
    d["prev_block"] = d.block.shift(1)
    s["trials"], s["events"] = d, ev
    s["licks"] = t[1:][(lick[1:] > 0) & (lick[:-1] == 0)]
    s["lick_stuck"] = float((lick > 0).mean())
    s["signature"] = (len(x), float(x[:2000].sum()), round(float((start[1:] - start[:-1])[:20].sum()), 4))
    return s


def load_all(which: str = "all", workers: int = 8) -> list[dict]:
    """Every session ("ephys", "opto" or "all") of the pinned version, by path."""
    a = assets()
    a = a[a.path.str.endswith(".nwb")]
    if which != "all":
        a = a[a.path.str.contains("ecephys") == (which == "ephys")]
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(load_session, a[["path", "asset_id"]].to_dict("records")))


# ---------------------------------------------------------------- conditions

def zone_of(s: dict, n_sub: int = 1, reading: str = "a") -> np.ndarray:
    """Zone (1-3) or, with n_sub=3, microzone (1-9) of each press, 0 for none (open detail Z).

    Reading a: every press whose peak lands in the range, whatever the target. Reading b: correct
    presses only, by the target. A peak on a border belongs to the farther part, except on the far
    edge of zone 3 (a) or of the target (b), which the rig counts as inside the zone.
    """
    d = s["trials"]
    w = MM_PER_ZONE / n_sub
    if reading == "a":
        k = np.floor((d.peak - s["zones"][0]) / w + 1e-6) + 1
        k[np.isclose(d.peak, s["zones"][0] + 3 * MM_PER_ZONE)] = 3 * n_sub
        return np.where((k >= 1) & (k <= 3 * n_sub), k, 0).astype(int)
    k = np.clip(np.floor((d.peak - d.lo) / w + 1e-6), 0, n_sub - 1) + (d.target - 1) * n_sub + 1
    return np.where(d.kind == "correct", k, 0).astype(int)


# ---------------------------------------------------------------- spikes

def counts(spk: np.ndarray, times: np.ndarray, a: float, b: float) -> np.ndarray:
    """Spikes in [t+a, t+b) for each t."""
    return np.searchsorted(spk, times + b) - np.searchsorted(spk, times + a)


def binned(spk: np.ndarray, times: np.ndarray, a: float, b: float, width: float = BIN) -> np.ndarray:
    """Trials x bins of spike counts from t+a to t+b."""
    edges = a + width * np.arange(int(round((b - a) / width)) + 1)
    return np.diff(np.searchsorted(spk, times[:, None] + edges[None, :]), axis=1)


def trial_matrix(s: dict, times: np.ndarray, a: float, b: float) -> np.ndarray:
    """Trials x units x (bins + 2 PAD) of spike counts around `times`."""
    out = np.empty((len(times), len(s["spikes"]), int(round((b - a) / BIN)) + 2 * PAD), np.float32)
    for u, spk in enumerate(s["spikes"]):
        out[:, u] = binned(spk, times, a - PAD * BIN, b + PAD * BIN)
    return out


def smooth(m: np.ndarray) -> np.ndarray:
    """Counts per 10 ms bin (with PAD) to smoothed rates in Hz, PAD removed."""
    return gaussian_filter1d(m, SIGMA, axis=-1, mode="nearest")[..., PAD:-PAD] / BIN


def rank_p(a, b, alternative="two-sided") -> float:
    """Wilcoxon rank-sum p value (Methods, Statistical analyses), normal approximation with ties."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a[~np.isnan(a)], b[~np.isnan(b)]
    if len(a) == 0 or len(b) == 0 or np.ptp(np.r_[a, b]) == 0:
        return 1.0
    return float(stats.mannwhitneyu(a, b, alternative=alternative, method="asymptotic").pvalue)


def paired(a, b):
    """Two-sided paired t-test: mean difference a - b, t, p, n."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    k = ~np.isnan(a) & ~np.isnan(b)
    r = stats.ttest_rel(a[k], b[k])
    return float((a[k] - b[k]).mean()), float(r.statistic), float(r.pvalue), int(k.sum())


# ---------------------------------------------------------------- neuron tests

def rank_columns(x: np.ndarray, y: np.ndarray, alternative: str) -> np.ndarray:
    """Rank-sum p value for every column of x against the same column of y."""
    if len(x) == 0 or len(y) == 0:
        return np.ones(x.shape[1])
    with np.errstate(all="ignore"):
        p = stats.mannwhitneyu(x, y, alternative=alternative, method="asymptotic", axis=0).pvalue
    return np.where(np.isnan(p), 1.0, p)


def response(s: dict, times, window=(0.0, 0.1), base=(-0.3, -0.2), base_times=None, alternative="greater"):
    """Per unit: p of firing in `window` against `base` around the events, and both mean rates (Hz)."""
    times = np.asarray(times, float)
    bt = times if base_times is None else np.asarray(base_times, float)
    x = np.stack([counts(u, times, *window) for u in s["spikes"]], 1)
    y = np.stack([counts(u, bt, *base) for u in s["spikes"]], 1)
    dx, dy = window[1] - window[0], base[1] - base[0]
    if not np.isclose(dx, dy):                       # compare rates when the windows differ in length
        x, y = x / dx, y / dy
        return rank_columns(x, y, alternative), x.mean(0), y.mean(0)
    return rank_columns(x, y, alternative), x.mean(0) / dx, y.mean(0) / dy


def random_pieces(t0, t1, gen, width=0.1):
    """Start of one randomly placed piece of `width` seconds in each interval t0..t1, NaN where it does not fit.
    Rank-sum tests on rates from windows of unequal length find differences without any (longer windows have
    fewer zeros), so an interval is compared with a baseline of `width` through such a piece."""
    t0, t1 = np.asarray(t0, float), np.asarray(t1, float)
    room = t1 - t0 - width
    return np.where(room >= 0, t0 + gen.random(len(t0)) * np.maximum(room, 0), np.nan)


def sliding_response(s, times, starts, width=0.05, base=(-0.3, -0.2), base_times=None):
    """Units x windows of one-sided p, against a baseline cut in pieces of the window's own length."""
    times = np.asarray(times, float)
    bt = times if base_times is None else np.asarray(base_times, float)
    pieces = np.arange(base[0], base[1] - width + 1e-9, width)
    out = np.ones((len(s["spikes"]), len(starts)))
    for u, spk in enumerate(s["spikes"]):
        x = np.stack([counts(spk, times, a, a + width) for a in starts], 1)
        y = np.concatenate([counts(spk, bt, a, a + width) for a in pieces])
        out[u] = rank_columns(x, np.repeat(y[:, None], len(starts), 1), "greater")
    return out


def favor(x1: np.ndarray, x2: np.ndarray, gen, n_perm=1000, pooled=False) -> np.ndarray:
    """Modulation index test (Methods, Statistical analyses, last paragraph).

    x1, x2: trials x K counts of the two conditions. Returns +1 where (C1-C2)/(C1+C2) lies above the
    97.5th percentile of the shuffled indices, -1 below the 2.5th, 0 otherwise. `pooled` shuffles the
    counts over trials and columns together (open detail P, reading b) and not the trials of each column.
    """
    n1, n2 = len(x1), len(x2)
    if n1 == 0 or n2 == 0:
        return np.zeros(x1.shape[1], int)
    x = np.concatenate([x1, x2]).astype(np.float32)
    total = x.sum(0)

    def index(m1, tot):
        m2 = (tot - m1 * n1) / n2
        with np.errstate(all="ignore"):
            return (m1 - m2) / (m1 + m2)

    real = index(x[:n1].mean(0), total)
    if pooled:
        flat = x.ravel()
        null = np.empty((n_perm, x.shape[1]), np.float32)
        for k in range(n_perm):
            y = gen.permutation(flat).reshape(x.shape)
            null[k] = index(y[:n1].mean(0), y.sum(0))
    else:
        pick = np.zeros((n_perm, n1 + n2), np.float32)
        order = np.argsort(gen.random((n_perm, n1 + n2)), axis=1)[:, :n1]
        np.put_along_axis(pick, order, 1.0 / n1, axis=1)
        null = index(pick @ x, total)
    with np.errstate(all="ignore"):
        lo, hi = np.nanpercentile(null, [2.5, 97.5], axis=0)
    # indices are ratios of counts: a tolerance keeps ties with the percentile from counting as beyond it
    return np.where(real > hi + 1e-5, 1, np.where(real < lo - 1e-5, -1, 0))


def count_matrix(s, times, a, b, units=None):
    units = range(len(s["spikes"])) if units is None else units
    times = np.asarray(times, float)
    return np.stack([counts(s["spikes"][u], times, a, b) for u in units], 1) if len(units) else np.zeros((len(times), 0))


def fork_map(f, items, workers=4):
    """Parallel map over forked workers, which share the loaded sessions."""
    import multiprocessing as mp
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as pool:
        return list(pool.map(f, items))


def decode(X: np.ndarray, y: np.ndarray, gen, runs=1000):
    """Mean accuracy of a linear SVM with true and with shuffled labels (Methods, Decoding analyses): counts
    z-scored over trials, equal numbers of trials per condition drawn in every run, 80% to train and 20% to
    test. C = 1, the default of the paper's fitcecoc. Returns the two accuracies and the trials per condition."""
    from sklearn.svm import SVC
    sd = X.std(0)
    X = (X - X.mean(0)) / np.where(sd > 0, sd, 1)
    one, two = np.flatnonzero(y == 1), np.flatnonzero(y == 0)
    n = min(len(one), len(two))
    if n < 5:
        return np.nan, np.nan, n
    k, hits = int(round(1.6 * n)), [[], []]
    for _ in range(runs):
        i = gen.permutation(np.r_[gen.choice(one, n, False), gen.choice(two, n, False)])
        for shuffled in (0, 1):
            t = gen.permutation(y[i]) if shuffled else y[i]
            if t[:k].min() == t[:k].max():
                continue
            hits[shuffled].append(np.mean(SVC(kernel="linear", C=1.0).fit(X[i[:k]], t[:k]).predict(X[i[k:]]) == t[k:]))
    return float(np.mean(hits[0])), float(np.mean(hits[1])), n


def sliding_favor(s, times, first, second, starts, gen, width=0.05, n_perm=1000) -> np.ndarray:
    """`favor` in windows of `width` from each of `starts` around the events. Units x windows."""
    times = np.asarray(times, float)
    first, second = np.asarray(first, bool), np.asarray(second, bool)
    X = np.stack([counts(u, times[:, None], starts[None], starts[None] + width) for u in s["spikes"]], 1)
    k = X.shape[2]
    return favor(X[first].reshape(first.sum(), -1), X[second].reshape(second.sum(), -1), gen, n_perm).reshape(-1, k)


def sliding_favor_pooled(s, times, first, second, starts, gen, width=0.05, n_perm=1000) -> np.ndarray:
    """As `sliding_favor`, with the counts of each window shuffled over trials and neurons together (open detail
    P, reading b). Each window has its own shuffle, as in the single-window tests."""
    times = np.asarray(times, float)
    first, second = np.asarray(first, bool), np.asarray(second, bool)
    X = np.stack([counts(u, times[:, None], starts[None], starts[None] + width) for u in s["spikes"]], 1)
    return np.stack([favor(X[first][..., w], X[second][..., w], gen, n_perm, pooled=True) for w in range(len(starts))], 1)


# ---------------------------------------------------------------- the clock of the spikes
#
# In every recording the spikes and the raw voltage start at 0 while the events (trials, tones, lever)
# are on another clock, later by several hundred seconds. The offset is measured per session in two steps.
#  1. Coarse, from the spikes: the lag at which population firing best follows the passive tones and
#     the entry tones together (both must show it).
#  2. Fine, from the raw voltage and no neural response: tones leave an electrical artifact at onset and
#     offset, 50 ms apart (the tone duration of the Methods). The artifact onset around the passive tones
#     and, independently, around the entry tones gives the offset to about a millisecond.
# When the two tone types do not agree clearly in step 1, or step 2 finds no clear artifact there, all
# 140 passive tones are matched to the raw voltage over +-40 s around the best passive lag of step 1.
# In one recording the spike times also last 1.5 times as long as the raw voltage; they are divided by
# that ratio first (`spike_scale`). None of this uses the task's trials, outcomes or exit tones.

LAGS = (-4000.0, 4000.0)


def lag_scan(s: dict, events: np.ndarray, h: float = 0.01):
    """z of population firing in 50 ms after `events` + lag, for lags in steps of h."""
    from scipy.signal import fftconvolve
    last = max(max(u[-1] for u in s["spikes"]), s["trials"].stop.max(), np.nanmax(s["tones_t"])) + 10
    n = int(last / h) + 1
    r = np.zeros(n)
    for u in s["spikes"]:
        c = np.bincount((u[u >= 0] / h).astype(int), minlength=n)[:n].astype(float)
        r += (c - c.mean()) / (c.std() + 1e-9)
    r = np.clip((r - r.mean()) / r.std(), -6, 6)
    r = r - gaussian_filter1d(r, 100)                       # drifts slower than 1 s
    e = np.bincount((events / h).astype(int), minlength=n)[:n].astype(float)
    x = fftconvolve(r, e[::-1]) / np.sqrt(len(events) * 5)
    x = np.convolve(x, np.ones(5), "same")
    lags = (np.arange(len(x)) - (n - 1)) * h
    k = (lags >= LAGS[0]) & (lags <= LAGS[1])
    return lags[k], x[k]


FS = 30000                        # raw sampling rate, as the files give it
TONE_S = 0.05                     # tone duration (Methods)


def _steps(asset_id: str, spans, bin_s=0.0005):
    """Absolute step of the mean of the first 64 channels, over the median step of its chunk, capped at 30
    and taken as the maximum in bins of `bin_s`. Yields (start time, profile) for each (t0, t1) of `spans`."""
    width = int(round(FS * bin_s))
    with open_nwb(asset_id) as f:
        data = f["acquisition/ElectricalSeries/data"]
        size, cache = data.chunks[0], {}
        for t0, t1 in spans:
            i0, i1 = max(int(round(t0 * FS)), 0), min(int(round(t1 * FS)), data.shape[0])
            if i1 - i0 < width:
                continue
            parts = []
            for c in range(i0 // size, (i1 - 1) // size + 1):
                if c not in cache:
                    while len(cache) > 1:
                        cache.pop(next(iter(cache)))
                    x = data[c * size:(c + 1) * size, :data.chunks[1]].mean(1, dtype=np.float32)
                    d = np.abs(np.diff(x, append=x[-1]))
                    cache[c] = np.minimum(d / np.median(d), 30)
                a = c * size
                parts.append(cache[c][max(i0 - a, 0):i1 - a])
            x = np.concatenate(parts)
            k = len(x) // width * width
            yield i0 / FS, x[:k].reshape(-1, width).max(1)


def _pairs(p, bin_s=0.0005):
    """Onset and offset artifact together: the smaller of the profile now and 50 ms later (+- 1 bin)."""
    n = int(round(TONE_S / bin_s))
    late = np.maximum.reduce([p[n - 1:-2], p[n:-1], p[n + 1:]])
    return np.minimum(p[:len(late)], late)


def _z(x):
    med = np.median(x)
    return (x - med) / (1.4826 * np.median(np.abs(x - med)) + 1e-9)


def artifact(asset_id, events, lag, n=50, half=0.2, bin_s=0.0005):
    """Offset at which the tone artifact starts around events + lag, and its z over +-half s."""
    pick = events[np.unique(np.linspace(0, len(events) - 1, min(n, len(events))).astype(int))]
    want = int(round(2 * half / bin_s))
    acc = [_pairs(p)[:want] for t0, p in _steps(asset_id, [(t + lag - half, t + lag + half + 0.06) for t in pick])]
    acc = [a for a in acc if len(a) == want]
    z = _z(np.mean(acc, 0))
    k = int(np.argmax(z))
    return lag - half + k * bin_s, float(z[k])


def comb(asset_id, tones, lag, half=40.0, bin_s=0.0005):
    """As `artifact`, matching all passive tones at once over +-half s. Also the z of the next best lag."""
    edges = np.arange(tones[0] + lag - half, tones[-1] + lag + half, 20.0)
    n = int((edges[-1] + 20 - edges[0]) / bin_s) + 200
    whole = np.zeros(n)
    for t0, p in _steps(asset_id, [(e, e + 20.0) for e in edges]):
        i = int(round((t0 - edges[0]) / bin_s))
        whole[i:i + len(p)] = p[:n - i]
    q = _pairs(whole)
    lags = np.arange(int(2 * half / bin_s))
    score = np.zeros(len(lags))
    for t in tones:
        i = int(round((t - tones[0]) / bin_s))
        seg = q[i:i + len(lags)]
        score[:len(seg)] += seg
    z = _z(score)
    k = int(np.argmax(z))
    far = np.abs(lags - k) > 0.1 / bin_s
    return lag - half + k * bin_s, float(z[k]), float(z[far].max())


def align(s: dict, asset_id: str, check: bool = True) -> dict:
    """Put a session's spikes on the clock of its events (adds `clock`, replaces `spikes`)."""
    last = max(u[-1] for u in s["spikes"])
    ratio = last / s["raw_s"]
    scale = 1.5 if abs(ratio - 1.5) < 0.01 else 1.0
    s = {**s, "spikes": [u / scale for u in s["spikes"]]}
    tones = s["tones_t"][~np.isnan(s["tones_t"])]
    lags, a = lag_scan(s, tones)
    _, b = lag_scan(s, s["events"]["toneIN"])
    a, b = a / a.std(), b / b.std()
    both = np.minimum(a, b)
    k, zero = int(np.argmax(both)), np.abs(lags) < 0.15
    c = {"key": s["key"], "area": s["area"], "last_spike": last, "raw_s": s["raw_s"], "spike_scale": scale,
         "coarse": float(lags[k]), "z_passive": float(a[k]), "z_entry": float(b[k]),
         "z_as_deposited": float(both[zero].max())}
    on, z = artifact(asset_id, tones, c["coarse"])
    c["how"] = "coarse + artifact"
    if both[k] < 8 or z < 8 or not -0.1 < on - c["coarse"] < 0.02:
        on, z, c["z_next"] = comb(asset_id, tones, float(lags[np.argmax(a)]))
        c["how"] = "all passive tones"
    c["offset"], c["z_artifact"] = on, z
    if check:
        e, ze = artifact(asset_id, s["events"]["toneIN"], on, 30, half=0.1)
        c["entry_minus_passive_ms"], c["z_entry_artifact"] = 1000 * (e - on), ze
    s["clock"] = c
    s["spikes"] = [u - on for u in s["spikes"]]
    return s


def load_aligned(check: bool = False, workers: int = 4) -> list[dict]:
    """Every ephys session with its spikes on the clock of its events."""
    ids = assets().set_index("path").asset_id
    sessions = load_all("ephys")
    import multiprocessing as mp
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as pool:
        return list(pool.map(align, sessions, [ids[s["path"]] for s in sessions], [check] * len(sessions)))


# ---------------------------------------------------------------- population dynamics

def aligned_counts(s: dict, times, a: float, b: float) -> np.ndarray:
    """Trials x units x bins (10 ms, with PAD on both sides) as small integers; events may be NaN-free only."""
    times = np.asarray(times, float)
    n = int(round((b - a) / BIN)) + 2 * PAD
    out = np.zeros((len(times), len(s["spikes"]), n), np.uint8)
    for u, spk in enumerate(s["spikes"]):
        out[:, u] = np.minimum(binned(spk, times, a - PAD * BIN, b + PAD * BIN), 255)
    return out


def enough(conds: np.ndarray, n_cond: int, minimum: int = MIN_TRIALS) -> bool:
    """At least `minimum` trials in every condition 1..n_cond."""
    return bool((np.bincount(conds, minlength=n_cond + 1)[1:n_cond + 1] >= minimum).all())


def weights(cond: np.ndarray, n_cond: int, n_split: int, gen, half: bool = True):
    """Averaging weights: (splits, 2, conditions, trials) for random halves, or (1, 1, ...) for all trials."""
    if not half:
        w = np.zeros((1, 1, n_cond, len(cond)), np.float32)
        for c in range(n_cond):
            k = cond == c + 1
            w[0, 0, c, k] = 1 / k.sum()
        return w
    w = np.zeros((n_split, 2, n_cond, len(cond)), np.float32)
    for c in range(n_cond):
        k = np.flatnonzero(cond == c + 1)
        order = k[np.argsort(gen.random((n_split, len(k))), axis=1)]
        h = len(k) // 2
        i = np.arange(n_split)[:, None]
        w[i, 0, c, order[:, :h]] = 1 / h
        w[i, 1, c, order[:, h:]] = 1 / (len(k) - h)
    return w


def psths(blocks, conds, n_cond, w_list) -> np.ndarray:
    """Splits x halves x units x conditions x bins, smoothed, over the pooled units of all sessions."""
    out = []
    for x, w in zip(blocks, w_list):
        t, u, b = x.shape
        m = w.reshape(-1, t) @ x.reshape(t, -1).astype(np.float32)
        m = smooth(m.reshape(-1, b)).reshape(*w.shape[:3], u, -1)
        out.append(np.moveaxis(m, 3, 2))
    return np.concatenate(out, axis=2).astype(np.float32)


def zfit(m: np.ndarray):
    """Per-unit mean and SD over all conditions and bins of units x conditions x bins."""
    flat = m.reshape(len(m), -1)
    sd = flat.std(1)
    return flat.mean(1), np.where(sd > 0, sd, np.inf)


def zapply(m, mean, sd):
    return ((m.reshape(len(m), -1) - mean[:, None]) / sd[:, None]).astype(np.float64)


def pca(z: np.ndarray, k: int):
    """Loadings (units x k), scores (samples x k) and variance fractions of a z-scored units x samples matrix."""
    z = z - z.mean(1, keepdims=True)
    small = z.T @ z if z.shape[1] <= z.shape[0] else z @ z.T
    val, vec = np.linalg.eigh(small)
    val, vec = np.maximum(val[::-1], 0), vec[:, ::-1]
    frac = val[:k] / val.sum()
    load = (z @ vec[:, :k]) / np.sqrt(np.maximum(val[:k], 1e-12)) if z.shape[1] <= z.shape[0] else vec[:, :k]
    return load, z.T @ load, frac


def procrustes_d(x: np.ndarray, y: np.ndarray) -> float:
    """MATLAB procrustes dissimilarity with rotation, reflection, scaling and translation. With scaling it is
    1 - (sum of singular values)^2 of the standardized shapes, the same whichever is the reference."""
    x, y = x - x.mean(0), y - y.mean(0)
    x, y = x / np.linalg.norm(x), y / np.linalg.norm(y)
    return float(1 - np.linalg.svd(x.T @ y, compute_uv=False).sum() ** 2)


def population(sessions, n_sub, reading, a, b, times="start"):
    """Sessions with enough trials in every (micro)zone: count blocks, conditions, keys and unit counts."""
    blocks, conds, keys, units = [], [], [], []
    for s in sessions:
        c = zone_of(s, n_sub, reading)
        if not enough(c, 3 * n_sub):
            continue
        k = c > 0
        blocks.append(aligned_counts(s, s["trials"][times][k], a, b))
        conds.append(c[k])
        keys.append(s["key"])
        units.append(len(s["spikes"]))
    return {"x": blocks, "c": conds, "keys": keys, "units": units, "n": 3 * n_sub}


def window(p: dict, a0: float, a: float, b: float) -> dict:
    """The sub-window a..b of a population cut from a0, keeping PAD bins on both sides."""
    i, j = int(round((a - a0) / BIN)), int(round((b - a0) / BIN)) + 2 * PAD
    return {**p, "x": [x[:, :, i:j] for x in p["x"]]}


def all_trials(p):
    return psths(p["x"], p["c"], p["n"], [weights(c, p["n"], 1, None, half=False) for c in p["c"]])[0, 0]


def halves(p, gen, n):
    return psths(p["x"], p["c"], p["n"], [weights(c, p["n"], n, gen) for c in p["c"]])


def planning(p, gen, runs=1000, batch=50):
    """PC1 fitted on one half of the trials, the other half projected on it, for every run.
    Runs x conditions x bins, signed so that the farthest condition lies above the nearest in the
    fitted half. The held-out half is scaled with the fitted half's mean and SD."""
    out = []
    for i in range(0, runs, batch):
        h = halves(p, gen, min(batch, runs - i))
        for tr, te in h:
            mean, sd = zfit(tr)
            load, score, _ = pca(zapply(tr, mean, sd), 1)
            q = (zapply(te, mean, sd).T @ load[:, 0]).reshape(p["n"], -1)
            r = score[:, 0].reshape(p["n"], -1).mean(1)
            slope = np.polyfit(np.arange(p["n"]), r, 1)[0]
            out.append(q if slope > 0 else -q)
    return np.array(out)


# ---------------------------------------------------------------- feedback on the planning and execution axes

ADVANCE = 0.075      # undershoot PSTHs are moved 75 ms earlier (Methods, Principal Component Analysis)
GROUPS = {"away": ("under", "correct", "over"), "toward": ("under", "over")}


def feedback_events(s: dict, group: str, advance: float = ADVANCE) -> dict:
    """Presses of Figure 3o ("away": peak in zone 2, targets 3, 2 and 1) or 3p ("toward": target 2, peak in
    zone 1 or 3), as {outcome: (trial numbers, feedback times)}. The feedback is the entry tone (correct),
    the exit tone (overshoot) or the first apex less `advance` (undershoot)."""
    d, z = s["trials"], zone_of(s)
    if group == "away":
        k = {"under": (d.kind == "under") & (d.target == 3) & (z == 2),
             "correct": (d.kind == "correct") & (d.target == 2),
             "over": (d.kind == "over") & (d.target == 1) & (z == 2) & d.t_exit.notna()}
    else:
        k = {"under": (d.kind == "under") & (d.target == 2) & (z == 1),
             "over": (d.kind == "over") & (d.target == 2) & (z == 3) & d.t_exit.notna()}
    t = {"under": d.t_apex - advance, "correct": d.t_in, "over": d.t_exit}
    return {o: (np.flatnonzero(v), t[o][v].to_numpy()) for o, v in k.items()}


def axis_data(sessions, group, n_sub, reading, axis=(-0.54, -0.29), fb=(-0.125, 0.125), advance=ADVANCE,
              normalized=None, kernel=30):
    """Trial-averaged data for projecting feedback PSTHs on an axis: `base` units x conditions x bins around
    trial start, `fb` units x outcomes x bins around the feedback. Sessions need 10 trials in every
    condition of both. With `normalized` = (start, end), `fb` is instead 200 equal bins of that span around
    trial start, smoothed with a Gaussian of `kernel` bins (Methods, Trial-duration normalization)."""
    base, out, keys, units = [], [], [], []
    for s in sessions:
        c, ev = zone_of(s, n_sub, reading), feedback_events(s, group, advance)
        if not enough(c, 3 * n_sub) or min(len(v[0]) for v in ev.values()) < MIN_TRIALS:
            continue
        d, k = s["trials"], c > 0
        base.append(psths([aligned_counts(s, d.start[k], *axis)], [c[k]], 3 * n_sub,
                          [weights(c[k], 3 * n_sub, 1, None, half=False)])[0, 0])
        rows = []
        for trials, times in ev.values():
            if normalized is None:
                rows.append(smooth(aligned_counts(s, times, *fb).mean(0)))
            else:
                w = (normalized[1] - normalized[0]) / 200
                st = d.start.to_numpy()[trials]
                m = np.stack([binned(u, st, normalized[0], normalized[1], w).mean(0) for u in s["spikes"]]) / w
                rows.append(gaussian_filter1d(m, kernel, axis=1, mode="nearest"))
        out.append(np.stack(rows, 1))
        keys.append(s["key"])
        units.append(len(s["spikes"]))
    if not base:
        return None
    return {"base": np.concatenate(base), "fb": np.concatenate(out), "keys": keys, "units": units,
            "outcomes": GROUPS[group], "n": 3 * n_sub}


def bootstrap_axes(a: dict, gen, runs=1000, pcs=(0,), planning_sign=True) -> np.ndarray:
    """Runs x axes x outcomes x bins: feedback PSTHs, scaled with the axis data's mean and SD, projected on
    principal components refitted on resampled neurons (Methods, PCA). With `planning_sign` a component
    points to longer presses; otherwise each refitted component is matched to the one of all neurons."""
    mean, sd = zfit(a["base"])
    zb = zapply(a["base"], mean, sd)
    zf = (a["fb"] - mean[:, None, None]) / sd[:, None, None]
    n, kmax = len(zb), max(pcs) + 1
    ref = pca(zb, kmax)[1]
    out = np.empty((runs, len(pcs), *zf.shape[1:]))
    for r in range(runs):
        i = gen.integers(0, n, n)
        load, score, _ = pca(zb[i], kmax + (0 if planning_sign else 2))
        for j, p in enumerate(pcs):
            if planning_sign:
                q = p
                sign = np.sign(np.polyfit(np.arange(a["n"]), score[:, q].reshape(a["n"], -1).mean(1), 1)[0])
            else:
                cc = np.array([np.corrcoef(ref[:, p], score[:, m])[0, 1] for m in range(score.shape[1])])
                q = int(np.argmax(np.abs(cc)))
                sign = np.sign(cc[q])
            out[r, j] = np.einsum("u,ucb->cb", load[:, q] * sign, zf[i])
    return out


# ---------------------------------------------------------------- canonical correlation

def canoncorr(x, y):
    """MATLAB canoncorr: weights a, b (columns, unit-variance scores), correlations and the two means."""
    mx, my = x.mean(0), y.mean(0)
    qx, rx = np.linalg.qr(x - mx)
    qy, ry = np.linalg.qr(y - my)
    u, r, vt = np.linalg.svd(qx.T @ qy, full_matrices=False)
    k = np.sqrt(len(x) - 1)
    return np.linalg.solve(rx, u) * k, np.linalg.solve(ry, vt.T) * k, r, mx, my
