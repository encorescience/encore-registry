"""Loading and measures for dandiset 000217 (Findley et al. 2021, eLife 10:e58523).

The dandiset holds, per session file, a trial table (`intervals/trials`, columns `level`,
`side`, `chosen`, `start_time`, `stop_time`) and, in 122 of 1121 files, the thermistor sniff
signal (`acquisition/sniff_signal`). It holds no tracking. Files are streamed from the archive
with remfile and h5py; nothing is written to disk.

Where parameters come from:

- Codes of `level`: 0 = 100:0, 1 = 80:20, 2 = 60:40, 3 = 0:0, from the paper's code
  (behavioral_assay/"FMOS Protocol -Data Key.txt", "Condition"), as the claims file gives it.
  For the thresholding experiment 1 = 90:30, 2 = 30:10, 3 = 0:0, from the paper's code
  (analysis/data visualization/Fig2S2B-thresholding_first_session.py, `conc_list`), repository
  https://github.com/Smear-Lab/Olfactory_Search at a53d1c7af85a24aa0586c1c3a8cd88e1a64963b9.
- `chosen`: 1 = correct, 0 = incorrect (Data Key, "Response"). The notebook checks this against
  the longer inter-trial interval after errors (Methods, "Arena and task structure": ITI 4 s
  after a correct trial, 10 s after an incorrect one).
- Sampling rate of the sniff signal: 800 Hz. The file's `rate` attribute is 0.00125, which is
  the sample period; the notebook shows that 800 Hz makes the signal span the trials.
- Inhalation and exhalation times: peaks and troughs of the signal after a 25 ms moving average
  (Methods, "Data analysis"). Peaks are inhalation onsets in the main reading (claims file,
  opening comment); `polarity=-1` gives the opposite reading. The Methods give no threshold for
  a peak; a peak must have a prominence of at least `prom` times the session's interquartile
  range of the smoothed signal (assumption: without one, quantization steps of the 25 ms
  average give spurious extrema; the notebook shows prom = 0, 0.1 and 0.3).
- Sniffs shorter than the 5th or longer than the 95th percentile of durations are excluded
  (Methods, "Data analysis"); the pool of the percentiles is open (claims file) and is a
  parameter of `exclude_percentiles`.
- Session and trial exclusions of Figure 2 (Methods, "Figure 2"): sessions under 80 trials or
  under 60% correct on 80:20 (90:30 for the thresholding experiment) and trials over 10 s.
"""
import re
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
from scipy import signal as sps

DANDISET = "000217"
VERSION = "0.220125.2004"
API = "https://api.dandiarchive.org/api"
SNIFF_FS = 800.0  # Hz; see module docstring
LEVEL_NAMES = {0: "100:0", 1: "80:20", 2: "60:40", 3: "0:0"}
THRESH_NAMES = {1: "90:30", 2: "30:10", 3: "0:0"}


def _get(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.loads(r.read())


def list_assets():
    """All assets of the pinned version, as dicts with path, size and asset_id."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        page = _get(url)
        out += page["results"]
        url = page["next"]
    return out


def s3_url(asset_id):
    """The S3 address an asset's download redirects to."""
    req = urllib.request.Request(f"{API}/assets/{asset_id}/download/", method="HEAD")

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None

    opener = urllib.request.build_opener(NoRedirect)
    try:
        opener.open(req, timeout=60)
    except urllib.error.HTTPError as e:
        if e.code in (301, 302, 303, 307, 308):
            return e.headers["Location"]
        raise
    raise RuntimeError("no redirect for asset " + asset_id)


def open_h5(asset_id):
    return h5py.File(remfile.File(s3_url(asset_id)), "r")


def _read_meta(asset):
    for attempt in range(4):
        try:
            f = open_h5(asset["asset_id"])
            desc = f["session_description"][()].decode()
            typ, mouse, ses = re.match(
                r"Experiment type: (.*?), Mouse (\d+), Session (\S+)", desc).groups()
            t = f["intervals/trials"]
            tr = {c: t[c][:] for c in ["level", "side", "chosen", "start_time", "stop_time"]}
            paths = []
            f.visititems(lambda n, o: paths.append(n) if isinstance(o, h5py.Dataset)
                         and not n.startswith("specifications") else None)
            col_desc = {c: str(t[c].attrs.get("description", "")) for c in tr}
            d = dict(path=asset["path"], asset_id=asset["asset_id"], size=asset["size"],
                     type=typ, mouse=mouse, session=int(ses), identifier=f["identifier"][()].decode(),
                     start=f["session_start_time"][()].decode(), trials=tr,
                     datasets=sorted(paths), col_desc=col_desc, description=desc,
                     has_sniff="acquisition/sniff_signal" in f)
            if d["has_sniff"]:
                s = f["acquisition/sniff_signal"]
                d["sniff_n"] = int(s["data"].shape[0])
                d["sniff_rate_attr"] = float(s["starting_time"].attrs["rate"])
                d["sniff_unit"] = str(s["data"].attrs.get("unit"))
                d["sniff_t0"] = float(s["starting_time"][()])
            f.close()
            return d
        except Exception as e:  # network errors: retry, then fail loudly
            err = e
    raise RuntimeError(f"could not read {asset['path']}: {err!r}")


def survey(assets, workers=16):
    """Read every file's description and trial table (not the sniff signal)."""
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(_read_meta, assets))


def trials_frame(meta):
    """The trial table of one file as a DataFrame, rows with NaN in every column dropped."""
    df = pd.DataFrame(meta["trials"])
    df = df.dropna(how="all", subset=["level", "side", "chosen"]).copy()
    df["duration"] = df["stop_time"] - df["start_time"]
    return df.reset_index(drop=True)


def table_signature(meta):
    tr = meta["trials"]
    return hash((np.round(np.nan_to_num(tr["start_time"]), 4).tobytes(),
                 np.nan_to_num(tr["level"]).tobytes()))


def load_sniff(asset_id):
    f = open_h5(asset_id)
    x = f["acquisition/sniff_signal/data"][:].astype(np.float32)
    f.close()
    return x


def smooth(x, ms=25.0, fs=SNIFF_FS):
    """Moving average over `ms` milliseconds (Methods, "Data analysis": 25 ms window)."""
    n = int(round(ms * fs / 1000.0))
    return np.convolve(x, np.ones(n, dtype=np.float32) / n, mode="same")


def detect_sniffs(x, polarity=1, prom=0.1, fs=SNIFF_FS):
    """Inhalation onsets and the following exhalation onsets, in seconds.

    Peaks of the smoothed signal (times polarity) are inhalation onsets; the trough that
    follows each is the exhalation onset. `prom` is the minimum prominence in units of the
    interquartile range of the smoothed signal (assumption; see module docstring).
    Returns arrays inh (n,), exh (n,) where exh[i] is the first trough after inh[i] and before
    inh[i+1] (NaN when there is none).
    """
    s = smooth(x, fs=fs) * polarity
    iqr = np.subtract(*np.percentile(s, [75, 25]))
    p = prom * iqr if prom > 0 else None
    pk, _ = sps.find_peaks(s, prominence=p)
    tr, _ = sps.find_peaks(-s, prominence=p)
    inh = pk / fs
    exh = np.full(len(pk), np.nan)
    j = np.searchsorted(tr, pk)
    ok = j < len(tr)
    nxt = np.append(pk[1:], np.iinfo(np.int64).max)
    ok &= np.where(ok, tr[np.minimum(j, len(tr) - 1)] < nxt, False)
    exh[ok] = tr[j[ok]] / fs
    return inh, exh


def sniff_table(inh, exh):
    """One row per sniff: onset, sniff duration (to next onset), inhalation duration."""
    return pd.DataFrame({"onset": inh[:-1], "sniff_dur": np.diff(inh),
                         "inh_dur": exh[:-1] - inh[:-1]})


def label_epochs(onsets, trials):
    """'trial' for onsets between a trial's start and stop, 'iti' between a stop and the next
    start (Figure 3A legend; claims file fig3bc), '' otherwise."""
    st = trials["start_time"].to_numpy()
    sp = trials["stop_time"].to_numpy()
    lab = np.full(len(onsets), "", dtype=object)
    k = np.searchsorted(st, onsets, side="right") - 1
    valid = k >= 0
    kk = np.where(valid, k, 0)
    in_trial = valid & (onsets < sp[kk])
    lab[in_trial] = "trial"
    nxt = np.append(st[1:], np.inf)
    in_iti = valid & (onsets >= sp[kk]) & (onsets < nxt[kk]) & np.isfinite(nxt[kk])
    lab[in_iti] = "iti"
    return lab


def peri_event_rate(inh, events, lo=-2.0, hi=4.0, bin_s=0.05):
    """Mean inhalation rate (Hz) in bins around events."""
    edges = np.arange(lo, hi + bin_s / 2, bin_s)
    counts = np.zeros(len(edges) - 1)
    for e in events:
        counts += np.histogram(inh - e, edges)[0]
    return edges[:-1] + bin_s / 2, counts / (len(events) * bin_s)


def alignment_score(inh, starts, rng, n_shift=200, lo=-2.0, hi=4.0, bin_s=0.05):
    """How strongly sniffing is locked to the trial starts, against shifted starts.

    The statistic is the standard deviation across bins of the peri-start inhalation rate. The
    null shifts all starts by one random offset of 30 to 300 s (either sign, wrapped within the
    recording), keeping their spacing. Returns the statistic, the z-score against the null and
    the fraction of shifts at or above it.
    """
    dur = inh[-1]
    def stat(ev):
        return peri_event_rate(inh, ev, lo, hi, bin_s)[1].std()
    real = stat(starts)
    null = []
    for _ in range(n_shift):
        off = rng.uniform(30, 300) * rng.choice([-1, 1])
        ev = np.mod(starts + off, dur)
        ev = ev[(ev > -lo) & (ev < dur - hi)]
        null.append(stat(ev))
    null = np.array(null)
    return real, (real - null.mean()) / null.std(), float((null >= real).mean())


def exclude_percentiles(df, by, col="sniff_dur", lo=5, hi=95):
    """Drop sniffs whose duration is below the 5th or above the 95th percentile within each
    group of `by` (a column name, a list, or None for all sniffs pooled)."""
    if by is None:
        q = df[col].quantile([lo / 100, hi / 100])
        return df[(df[col] >= q.iloc[0]) & (df[col] <= q.iloc[1])]
    g = df.groupby(by)[col]
    a = g.transform(lambda v: v.quantile(lo / 100))
    b = g.transform(lambda v: v.quantile(hi / 100))
    return df[(df[col] >= a) & (df[col] <= b)]


def session_filter(df, criterion_level, min_trials=80, min_perf=0.6):
    """Methods, Figure 2: keep a session with at least 80 trials and at least 60% correct on
    the criterion level (80:20, or 90:30 for the thresholding experiment)."""
    if len(df) < min_trials:
        return False
    sub = df[df["level"] == criterion_level]
    return len(sub) > 0 and sub["chosen"].mean() >= min_perf
