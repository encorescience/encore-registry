"""Load the recordings of FIGSHARE:6739514, version 1 (doi:10.6084/m9.figshare.6739514.v1).

The files are streamed from Figshare into memory and checked against the MD5 the archive lists.
Where each parameter comes from is said beside it.
"""
import hashlib
import io
import zipfile

import fsspec
import numpy as np
import pandas as pd
import pyreadstat
import requests
import scipy.io
from scipy.signal import find_peaks

ARTICLE, VERSION = "6739514", "1"
API = f"https://api.figshare.com/v2/articles/{ARTICLE}/versions/{VERSION}"
FS = 20000  # Hz: `fs` in every .mat file; Methods, In vivo electrophysiology ("sampled at 20 kHz")

# The visual stimulation seen in the traces (section "Visual stimulation" of the notebook): responses
# start 3 s into a 51 s recording and return every 4 s, which fits 12 gratings of 2 s with 2 s between.
# The files do not state it. It is an assumption of the resting-potential claim, reading (b).
FIRST_GRATING, PERIOD, GRATING = 3.0, 4.0, 2.0


def file_list():
    """The version's files, as the archive lists them."""
    reply = requests.get(API, timeout=60)
    reply.raise_for_status()
    return {f["name"]: f for f in reply.json()["files"]}


def read(files, name):
    """One file's bytes, streamed into memory, with its MD5 checked."""
    with fsspec.open(files[name]["download_url"], block_size=2**20) as f:
        data = f.read()
    if hashlib.md5(data).hexdigest() != files[name]["computed_md5"]:
        raise ValueError(f"{name}: MD5 differs from the archive's")
    return data


def recordings(zipped):
    """{'PV/06-08_12': trace} for every .mat file of one of the three zips."""
    out = {}
    with zipfile.ZipFile(io.BytesIO(zipped)) as z:
        for name in z.namelist():
            mat = scipy.io.loadmat(io.BytesIO(z.read(name)))
            if sorted(k for k in mat if not k.startswith("__")) != ["data", "fs"] or int(mat["fs"][0, 0]) != FS:
                raise ValueError(f"{name}: unexpected content")
            out[name.removesuffix(".mat")] = mat["data"][:, 0]
    return out


def sav(data):
    """An SPSS file as a table, and its column labels."""
    table, meta = pyreadstat.read_sav(io.BytesIO(data))
    return table, meta.column_names_to_labels


def spikes(x):
    """Sample indices of spike peaks: at least 45% of the way from the median to the maximum of the trace,
    with a prominence of 30% of that distance, 2 ms apart. A standard choice, relative to each trace
    because the recordings do not share a scale; the paper gives no threshold."""
    height = x.max() - np.median(x)
    return find_peaks(x, height=np.median(x) + 0.45 * height, prominence=0.3 * height, distance=40)[0]


def no_spike(x):
    """Mask of samples away from spikes: 2 ms before to 10 ms after each peak are left out (a standard
    choice; the notebook gives the result without it)."""
    keep = np.ones(len(x), bool)
    for i in spikes(x):
        keep[max(0, i - 40):i + 200] = False
    return keep


def has_schedule(x):
    """Whether a recording is long enough to hold the 51 s visual protocol."""
    return len(x) / FS >= FIRST_GRATING + 12 * PERIOD


def between_gratings(x, settle=0.0):
    """Mask of the first 3 s and of the periods between gratings, less `settle` seconds after each grating."""
    t = np.arange(len(x)) / FS
    return (t < FIRST_GRATING) | ((t - FIRST_GRATING) % PERIOD >= GRATING + settle)


def table_rows_in(ap, traces, tol=1e-6):
    """Where each spike of the authors' AP.sav is in the recordings: one row per match (row, recording, sample).

    The columns were worked out from the values, as nothing describes them beyond their labels. With p the
    peak, RT the time before it at which the authors put the threshold, and FT the time from it to the minimum
    of the next 3 ms, RR is (x[p] - x[p - RT]) / RT and FR is (x[p] - x[p + FT]) / RT. A match needs FT to be the
    time of that minimum and both rates to agree to `tol` in the files' units (rounding error only).
    """
    rt, ft = (np.round(ap[c].to_numpy() * FS / 1000).astype(int) for c in ("RT", "FT"))
    rise, fall = (ap[c].to_numpy() * ap.RT.to_numpy() for c in ("RR", "FR"))
    found = []
    for name, x in traces.items():
        p = np.flatnonzero((x[1:-1] >= x[:-2]) & (x[1:-1] >= x[2:])) + 1
        p = p[(p > 60) & (p < len(x) - 61) & (x[p] > np.median(x) + 0.2 * (x.max() - np.median(x)))]
        after = x[p[:, None] + np.arange(61)]
        drop = x[p] - after.min(1)
        order = np.argsort(drop)
        p, drop, low = p[order], drop[order], after.argmin(1)[order]
        first, last = np.searchsorted(drop, fall - tol), np.searchsorted(drop, fall + tol)
        for i in np.flatnonzero(last > first):
            for k in range(first[i], last[i]):
                if low[k] == ft[i] and abs(x[p[k]] - x[p[k] - rt[i]] - rise[i]) < tol:
                    found.append((i, name, p[k]))
    return pd.DataFrame(found, columns=["row", "recording", "sample"])


def locked_events(x):
    """Spike times, the interval at which spikes recur (1 to 8 s, 5 ms bins, a standard choice), and the times
    of the first spike of each event that recurs at it."""
    t = spikes(x) / FS
    lags = t[None] - t[:, None]
    lags = lags[(lags > 1) & (lags < 8)]
    h, edges = np.histogram(lags, np.arange(1, 8.001, 0.005))
    period = np.median(lags[np.abs(lags - edges[h.argmax()] - 0.0025) < 0.005])
    recur = np.array([u for u in t if np.any(np.abs(np.abs(t - u) - period) < 0.004)])
    return t, period, h, recur[np.r_[True, np.diff(recur) > 0.1]]


def per_grating(x):
    """For each of the 12 gratings: spikes in its 2 s, spikes in the 2 s before it, and the area of
    depolarization (mV s) above the mean of those 2 s, without spikes. Windows and measures from the Methods
    (Visual stimulation; Evaluation of effects), at the inferred grating times."""
    t, y, rows = spikes(x) / FS, np.where(no_spike(x), x, np.nan), []
    for k in range(12):
        a = FIRST_GRATING + k * PERIOD
        during, before = (y[int(u * FS):int((u + GRATING) * FS)] for u in (a, a - GRATING))
        rows.append({"spikes": ((t >= a) & (t < a + GRATING)).sum(), "spikes before": ((t >= a - GRATING) & (t < a)).sum(),
                     "area": GRATING * (np.nanmean(during) - np.nanmean(before))})
    return pd.DataFrame(rows)


def binned(x, n=200):
    """Means of n samples (200 is 10 ms)."""
    return x[:len(x) // n * n].reshape(-1, n).mean(1)


def circular_correlation(a, b):
    """Correlation of two equally long series at every circular shift; element 0 is no shift."""
    a, b = (a - a.mean()) / a.std(), (b - b.mean()) / b.std()
    return np.fft.irfft(np.fft.rfft(a) * np.conj(np.fft.rfft(b)), len(a)) / len(a)


def fold_ratio(b, period_bins):
    """Variance of the average cycle over total variance / cycles. With no locking this is 1 only when bins are
    independent. Slow fluctuations change it, so the notebook compares it with the ratio at other periods."""
    cycles = len(b) // period_bins
    folded = b[:cycles * period_bins].reshape(cycles, period_bins)
    return folded.mean(0).var() / folded.var() * cycles


def overview(traces):
    """One row per recording: length, spikes and levels, in the files' units."""
    rows = []
    for name, x in traces.items():
        s = spikes(x)
        rows.append({"recording": name, "seconds": len(x) / FS, "min": x.min(), "median": np.median(x),
                     "max": x.max(), "spikes": len(s), "spikes_per_s": len(s) / (len(x) / FS),
                     "spike_height": np.median(x[s]) - np.median(x)})
    return pd.DataFrame(rows).set_index("recording")
