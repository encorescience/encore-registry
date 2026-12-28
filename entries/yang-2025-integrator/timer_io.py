"""Streaming and unit selection for dandiset 001610 (Yang et al. 2025, lick-timing task).

Every NWB file is read by HTTP range requests and reduced while it loads: nothing is written to
disk. One `Session` holds one file (one area on one day).

Where the parameters come from
- Units (Methods, Spike sorting and cell-type classification): units with fewer than 75 trials
  excluded; ALM, spike width >= 0.5 ms and mean rate > 0.5 Hz; striatum, Allen CCF label
  "striatum", "caudoputamen" or "fundus of striatum" and mean rate > 0.1 Hz.
- Units with violated inter-spike intervals (Methods, same section): "we used quality metrics (described
  in Majumder et al. 68) to select single units ... For the single-session population analysis, units with
  violated inter-spike interval were included". Majumder et al. (doi:10.1101/2023.08.09.552699, PMC10441538,
  Extracellular recording analysis) keep units with a false positive rate below 0.15, estimated from the
  violations as in Hill et al. 2011. `single_units` applies this rule; the single-session analyses do not use it.
  Assumed: a refractory period of 2 ms and no censored period, which neither paper gives (1.5 and 2.5 ms are
  shown). The other metric of Majumder et al. (isolation of the spike features, AUC) needs waveform features
  that are not in the files.
- Trials (claims file, header): GoodTrials true and a cue time present, as in the paper's
  plotNWBdata.m. Spike times are relative to the trial, and that code aligns them by subtracting
  CueOnset.
- Trial range of a unit: from its first to its last trial with a spike, as in plotNWBdata.m.
- Mean rate: spikes over 14 s per trial, because every trial holds spikes from -7 to 7 s (checked in
  the notebook). A standard choice.
- Spike times are rounded to 1 ms on loading, a standard choice that cannot change a result.
"""
import json
import multiprocessing as mp
import time
import urllib.request
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile

DANDISET_ID = "001610"
DANDISET_VERSION = "0.251125.0504"
API = "https://api.dandiarchive.org/api"
STRIATUM = {"striatum", "caudoputamen", "fundus of striatum"}
T0, T1 = -3000, 5000  # kept window around the cue, ms


def list_assets():
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000&order=path"
    with urllib.request.urlopen(url) as r:
        return json.load(r)["results"]


def open_asset(asset_id):
    return h5py.File(remfile.File(f"{API}/assets/{asset_id}/download/"), "r")


def _s(b):
    return b.decode() if isinstance(b, bytes) else str(b)


def _scalar(f, k):
    v = f[k][()]
    return _s(v if np.ndim(v) == 0 else v[0])


class Session:
    """One file: `trials` (DataFrame), `units` (selected units), and their spikes around the cue.

    `t` holds spike times in ms from the cue, sorted by unit, trial and time; `ptr[u*ntr + k]` is
    where the spikes of unit u in trial k start."""

    def key(self):
        n = len(self.trials)
        rep = np.repeat(np.arange(len(self.ptr) - 1), np.diff(self.ptr))
        return rep.astype(np.int64) * 16384 + (self.t.astype(np.int64) - T0)

    def window(self, a, b):
        """Spike counts, units x trials, in [a, b) ms from the cue; a and b scalars or per trial."""
        n = len(self.trials)
        if not hasattr(self, "_key"):
            self._key = self.key()
        base = np.arange(len(self.units) * n, dtype=np.int64) * 16384
        ok = np.isfinite(np.broadcast_to(a, n) + np.broadcast_to(b, n))

        def edge(x):
            x = np.where(ok, np.broadcast_to(x, n).astype(float), 0)
            x = np.clip(np.round(x), T0, T1).astype(np.int64) - T0
            return np.searchsorted(self._key, base + np.tile(x, len(self.units)))
        c = (edge(b) - edge(a)).reshape(len(self.units), n).astype(np.float32)
        c[:, ~ok] = np.nan
        return c

    def binned(self, start, stop, width):
        """Counts, units x trials x bins, in bins of `width` ms from `start` to `stop`."""
        n, nb = len(self.trials), int((stop - start) // width)
        rep = np.repeat(np.arange(len(self.ptr) - 1), np.diff(self.ptr))
        m = (self.t >= start) & (self.t < start + nb * width)
        b = (self.t[m].astype(np.int64) - start) // width
        c = np.bincount(rep[m] * nb + b, minlength=len(self.units) * n * nb)
        return c.reshape(len(self.units), n, nb).astype(np.float32)


def subset(s, keep):
    """A copy of a session with only the units where `keep` is true."""
    n, r = len(s.trials), Session()
    r.__dict__.update({k: v for k, v in s.__dict__.items() if k != "_key"})
    counts = np.diff(s.ptr).reshape(len(s.units), n) if len(s.units) else np.zeros((0, n), int)
    r.units = s.units[keep].reset_index(drop=True)
    r.t = s.t[np.repeat(np.asarray(keep), counts.sum(1))]
    r.ptr = np.r_[0, np.cumsum(counts[np.asarray(keep)].ravel())]
    r.present = s.present[np.asarray(keep)]
    return r


def false_positive_rate(violations, n, duration, tau):
    """Hill et al. 2011: violations = 2 tau n^2 f (1 - f) / duration, solved for f; 1 where no f solves it."""
    x = violations * duration / (2 * tau * np.maximum(n, 1.0) ** 2)
    return np.where(x <= 0.25, (1 - np.sqrt(np.clip(1 - 4 * x, 0, None))) / 2, 1.0)


def single_units(sessions, tau="2", limit=0.15):
    """The sessions with only the units whose false positive rate is below `limit`."""
    return [subset(s, (s.units["fp_" + tau] < limit).values) if len(s.units) else s for s in sessions]


def shared_units(sessions):
    """Per ALM file, the units whose spike train is also in a striatal file: name -> boolean per selected unit."""
    st = {q for s in sessions if s.area == "STR" for q in s.all_units.signature[s.all_units.n_spikes >= 200]}
    return {s.name: s.units.signature.isin(st).values for s in sessions if s.area == "ALM"}


def drop_shared(sessions):
    """ALM files without the units that are also in a striatal file (see finding-striatal-units-in-alm-files)."""
    sh = shared_units(sessions)
    return [subset(s, ~sh[s.name]) if s.name in sh and sh[s.name].any() else s for s in sessions]


def read_session(asset, spikes=True):
    for attempt in range(5):
        try:
            return _read(asset, spikes)
        except OSError:
            if attempt == 4:
                raise
            time.sleep(2 + 3 * attempt)


def _read(asset, spikes):
    f = open_asset(asset["asset_id"])
    s = Session()
    s.path = asset["path"]
    s.name = s.path.split("ses-")[1][:-4]
    s.mouse = s.path.split("/")[0][4:]
    s.day = s.name.rsplit("-", 1)[0]
    s.area = "ALM" if s.name.endswith("ALM") else "STR"
    s.strain = _scalar(f, "general/subject/strain")
    s.experiment = _scalar(f, "general/experiment_description")
    s.stim_site = _scalar(f, "general/optogenetics/photostim/description")
    T = f["intervals/trials"]
    s.trials = pd.DataFrame({k: T[k][:] for k in T if isinstance(T[k], h5py.Dataset)})
    E = f["general/extracellular_ephys/electrodes"]
    keep = [k for k in ("cell_type", "ontology", "spike_width", "longISI_ratio",
                        "post_spike_suppression", "unit_name") if k in E]
    u = pd.DataFrame({k: ([_s(x) for x in E[k][:]] if E[k].dtype == object else E[k][:]) for k in keep})
    idx = np.r_[0, f["units/spike_times_index"][:].astype(np.int64)]
    u["n_spikes"] = np.diff(idx)
    s.all_units = u
    if not spikes:
        return s
    st, tr = f["units/spike_times"][:], f["units/trialsID"][:].astype(np.int64) - 1
    s.raw_range = (float(st.min()), float(st.max()), int(tr.min()) + 1, int(tr.max()) + 1)
    s.unsorted = float(np.mean([np.any(np.diff(st[a:b]) < 0) for a, b in zip(idx[:-1], idx[1:])]))
    s.coverage = np.histogram(st, np.arange(-7, 8))[0]
    first = np.array([tr[a:b].min() if b > a else 0 for a, b in zip(idx[:-1], idx[1:])])
    last = np.array([tr[a:b].max() if b > a else -1 for a, b in zip(idx[:-1], idx[1:])])
    u["first"], u["last"] = first, last
    u["n_trials"] = last - first + 1
    u["rate"] = u.n_spikes / (14.0 * u.n_trials.clip(lower=1))
    # fraction of intervals under 2 ms within a trial; a signature of each spike train (its first 200 spikes) and one of all
    # its spikes, for the checks
    isi, sig, full, viol = np.full(len(u), np.nan), [], [], np.zeros((len(u), 3))
    for i, (a, b) in enumerate(zip(idx[:-1], idx[1:])):
        x = np.sort(tr[a:b] * 100.0 + st[a:b])
        if b - a > 1:
            d = np.diff(x)
            isi[i] = np.mean(d[d < 50] < 0.002)
            viol[i] = [(d < q).sum() for q in (.0015, .002, .0025)]
        sig.append(hash(np.round(x[:200], 4).tobytes()) if b - a >= 200 else i)
        full.append(hash(np.round(x, 4).tobytes()) if b > a else i)
    u["isi_2ms"], u["signature"], u["full_train"] = isi, sig, full
    for j, (k, q) in enumerate((("1.5", .0015), ("2", .002), ("2.5", .0025))):
        u["fp_" + k] = false_positive_rate(viol[:, j], u.n_spikes.values, 14.0 * u.n_trials.clip(lower=1).values, q)
    s.lick_signature = hash(np.nan_to_num(s.trials.FirstLick.values[:200], nan=-1).round(4).tobytes())
    ok = u.n_trials >= 75
    if s.area == "ALM":
        ok &= (u.spike_width >= 0.5) & (u.rate > 0.5)
    else:
        ok &= u.ontology.str.lower().isin(STRIATUM) & (u.rate > 0.1)
    s.units = u[ok].reset_index(drop=True)
    s.units["session"], s.units["mouse"], s.units["day"] = s.name, s.mouse, s.day
    cue, n = s.trials.CueOnset.values, len(s.trials)
    T_all, K_all = [], []
    for j, i in enumerate(np.where(ok)[0]):
        a, b = idx[i], idx[i + 1]
        k = tr[a:b]
        t = np.round((st[a:b] - cue[k]) * 1000)
        m = (t >= T0) & (t < T1)          # trials without a cue time drop out here
        T_all.append(t[m].astype(np.int16))
        K_all.append(j * n + k[m])
    if T_all:
        t, k = np.concatenate(T_all), np.concatenate(K_all)
        o = np.lexsort((t, k))
        s.t = t[o]
        s.ptr = np.r_[0, np.cumsum(np.bincount(k, minlength=ok.sum() * n))]
    else:
        s.t, s.ptr = np.zeros(0, np.int16), np.zeros(1, np.int64)
    # which trials each unit was present in
    kk = np.arange(n)
    s.present = (kk >= s.units["first"].values[:, None]) & (kk <= s.units["last"].values[:, None])
    tab = s.trials
    s.trials = tab.assign(
        cue=(tab.GoodTrials == 1) & tab.CueOnset.notna() & ~tab.NoCue.astype(bool),
        nocue=(tab.GoodTrials == 1) & tab.CueOnset.notna() & tab.NoCue.astype(bool),
        lick=tab.FirstLick, stim=tab.PhotostimulationType.fillna(-1).astype(int))
    return s


def load_all(assets=None, workers=6, spikes=True):
    assets = list_assets() if assets is None else assets
    # forked, so that the hashes used as signatures agree between processes
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        return list(ex.map(read_session, assets, [spikes] * len(assets)))
