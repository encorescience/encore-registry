"""Loading the recordings of Li, Chen, Guo, Gerfen & Svoboda (2015) from its three deposits.

- DANDI:000010, version 0.220126.1905: electrophysiology and imaging, NWB 2.
- CRCNS:alm-1: electrophysiology, the NWB 1.0 files under alm-1/live/datafiles/nwb_files.
- CRCNS:alm-2: imaging, the MATLAB files in alm-2/live/datafiles.tar.gz.

Everything is streamed and reduced while it loads; nothing is written to disk.

Where parameters come from
--------------------------
"the authors' script" is the MATLAB code that ships inside alm-1 (live/matlab_scripts/analyses_scripts)
and alm-2 (live/analysis_scripts). The claims file allows an author to use it to settle a detail the
paper leaves open. Each function names the script it follows.
"""
import collections
import io
import json
import re
import tarfile
import time
import urllib.request
import zlib
from concurrent.futures import ProcessPoolExecutor

import fsspec
import h5py
import numpy as np
import remfile
import scipy.io as sio

DANDISET, VERSION = "000010", "0.220126.1905"
CRCNS_VERSION = "unversioned"  # CRCNS does not version alm-1 and alm-2; the notebook prints the MD5 sums
API = "https://api.dandiarchive.org/api"
BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/"
NWB1 = "alm-1/live/datafiles/nwb_files/"
FS = 10000.0  # Hz, sampling of the lick and laser traces (checked in _trace_starts)


def retry(fn, *a, n=4):
    """Call fn again after a dropped connection."""
    for i in range(n):
        try:
            return fn(*a)
        except Exception:
            if i == n - 1:
                raise
            time.sleep(3 * (i + 1))


# ---------------------------------------------------------------- listings
def dandi_assets():
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    res = json.load(urllib.request.urlopen(url))["results"]
    return sorted((a["path"], a["asset_id"]) for a in res)


def dandi_count(version):
    """Number of files DANDI lists for a version of the dandiset."""
    url = f"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=1"
    return json.load(urllib.request.urlopen(url))["count"]


def crcns_keys(prefix):
    xml = urllib.request.urlopen(f"{BUCKET}?list-type=2&prefix={prefix}").read().decode()
    return sorted(k for k in re.findall(r"<Key>(.*?)</Key>", xml) if not k.endswith("/"))


def crcns_md5(dataset):
    txt = urllib.request.urlopen(f"{BUCKET}{dataset}/live/checksums.md5").read().decode()
    return dict(reversed(line.split(None, 1)) for line in txt.splitlines() if line.strip())


def open_nwb(url):
    return h5py.File(remfile.File(url), "r")


def dandi_url(asset_id):
    return f"{API}/assets/{asset_id}/download/"


# ---------------------------------------------------------------- electrophysiology
# A session is a dict:
#   name, mouse
#   right  instructed lick right (pole posterior), left, hit, err, nolick, early, good   bool, per trial
#   stim   0 no light, 1 light on PT axons, 2 light on IT axons, 9 other light (not to be analysed)
#   start, pole_in, pole_out, cue   s, session time, per trial
#   units  list of dict(t spike times in s, trial index of each spike, types, wave mean waveform, chan)

def _pulses(row):
    """Onsets (s from trace start), widths (s) and peak of the light pulses in one trial's power trace."""
    peak = float(row.max())
    if peak < 1.0:  # mW; the traces of trials without light stay below 0.1
        return np.zeros(0), np.zeros(0), peak
    d = np.diff((row > 0.3 * peak).astype(np.int8), prepend=0, append=0)
    on, off = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
    return on / FS, (off - on) / FS, peak


def load_crcns_ephys(key, traces=True):
    f = open_nwb(BUCKET + key)
    name = key.split("data_structure_")[1][:-4]
    s = dict(name=name, mouse=name[3:9])
    rows = [r.decode() for r in f["analysis/trial_type_string"][()]]
    mat = dict(zip(rows, f["analysis/trial_type_mat"][()].astype(bool)))
    start = f["analysis/trial_start_times"][()].astype(float)
    n = len(start)
    s["right"] = mat["HitR"] | mat["ErrR"] | mat["NoLickR"]
    s["left"] = mat["HitL"] | mat["ErrL"] | mat["NoLickL"]
    s["hit"], s["err"] = mat["HitR"] | mat["HitL"], mat["ErrR"] | mat["ErrL"]
    s["nolick"], s["early"] = mat["NoLickR"] | mat["NoLickL"], mat["LickEarly"]
    s["stimrow"] = mat["StimTrials"]
    s["start"] = start
    for k, p in (("pole_in", "pole_in"), ("pole_out", "pole_out"), ("cue", "auditory_cue")):
        s[k] = f[f"stimulus/presentation/{p}/timestamps"][()]
    tags, t0 = [], np.full(n, np.nan)
    for i in range(n):
        e = f[f"epochs/trial_{i + 1:03d}"]
        tags.append([x.decode() for x in e["tags"][()]])
        t0[i] = e["start_time"][()]
    s["start"] = t0
    s["good"] = np.array(["Good trial" in t for t in tags])
    code = {"non-stimulation trial": 0, "PT axonal stimulation": 1, "IT axonal stimulation": 2}
    s["stim"] = np.array([next((code[x] for x in t if x in code), 9) for t in tags])
    s["tags"] = collections.Counter(x for t in tags for x in t)
    s["genotype"] = f["general/subject/genotype"][()].decode()
    s["notes"] = f["general/notes"][()].decode()
    s["site"] = {k: f["general/optogenetics"][k]["location"][()].decode()
                 for k in f["general/optogenetics"]} if "general/optogenetics" in f else {}
    u = f["processing/extracellular_units"]
    types = {}
    for x in u["UnitTimes/cell_types"][()]:
        a, b = x.decode().split(" - ", 1) if " - " in x.decode() else (x.decode(), "")
        types[a.strip()] = [y.strip() for y in b.split(" and ")]
    s["units"] = []
    for k in sorted(x for x in u["UnitTimes"] if re.fullmatch(r"unit_\d+", x)):
        g, w = u["UnitTimes"][k], u["EventWaveform"][k]
        s["units"].append(dict(
            t=g["times"][()], trial=g["trial_ids"][()].astype(int) - 1, types=types.get(k, []),
            wave=w["data"][()].mean(0), chan=float(np.median(w["electrode_idx"][()]))))
    if traces:
        _add_traces(f, s)
    f.close()
    return s


def _trace_starts(f, path, n_guess=50000):
    """First time stamp of each trial's trace, and its length in samples."""
    d = f[path + "/timestamps"]
    head = d[:4 * n_guess]
    gaps = np.flatnonzero(np.abs(np.diff(head) - 1 / FS) > 5e-6)
    m = int(gaps[0]) + 1
    assert len(d) % m == 0, (len(d), m)
    t = d[()].reshape(-1, m)
    assert np.allclose(t[:, -1] - t[:, 0], (m - 1) / FS, atol=1e-3)
    return t[:, 0].copy(), m


def _add_traces(f, s, window=(-1.0, 1.0)):
    """Light pulses of every trial, and the lick (photodiode) trace at 1 kHz around the go cue."""
    p = "acquisition/timeseries/lick_trace"
    n = len(s["start"])
    s["lick"] = np.full((n, int(round((window[1] - window[0]) * 1000))), np.nan, "f4")
    s["pulse_on"], s["pulse_width"] = [np.zeros(0)] * n, [np.zeros(0)] * n
    s["power"] = np.full(n, np.nan)
    if p not in f:
        return
    t0, m = _trace_starts(f, p)
    idx = np.abs(s["start"][None] - t0[:, None]).argmin(1)
    ok = np.abs(s["start"][idx] - t0) < 0.05
    s["trace_unmatched"], s["trace_len"], s["n_traces"] = int((~ok).sum()), m / FS, len(t0)
    x = f[p + "/data"][()].reshape(-1, m)
    for j, i in enumerate(idx):
        if ok[j] and np.isfinite(s["cue"][i]):
            a = int(round((s["cue"][i] - t0[j] + window[0]) * FS))
            b = a + s["lick"].shape[1] * 10
            if a >= 0 and b <= m:
                s["lick"][i] = x[j, a:b].reshape(-1, 10).mean(1)
    del x
    q = [k for k in f["stimulus/presentation"] if k.startswith("photostimulus")]
    s["n_photostimulus"] = len(q)
    for k in q:
        d = f[f"stimulus/presentation/{k}/data"]
        if d.shape[0] != len(t0) * m:
            s["photostimulus_mismatch"] = d.shape
            continue
        x = d[()].reshape(-1, m)
        for j, i in enumerate(idx):
            if ok[j]:
                on, w, pk = _pulses(x[j])
                if not np.isfinite(s["power"][i]) or pk > s["power"][i]:
                    s["pulse_on"][i], s["pulse_width"][i], s["power"][i] = on + t0[j], w, pk
        del x


def load_dandi_ephys(asset, traces=False):
    path, aid = asset
    f = open_nwb(dandi_url(aid))
    txt = lambda d: np.array([x.decode() if isinstance(x, bytes) else str(x) for x in d[()]])
    t = f["intervals/trials"]
    s = dict(name=path.split("/")[1].split("_behavior")[0], mouse=path[4:10],
             identifier=f["identifier"][()].decode())
    ins, out = txt(t["trial_instruction"]), txt(t["outcome"])
    s["right"], s["left"] = ins == "right", ins == "left"
    s["hit"], s["err"], s["nolick"] = out == "hit", out == "miss", out == "ignore"
    s["good"] = out != "non-performing"
    s["early"] = txt(t["early_lick"]) == "early"
    s["start"], s["stop"] = t["start_time"][()], t["stop_time"][()]
    n = len(ins)
    ev = f["acquisition/BehavioralEvents"]
    order = np.argsort(s["start"], kind="stable")  # two sessions restart their clock half way

    def trial_of(x):
        return order[np.searchsorted(s["start"][order], x, side="right") - 1]

    s["clock_restarts"] = int((np.diff(s["start"]) < 0).sum())
    for k, e in (("pole_in", "sample"), ("pole_out", "delay"), ("cue", "go")):
        s[k] = np.full(n, np.nan)
        x = ev[e]["timestamps"][()]
        s[k][trial_of(x)] = x
    s["stim"] = np.zeros(n, int)
    s["light_on"], s["light_off"] = np.full(n, np.nan), np.full(n, np.nan)
    if "photostim_start_time" in ev:
        g = ev["photostim_start_time"]
        i = trial_of(g["timestamps"][()])
        s["stim"][i] = 1
        s["light_on"][i] = g["timestamps"][()]
        s["light_off"][i] = ev["photostim_stop_time/timestamps"][()]
    s["stim_series"] = list(f["stimulus/presentation"])
    s["ogen_sites"] = list(f["general/optogenetics"]) if "general/optogenetics" in f else []
    s["genotype"] = f["general/subject/genotype"][()].decode()
    u = f["units"]
    end = u["spike_times_index"][()]
    st = u["spike_times"][()]
    wave, ct, ql = u["waveform_mean"][()], txt(u["cell_type"]), txt(u["quality"])
    el = u["electrodes"][()]
    oi, oe = u["obs_intervals"][()], u["obs_intervals_index"][()]
    s["units"] = []
    for k in range(len(end)):
        a = st[end[k - 1] if k else 0:end[k]]
        i = trial_of(a)
        o = oi[oe[k - 1] if k else 0:oe[k]]
        s["units"].append(dict(t=a, trial=i, types=[ct[k]], wave=wave[k], chan=float(el[k]),
                               quality=ql[k], obs=(o[0, 0], o[-1, 1], len(o)) if len(o) else None))
    f.close()
    return s


def _job(a):
    fn, x, kw = a
    return retry(lambda: fn(x, **kw))


def load_many(fn, items, workers=4, **kw):
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_job, [(fn, x, kw) for x in items]))


MAT = "alm-1/live/datafiles/data_structure_files/data_structure_{}.tar.gz"
NO_LASER_TRACE = ("ANM218453", "ANM218457", "ANM218693", "ANM210861", "ANM210862", "ANM210863")


def load_mat_light(animal):
    """Light pulses and photostimulation codes from the MATLAB files of one mouse.

    For the six mice above the alm-1 NWB files have no light trace, and codes 3 to 5 of
    PhotostimulationType read "discard". The MATLAB files have both."""
    f = fsspec.open(BUCKET + MAT.format(animal), block_size=2 ** 24).open()
    out = {}
    with tarfile.open(fileobj=f, mode="r|gz") as tf:
        for m in tf:
            if not m.isfile():
                continue
            b = io.BytesIO(tf.extractfile(m).read())
            o = sio.loadmat(b, squeeze_me=True, struct_as_record=False)["obj"]
            del b
            v = np.atleast_1d(o.timeSeriesArrayHash.value)[0]
            h = [np.asarray(x, float) for x in o.trialPropertiesHash.value]
            tr, ids = np.asarray(v.trial).astype(int), np.asarray(o.trialIds).astype(int)
            seg = np.r_[0, np.flatnonzero(np.diff(tr)) + 1, len(tr)]
            n = len(ids)
            on, width = [np.zeros(0)] * n, [np.zeros(0)] * n
            volts, power, has = np.full(n, np.nan), np.full(n, np.nan), np.zeros(n, bool)
            pos = {k: i for i, k in enumerate(ids)}
            for a, e in zip(seg[:-1], seg[1:]):
                i = pos.get(int(tr[a]))
                if i is None:
                    continue
                x = v.valueMatrix[a:e, 1]  # aom_input_trace, volts; below 0.05 without light
                has[i], volts[i] = True, x.max()
                power[i] = v.valueMatrix[a:e, 2].max()
                if x.max() > 0.2:
                    d = np.diff((x > 0.3 * x.max()).astype(np.int8), prepend=0, append=0)
                    p, q = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
                    on[i], width[i] = p / FS + float(v.time[a]), (q - p) / FS
            out[m.name.split("data_structure_")[-1][:-4]] = dict(
                pulse_on=on, pulse_width=width, volts=volts, power=power, has=has,
                code=h[4], good=h[3] == 1, pole_in=h[0], cue=h[2],
                start=np.asarray(o.trialStartTimes, float))
            del o, v
    return out


# ---------------------------------------------------------------- imaging
# A field of view is a dict:
#   name, mouse, depth (um, NaN when the copy does not give it), ct cell label,
#   xy      ROI centre in pixels, image row then column in both copies (the pixel lists of alm-2 are MATLAB indices)
#   A       cells x trials x frames, F - 0.7 neuropil, frames LEAD before to TAIL after the cue frame
#   f0_start  cells x trials, the same signal averaged over the 0.5 s before the trial start
#   mf, mn  mean fluorescence of the ROI and of its neuropil over the session
#   right, left, hit, err, nolick, performing  per trial; start, pole_in, pole_out, cue in s
LEAD, TAIL = 60, 46
R_NEUROPIL = 0.7  # Methods, Calcium imaging data analyses, "with r = 0.7"


def _align(o):
    f = o.pop("F").astype("f8") - R_NEUROPIL * o["N"].astype("f8")
    o["mf"], o["mn"] = o.pop("Fmean"), o.pop("N").mean(1)
    t, T = o["t"], f.shape[1]
    frame = np.array([np.abs(t - c).argmin() for c in o["cue"]])
    idx = np.clip(frame[:, None] + np.arange(-LEAD, TAIL + 1)[None], 0, T - 1)
    o["A"] = f[:, idx].astype("f4")
    o["f0_start"] = np.array([f[:, max(0, i - 7):max(i, 1)].mean(1) for i in
                              np.searchsorted(t, o["start"])]).T  # 7 frames = 0.47 s at 14.84 Hz
    o["rate"] = 1 / np.median(np.diff(t))
    return o


def load_crcns_ophys(_=None):
    """All fields of view of alm-2, from one pass over datafiles.tar.gz."""
    f = fsspec.open(BUCKET + "alm-2/live/datafiles.tar.gz", block_size=2 ** 24).open()
    out, meta = [], {}
    with tarfile.open(fileobj=f, mode="r|gz") as tf:
        for m in tf:
            if not re.search(r"/(data|meta)_an", m.name):
                continue
            x = sio.loadmat(io.BytesIO(tf.extractfile(m).read()), squeeze_me=True, struct_as_record=False)
            key = re.search(r"/(?:data|meta)_(.*)\.mat", m.name).group(1)
            if "/meta_" in m.name:
                y = x["meta_data"]
                meta[key] = dict(animal=y.animalID, strain=str(y.animalStrain), gene=str(y.animalGeneModification))
                continue
            o = x["obj"]
            roi, neu = o.timeSeriesArrayHash.value
            pin, pout, cue = [np.asarray(v, float) for v in o.trialPropertiesHash.value]
            st = np.asarray(o.trialStartTimes, float)
            mat = {k: np.asarray(o.trialTypeMat)[i].astype(bool) for i, k in enumerate(o.trialTypeStr)}
            px = [np.atleast_1d(p).astype(int) - 1 for p in roi.pixel_list]
            d = dict(name=key, mouse=key[:5], depth=float(roi.depth),
                     ct=np.array([c if isinstance(c, str) else "" for c in roi.cellType]),
                     xy=np.array([[(p % 512).mean(), (p // 512).mean()] for p in px]),  # image row, column
                     npix=np.array([len(p) for p in px]), F=roi.valueMatrix, N=neu.valueMatrix, Fmean=roi.valueMatrix.mean(1), t=roi.time,
                     start=st, pole_in=st + pin, pole_out=st + pout, cue=st + cue,
                     right=mat["HitR"] | mat["ErrR"] | mat["NoLickR"],
                     left=mat["HitL"] | mat["ErrL"] | mat["NoLickL"],
                     hit=mat["HitR"] | mat["HitL"], err=mat["ErrR"] | mat["ErrL"],
                     nolick=mat["NoLickR"] | mat["NoLickL"], trial_info=[str(k) for k in (*o.trialTypeStr, *o.trialPropertiesHash.keyNames)], first=roi.valueMatrix[:, 0].copy())
            out.append(_align(d))
    for d in out:
        d["meta"] = meta.get(d["name"])
    return sorted(out, key=lambda d: d["name"])


def load_dandi_ophys(asset):
    path, aid = asset
    f = open_nwb(dandi_url(aid))
    txt = lambda d: np.array([x.decode() if isinstance(x, bytes) else str(x) for x in d[()]])
    t = f["intervals/trials"]
    ins, out = txt(t["trial_instruction"]), txt(t["outcome"])
    ev = f["processing/behavior/BehavioralEvents"]
    fl = f["processing/ophys/Fluorescence"]
    ps = f["processing/ophys/ImageSegmentation/PlaneSegmentation"]
    F, N = fl["RoiResponseSeries/data"][()].T, fl["NeuropilResponseSeries/data"][()].T
    s0 = fl["RoiResponseSeries/starting_time"]
    xy = []
    for k in range(F.shape[0]):
        a, b = np.nonzero(ps["image_mask"][k])
        xy.append([a.mean(), b.mean()])
    d = dict(name=path.split("/")[1].split("_behavior")[0], mouse=path[4:10], depth=np.nan,
             ct=txt(ps["cell_type"]), xy=np.array(xy), F=F, N=N, Fmean=F.mean(1),
             t=s0[()] + np.arange(F.shape[1]) / s0.attrs["rate"], included=ps["included"][()],
             start=t["start_time"][()], pole_in=ev["sample/timestamps"][()],
             pole_out=ev["delay/timestamps"][()], cue=ev["go/timestamps"][()],
             right=ins == "right", left=ins == "left", hit=out == "hit", err=out == "miss",
             nolick=out == "ignore", light="general/optogenetics" in f or len(f["stimulus/presentation"]) > 0, first=F[:, 0].copy())
    f.close()
    return _align(d)


RAW = "alm-2/live/raw_images/"


def raw_zoom(key):
    """Zoom factor of the microscope in the header of the first two raw images of one imaging day.
    Returns the day as in the field names (an019_2013_08_15), the image names and the zoom factors."""
    f = fsspec.open(BUCKET + key, block_size=2 ** 22).open()
    names, zoom = [], []
    with tarfile.open(fileobj=f, mode="r|gz") as tf:
        for m in tf:
            if m.isfile() and m.name.endswith(".tif"):
                head = tf.extractfile(m).read(200000)
                zoom.append(float(re.search(rb"SI4\.scanZoomFactor = ([\d.]+)", head).group(1)))
                names.append(m.name.split("/")[-1])
                if len(names) == 2:
                    break
    return key[len(RAW):-7].replace("/", "_"), names, zoom


def um_per_pixel(zoom):
    """The scanned width goes as 1/zoom. The paper gives fields of 400 or 600 um and 512 pixels; the
    highest zoom, 2.5, is taken as 400 um, which makes 2 and 1.6 500 and 625 um. A factor common to all
    fields changes no test."""
    return 1000 / zoom / 512


def script_lines(key, numbers):
    """Lines of one of the authors' scripts, by number."""
    txt = urllib.request.urlopen(BUCKET + key).read().decode("latin1").replace("\r", "").split("\n")
    return [(i, txt[i - 1].strip()) for i in numbers]


# ---------------------------------------------------------------- imaging measures
RATE = 14.84  # Hz, checked in the notebook ("15 Hz" in the Methods)
SAMPLE_ON = -2.6  # s from the go cue


def frames(a, b):
    """Columns of A whose time from the cue frame is in [a, b) seconds."""
    k = np.arange(-LEAD, TAIL + 1)
    return np.flatnonzero((k / RATE >= a - 1e-9) & (k / RATE < b - 1e-9))


def kruskal_p(X):
    """Kruskal-Wallis p over the last axis (groups); X is cells x repeats x groups. Ties corrected."""
    from scipy.stats import chi2, rankdata
    c, r, g = X.shape
    N = r * g
    R = rankdata(X.reshape(c, N), axis=1)
    H = 12 / (N * (N + 1)) * (R.reshape(c, r, g).sum(1) ** 2 / r).sum(1) - 3 * (N + 1)
    S = np.sort(R, axis=1)
    ties = np.zeros(c)
    for i in np.flatnonzero((np.diff(S, axis=1) == 0).any(1)):
        n = np.unique(S[i], return_counts=True)[1].astype(float)
        ties[i] = (n ** 3 - n).sum()
    return chi2.sf(H / (1 - ties / (N ** 3 - N)), g - 1)


def ranksum_p(X, Y):
    """Wilcoxon rank sum p along axis 1. Exact for small samples by MATLAB's rule, as the authors'
    script calls MATLAB's ranksum; normal approximation with continuity correction otherwise."""
    from scipy.stats import mannwhitneyu
    small = min(X.shape[1], Y.shape[1]) < 10 and X.shape[1] + Y.shape[1] < 20
    return mannwhitneyu(X, Y, axis=1, method="exact" if small else "asymptotic").pvalue


# Response epoch, start of the task bins, F0. "script" is the authors' fcn_analyzeROI.m: frames
# -45 to 45 around the cue frame, F0 the first six of them, Kruskal-Wallis over 18 bins of the first
# 90 frames, response the mean of frames 7 to 90.
RESPONSE = {"r1": 1.3, "r2": 1.5, "r3": 3.0}
TRIAL_START = -3.18  # s from the cue, the usual start of the trial record (0.58 s before the sample)


def imaging_cells(fov, trials="correct", resp="r3", bins="i", f0="s2", script=False):
    """Per cell of one field of view: task p (right, left), selectivity p, contra minus ipsi dF/F.

    Returns a dict of arrays: task (min p of the two trial types), sel_a, d_a (reading a, the three
    epochs together), sel_b (smallest p of the three epochs), d_b (difference in the epoch where it is largest)."""
    ok = fov["hit"] if trials == "correct" else (fov["hit"] | fov["err"])
    A = fov["A"].astype("f8")
    if script:
        z = LEAD - 45
        F0, task_cols = A[:, :, z:z + 6].mean(2), np.arange(z, z + 90)
        epochs = [np.arange(z + 6, z + 90)]
    else:
        end = RESPONSE[resp]
        F0 = fov["f0_start"] if f0 == "s1" else A[:, :, frames(SAMPLE_ON - 0.5, SAMPLE_ON)].mean(2)
        a = SAMPLE_ON if bins == "i" else TRIAL_START
        c = frames(a, end)
        task_cols = c[:len(c) // 5 * 5]
        d = np.nanmedian(fov["pole_out"] - fov["cue"])
        epochs = [frames(SAMPLE_ON, end), frames(SAMPLE_ON, d), frames(d, 0), frames(0, end)]
    P, M = [], []
    for side in ("right", "left"):
        g = ok & fov[side]
        x = A[:, g]
        P.append(kruskal_p(x[:, :, task_cols].reshape(len(x), g.sum(), -1, 5).mean(3)))
        # The script tests fluorescence, not dF/F; the ranking across bins is taken on F as it does.
        M.append([(x[:, :, e].mean(2) - F0[:, g]) / F0[:, g] for e in epochs])
    out = dict(task=np.minimum(*P))
    diff = np.array([a.mean(1) - b.mean(1) for a, b in zip(*M)])
    p = np.array([ranksum_p(a, b) for a, b in zip(*M)])
    out["sel_a"], out["d_a"] = p[0], diff[0]
    if not script:
        out["sel_b"] = p[1:].min(0)
        k = np.abs(diff[1:]).argmax(0)
        out["d_b"] = np.take_along_axis(diff[1:], k[None], 0)[0]
    return out


def neighbour_stats(xy, typ, cand):
    """typ: +1 contra, -1 ipsi, 0 other. cand: the cells among which the nearest neighbour is sought.
    Returns, for the typed cells, the index of the nearest candidate and the distance matrix."""
    t = np.flatnonzero(typ)
    D = np.hypot(*(xy[t][:, None] - xy[None]).transpose(2, 0, 1))
    D[np.arange(len(t)), t] = np.inf
    D[:, ~cand] = np.inf
    return t, D


def shuffle_same_type(fields, rng, across=False, n=10000):
    """fields: list of (typ, xy, include) per field of view. Two statistics of the Methods, "Calcium
    imaging data analyses", paragraph 3, with their values under n shuffles of the type labels.

    prob_a, prob_b: probability that the nearest neighbour of a typed cell has its type, the
    neighbour sought among typed cells (a) or among all included cells (b, an untyped one does not
    match). mean, median: distance (in the unit of xy) from a typed cell to the nearest cell of its own type."""
    lab, near_a, near_b, orders, dists, size = [], [], [], [], [], []
    base = 0
    for typ, xy, inc in fields:
        t, D = neighbour_stats(xy, typ, inc)
        if len(t) < 2:
            continue
        pos = np.full(len(typ), -1)
        pos[t] = np.arange(len(t))
        Dt = D[:, t]
        near_a.append(base + Dt.argmin(1))
        b = pos[D.argmin(1)]
        near_b.append(np.where(b >= 0, base + b, -1))
        o = Dt.argsort(1)[:, :-1]  # the last is the cell itself, at infinity
        orders.append(o)
        dists.append(np.take_along_axis(Dt, o, 1))
        lab.append(typ[t])
        size.append(len(t))
        base += len(t)
    lab = np.concatenate(lab)
    na, nb = np.concatenate(near_a), np.concatenate(near_b)
    cut = np.r_[0, np.cumsum(size)]

    def stats(L):  # L: labels, repeats x cells
        pa = (L[:, na] == L).mean(1)
        pb = ((L[:, nb] == L) & (nb >= 0)).mean(1)
        dist = np.empty(L.shape, "f4")
        for i, (o, d) in enumerate(zip(orders, dists)):
            l = L[:, cut[i]:cut[i + 1]]
            same = l[:, o] == l[:, :, None]
            k = same.argmax(2)
            v = d[np.arange(len(o))[None], k]
            dist[:, cut[i]:cut[i + 1]] = np.where(same.any(2), v, np.nan)
        return np.array([pa, pb, np.nanmean(dist, 1), np.nanmedian(dist, 1)])

    obs = stats(lab[None])[:, 0]
    null = []
    for _ in range(n // 500):
        if across:
            L = np.array([rng.permutation(lab) for _ in range(500)])
        else:
            L = np.concatenate([np.array([rng.permutation(lab[cut[i]:cut[i + 1]]) for _ in range(500)])
                                for i in range(len(size))], 1)
        null.append(stats(L))
    null = np.concatenate(null, 1)
    p = np.r_[(null[:2] > obs[:2, None]).mean(1), (null[2:] < obs[2:, None]).mean(1)]
    return dict(zip(("prob_a", "prob_b", "mean", "median"), zip(obs, null.mean(1), p)))


# ---------------------------------------------------------------- electrophysiology measures
BIN = 0.01  # s
T0, T1 = -3.4, 1.9  # s from the go cue, the span of the binned spike counts
MIN_TRIALS = 15  # the authors' script keeps units with more than 15 correct trials of each type for
#                  time courses (analysis_ALM_population_selectivity.m, line 396; analysis_compile_all_data.m, line 352)


def spike_width(w, fine=100):
    """Trough-to-peak interval (ms) of a mean waveform sampled at 19531.25 Hz, on a cubic spline."""
    from scipy.interpolate import CubicSpline
    n = len(w)
    x = np.linspace(0, n - 1, (n - 1) * fine + 1)
    y = CubicSpline(np.arange(n), w)(x)
    i = y.argmin()
    return (x[i + y[i:].argmax()] - x[i]) / 19.53125


def trial_masks(s, lo, hi, early="e1", light="t2", stable=True):
    """Correct and error trials of one unit whose spikes span trials lo to hi.

    Correct trials only, Methods, Electrophysiology data analyses. early e1 leaves lick early trials
    out, e2 keeps them; light t1 keeps trials with light on the axons, t2 leaves them out. The
    authors' script (analysis_compile_all_data.m) uses e1 and t2, trials marked GoodTrials, and only
    the trials between the unit's first and last spike (stable=True)."""
    n = len(s["start"])
    g = s["good"] & np.isfinite(s["cue"]) & np.isfinite(s["pole_in"])
    if early == "e1":
        g = g & ~s["early"]
    g = g & ((s["stim"] == 0) if light == "t2" else (s["stim"] != 9))
    if stable:
        k = np.zeros(n, bool)
        k[lo:min(hi, n - 1) + 1] = True
        g = g & k
    return dict(R=g & s["hit"] & s["right"], L=g & s["hit"] & s["left"],
                eR=g & s["err"] & s["right"], eL=g & s["err"] & s["left"])


def epoch_rates(s, t, tr, resp=1.3):
    """Rates (Hz) of one unit per trial: sample, delay, response, the three together, 0.5 s before
    the sample, 0.4 s before it, all recorded time before it, and the counts 570 ms before the cue."""
    n = len(s["start"])

    def rate(a, b):
        with np.errstate(all="ignore"):
            return np.bincount(tr[(t > a[tr]) & (t < b[tr])], minlength=n) / (b - a)

    pi, po, c = s["pole_in"], s["pole_out"], s["cue"]
    return np.array([rate(pi, po), rate(po, c), rate(c, c + resp), rate(pi, c + resp),
                     rate(pi - 0.5, pi), rate(pi - 0.4, pi), rate(s["start"], pi),
                     rate(c - 0.57, c), rate(c - 0.57, c + resp)])


COLS = dict(sample=0, delay=1, response=2, all=3, base05=4, base04=5, baseall=6, pre570=7, pre570resp=8)


def ttest(a, b, equal=True):
    from scipy.stats import t as tdist
    if len(a) < 1 or len(b) < 1 or len(a) + len(b) < 3:
        return np.nan
    va, vb = (a.var(ddof=1) if len(a) > 1 else 0), (b.var(ddof=1) if len(b) > 1 else 0)
    na, nb = len(a), len(b)
    if equal:
        df = na + nb - 2
        se2 = ((na - 1) * va + (nb - 1) * vb) / df * (1 / na + 1 / nb)
    else:
        se2 = va / na + vb / nb
        df = se2 ** 2 / ((va / na) ** 2 / max(na - 1, 1) + (vb / nb) ** 2 / max(nb - 1, 1)) if se2 > 0 else 1
    if se2 <= 0:
        return np.nan
    return 2 * tdist.sf(abs(a.mean() - b.mean()) / np.sqrt(se2), df)


def unit_table(s, resp=1.3, early="e1", light="t2", stable=True, welch=False):
    """One row per unit: trial counts, mean rates per epoch and trial type, p of the three epochs."""
    rows = []
    n = len(s["start"])
    for u in s["units"]:
        k = u["trial"] < n
        t, tr = u["t"][k], u["trial"][k]
        lo, hi = (u["trial"].min(), u["trial"].max()) if len(u["trial"]) else (0, 0)
        m = trial_masks(s, lo, hi, early, light, stable)
        X = epoch_rates(s, t, tr, resp)
        row = dict(session=s["name"], mouse=s["mouse"], types="+".join(x for x in u["types"] if x != "[]"))
        for g in m:
            row["n" + g] = int(m[g].sum())
            row["r" + g] = X[:, m[g]].mean(1) if m[g].any() else np.full(len(X), np.nan)
        row["p"] = np.array([ttest(X[i, m["R"]], X[i, m["L"]], not welch) for i in range(3)])
        rows.append(row)
    return rows


def binned(s, u, which="RL", **kw):
    """Spike counts of a unit in 10 ms bins from T0 to T1 around the cue, per correct trial of each type."""
    n = len(s["start"])
    k = u["trial"] < n
    t, tr = u["t"][k], u["trial"][k]
    m = trial_masks(s, u["trial"].min(), u["trial"].max(), **kw)
    nb = int(round((T1 - T0) / BIN))
    with np.errstate(invalid="ignore"):
        b = np.floor((t - s["cue"][tr] - T0) / BIN)
    ok = (b >= 0) & (b < nb)
    H = np.zeros((n, nb), "u1")
    np.add.at(H, (tr[ok], b[ok].astype(int)), 1)
    return [H[m[g]] for g in which]


def smooth(X, w=20):
    """Sum over a sliding window of w bins, last axis; entry i covers bins i to i + w - 1."""
    c = np.cumsum(np.concatenate([np.zeros(X.shape[:-1] + (1,)), X], -1), -1)
    return c[..., w:] - c[..., :-w]


def psth_table(s, rng_seed, repeats=10, **kw):
    """Per unit with enough trials: counts per 200 ms window every 10 ms for each trial type (mean
    rate), the p of a t-test between types every 100 ms, and the selectivity after a random screen of
    10 trials of each type (A, the authors' script) or of 10 trials in all (B)."""
    from scipy.stats import t as tdist
    out = []
    for j, u in enumerate(s["units"]):
        R, L = binned(s, u, **kw)
        d = dict(unit=j, nR=len(R), nL=len(L))
        if len(R) and len(L):
            d["psth"] = np.array([smooth(R.mean(0)), smooth(L.mean(0))]) / 0.2
        if len(R) > MIN_TRIALS and len(L) > MIN_TRIALS:
            a, b = smooth(R)[:, ::10], smooth(L)[:, ::10]
            df = len(a) + len(b) - 2
            se = np.sqrt(((len(a) - 1) * a.var(0, ddof=1) + (len(b) - 1) * b.var(0, ddof=1)) / df
                         * (1 / len(a) + 1 / len(b)))
            with np.errstate(all="ignore"):
                d["pt"] = np.nan_to_num(2 * tdist.sf(np.abs(a.mean(0) - b.mean(0)) / se, df), nan=1.0)
            z = slice(int(round((-2.6 - T0) / BIN)), int(round((1.3 - T0) / BIN)))
            cR, cL = R[:, z].sum(1).astype(float), L[:, z].sum(1).astype(float)
            rng = np.random.default_rng([rng_seed, zlib.crc32(s["name"].encode()), j])
            for key in "AB":
                acc = []
                for _ in range(repeats):
                    if key == "A":
                        i, k = rng.permutation(len(R)), rng.permutation(len(L))
                        nr = nl = 10
                    else:
                        nr = 0
                        while not 0 < nr < 10:  # both types are needed to compare them
                            nr = int((rng.permutation(len(R) + len(L))[:10] < len(R)).sum())
                        nl = 10 - nr
                        i, k = rng.permutation(len(R)), rng.permutation(len(L))
                    sg = 1 if cR[i[:nr]].mean() > cL[k[:nl]].mean() else -1
                    acc.append(sg * (smooth(R[i[nr:]].mean(0)) - smooth(L[k[nl:]].mean(0))) / 0.2)
                d["sel" + key] = np.array(acc, "f4")
        out.append(d)
    return out


def light_response(t, onsets, horizon):
    """First spike after each pulse within horizon (s), its latency in s (NaN when none)."""
    t = np.sort(t)
    i = np.searchsorted(t, onsets, side="right")
    lat = np.where(i < len(t), t[np.minimum(i, len(t) - 1)] - onsets, np.nan)
    return np.where(lat <= horizon, lat, np.nan)


def last_before(t, onsets):
    """Time from the last spike before each pulse to the pulse (s)."""
    t = np.sort(t)
    i = np.searchsorted(t, onsets, side="right") - 1
    return np.where(i >= 0, onsets - t[np.maximum(i, 0)], np.inf)


def evoked_peak(t, onsets, horizon=0.010, step=0.00025, half=0.001):
    """The evoked peak of a unit's latency histogram: its highest bin, widened by 1 ms each way.
    A standard choice; the notebook shows other widths."""
    r = np.concatenate([t[np.searchsorted(t, q):np.searchsorted(t, q + horizon)] - q for q in onsets])
    h, e = np.histogram(r, np.arange(0, horizon + step / 2, step))
    c = e[h.argmax()] + step / 2
    return c - half, c + half, h.max()


def boot_p(contra, ipsi, rng, n=10000):
    """Methods: neurons resampled with replacement; P is the fraction of resamples with more
    ipsi-preferring than contra-preferring neurons, one-tailed."""
    k = contra + ipsi
    b = rng.binomial(k, contra / k, n)
    return (k - b > b).mean()


# ---------------------------------------------------------------- tables for the notebook
def light(s):
    """A session without its traces, small enough to send to worker processes."""
    return {k: v for k, v in s.items() if k not in ("lick", "pulse_on", "pulse_width")}


def merge_double_units(s):
    """DANDI:000010 lists each PT and IT neuron twice, once as PT or IT and once as Pyr, with the same
    spike times. Return the session with each neuron once and both labels."""
    seen = {}
    for u in s["units"]:
        k = (len(u["t"]), round(float(u["t"].sum()), 4))
        if k in seen:
            seen[k]["types"] = seen[k]["types"] + u["types"]
        else:
            seen[k] = dict(u)
    return dict(s, units=list(seen.values()))


class Table:
    """The rows of unit_table as arrays, with the selections the claims use."""

    def __init__(self, rows, alpha=0.05):
        ty = [set(r["types"].split("+")) for r in rows]
        has = lambda *n: np.array([bool(t & set(n)) for t in ty])
        self.rows = rows
        self.pyr, self.fs = has("pyramidal", "Pyr"), has("FS")
        self.pt, self.it = has("PT"), has("IT")
        self.mouse = np.array([r["mouse"] for r in rows])
        self.session = np.array([r["session"] for r in rows])
        self.p = np.nan_to_num(np.array([r["p"] for r in rows]), nan=1.0)  # no spikes, no difference
        self.sel = (self.p < alpha).any(1)
        self.prep, self.peri = (self.p[:, :2] < alpha).any(1), self.p[:, 2] < alpha
        for g in ("R", "L", "eR", "eL"):
            setattr(self, g, np.array([r["r" + g] for r in rows]))
            setattr(self, "n" + g, np.array([r["n" + g] for r in rows]))
        self.d, self.e = self.R - self.L, self.eR - self.eL
        self.contra, self.ipsi = self.sel & (self.d[:, 3] > 0), self.sel & (self.d[:, 3] < 0)


def _table_job(a):
    s, kw = a
    return unit_table(s, **kw)


def tables(sessions, settings, workers=4):
    """{name: Table} for each named set of unit_table settings."""
    small = [light(s) for s in sessions]
    out = {}
    with ProcessPoolExecutor(workers) as ex:
        for name, kw in settings.items():
            out[name] = Table(sum(ex.map(_table_job, [(s, kw) for s in small], chunksize=4), []))
    return out


def psth_tables(sessions, seed, workers=4):
    return sum(load_many(psth_table, [light(s) for s in sessions], workers, rng_seed=seed), [])


def match_session(d, sessions):
    """The alm-1 session with the trial start times of a DANDI session."""
    m = [c for c in sessions if c["mouse"] == d["mouse"] and len(c["start"]) == len(d["start"])
         and np.nanmax(np.abs(c["start"] - d["start"])) < 0.01]
    assert len(m) == 1, (d["name"], len(m))
    return m[0]


def analysed(s):
    """Trials the epoch rates of correct trials can use."""
    return s["good"] & (s["stim"] == 0) & ~s["early"] & s["hit"] & np.isfinite(s["cue"])


def compare_spikes(c, d, tol=0.0015):
    """Spikes of the units of DANDI session d against the alm-1 session c. Counts."""
    def missing(a, b):
        b = np.sort(b)
        i = np.clip(np.searchsorted(b, a), 1, max(len(b) - 1, 1))
        return np.minimum(np.abs(a - b[i - 1]), np.abs(a - b[np.minimum(i, len(b) - 1)])) > tol
    n = collections.Counter()
    ok = analysed(c)
    for u in d["units"]:
        step = max(1, len(u["t"]) // 300)
        miss = [missing(u["t"][::step], v["t"]).mean() if len(v["t"]) > 1 else 1 for v in c["units"]]
        v = c["units"][int(np.argmin(miss))]
        e = missing(v["t"], u["t"])
        k = v["trial"] < len(ok)
        use = np.zeros(len(k), bool)
        use[k] = ok[v["trial"][k]]
        n["units"] += 1
        n["units not matched"] += min(miss) > 0.05
        n["spikes in alm-1"] += len(e)
        n["spikes only in alm-1"] += int(e.sum())
        n["spikes only in DANDI"] += int(missing(u["t"], v["t"]).sum())
        n["spikes only in alm-1, in analysed trials"] += int((e & use).sum())
    return n


def clock_check(s, shift=0):
    """Fraction of a session's units that separate lick right from lick left trials (t-test, P < 0.05)
    in the 0.5 s before the sample, the delay and the response epoch. shift moves the trial labels by that many trials."""
    ok = analysed(s)
    i = np.flatnonzero(ok)
    lab = np.roll(s["right"][i], shift)
    out = []
    for u in s["units"]:
        k = u["trial"] < len(ok)
        X = epoch_rates(s, u["t"][k], u["trial"][k])[:, i]
        out.append([np.nan_to_num(ttest(X[j][lab], X[j][~lab]), nan=1.0) < 0.05 for j in (4, 1, 2)])
    return np.mean(out, 0)


def pulse_times(s, unit_kind, mat=None):
    """Onsets (s, session time) of the first and the second pulse of each pair on the axons of the
    unit's kind. mat: the output of load_mat_light for the six mice whose NWB files have no light trace;
    there every code of light (2 to 5) goes to the one site these mice have."""
    if mat is not None:
        q = mat[s["name"]]
        on = [x for x, c in zip(q["pulse_on"], q["code"]) if c in (2, 3, 4, 5) and len(x)]
    else:
        on = [s["pulse_on"][i] for i in np.flatnonzero(s["stim"] == (1 if unit_kind == "PT" else 2))
              if len(s["pulse_on"][i])]
    first = [np.r_[True, np.diff(x) > 0.05] for x in on]
    return (np.concatenate([x[f] for x, f in zip(on, first)]),
            np.concatenate([x[~f] for x, f in zip(on, first)]))


def antidromic(t, onsets, spikes="iii", half=0.001, drop_collisions=True, first=None):
    """Latency (ms) of the antidromic spike after each pulse, NaN when none. Readings of the claim:
    i first spike within 10 ms, ii within 20 ms, iii first spike inside the evoked peak.

    first: for second pulses, the onsets of the first pulses. Only a spontaneous spike makes a
    collision (criterion of antidromic-latencies), so the spikes the first pulse evoked, those inside
    its own evoked peak, are not counted as one. They run down the axon ahead of the second."""
    lo, hi, _ = evoked_peak(t, onsets, half=half)
    if spikes == "iii":
        x = light_response(t, onsets + lo, hi - lo) + lo
    else:
        x = light_response(t, onsets, 0.010 if spikes == "i" else 0.020)
    if drop_collisions:  # a spontaneous spike within the antidromic latency before the pulse
        spont = t if first is None else t[~evoked_by(t, first, half)]
        x = np.where(last_before(spont, onsets) < (lo + hi) / 2, np.nan, x)
    return x * 1e3


def evoked_by(t, onsets, half=0.001):
    """True for the spikes inside the evoked peak after one of the pulses."""
    lo, hi, _ = evoked_peak(t, onsets, half=half)
    q = np.sort(onsets)
    i = np.searchsorted(q, t, side="right") - 1
    d = np.where(i >= 0, t - q[np.maximum(i, 0)], np.inf)
    return (d >= lo) & (d <= hi)


def conditioned(t, first, second, half=0.001):
    """True for the second pulses whose first pulse, less than 50 ms earlier, evoked a spike."""
    hit = np.isfinite(antidromic(t, first, "iii", half, False))
    i = np.searchsorted(first, second) - 1
    return (i >= 0) & (second - first[np.maximum(i, 0)] < 0.05) & hit[np.maximum(i, 0)]


def movement_time(L, k, hold=1, start=1000, base=(500, 1000)):
    """ms from sample `start` until the trace (1 kHz) stays more than k s.d. from its mean over
    `base` for `hold` ms. NaN when it never does."""
    B = L[:, base[0]:base[1]]
    m, sd = B.mean(1, keepdims=True), np.maximum(B.std(1, keepdims=True), 1e-4)
    c = np.abs(L[:, start:] - m) > k * sd
    q = np.cumsum(np.c_[np.zeros(len(c)), c], 1)
    c = (q[:, hold:] - q[:, :-hold]) == hold
    return np.where(c.any(1), c.argmax(1), np.nan)


def imaging_readings(fov):
    """imaging_cells of one field for the authors' script and every reading of the claims file."""
    import itertools
    out = {"script": imaging_cells(fov, script=True)}
    for k in itertools.product(("correct", "all"), ("r1", "r2", "r3"), ("i", "ii"), ("s1", "s2")):
        out[",".join(k)] = imaging_cells(fov, *k)
    return out


def shuffle_job(a):
    fields, across, seed, n = a
    return shuffle_same_type(fields, np.random.default_rng(seed), across=across, n=n)


def dandi_with_alm1_trials(d, c, marks=True, spikes=True):
    """A DANDI session with what alm-1 adds to it. marks: its trials with undescribed test light are
    left out. spikes: when the clock of the session restarts, the trials take the pole and cue times of
    alm-1, and each spike the trial number of the spike of alm-1 at the same time (1.5 ms or less apart)
    in the unit that shares most spike times."""
    z = dict(d)
    if marks:
        z["stim"] = np.where(c["stim"] == 9, 9, d["stim"])
    if spikes and d["clock_restarts"]:
        same = [np.nan_to_num(np.abs(c[k] - d[k]), nan=9.0) < 0.01 for k in ("pole_in", "pole_out", "cue")]
        z["events_moved"] = int((~np.all(same, 0) & np.isfinite(c["cue"])).sum())
        z.update({k: c[k] for k in ("pole_in", "pole_out", "cue")})
        z["units"] = []
        for u in d["units"]:
            best = None
            for v in c["units"]:
                if len(v["t"]) < 2:
                    continue
                o = np.argsort(v["t"], kind="stable")
                i = np.clip(np.searchsorted(v["t"][o], u["t"]), 1, len(o) - 1)
                i = np.where(np.abs(v["t"][o[i - 1]] - u["t"]) <= np.abs(v["t"][o[i]] - u["t"]), i - 1, i)
                ok = np.abs(v["t"][o[i]] - u["t"]) <= 0.0015
                if best is None or ok.mean() > best[0]:
                    best = ok.mean(), np.where(ok, v["trial"][o[i]], len(d["start"])), ok
            _, tr, ok = best
            z["units"].append(dict(u, t=u["t"][ok], trial=tr[ok], moved=int((tr[ok] != u["trial"][ok]).sum())))
    return z
