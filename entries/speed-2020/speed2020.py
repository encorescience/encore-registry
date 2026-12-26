"""Loading and measures for FIGSHARE:12568577, the data and code of Speed et al. (2020).

Speed, Del Rosario, Mikail & Haider (2020), Nature Communications 11, 505,
doi:10.1038/s41467-020-14355-4.

The dataset is one zip of processed MATLAB files, one folder per main figure, with the authors'
plotting scripts ("the deposited code" below). It is streamed into memory from the pinned version;
nothing is written to disk.

Where the parameters come from:

- LFP time base, -0.05 to 0.35 s in 1 ms steps, and microvolts: deposited code,
  F1/plot_Grating_Resps.m and F3/plot_LFP_Bar_Resps.m. The same scripts give the session average
  (all blocks and the three trials of a group stacked, then averaged).
- Trials 1 to 3 against 4 to 6: legends of Fig. 1g to 1j and 3b.
- LFP response, reading 1, early peak negativity. The paper gives no window. ASSUMPTION: 0 to 0.15 s,
  the only bound the paper gives for "early" ("short latency (<0.15 s)", Results, Enhancement of
  excitatory and inhibitory neuron responses; Fig. 3e). `window_sweep` shows other windows.
- LFP response, reading 2, mean from 0.075 to 0.15 s: legend of Supplementary Fig. 4c, as the claims
  file gives it.
- Spike profiles: 19 values at -0.1 to 0.35 s in 25 ms steps (F3/plotSpike_Bar_Resps.m), divided by
  0.025 to give spikes/s (same script). The last value is 0 in every row, as the last bin of MATLAB's
  histc is, so value i is taken as the count from t[i] to t[i] + 0.025 s. Early is 0 to 0.15 s and
  late 0.15 to 0.3 s (legend of Fig. 3e).
- Membrane potential: sample 1 is probe onset and samples are 1 ms (axis of Fig. 7c against the
  sample numbers plotted by F7/Fig7.m). The sample ranges in `vm_components` are those of Fig7.m.
- Behaviour: the arrays are trial position x mouse (the script's own comment, and every column has one
  total at all 15 positions, as whole blocks give). The rates over all trials, d' and the criterion are the
  formulas of F1/Fig1f.m. `fig1f_script` is that script line by line; it sums over the 15 rows, so the
  first index of its rates is a mouse, although it is plotted and tested as the trial number.
  `leave_one_out` is the same resampling with the sum taken over mice at each trial position.
"""

from __future__ import annotations

import functools
import hashlib
import io
import time
import zipfile

import fsspec
import numpy as np
import scipy.io as sio
from scipy import stats
from scipy.signal import welch

FIGSHARE_ID = "12568577"
VERSION = "1"
DOI = "10.35092/yhjc.12568577.v1"
FILE_ID = "23441993"
MD5 = "14c300e4e9aeeb8ed5dd4a645f4aa8b3"
URL = f"https://ndownloader.figshare.com/files/{FILE_ID}"

T_LFP = np.arange(-50, 351) / 1000          # s from stimulus onset
T_PUPIL_SPLIT = np.arange(-50, 401) / 1000  # s, F4/plot_Fig_4B.m
T_SPIKE = np.arange(-4, 15) * 0.025         # s, left edge of each 25 ms bin
PEAK_WINDOW = (0.0, 0.15)                   # assumption, see above
MEAN_WINDOW = (0.075, 0.15)                 # Supplementary Fig. 4c
EARLY, LATE = slice(4, 10), slice(10, 16)   # bins from 0 to 0.15 s and 0.15 to 0.3 s
CODE_WINDOW = slice(11, 18)                 # 12:18 in plotSpike_Bar_Resps.m, 0.175 to 0.35 s
FIRST, SECOND = (0, 1, 2), (3, 4, 5)        # trials 1 to 3 and 4 to 6


@functools.cache
def archive() -> zipfile.ZipFile:
    """The dataset's one file, in memory, checked against the MD5 the archive gives."""
    for attempt in range(4):
        try:
            with fsspec.open(URL, block_size=2**20) as f:
                raw = f.read()
            if hashlib.md5(raw).hexdigest() == MD5:
                return zipfile.ZipFile(io.BytesIO(raw))
            problem = "the MD5 does not match"
        except Exception as error:  # the archive's download link can fail for a moment
            problem = repr(error)
        time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"could not read {URL}: {problem}")


@functools.cache
def mat(name: str) -> dict:
    """The variables of one MATLAB file, such as mat("F1/behaviorData.mat")."""
    found = sio.loadmat(io.BytesIO(archive().read(f"Data_for_figshare/{name}")))
    return {k: v for k, v in found.items() if not k.startswith("__")}


def script(name: str) -> str:
    return archive().read(f"Data_for_figshare/{name}").decode("latin1")


# --- LFP ----------------------------------------------------------------------

@functools.cache
def lfp(name: str) -> tuple:
    """Per session an array of block row x trial position x time. NaN where there is no trial."""
    file = {"Grating": "F1/Grating_Resps_LFP_L4.mat", "Bar": "F3/Bar_Resps_LFP_L4.mat"}[name.split("_")[1]]
    cells, out = mat(file)[f"{name}_Resps"], []
    for j in range(cells.shape[1]):
        session = cells[0, j]
        a = np.full((session[0, 0].shape[0], session.shape[1], len(T_LFP)), np.nan)
        for k in range(session.shape[1]):
            if session[0, k].size:
                a[:, k] = session[0, k]
        out.append(a)
    return tuple(out)


def session_means(name: str, trials) -> np.ndarray:
    """Session x time: the mean over blocks and the given trial positions (deposited code)."""
    return np.array([np.nanmean(a[:, list(trials)].reshape(-1, a.shape[2]), axis=0) for a in lfp(name)])


def block_means(name: str, trials) -> np.ndarray:
    return np.array([np.nanmean(block[list(trials)], axis=0) for a in lfp(name) for block in a])


def peak(x, window=PEAK_WINDOW, t=T_LFP):
    """Size of the most negative value in the window, positive for a negative response."""
    x = np.atleast_2d(x)
    return -x[:, (t >= window[0] - 1e-9) & (t <= window[1] + 1e-9)].min(axis=1)


def mean_response(x, window=MEAN_WINDOW, t=T_LFP):
    """Minus the mean in the window, positive for a negative response."""
    x = np.atleast_2d(x)
    return -x[:, (t >= window[0] - 1e-9) & (t <= window[1] + 1e-9)].mean(axis=1)


MEASURES = {"peak 0-0.15 s": peak, "mean 0.075-0.15 s": mean_response}


def compare(before: np.ndarray, after: np.ndarray, measure) -> dict:
    """Two sets of paired responses: means, changes and tests, over rows that have both."""
    keep = np.isfinite(before[:, 0]) & np.isfinite(after[:, 0])
    a, b = measure(before[keep]), measure(after[keep])
    ga, gb = measure(before[keep].mean(axis=0))[0], measure(after[keep].mean(axis=0))[0]
    up = int((b > a).sum())
    return {"n": len(a), "before_uV": a.mean(), "after_uV": b.mean(),
            "change_of_mean_%": 100 * (b.mean() / a.mean() - 1), "mean_of_changes_%": 100 * np.mean(b / a - 1),
            "change_of_average_trace_%": 100 * (gb / ga - 1), "trace_before": ga, "trace_after": gb,
            "n_larger": up, "p_sign": stats.binomtest(up, len(a)).pvalue,
            "p_signedrank": stats.wilcoxon(a, b).pvalue, "p_ranksum": stats.ranksums(a, b).pvalue}


def window_sweep(before, after) -> list[dict]:
    """The peak measure in 49 windows, starting 0 to 0.06 s and ending 0.09 to 0.15 s."""
    rows = []
    for start in np.arange(0, 0.061, 0.01):
        for stop in np.arange(0.09, 0.151, 0.01):
            rows.append({"start": start, "stop": stop,
                         **compare(before, after, functools.partial(peak, window=(start, stop)))})
    return rows


# --- spikes -------------------------------------------------------------------

def spike_rates(cell_type: str, window: slice) -> dict:
    """Rate in the window for every row of FS or RS. i/o: detect inside/outside RF; e/l: trials 1 to 3/4 to 6."""
    return {k: v[:, window].mean(axis=1) / 0.025 for k, v in mat(f"F3/{cell_type}_RespProfs_Norm.mat").items()}


# --- behaviour ----------------------------------------------------------------

def behaviour() -> dict:
    """Counts, trial position x mouse."""
    names = {"hit": "allmTrialY", "nolick": "allmNoLickY", "late": "allmMissesY", "fa": "allmFAY"}
    return {k: mat("F1/behaviorData.mat")[v].astype(float) for k, v in names.items()}


def leave_one_out(x: np.ndarray) -> np.ndarray:
    """Sums over all mice but one, trial position x mouse left out."""
    return x.sum(axis=-1, keepdims=True) - x


def fig1f_script() -> dict:
    """Port of F1/Fig1f.m as written: 14 columns kept x 15 columns left out, summed over the rows.

    nchoosek(1:15,14) lists the kept columns with column 15 left out first and column 1 last. MATLAB's sum
    runs down the rows, which are trial positions, so entry k is one mouse pooled over all positions.
    """
    counts = behaviour()
    total = sum(counts.values()).sum(axis=0)
    kept = np.array([[c for c in range(15) if c != left] for left in range(14, -1, -1)])
    rate = lambda x: (x.sum(axis=0) / total)[kept].T
    hit, miss, fa = rate(counts["hit"]), rate(counts["late"] + counts["nolick"]), rate(counts["fa"])
    zh, zf = stats.norm.ppf(hit), stats.norm.ppf(fa)
    return {"hit": hit, "miss": miss, "false alarm": fa, "d'": zh - zf, "criterion": -(zh + zf) / 2, "column": kept.T + 1}


# --- membrane potential -------------------------------------------------------

def vm_rows(side: str) -> np.ndarray:
    """12 rows (6 neuron slots for black probes, then 6 for white) x time in ms, mean of 3 positions (Fig7.m)."""
    cells = mat("F7/VmData.mat")[side][0, 0]
    return np.vstack([np.nanmean(cells[k][0, j], axis=0) for k in ("bCorrect", "wCorrect") for j in range(6)])


def vm_components(inside: np.ndarray, outside: np.ndarray) -> dict:
    """Port of F7/Fig7.m: leave-one-row-out values of the tonic and transient components."""
    dc, tr, t_in, t_out, by_time = [], [], [], [], []
    for left in range(len(inside)):
        keep = np.arange(len(inside)) != left
        i, o = np.nanmean(inside[keep], axis=0), np.nanmean(outside[keep], axis=0)
        dc.append(i[4:75].mean() - o[4:75].mean())
        diff = (i - o)[99:200]
        tr.append((diff.max(), diff[:20].mean()))
        t_in.append((i[99:200] - i[99])[:50].max())
        t_out.append((o[99:200] - o[99])[:50].max())
        by_time.append(((i[99:200] - i[99])[:50], (o[99:200] - o[99])[:50]))
    tr, by_time = np.array(tr), np.array(by_time)
    # Fig7.m calls nanmax without a dimension in its last signrank, so that test runs over 50 time points.
    p_script = stats.wilcoxon(by_time[:, 0].max(axis=0), by_time[:, 1].max(axis=0)).pvalue
    return {"tonic": np.array(dc), "transient": tr[:, 0].mean() - tr[:, 1].mean(), "transient_sd": tr[:, 0].std(ddof=1),
            "transient_max": tr[:, 0], "peak_in": np.array(t_in), "peak_out": np.array(t_out), "p_script_peak": p_script}


def transient(diff: np.ndarray, start: int = 99) -> float:
    """The transient of Fig7.m on an inside minus outside trace: maximum in 101 ms minus the mean of its first 20 ms."""
    w = diff[start:start + 101]
    return w.max() - w[:20].mean()


# --- power --------------------------------------------------------------------

def band_power(x: np.ndarray, low: float, high: float, fs: float = 1000.0) -> float:
    """Integral of Welch's estimate with MATLAB pwelch's defaults: 8 segments, half overlap, Hamming, no detrending."""
    n = int(len(x) / 4.5)
    f, p = welch(x, fs, "hamming", n, n // 2, nfft=256, detrend=False)
    band = (f >= low) & (f <= high)
    return np.trapezoid(p[band], f[band])
