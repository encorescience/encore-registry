"""Loading and measures for Siegle, Jia et al. (2021) on dandisets 000021 and 000022.

Where the parameters come from. "Methods" is the paper's Methods section; "criterion" is the claim's
criterion in claims/siegle-2021.yaml; "code" is the paper's repository
(github.com/AllenInstitute/neuropixels_platform_paper at 4f8bcc26) or the AllenSDK (v1.8.0), which
the paper names as the code for its stimulus metrics.

- Gabor responses: spike counts over the 250 ms presentation (Methods, Receptive field analysis).
- Where the Methods and the code disagree, the Methods give the main result and the code a variant
  (protocol, Reader, step 2).
- Receptive field p-value (`p_rf0` to `p_rf4`, one per seed): chi-square statistic against 1,000
  shuffles of the locations (Methods). The AllenSDK draws the presentations with replacement in place
  of a shuffle (chisquare_categorical.py); that is `p_rf_sdk`.
- Receptive field area: Gaussian smoothing with sigma 1, threshold max - 1 SD, largest contiguous
  region, 100 deg2 per pixel (Methods, criterion). The AllenSDK's default threshold is max - 0.5 SD
  and it keeps the region with the highest peak; that is `area_rf_sdk`.
- At least 10 spikes in the gabor presentations, or no receptive field is computed (AllenSDK
  minimum_spike_count).
- Modulation index: Methods formula, Welch spectrum of the PSTH in 10 ms bins at the condition with
  the most spikes, blank sweeps left out (Methods, AllenSDK). The AllenSDK uses 1 ms bins and
  segments of 1,024 samples; that is `mi_sdk`.
- Time to first spike: first spike from 30 ms, trials without one within 250 ms left out, median over
  trials (Methods, Response latency). The ends 200 and 500 ms are those of the paper's code. The
  preferred flash colour (`tfs_pref`, `tfs_pref_200`), the one with more spikes in the 250 ms of the
  flash, is a variant found by comparison with data/time_to_first_spike.csv; no source states it.
- Response decay timescale: counts in 10 ms bins, 0 to 250 ms (Methods) or 40 to 290 ms (code);
  autocorrelation and fit as Figure3/timescale_calculation.py does them.
- Intrinsic timescale: the 1 s before each flash (Methods) or 1 to 2 s after it (code).
- Presentations that overlap an interval the file marks invalid for the stimulus are left out,
  as the AllenSDK does (_mask_invalid_stimulus_presentations).
- CCG: see `ccg_peaks`.
"""
import io
import json
import multiprocessing
import os
import time
import urllib.request
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import h5py
import numba
import numpy as np
import pandas as pd
import remfile
import requests
import scipy.ndimage as ndi
from scipy import fft, signal
from scipy.optimize import curve_fit

VERSIONS = {"000021": "0.251116.2246", "000022": "0.251116.2247", "000253": "0.240923.1441"}
OTHER_VERSIONS = {"000713": "0.240702.1725"}     # opened only to see whether it holds the behaviour sessions
API = "https://api.dandiarchive.org/api"
CODE = ("https://raw.githubusercontent.com/AllenInstitute/neuropixels_platform_paper/"
        "4f8bcc26fa6fbec1ae687c650bacc9ea67a7036d/")
CCG_CODE = "https://raw.githubusercontent.com/jiaxx/ccg_jitter/6559a4dfbc13f8e2ac8441a881bc8768bd6363a1/"
CORTEX = ["VISp", "VISl", "VISrl", "VISal", "VISpm", "VISam"]
AREAS = ["LGd", "VISp", "VISl", "VISrl", "LP", "VISal", "VISpm", "VISam"]
NAMES = {"LGd": "LGN", "VISp": "V1", "VISl": "LM", "VISrl": "RL", "LP": "LP", "VISal": "AL",
         "VISpm": "PM", "VISam": "AM"}
HPC = ["CA1", "CA3", "DG"]
OTHER_CORTEX = ["VIS", "VISli", "VISmma", "VISmmp"]   # the other cortical labels, for the pooled layers
# Anatomical hierarchy scores, fixed in Figure3/Figure3.py of the paper's repository (outside input).
SCORE = {"LGd": -0.515, "VISp": -0.357, "VISl": -0.093, "VISrl": -0.059, "LP": 0.105, "VISal": 0.152,
         "VISpm": 0.327, "VISam": 0.441}


def seeds(claim):
    """The claim's seed and the four the protocol adds."""
    s = zlib.crc32(f"siegle-2021/{claim}".encode())
    return [s + k for k in (0, 1000, 2000, 3000, 4000)]


# ---------------------------------------------------------------- archive

def _get_json(url):
    for k in range(5):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return json.load(r)
        except Exception:
            if k == 4:
                raise
            time.sleep(2 ** k)


def list_assets(dandiset):
    url = f"{API}/dandisets/{dandiset}/versions/{(VERSIONS | OTHER_VERSIONS)[dandiset]}/assets/?page_size=1000"
    out = []
    while url:
        page = _get_json(url)
        out += page["results"]
        url = page["next"]
    return sorted(out, key=lambda a: a["path"])


def list_sessions():
    """The session files (spikes and stimuli) of both dandisets; the probe files hold the LFP."""
    return [dict(dandiset=d, path=a["path"], asset_id=a["asset_id"])
            for d in ("000021", "000022") for a in list_assets(d) if "_probe-" not in a["path"]]


def s3_url(asset_id):
    for k in range(5):
        try:
            r = requests.get(f"{API}/assets/{asset_id}/download/", allow_redirects=False, timeout=60)
            r.raise_for_status()
            return r.headers["Location"]
        except Exception:
            if k == 4:
                raise
            time.sleep(2 ** k)


def open_nwb(asset_id):
    return h5py.File(remfile.File(s3_url(asset_id)), "r")


def read_code_csv(name):
    """A table of the paper's repository, at the pinned commit."""
    with urllib.request.urlopen(CODE + "data/" + name, timeout=120) as r:
        return pd.read_csv(io.BytesIO(r.read()), low_memory=False)


def code_lines(path, words, base=CODE, only=None):
    """Print the lines of a file of the authors' code that hold any of the words, with their place; `only`
    names the cells of a notebook to look in."""
    with urllib.request.urlopen(base + path, timeout=120) as r:
        src = r.read().decode()
    cells = ([(f"cell {i} ", "".join(c["source"])) for i, c in enumerate(json.loads(src)["cells"])
              if only is None or i in only]
             if path.endswith(".ipynb") else [("", src)])
    print(path)
    for where, body in cells:
        for n, line in enumerate(body.splitlines(), 1):
            if any(w in line for w in words):
                print(f"  {where}line {n}: {line.strip()}")


def text(x):
    return x.decode() if isinstance(x, bytes) else str(x)


UNIT_COLS = ["id", "snr", "firing_rate", "isi_violations", "amplitude_cutoff", "presence_ratio"]


def unit_table(f):
    """All units of a file with their peak channel's area, probe and CCF position."""
    u, e = f["units"], f["general/extracellular_ephys/electrodes"]
    df = pd.DataFrame({c: u[c][:] for c in UNIT_COLS}).rename(columns={"id": "unit_id"})
    df["quality"] = [text(q) for q in u["quality"][:]]
    ch = pd.DataFrame({"area": [text(a) for a in e["location"][:]], "probe_id": e["probe_id"][:],
                       "probe": [text(a) for a in e["group_name"][:]],
                       "ccf_ap": e["x"][:], "ccf_dv": e["y"][:], "ccf_ml": e["z"][:]}, index=e["id"][:])
    ch = ch.loc[u["peak_channel_id"][:]].reset_index(drop=True)
    df = pd.concat([df, ch], axis=1)
    stop = u["spike_times_index"][:].astype("int64")
    df["i1"], df["i0"] = stop, np.r_[0, stop[:-1]]
    return df


def intervals(f, name, cols):
    g = f["intervals"][name]
    out = {}
    for c in ["start_time", "stop_time"] + cols:
        if c in g:
            v = g[c][:]
            out[c] = [text(x) for x in v] if v.dtype == object else v
    return pd.DataFrame(out)


def invalid_times(f):
    if "invalid_times" not in f["intervals"]:
        return pd.DataFrame({"start": [], "stop": [], "tags": []})
    g = f["intervals/invalid_times"]
    tags, stop = [text(t) for t in g["tags"][:]], g["tags_index"][:].astype(int)
    return pd.DataFrame({"start": g["start_time"][:], "stop": g["stop_time"][:],
                         "tags": [tags[a:b] for a, b in zip(np.r_[0, stop[:-1]], stop)]})


def drop_invalid(tab, inv):
    """Leave out presentations that overlap an interval the file marks invalid for the stimulus."""
    keep = np.ones(len(tab), bool)
    for _, r in inv.iterrows():
        if "stimulus" in r.tags:
            keep &= ~((tab.start_time.values < r.stop) & (tab.stop_time.values > r.start))
    return tab[keep].reset_index(drop=True)


def read_spikes(f, url, units, workers=8, block=16 * 2 ** 20):
    """Spike times of the given units, one array each, by ranged reads of the contiguous dataset."""
    ds = f["units/spike_times"]
    if ds.chunks is not None or ds.dtype != np.dtype("<f8"):
        raise ValueError("spike_times is not a contiguous float64 dataset")
    base, sess = ds.id.get_offset(), requests.Session()
    runs = []                                    # merge neighbouring units into runs of the file
    for a, b in units[["i0", "i1"]].sort_values("i0").values:
        if runs and a - runs[-1][1] < 2 ** 16:
            runs[-1][1] = b
        else:
            runs.append([a, b])
    buf = [np.empty(b - a, "<f8") for a, b in runs]
    jobs = [(k, s, min(s + block // 8, b)) for k, (a, b) in enumerate(runs) for s in range(a, b, block // 8)]

    def fetch(job):
        k, s, t = job
        for n in range(6):
            try:
                r = sess.get(url, headers={"Range": f"bytes={base + 8 * s}-{base + 8 * t - 1}"}, timeout=120)
                r.raise_for_status()
                if len(r.content) != 8 * (t - s):
                    raise IOError("short read")
                buf[k][s - runs[k][0]:t - runs[k][0]] = np.frombuffer(r.content, "<f8")
                return
            except Exception:
                if n == 5:
                    raise
                time.sleep(2 ** n)

    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(fetch, jobs))
    starts = np.array([r[0] for r in runs])
    out, unsorted = [], 0
    for a, b in units[["i0", "i1"]].values:
        k = np.searchsorted(starts, a, "right") - 1
        st = buf[k][a - runs[k][0]:b - runs[k][0]]
        if len(st) > 1 and np.any(np.diff(st) < 0):
            unsorted += 1
            st = np.sort(st)
        out.append(st)
    return out, unsorted


# ---------------------------------------------------------------- measures

def count_matrix(st, starts, edges):
    """Presentations x bins spike counts; edges in seconds from each start."""
    idx = np.searchsorted(st, (starts[:, None] + edges[None, :]).ravel()).reshape(len(starts), -1)
    return np.diff(idx, axis=1)


@numba.njit(error_model="numpy")
def _chi_shuffles(X, cat, ncat, nshuf, seed, resample):
    # The expected count is the same at every location up to the number of presentations, so the
    # chi-square statistic sum((O - E)^2 / E) is computed from the counts of each location.
    np.random.seed(seed)
    n, m = X.shape
    w = np.zeros(ncat)
    for c in cat:
        w[c] += 1

    def chi(order):
        obs = np.zeros((ncat, m), np.float32)
        for i in range(n):
            row, src = obs[cat[i]], X[order[i]]
            for j in range(m):
                row[j] += src[j]
        tot = np.zeros(m)
        for c in range(ncat):
            for j in range(m):
                tot[j] += obs[c, j]
        out = np.zeros(m)
        for c in range(ncat):
            f = w[c] / n
            for j in range(m):
                e = f * tot[j]
                out[j] += (obs[c, j] - e) ** 2 / e if e > 0 else 0.0
        return out

    order = np.arange(n)
    actual = chi(order)
    above = np.zeros(m)
    for _ in range(nshuf):
        if resample:
            order = np.random.randint(0, n, n)
        else:
            order = np.random.permutation(n)
        s = chi(order)
        for j in range(m):
            above[j] += actual[j] < s[j] - 1e-9
    return above / nshuf


def rf_pvalues(X, cat, seed, resample=False, nshuf=1000):
    """Fraction of shuffles whose chi-square exceeds the unit's own. X is presentations x units."""
    # Blocks of units that fit in the cache; every block sees the same shuffles, as the seed is the same.
    cat = cat.astype(np.int64)
    return np.concatenate([_chi_shuffles(np.ascontiguousarray(X[:, k:k + 128].astype(np.float32)), cat,
                                         int(cat.max()) + 1, nshuf, seed % 2 ** 32, resample)
                           for k in range(0, X.shape[1], 128)])


def rf_area(rf, k=1.0, sdk=False):
    s = ndi.gaussian_filter(rf.astype(float), 1)
    lab, n = ndi.label(s > s.max() - k * s.std())
    if n == 0:
        return np.nan
    ids = np.arange(1, n + 1)
    size = ndi.sum(np.ones_like(s), lab, ids)
    best = np.argmax(ndi.maximum(s, lab, ids)) if sdk else np.argmax(size)
    return 100.0 * size[best]


def modulation_index(psth, tf, fs, nperseg):
    f, p = signal.welch(psth, fs=fs, nperseg=min(nperseg, len(psth)))
    if p.mean() == 0:
        return np.nan
    return abs((p[min(np.searchsorted(f, tf - 1e-9), len(p) - 1)] - p.mean()) / np.sqrt((p ** 2).mean() - p.mean() ** 2))


def first_spike(st, starts, lo, hi):
    """Median over trials of the first spike in [start + lo, start + hi), from start; NaN if none."""
    if not len(st) or not len(starts):
        return np.nan
    i = np.searchsorted(st, starts + lo)
    t = np.where(i < len(st), st[np.minimum(i, len(st) - 1)], np.inf) - starts
    t = t[t < hi]
    return np.median(t) if len(t) else np.nan


def _exp(t, a, b, c):
    return a * np.exp(-t / b) + c


def _exp_jac(t, a, b, c):
    e = np.exp(-t / b)
    return np.stack([e, a * e * t / b ** 2, np.ones_like(t)], axis=1)


def fit_exp(t, y):
    """fit_exp of Figure3/timescale_calculation.py; returns the timescale and its SD."""
    if not np.all(np.isfinite(y)):
        return np.nan, np.nan
    try:
        p, cov = curve_fit(_exp, t, y, p0=(5, 20, 0.1), method="trf", max_nfev=5000, jac=_exp_jac,
                           bounds=([0, 1, -np.inf], [np.inf, 1000, np.inf]))
    except (RuntimeError, ValueError):
        return np.nan, np.nan
    return p[1], np.sqrt(cov[1, 1])


def decay_timescale(x):
    """Response decay timescale of a trials x bins matrix (autocorr2D and the fit of the code)."""
    ac = signal.correlate(x.astype(float), x.astype(float), mode="same")
    ac = np.delete(ac, ac.shape[0] // 2, axis=0).mean(0)
    n = x.shape[1]
    ac = ac[n // 2:]
    return (*fit_exp(np.linspace(0, n / 2 * 10, len(ac)), ac), x.sum())


def intrinsic_timescale(x, code=False):
    """Intrinsic timescale of a trials x 100 bins matrix: first 50 lags, or lags 2 to 50 as in the code."""
    with np.errstate(all="ignore"):
        r = np.corrcoef(x.astype(float), rowvar=False)
        ok = np.isfinite(r)
        r = np.where(ok, r, 0)
        lag = np.array([np.trace(r, k) / np.trace(ok, k) for k in range(1, 51)])
    if code:
        return (*fit_exp(np.linspace(10, 500, 49), lag[1:50]), x.sum())
    return (*fit_exp(np.arange(1, 51) * 10.0, lag), x.sum())


def grating_table(f, inv):
    name = "drifting_gratings_presentations"
    if name not in f["intervals"]:
        name = "drifting_gratings_75_repeats_presentations"
    g = intervals(f, name, ["orientation", "temporal_frequency", "contrast"])
    for c in ("orientation", "temporal_frequency", "contrast"):
        g[c] = pd.to_numeric(g[c], errors="coerce")
    return drop_invalid(g, inv)


def session_metrics(sess, rf_claim="fig1g-receptive-fields", areas=tuple(AREAS + OTHER_CORTEX + HPC)):
    """Every unit metric of Figures 1g and 3 for one session: the non-noise units of the eight visual
    areas and the other visual cortex, and of CA1, CA3 and DG for the receptive field test."""
    url = s3_url(sess["asset_id"])
    f = h5py.File(remfile.File(url), "r")
    units = unit_table(f)
    units = units[(units.quality == "good") & units.area.isin(areas)].reset_index(drop=True)
    inv = invalid_times(f)
    info = dict(session=text(f["identifier"][()]), dandiset=sess["dandiset"])
    raw = {}
    for k, cols in (("gabors", ["x_position", "y_position"]), ("flashes", ["color"])):
        t = intervals(f, f"{k}_presentations", cols)
        raw[k] = len(t)
        t = drop_invalid(t, inv)
        info[f"{k}_dropped"] = raw[k] - len(t)
        if k == "gabors":
            gab = t
        else:
            fl = t
    dg = grating_table(f, inv)
    spikes, info["unsorted_units"] = read_spikes(f, url, units)
    info["n_spikes"] = int(sum(map(len, spikes)))

    # response to the flash onset, as a check that spikes and stimuli share a clock
    v = [st for st, a in zip(spikes, units.area) if a in AREAS]
    on, off = (np.mean([count_matrix(st, fl.start_time.values + d, np.array([0, .08])).mean() for st in v]) for d in (.04, -.1))
    info["flash_response"] = on / off

    # receptive fields
    g0 = gab.start_time.values
    X = np.array([count_matrix(st, g0, np.array([0, 0.25]))[:, 0] for st in spikes]).T
    xs, ys = np.unique(gab.x_position), np.unique(gab.y_position)
    cat = np.searchsorted(ys, gab.y_position) * len(xs) + np.searchsorted(xs, gab.x_position)
    nspk = X.sum(0)
    for k, s in enumerate(seeds(rf_claim)):
        p = rf_pvalues(X, cat, s)
        units[f"p_rf{k}"] = np.where(nspk < 10, np.nan, p)
    units["p_rf_sdk"] = np.where(nspk < 10, np.nan, rf_pvalues(X, cat, seeds(rf_claim)[0], resample=True))
    rf = np.zeros((len(xs) * len(ys), len(units)))
    np.add.at(rf, cat, X)
    rf = rf.T.reshape(len(units), len(ys), len(xs))
    units["area_rf"] = [rf_area(r) if n >= 10 else np.nan for r, n in zip(rf, nspk)]
    units["area_rf_sdk"] = [rf_area(r, 0.5, True) if n >= 10 else np.nan for r, n in zip(rf, nspk)]

    # drifting gratings: rate over the blocks (AllenSDK overall_firing_rate) and modulation index
    s0, s1 = dg.start_time.values, dg.stop_time.values
    gap = np.where(np.diff(s0) > 4)[0]
    b0, b1 = s0[np.r_[0, gap + 1]], s1[np.r_[gap, len(s0) - 1]]
    units["fr_dg"] = [np.sum(np.searchsorted(st, b1) - np.searchsorted(st, b0)) / np.sum(b1 - b0) for st in spikes]
    ok = dg.temporal_frequency.notna().values
    key = dg.loc[ok, ["orientation", "temporal_frequency", "contrast"]]
    cond = key.groupby(list(key.columns)).ngroup().values
    ntr = np.bincount(cond)
    d0, tfs = s0[ok], key.temporal_frequency.values
    vis = ~units.area.isin(HPC).values
    mi10, mi1 = np.full(len(units), np.nan), np.full(len(units), np.nan)
    for i in np.where(vis)[0]:
        c = count_matrix(spikes[i], d0, np.array([0, 2.0]))[:, 0]
        if c.sum() == 0:
            continue
        best = np.argmax(np.bincount(cond, weights=c) / ntr)
        sel = cond == best
        p10 = count_matrix(spikes[i], d0[sel], np.arange(201) / 100).mean(0)
        p1 = count_matrix(spikes[i], d0[sel], np.arange(0, 2.0, 0.001)).mean(0)
        mi10[i] = modulation_index(p10, tfs[sel][0], 100, 1024)
        mi1[i] = modulation_index(p1, tfs[sel][0], 1000, 1024)
    units["mi"], units["mi_sdk"] = mi10, mi1

    # flashes
    t0 = fl.start_time.values
    dark = np.array([float(c) < 0 for c in fl.color])
    lat = {"tfs": (t0, .03, .25), "tfs_dark": (t0[dark], .03, .25), "tfs_light": (t0[~dark], .03, .25),
           "tfs_200": (t0, .03, .2), "tfs_500": (t0, .03, .5), "tfs_grey_a": (t0 - 1, .03, .25),
           "tfs_grey_b": (t0 - 1, .03, 1.0)}
    for k, a in lat.items():
        units[k] = [1000 * first_spike(st, *a) if v else np.nan for st, v in zip(spikes, vis)]
    units["tfs_grey_code"] = [1000 * first_spike(st, t0 + 1.5, .03, .2) if v else np.nan for st, v in zip(spikes, vis)]
    n_dark, n_light = (np.array([count_matrix(st, t0[k], np.array([0, .25])).mean() for st in spikes]) for k in (dark, ~dark))
    for c, hi in (("tfs_pref", .25), ("tfs_pref_200", .2)):
        units[c] = [1000 * first_spike(st, t0[dark if d > w else ~dark], .03, hi) if v else np.nan
                    for st, v, d, w in zip(spikes, vis, n_dark, n_light)]
    units["fr_grey"] = [count_matrix(st, t0 - 1, np.array([0, 1.0])).mean() if v else np.nan for st, v in zip(spikes, vis)]

    # timescales, for the units of Figure3/timescale_calculation.py under any seed or variant
    pmin = units[[f"p_rf{k}" for k in range(5)] + ["p_rf_sdk"]].min(axis=1)
    fit = vis & (pmin < 0.01) & (units[["area_rf", "area_rf_sdk"]].min(axis=1) < 2500) & (units.snr > 1) & (units.fr_dg > 0.1)
    rows = np.full((len(units), 12), np.nan)
    b250 = np.arange(26) / 100
    b1000 = np.arange(101) / 100
    for i in np.where(fit)[0]:
        st = spikes[i]
        rows[i] = np.r_[decay_timescale(count_matrix(st, t0, b250)),
                        decay_timescale(count_matrix(st, t0 + 0.04, b250)),
                        intrinsic_timescale(count_matrix(st, t0 - 1, b1000)),
                        intrinsic_timescale(count_matrix(st, t0 + 1, b1000), code=True)]
    cols = [f"{m}_{q}" for m in ("ac", "ac_code", "it", "it_code") for q in ("tau", "sd", "n")]
    units[cols] = rows
    units["session"], units["dandiset"] = info["session"], info["dandiset"]
    return units.drop(columns=["i0", "i1"]), info


def session_survey(sess):
    """What a session file holds, without its spikes: subject, units, electrodes, stimuli, gaze."""
    f = open_nwb(sess["asset_id"])
    sub = {k: text(f["general/subject"][k][()]) for k in f["general/subject"]}
    u = unit_table(f)
    e = f["general/extracellular_ephys/electrodes"]
    xyz = {k: e[k][:] for k in "xyz"}
    ok = np.isfinite(xyz["x"]) & (xyz["x"] > 0)
    inv = invalid_times(f)
    row = dict(dandiset=sess["dandiset"], session=text(f["identifier"][()]), subject=sub["subject_id"],
               genotype=sub.get("genotype", ""), sex=sub.get("sex", ""),
               start=text(f["session_start_time"][()]), units=len(u), noise=int((u.quality != "good").sum()),
               probes=len(np.unique(e["probe_id"][:])), channels=len(ok), channels_ccf=int(ok.sum()),
               z_equals_y=bool(np.array_equal(xyz["y"], xyz["z"], equal_nan=True)),
               spikes=int(f["units/spike_times"].shape[0]),
               flashes=len(f["intervals/flashes_presentations/id"]), gabors=len(f["intervals/gabors_presentations/id"]),
               invalid_stimulus=int(sum("stimulus" in t for t in inv.tags)), invalid_all=len(inv),
               stimulus_set="Functional Connectivity" if "drifting_gratings_75_repeats_presentations" in f["intervals"]
               else "Brain Observatory 1.1")
    if "raw_gaze_mapping" in f["processing"]:
        valid = {}
        for k in ("raw", "filtered"):
            d = f[f"processing/{k}_gaze_mapping/screen_coordinates_spherical/data"]
            x = d[:]
            m = np.isfinite(x).all(1)
            x = x[m] - x[m].mean(0)
            row[f"gaze_{k}_radial"] = np.percentile(np.hypot(x[:, 0], x[:, 1]), 95)
            row[f"gaze_{k}_axis"] = np.percentile(np.abs(x), 95, axis=0).max()
            row[f"gaze_{k}_valid"] = m.mean()
            row["gaze_unit"] = text(d.attrs["unit"])
            valid[k] = m
        fits = np.all([np.isfinite(f[f"processing/eye_tracking/{e}_ellipse_fits/center_x"][:]) for e in ("eye", "pupil", "cr")], axis=0)
        row["gaze_frames"] = len(fits)
        row["gaze_raw_is_fitted"] = (valid["raw"] == fits).mean()          # frames where raw gaze and all three fits agree
        row["gaze_filtered_in_raw"] = bool((valid["filtered"] <= valid["raw"]).all())
    u["session"] = row["session"]
    return u.drop(columns=["i0", "i1"]), row


def fig3_units(u, p="p_rf0", area="area_rf", latency="tfs"):
    """The Figure 3 selection (criterion of fig3-unit-counts; Figure3.py)."""
    return (u.area.isin(AREAS) & (u[p] < 0.01) & (u[area] < 2500) & (u.snr > 1) & (u.fr_dg > 0.1) & (u[latency] < 100))


def decay_ok(u, m="ac"):
    """Limits on the response decay timescale (Methods: SD below 20, at least 50 spikes; code: 1 to 300 ms)."""
    return (u[m + "_tau"] > 1) & (u[m + "_tau"] < 300) & (u[m + "_n"] >= 50) & (u[m + "_sd"] < 20)


def area_means(u, keep, col, log=False):
    x = np.log10(u.loc[keep, col].where(u.loc[keep, col] > 0)) if log else u.loc[keep, col]
    return x.groupby(u.loc[keep, "area"]).mean().reindex(AREAS)


def against_hierarchy(m):
    """Pearson r and p of eight area means with the hierarchy scores."""
    from scipy.stats import pearsonr
    return tuple(pearsonr([SCORE[a] for a in m.index], m.values))


def area_pairs(u, keep, col):
    """BH-corrected rank-sum p-values of the 28 pairs of areas (Methods, Other statistical methods;
    1e-5 is added to each p before the correction, as Figure3.py does)."""
    from scipy.stats import false_discovery_control, ranksums
    v = {a: u.loc[keep & (u.area == a), col].dropna() for a in AREAS}
    n = [(a, b) for i, a in enumerate(AREAS) for b in AREAS[i + 1:]]
    q = false_discovery_control(np.minimum([ranksums(v[a], v[b]).pvalue + 1e-5 for a, b in n], 1))
    return pd.Series(q, [f"{NAMES[a]}-{NAMES[b]}" for a, b in n])


def run_sessions(func, items, workers=4):
    """Run a function over sessions in fresh processes with one linear-algebra thread each."""
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = "1"
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn")) as ex:
        return list(ex.map(func, items))


# ---------------------------------------------------------------- cross-correlograms

LAGS = np.r_[np.arange(-100, -49), np.arange(-10, 11), np.arange(50, 101)]   # ms; peak window and flanks


def bin_trials(spikes, starts, nbins=2000):
    """Units x trials x 1 ms bins, 1 where the unit fired (the code works on binarized trains)."""
    X = np.zeros((len(spikes), len(starts), nbins), np.uint8)
    for i, st in enumerate(spikes):
        a, b = np.searchsorted(st, starts), np.searchsorted(st, starts + nbins / 1000)
        k = np.repeat(np.arange(len(starts)), b - a)
        if len(k):
            j = np.concatenate([np.arange(x, y) for x, y in zip(a, b)])
            t = ((st[j] - starts[k]) * 1000).astype(int)
            X[i, k[t < nbins], t[t < nbins]] = 1
    return X


def _jitter_shape(X, window):
    """PSTH over its sum in each window (units x bins)."""
    n, _, t = X.shape
    psth = X.mean(1, dtype=np.float64)
    tot = np.repeat(psth.reshape(n, t // window, window).sum(-1), window, 1)
    return np.divide(psth, tot, out=np.zeros_like(psth), where=tot > 0).astype(np.float32)


def jitter_expected(X, shape, window=25):
    """Expected value of trains jittered within consecutive windows (jitter.py of github.com/jiaxx/jitter):
    the trial's count in the window times the trial-averaged PSTH over its sum in the window."""
    n, k, t = X.shape
    count = X.reshape(n, k, t // window, window).sum(-1, dtype=np.float32)
    return np.repeat(count, window, 2) * shape[:, None, :]


def ccg_peaks(groups, rates=None, ratio=7.0, window=25, block=64, chunk=75, threads=4):
    """Sharp peaks of the jitter-corrected CCG of every pair of units (i < j, in the order given).

    `groups` holds one units x trials x 1 ms bins array per grating direction (Methods, Cross-correlation
    analysis). In each, the CCG is the trial average of sum_t x_i(t) x_j(t + tau), over the triangular
    overlap and the geometric mean rate of the pair, and the CCG expected under jitter within 25 ms
    windows is subtracted; the results are averaged over the groups. A positive offset means unit i
    leads. The rate is that of each direction ("an individually normalized CCG is computed separately
    for each drifting grating orientation"); `rates` replaces it by one rate per unit, as get_ccgjitter
    does. A peak is significant when the maximum within +/-10 ms exceeds `ratio` times the SD of the
    flanks at 50 to 100 ms from zero, both sides together (Methods).
    Computed through the Fourier transform, padded so that lags up to 100 ms do not wrap.
    Returns i, j, offset (ms) and peak over flank SD of the significant pairs.
    """
    n, _, t = groups[0].shape
    nfft = {2000: 2160, 1000: 1125}[t]
    nf = nfft // 2 + 1
    w = np.full(nf, 2.0)
    w[0] = 1
    if nfft % 2 == 0:
        w[-1] = 1
    ph = 2 * np.pi * np.outer(LAGS, np.arange(nf)) / nfft
    # c(tau) = sum_f w Re(conj(Xi) Xj exp(i 2 pi f tau / nfft)), over the overlap t - |tau|
    scale = (w / nfft)[None, :] / (t - np.abs(LAGS))[:, None]
    C, S = (np.cos(ph) * scale).astype(np.float32), (np.sin(ph) * scale).astype(np.float32)
    edges = list(range(0, n, block))
    acc = {a: 0 for a in edges}
    for X in groups:
        lam = X.mean((1, 2), dtype=np.float64) if rates is None else rates
        norm = (np.where(lam > 0, 1 / np.sqrt(np.where(lam > 0, lam, 1)), 0) /
                np.sqrt(X.shape[1] * len(groups))).astype(np.float32)[:, None, None]
        shape = _jitter_shape(X, window)
        for k in range(0, X.shape[1], chunk):
            Y = X[:, k:k + chunk]
            F = fft.rfft(Y * norm, nfft, axis=2, workers=threads).transpose(2, 0, 1).copy()
            J = fft.rfft(jitter_expected(Y, shape, window) * norm, nfft, axis=2, workers=threads).transpose(2, 0, 1).copy()

            def add(a):
                b = min(a + block, n)
                s = np.matmul(F[:, a:b].conj(), F[:, a:].transpose(0, 2, 1))
                s -= np.matmul(J[:, a:b].conj(), J[:, a:].transpose(0, 2, 1))
                s = s.reshape(nf, -1)
                acc[a] = acc[a] + (C @ s.real.copy() - S @ s.imag.copy())

            with ThreadPoolExecutor(threads) as ex:
                list(ex.map(add, edges))
    near, far = np.abs(LAGS) <= 10, np.abs(LAGS) >= 50
    out = []
    for a in edges:
        pk, sd = acc[a][near], acc[a][far].std(0)
        m = pk.max(0)
        ok = (m > ratio * sd) & (sd > 0)
        i, j = np.divmod(np.where(ok)[0], n - a)
        out.append(np.stack([i + a, j + a, pk[:, ok].argmax(0) - 10, m[ok] / sd[ok]])[:, i < j])
    o = np.concatenate(out, 1)
    return o[0].astype(int), o[1].astype(int), o[2].astype(int), o[3]


def ccg_session(sess, claim="fig2-sharp-peak-pairs", spontaneous=True, log=None):
    """Sharp peaks of one session of dandiset 000022, for gratings and for the 30 min grey screen.

    Units: non-noise units of the six cortical areas. Computed for every unit that any reading or
    variant needs; the columns of the returned unit table say which units each one keeps:
    rate_dg   mean rate 50 to 500 ms after onset, gratings at contrast 0.8 (Methods; above 2 Hz)
    count_dg  mean spike count per 2 s trial (get_ccgjitter applies its threshold of 2 to this)
    rate_grey mean rate in the grey period
    """
    tic = time.time()
    url = s3_url(sess["asset_id"])
    f = h5py.File(remfile.File(url), "r")
    units = unit_table(f)
    units = units[(units.quality == "good") & units.area.isin(CORTEX)].reset_index(drop=True)
    inv = invalid_times(f)
    session = text(f["identifier"][()])
    spikes, _ = read_spikes(f, url, units, workers=16)
    gab = drop_invalid(intervals(f, "gabors_presentations", ["x_position", "y_position"]), inv)
    X = np.array([count_matrix(st, gab.start_time.values, np.array([0, 0.25]))[:, 0] for st in spikes]).T
    xs, ys = np.unique(gab.x_position), np.unique(gab.y_position)
    cat = np.searchsorted(ys, gab.y_position) * len(xs) + np.searchsorted(xs, gab.x_position)
    with ThreadPoolExecutor(4) as ex:
        ps = list(ex.map(lambda s: rf_pvalues(X, cat, s), seeds(claim)))
    for k, p in enumerate(ps):
        units[f"p_rf{k}"] = np.where(X.sum(0) < 10, np.nan, p)
    dg = grating_table(f, inv)
    dg = dg[np.isclose(dg.contrast, 0.8)]
    s0 = dg.start_time.values
    units["rate_dg"] = [count_matrix(st, s0, np.array([.05, .5])).mean() / .45 for st in spikes]
    units["count_dg"] = [count_matrix(st, s0, np.array([0, 2.])).mean() for st in spikes]
    sp = intervals(f, "spontaneous_presentations", [])
    k = np.argmax(sp.stop_time - sp.start_time)
    g0, g1 = sp.start_time[k], sp.stop_time[k]
    units["rate_grey"] = [(np.searchsorted(st, g1) - np.searchsorted(st, g0)) / (g1 - g0) for st in spikes]
    units["session"], units["subject"] = session, text(f["general/subject/subject_id"][()])
    res = {}

    def run(name, keep, trains, **kw):
        idx = np.where(keep)[0]
        i, j, off, z = ccg_peaks(trains(idx), **{k: (v[idx] if k == "rates" else v) for k, v in kw.items()})
        res[name] = pd.DataFrame({"i": idx[i], "j": idx[j], "offset": off, "z": z, "session": session})

    dirs = np.unique(dg.orientation)
    gr = lambda idx: [bin_trials([spikes[k] for k in idx], s0[dg.orientation.values == d]) for d in dirs]
    keep = (units.rate_dg > 2) | (units.count_dg > 2)
    run("gratings", keep, gr)
    run("gratings_one_rate", units.rate_dg > 2, gr, rates=units.count_dg.values / 2000)
    if spontaneous:
        keep = (units.rate_grey > 2) | (units.rate_dg > 2)
        run("grey", keep, lambda idx: [bin_trials([spikes[k] for k in idx], np.arange(g0, g1 - 2, 2.0))])
        run("grey_1s", units.rate_grey > 2,
            lambda idx: [bin_trials([spikes[k] for k in idx], np.arange(g0, g1 - 1, 1.0), 1000)], chunk=150)
    info = dict(session=session, units=len(units), above_2hz=int((units.rate_dg > 2).sum()),
                trials=len(dg), directions=len(dirs), grey_s=round(g1 - g0), seconds=round(time.time() - tic))
    if log:
        log(info)
    return units.drop(columns=["i0", "i1"]), res, info


# ---------------------------------------------------------------- sharp peaks by area

ORDER = ["VISp", "VISl", "VISrl", "VISal", "VISpm", "VISam"]   # anatomical order of the cortex


def keep_units(u, reading, seed=0):
    """The three unit filters the criterion of fig2-sharp-peak-pairs names."""
    if reading == "a":
        return u[f"p_rf{seed}"] < 0.01
    if reading == "b":
        return pd.Series(True, u.index)
    return (u.isi_violations < 0.5) & (u.amplitude_cutoff < 0.1) & (u.presence_ratio > 0.95)


def select_pairs(sessions, name, keep):
    """Peaks whose two units pass `keep` (a function of the unit table), with the units' areas, and the
    number of possible pairs of each session. `sessions` holds (units, results) of ccg_session."""
    out, possible = [], {}
    for u, res in sessions:
        k = np.asarray(keep(u), bool)
        p = res[name]
        p = p[k[p.i.values] & k[p.j.values]].copy()
        p["ai"], p["aj"] = u.area.values[p.i.values], u.area.values[p.j.values]
        out.append(p)
        possible[u.session.iloc[0]] = int(k.sum() * (k.sum() - 1) // 2)
    return pd.concat(out, ignore_index=True), pd.Series(possible)


def offsets(p, src, tgt, both=True):
    """Peak offsets from area `src` to area `tgt`, positive when the source leads. Within an area no unit
    is source or target, so each pair enters in both directions, as cell 4 of the paper's
    ccg_distribution_model_final.ipynb takes them; `both=False` takes each pair once, in file order."""
    if src == tgt:
        x = p.offset[(p.ai == src) & (p.aj == src)].values
        return np.r_[x, -x] if both else x
    return np.r_[p.offset[(p.ai == src) & (p.aj == tgt)].values, -p.offset[(p.ai == tgt) & (p.aj == src)].values]


def ds(x):
    """Directionality score (Methods): zero lags enter neither count."""
    a, b = np.sum(x > 0), np.sum(x < 0)
    return (a - b) / (a + b) if a + b else np.nan


def ds_matrix(p, order=ORDER, per_mouse=False, both=True):
    """DS with sources as rows and targets as columns, pooled over mice or averaged across them."""
    if per_mouse:
        m = [ds_matrix(q, order, both=both) for _, q in p.groupby("session")]
        with np.errstate(all="ignore"):
            n = np.isfinite(m).sum(0)
            return np.where(n > 0, np.nansum(m, 0) / np.maximum(n, 1), np.nan)
    return np.array([[ds(offsets(p, a, b, both)) for b in order] for a in order])


# The 21 pairs: source lower than or equal to the target, in the order the paper's notebook uses.
NB_ORDER = ["VISp", "VISrl", "VISl", "VISal", "VISpm", "VISam"]
PAIRS21 = [(NB_ORDER[i], NB_ORDER[j]) for i in range(6) for j in range(i, 6)]


def hierarchy_corr(value, diagonal=True):
    """Pearson and Spearman of value(source, target) with the target minus source hierarchy score over the
    21 pairs, or the 15 without the diagonal; pairs without a value are left out."""
    from scipy.stats import pearsonr, spearmanr
    pairs = [(a, b) for a, b in PAIRS21 if diagonal or a != b]
    y = np.array([value(a, b) for a, b in pairs], float)
    x = np.array([SCORE[b] - SCORE[a] for a, b in pairs])
    k = np.isfinite(y)
    r, q = pearsonr(x[k], y[k]), spearmanr(x[k], y[k])
    return dict(r=r[0], p=r[1], rho=q[0], p_rho=q[1], n=int(k.sum()))
