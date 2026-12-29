"""Loading for earlier_findings.ipynb, which checks findings of an earlier attempt on Li et al. (2015).

It reads CRCNS:alm-1 (unversioned; MATLAB files and NWB 1.0 files) and DANDI:000010, version
0.220126.1905, with the addresses and the listings of alm.py. Files are streamed and reduced while
they load; nothing is written to disk.

Parameters. A trial has light when its AOM input trace passes 1 V (traces without light stay below
0.05 V), and a pulse starts where the trace crosses half of its maximum; both are standard choices.
The lick trace is described by its median over the 0.2 s before the go cue and by the sign of its
largest departure from it in the 1 s after the cue, a standard choice to describe a trace.
"""
import io
import tarfile
from concurrent.futures import ProcessPoolExecutor

import fsspec
import numpy as np
import scipy.io as sio

import alm

FS = 10000  # Hz, sampling of the lick, AOM and laser power traces


def animals():
    """The mice of alm-1, from the names of its MATLAB archives."""
    return [k.split("_ANM")[1].split(".")[0] for k in alm.crcns_keys("alm-1/live/datafiles/data_structure_files/") if "_ANM" in k]


def _session(o, name):
    ids = np.atleast_1d(o.trialIds).astype(int)
    props = dict(zip([str(k) for k in o.trialPropertiesHash.keyNames], o.trialPropertiesHash.value))
    kind = dict(zip([str(k).strip() for k in o.trialTypeStr], np.atleast_2d(o.trialTypeMat).astype(bool)))
    start = np.asarray(o.trialStartTimes, float)
    pole_in, pole_out, cue, good, code = (np.asarray(props[k], float) for k in
                                          ("PoleInTime", "PoleOutTime", "CueTime", "GoodTrials", "PhotostimulationType"))
    v = np.atleast_1d(o.timeSeriesArrayHash.value)[0]
    col = {str(k): i for i, k in enumerate(v.idStr)}
    trial = np.asarray(v.trial).astype(int)
    seg = np.r_[0, np.flatnonzero(np.diff(trial)) + 1, len(trial)]
    where = {k: i for i, k in enumerate(ids)}
    rows = [dict(session=name, mouse=name[3:9], good=good[i] == 1, code=code[i], correct=bool(kind["HitR"][i] | kind["HitL"][i]), early=bool(kind["LickEarly"][i]),
                 sample=pole_out[i] - pole_in[i], delay=cue[i] - pole_out[i], pole_in=pole_in[i], pole_out=pole_out[i], cue=cue[i],
                 pulses=0, onset=np.nan, width_ms=np.nan, power=np.nan, lick_base=np.nan, lick_sign=np.nan, lick_size=np.nan)
            for i in range(len(ids))]
    for a, b in zip(seg[:-1], seg[1:]):
        i = where.get(int(trial[a]))
        if i is None:
            continue
        r, t0 = rows[i], float(v.time[a]) - start[i]
        x = v.valueMatrix[a:b, col["aom_input_trace"]]
        r["power"] = float(v.valueMatrix[a:b, col["laser_power"]].max())
        if x.max() > 1:
            d = np.diff((x > x.max() / 2).astype(np.int8), prepend=0, append=0)
            on, off = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
            r.update(pulses=len(on), onset=t0 + on[0] / FS, width_ms=float(np.median(off - on)) / FS * 1e3)
        k = (cue[i] - t0) * FS
        if np.isfinite(k) and 2000 <= k <= b - a - FS:
            k = int(k)
            y = v.valueMatrix[a:b, col["lick_trace"]]
            base = float(np.median(y[k - 2000:k]))
            dev = y[k:k + FS] - base
            top = float(dev[np.abs(dev).argmax()])
            r.update(lick_base=base, lick_sign=np.sign(top), lick_size=abs(top))
    units = []
    for j, u in enumerate(np.atleast_1d(o.eventSeriesHash.value)):
        t = np.atleast_1d(u.eventTimes).astype(float)
        known = np.isin(np.atleast_1d(u.eventTrials).astype(int), ids)
        units.append(dict(session=name, unit=j + 1, spikes=len(t), back=int((np.diff(t) < 0).sum()),
                          beyond_table=int((~known).sum()), back_without_them=int((np.diff(t[known]) < 0).sum())))
    return rows, units


def load_mat(animal):
    """Trials and units of one mouse, from its MATLAB files in alm-1."""
    trials, units = [], []
    with fsspec.open(alm.BUCKET + alm.MAT.format(f"ANM{animal}"), block_size=2 ** 24).open() as f:
        with tarfile.open(fileobj=f, mode="r|gz") as tf:
            for m in tf:
                if m.isfile() and m.name.endswith(".mat"):
                    b = io.BytesIO(tf.extractfile(m).read())
                    o = sio.loadmat(b, squeeze_me=True, struct_as_record=False)["obj"]
                    del b
                    r, u = _session(o, m.name.split("data_structure_")[-1][:-4])
                    trials += r
                    units += u
                    del o
    return trials, units


def load_nwb1(key):
    """What an alm-1 NWB file says of light and of performing trials."""
    f = alm.open_nwb(alm.BUCKET + key)
    e = f["epochs"]
    tags = [[x.decode() for x in e[k]["tags"][()]] for k in e if k.startswith("trial_")]
    out = dict(session=key.split("data_structure_")[1][:-4], tags=tags, lick=dict(f["acquisition/timeseries/lick_trace"].attrs),
               light=[k for k in f["stimulus/presentation"] if k.startswith("photostimulus")])
    f.close()
    return out


def load_dandi(asset):
    """Spike order, epoch lengths, marks of light and stored traces of one DANDI session."""
    f = alm.open_nwb(alm.dandi_url(asset[1]))
    ev = f["acquisition/BehavioralEvents"]
    t, end = f["units/spike_times"][()], f["units/spike_times_index"][()]
    back = [int((np.diff(x) < 0).sum()) for x in np.split(t, end[:-1])]
    out = dict(session=asset[0].split("/")[1].split("_behavior")[0], back=back, acquisition=sorted(f["acquisition"]),
               events=sorted(ev), columns=sorted(f["intervals/trials"]), n=len(f["intervals/trials/start_time"]),
               restarts=int((np.diff(f["intervals/trials/start_time"][()]) < 0).sum()),
               sample=ev["sample/timestamps"][()], delay=ev["delay/timestamps"][()], go=ev["go/timestamps"][()],
               light=len(ev["photostim_start_time/timestamps"]) if "photostim_start_time" in ev else 0)
    f.close()
    return out


def load_many(fn, items, workers):
    """Results of fn over items, in worker processes, trying a dropped connection again."""
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(alm.retry, [fn] * len(items), items))
