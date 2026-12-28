"""Load dandiset 001054 (Connolly et al. 2024) and find its stimulation blocks from their artifacts.

The files hold raw traces only: no seizure marks, no stimulation times, no setting names. Everything
here is inferred from the stimulation artifact.

Where the parameters come from
- Contacts chan33 to chan56. Consistent with the paper (Methods, Surgery: two electrodes of 12
  contacts). The files do not say which channel is which contact. The assumption is supported by the
  artifact, which is large on all 24, and no result needs the order of the contacts.
- Pulses per second of each setting, from Methods, Stimulation paradigms: Full ADMES is 12 programs in
  1/7 s (84 per s, 11.9 ms apart), Ring ADMES 4 programs in 1/7 s (28 per s, 35.7 ms), Wide Ring and
  Dual Ring 2 programs in 1/31 s (62 per s, 16.1 ms).
- A block of 20 min of stimulation, 5 s on and 5 s off, with 10 min before and after, from Methods,
  Seizure experiments. The files show a train every 10.5 s, so 10.5 s is used to find the blocks (the
  notebook prints the scan of periods).
- Conventions of this attempt, not from the paper: the 5 min window, the 0.5 cut on the periodic
  share, the 15 min minimum length, the 0.7 cut on the autocorrelation
  and the 10% margin on a pulse interval. The notebook shows how the counts change with the cuts.
"""
import hashlib
import json
import time
import urllib.request
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime

import h5py
import numpy as np
import remfile

DANDISET_ID = "001054"
DANDISET_VERSION = "0.240701.1903"
API = f"https://api.dandiarchive.org/api/dandisets/{DANDISET_ID}/versions/"
RATE = 2000                                             # Hz, checked against every file in the notebook
CONTACTS = [f"chan{i}" for i in range(33, 57)]
DETECT = [f"chan{i}" for i in (33, 34, 39, 40, 45, 46, 51, 52)]     # the contacts present in every file
PERIOD = 10.5                                           # s, from one train to the next
SETTING_MS = {"7 Hz Full ADMES": 1000 / 84, "31 Hz Wide or Dual Ring": 1000 / 62, "7 Hz Ring ADMES": 1000 / 28}


def get_json(url):
    with urllib.request.urlopen(url) as r:
        return json.load(r)


def list_assets(version=DANDISET_VERSION):
    """Path, size, S3 address and blob of every file of a version, from the DANDI API."""
    url, out = f"{API}{version}/assets/?page_size=1000&metadata=true", []
    while url:
        page = get_json(url)
        out += page["results"]
        url = page["next"]
    return sorted(({"path": a["path"], "size": a["size"], "blob": a["blob"],
                    "url": next(u for u in a["metadata"]["contentUrl"] if "s3" in u)} for a in out),
                  key=lambda a: a["path"])


def session_of(path):
    return path.split("_ses-")[1].split("_")[0]


def open_file(asset):
    return h5py.File(remfile.File(asset["url"]), "r")


def retry(func, asset, tries=3):
    for k in range(tries):
        try:
            return func(asset)
        except OSError:
            if k == tries - 1:
                raise
            time.sleep(5)


def parallel(func, assets, workers=8):
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(retry, [func] * len(assets), assets))


def series_names(f):
    """A few files split the recording into numbered series; in time order."""
    return sorted(f["acquisition"], key=lambda s: int(s.replace("ElectricalSeries", "") or 0))


def survey(asset):
    """Everything a file holds besides the cached schema: dataset names, scalars, shapes, channels."""
    with open_file(asset) as f:
        names = []
        f.visititems(lambda n, o: names.append(n) if isinstance(o, h5py.Dataset)
                     and not n.startswith("specifications") else None)
        el = f["general/extracellular_ephys/electrodes"]
        text = {n: f[n][()].decode() for n in names if f[n].shape == () and f[n].dtype.kind == "O"}
        series = [f["acquisition"][s] for s in series_names(f)]
        factor = [s["data"].attrs["conversion"] * s["channel_conversion"][:] if "channel_conversion" in s
                  else np.array([s["data"].attrs["conversion"]]) for s in series]
        return {"path": asset["path"], "session": session_of(asset["path"]), "names": names, "text": text,
                "subject": text["general/subject/subject_id"], "sex": text["general/subject/sex"],
                "age": text["general/subject/age"], "start": text["session_start_time"],
                "n_series": len(series), "samples": sum(s["data"].shape[0] for s in series),
                "rates": sorted({float(s["starting_time"].attrs["rate"]) for s in series}),
                "unit": sorted({s["data"].attrs["unit"] for s in series}),
                "microvolt_per_count": sorted({round(float(x) * 1e6, 3) for y in factor for x in y}),
                "channels": [c.decode() for c in el["channel_name"][:]],
                "locations": sorted({x.decode() for x in el["location"][:]}),
                "groups": sorted({x.decode() for x in el["group_name"][:]})}


def middle_chunk(asset):
    """Start time, number of samples and a hash of the stored bytes of a chunk in the middle of a file."""
    with open_file(asset) as f:
        names = series_names(f)
        d = f["acquisition"][names[0]]["data"]
        row = (d.shape[0] // d.chunks[0] // 2) * d.chunks[0]
        return (f["session_start_time"][()].decode(), sum(f["acquisition"][s]["data"].shape[0] for s in names),
                hashlib.md5(d.id.read_direct_chunk((row, 0))[1]).hexdigest())


def reduce_file(asset):
    """One value per second (line length: mean absolute step between samples, median of 8 contacts) and the
    times of stimulation pulses (steps above 1000 counts, 250 microvolts, in the median contact)."""
    with open_file(asset) as f:
        channels = [c.decode() for c in f["general/extracellular_ephys/electrodes/channel_name"][:]]
        use = [channels.index(c) for c in DETECT]
        seconds, pulses, end = [], [], 0.0
        for s in series_names(f):
            data, n = f["acquisition"][s]["data"], f["acquisition"][s]["data"].shape[0]
            if n < RATE:                                # fragments under 1 s between lost packets
                continue
            start = max(float(f["acquisition"][s]["starting_time"][()]), end)   # one draft file restarts at 0
            end = start + n / RATE
            for i in range(0, n, data.chunks[0]):
                step = np.abs(np.diff(data[i:min(i + data.chunks[0], n)][:, use].astype(np.int32), axis=0))
                big = np.flatnonzero(np.median(step, axis=1) > 1000)
                if len(big):
                    pulses.append(start + (i + big[np.r_[True, np.diff(big) > 6]]) / RATE)
                k = len(step) // RATE
                if k:
                    level = np.median(step[:k * RATE].reshape(k, RATE, -1).mean(1), axis=1)
                    seconds.append(np.c_[start + i / RATE + np.arange(k), level])
        return {"path": asset["path"], "session": session_of(asset["path"]), "url": asset["url"],
                "start": f["session_start_time"][()].decode(), "minutes": end / 60,
                "level": np.concatenate(seconds) if seconds else np.zeros((0, 2)),
                "pulses": np.concatenate(pulses) if pulses else np.zeros(0)}


def periodic_share(level, period=PERIOD, window=300, step=30):
    """Share of the variance of log line length at one period, in sliding windows: (window start, share)."""
    out = []
    if len(level) < window:
        return np.zeros((0, 2))
    t, y = level[:, 0], np.log(level[:, 1] + 1)
    for a in np.arange(0, t[-1] - window + 2, step):
        m = (t >= a) & (t < a + window)
        if m.sum() < 0.8 * window:
            continue
        z = y[m] - np.polyval(np.polyfit(t[m] - a, y[m], 3), t[m] - a)
        out.append((a, 2 * abs(np.mean(z * np.exp(-2j * np.pi * t[m] / period))) ** 2 / (z.var() + 1e-9)))
    return np.array(out).reshape(-1, 2)


def find_blocks(rec, cut=0.5, min_minutes=15, window=300):
    """Stretches of intermittent stimulation: consecutive windows above the cut, at least min_minutes long.
    Start and end are those of the first and last train (over 60 pulses in 5 s) inside the stretch, when pulses
    are found there."""
    share = periodic_share(rec["level"])
    ok = np.flatnonzero(share[:, 1] > cut)
    blocks = []
    for run in np.split(ok, np.flatnonzero(np.diff(ok) > 4) + 1) if len(ok) else []:
        a, b = share[run[0], 0], share[run[-1], 0] + window
        if (b - a) / 60 < min_minutes:
            continue
        p = rec["pulses"][(rec["pulses"] >= a) & (rec["pulses"] <= b)]
        ahead = np.searchsorted(p, p + 5) - np.arange(len(p))          # pulses in the 5 s after each, and before
        behind = np.arange(len(p)) - np.searchsorted(p, p - 5)
        first, last = (p[ahead > 60][0], p[behind > 60][-1]) if (ahead > 60).any() and len(p) > 1000 else (a, b)
        blocks.append({"session": rec["session"], "start_min": first / 60, "end_min": last / 60,
                       "stim_min": (last - first) / 60, "share": float(np.median(share[run, 1])),
                       "middle_s": (a + b) / 2, "url": rec["url"], "path": rec["path"]})
    return blocks


def snippet(block):
    """4 s of a train near the middle of a block: autocorrelation of the artifact, and its contact profile."""
    with open_file(block) as f:
        channels = [c.decode() for c in f["general/extracellular_ephys/electrodes/channel_name"][:]]
        name = max(f["acquisition"], key=lambda s: f["acquisition"][s]["data"].shape[0])
        i = int(block["middle_s"] * RATE)
        x = f["acquisition"][name]["data"][i:i + 21 * RATE][:, [channels.index(c) for c in CONTACTS if c in channels]]
    step = np.abs(np.diff(x.astype(np.int32), axis=0))
    s = np.minimum(np.median(step, axis=1), 8000)
    n = 4 * RATE
    o = np.convolve(s, np.ones(n), "valid")[::200].argmax() * 200
    z = s[o:o + n] - s[o:o + n].mean()
    ac = np.correlate(z, z, "full")[n - 1:] / z.dot(z)
    profile = np.median(step[o:o + 124 * 64].reshape(124, 64, -1).max(1), axis=0)     # largest step per 32 ms
    return ac, profile, x[o:o + n]


def shortest_interval(ac, cut=0.7):
    """Shortest lag (ms, from 4 ms) that is a local peak of the autocorrelation above the cut."""
    lag = np.arange(8, 200)
    hit = [k for k in lag if ac[k] > cut and ac[k] >= ac[k - 1] and ac[k] >= ac[k + 1]]
    return hit[0] * 1000 / RATE if hit else np.nan


def setting_of(interval_ms):
    """The paper's setting whose pulse interval is within 10% of the one measured."""
    return next((k for k, ms in SETTING_MS.items() if abs(interval_ms - ms) < 0.1 * ms), "none of the four")


def coverage(block, recs, minutes=10):
    """Minutes recorded in the 10 min before and the 10 min after a block, over all files of that day."""
    clock = lambda r: datetime.fromisoformat(r["start"]).timestamp() / 60
    here = next(r for r in recs if r["path"] == block["path"])
    a, b = clock(here) + block["start_min"], clock(here) + block["end_min"]
    got = lambda lo, hi: sum(max(0, min(hi, clock(r) + r["minutes"]) - max(lo, clock(r))) for r in recs
                             if r["session"][:10] == block["session"][:10])
    return got(a - minutes, a), got(b, b + minutes)
