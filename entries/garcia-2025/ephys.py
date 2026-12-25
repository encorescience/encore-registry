"""Reading and measures for the linear-probe recordings of Garcia et al. (2025): DANDI:001419, 001420, 001421."""
import re

import numpy as np
from scipy import ndimage as ndi

import garcia

DIVISIONS = ("MGv", "MGd", "MGm", "BIC", "SG", "MZMG")


def _text(v):
    return v.decode() if isinstance(v, bytes) else v


def _load(job):
    import h5py
    import remfile
    d, a = job
    for k in range(4):
        try:
            f = h5py.File(remfile.File(garcia.asset_url(a)), "r")
            break
        except Exception as e:
            err = e
    else:
        raise err
    e, u, t = f["general/extracellular_ephys/electrodes"], f["units"], f["intervals/trials"]
    r = dict(dandiset=d, path=a["path"], subject=a["path"].split("/")[0][4:],
             session=(re.search(r"ses-([A-Za-z0-9]+)", a["path"]) or [0, ""])[1],
             description=_text(f["general/subject/description"][()]), device=list(f["general/devices"])[0],
             electrode_columns=[c for c in e if c != "id"], label=np.array([_text(v).strip() for v in e["location"][:]]),
             y=e["y"][:], waveform=u["waveforms"][:].T.astype(float), channel=u["electrodes"][:],
             quality=np.array([_text(v) for v in u["quality"][:]]),
             spikes=np.split(u["spike_times"][:], u["spike_times_index"][:][:-1]), trial=t["start_time"][:])
    r["images"] = sorted(k for k in f["acquisition"] if "istolog" in k) if "acquisition" in f else []
    if "processing/CSDAnalysis" in f:
        c = f["processing/CSDAnalysis/CSDtrace"]
        r.update(csd=c["data"][:].astype(np.float32), rate=float(c["starting_time"].attrs["rate"]),
                 csd_unit=_text(c["data"].attrs["unit"]))
        s = "stimulus/presentation/StimulusEvent/timestamps"
        r["stimulus"] = f[s][:] if s in f else None
    return r


def recordings(d):
    """The whole of every NWB file but its continuous traces, in memory."""
    jobs = [(d, a) for a in garcia.assets(d) if a["path"].endswith(".nwb")]
    return garcia.parallel(_load, jobs, 10)


# --- current source density (001419) ------------------------------------------
def area(r):
    """The area recorded, from the subject description; electrode labels of some A2 recordings say A1."""
    return re.match(r"\s*(A[12])", r["description"])[1]


def sound(r):
    return re.match(r"clicks|tones", r["session"])[0]


def layer_csd(r):
    """CSD as channel by time and the layer of each row. Neuropixels files have one CSD row per depth, that is one
    for every two electrodes ordered by depth."""
    c = r["csd"] if r["csd"].shape[0] < r["csd"].shape[1] else r["csd"].T
    layer = np.array([v[2:] for v in r["label"]])
    if len(c) != len(layer):
        layer = layer[np.argsort(r["y"], kind="stable")][::2][:len(c)]
    return c, layer


def sink(r, layer, fraction=1., earliest=0., run=0., onset=.05):
    """Sink of a layer: minus the CSD averaged over its channels (the upper `fraction` of them). Its latency is the
    first time after sound onset above 3 SD of the 50 ms before it (Methods), looked for from `earliest` ms and up to
    50 ms, staying above for `run` ms; and its mean above baseline in the 5 ms after that (Methods, preference index).
    """
    c, lay = layer_csd(r)
    i = np.where(lay == layer)[0]
    i = i[:max(1, int(round(len(i) * fraction)))]
    x, fs, a = -c[i].mean(0), r["rate"], int(onset * r["rate"])
    base = x[:a]
    up = (x[a:a + int(.05 * fs)] - base.mean()) / base.std() > 3
    up[:int(earliest * fs / 1e3)] = False
    if run:
        w = int(run * fs / 1e3)
        up = np.array([up[k:k + w].all() for k in range(len(up) - w)])
    j = np.where(up)[0]
    if not len(j):
        return np.nan, np.nan
    return j[0] / fs * 1e3, x[a + j[0]:a + j[0] + int(.005 * fs)].mean() - base.mean()


# --- spike waveforms (001421) -------------------------------------------------
def waveforms(R, fs=20.):
    """Per Kilosort unit: division, quality, the z-scored waveform smoothed over 5 samples (Methods) and its
    peak-trough interval in ms."""
    W = np.concatenate([r["waveform"] for r in R])
    D = np.concatenate([r["label"][r["channel"]] for r in R])
    Q = np.concatenate([r["quality"] for r in R])
    S = ndi.uniform_filter1d(W, 5, axis=1)
    Z = (S - S.mean(1, keepdims=True)) / S.std(1, keepdims=True)
    t = S.argmin(1)
    return D, Q, Z, np.array([s[k:].argmax() for s, k in zip(S, t)]) / fs


def elbow(inertia):
    """Number of clusters at the elbow: the point farthest below the line from the first to the last value."""
    y = (np.array(inertia) - inertia[-1]) / (inertia[0] - inertia[-1])
    return int(np.argmin(y + np.linspace(0, 1, len(y)))) + 1


def split_threshold(a, b, grid=np.arange(.1, 1.5, .025)):
    """The interval that best separates two clusters (fewest misplaced units, each cluster weighing the same)."""
    err = [(a > t).mean() + (b <= t).mean() for t in grid]
    best = np.where(np.isclose(err, min(err)))[0]
    return grid[best].mean(), min(err) / 2


def channels(R):
    """Per channel with a division label: spike amplitude, the peak-to-peak waveform averaged over its units weighted
    by their spikes, and the largest; and the spontaneous rate, from the whole-second spike times before the first
    click and from 2 s after the last one."""
    out = []
    for r in R:
        first, last = np.floor(r["trial"][0]), np.ceil(r["trial"][-1]) + 2
        end = max(s.max() for s in r["spikes"] if len(s))
        seconds = first + max(0, end - last)
        for c, l in enumerate(r["label"]):
            if not l:
                continue
            u = np.where(r["channel"] == c)[0]
            n = np.array([len(r["spikes"][i]) for i in u])
            a = np.array([np.ptp(r["waveform"][i]) for i in u])
            quiet = sum(((r["spikes"][i] < first) | (r["spikes"][i] > last)).sum() for i in u)
            out.append(dict(subject=r["subject"], division=l, units=len(u), rate=quiet / seconds, seconds=seconds,
                            amplitude=np.average(a, weights=n + 1) if len(u) else np.nan,
                            largest=a.max() if len(u) else np.nan))
    return out


def csd_words(a):
    """The words of a file that describe its CSD."""
    import h5py
    import remfile
    c = h5py.File(remfile.File(garcia.asset_url(a)), "r")["processing/CSDAnalysis/CSDtrace"]
    return {k: _text(c.attrs[k]) for k in ("description", "comments") if k in c.attrs}
