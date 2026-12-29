"""Loading and measures for DANDI:001776 (Feyerabend, Pommer et al. 2026).

Everything the notebook reuses is here: listing and streaming the files, the sweep quality control
and electrophysiological features of the paper's pipeline, the paper's Source Data file, matching
its cells to the dataset's, the classification, the statistics and the morphology.

Where the parameters come from
------------------------------
MATFX = github.com/mfeyerab/MATFX at commit b825115519819d559fd941ffe24e8b7a54cff964, the code the
paper links. Its functions are ported line by line: SweepwiseQC.m, BetweenSweepQC.m, int4APs.m,
estimatePeak.m, getSpikeParameter.m, getAPTrainParams.m, subThresFeatures.m, getRin.m, getRect.m and
LPsummary.m, with the values of Example_loadParams.m. Where Supplementary Table 2 words a feature differently
(hero sweep, time constant, fast trough), its wording is computed beside the code's, as a variant. Comments name the function a block ports.
The claims file names these files in its opening comment. Two things of the pipeline cannot be
ported. (1) The manual review of test pulses (Methods, "sweeps were flagged by manual curation"),
whose tables are not published. (2) MATLAB's own optimiser start points and robustfit; the same
models are fitted here (bisquare weights with MATLAB's documented tuning constant 4.685).
"""
import io
import json
import math
import os
import re
import sys
import time
import urllib.request
import warnings

for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_k, "1")                             # many small fits run in parallel
# UMAP with one seed gives another embedding on another processor, because numba, OpenBLAS and numpy each choose
# their instructions by the processor and the last digits differ. All three are held to AVX2 here, which every
# recent x86 processor has. A standard choice, for repeatability; it must be set before numpy is first imported.
PINNED = "numpy" not in sys.modules
os.environ.update(OPENBLAS_CORETYPE="Haswell", NUMBA_CPU_NAME="haswell", NUMBA_CPU_FEATURES="", NPY_DISABLE_CPU_FEATURES=(
    "AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR"))

import h5py
import numpy as np
import pandas as pd
from scipy import optimize, signal

DANDISET, VERSION = "001776", "0.261007.1914"
API = "https://api.dandiarchive.org/api"
# The paper's Source Data (MOESM4), from the versioned copy in PubMed Central's open-data bucket.
SOURCE_DATA = ("https://pmc-oa-opendata.s3.amazonaws.com/PMC13402634.1/"
               "41467_2026_73734_MOESM4_ESM.xlsx")

# ---------------------------------------------------------------- listing and streaming


def _get(url, tries=5, slow=30):
    """The bytes at a url. Some connections to the archive slow to a trickle while others are fast, so one that falls
    under 1 MB/s after its first 5 seconds is dropped and the rest is asked for on a new one, up to `slow` times."""
    got, size, errors, dropped = bytearray(), None, 0, 0
    while True:
        try:
            q = urllib.request.Request(url, headers={"Range": f"bytes={len(got)}-"} if got else {})
            with urllib.request.urlopen(q, timeout=120 if dropped >= slow else 15) as r:
                if got and r.status != 206:                    # the server sent the whole again
                    got = bytearray()
                if not got:
                    size = r.headers.get("Content-Length")
                t, n0 = time.time(), len(got)
                while b := r.read1(1 << 20):
                    got += b
                    dt = time.time() - t
                    if dropped < slow and dt > 5 and (len(got) - n0) / dt < 1e6:
                        break
            if size is None or len(got) >= int(size):
                if size is None and b:
                    raise OSError("dropped a reply of unknown length")
                return bytes(got)
            dropped += 1
        except Exception:
            errors += 1
            if errors >= tries + slow:
                raise
            time.sleep(min(2 * errors, 10))
            if size is None:
                got = bytearray()


def list_assets(version=VERSION):
    """One row per file: path, size, blob url and the subject metadata the archive read."""
    url = f"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=200&metadata=true"
    rows = []
    while url:
        page = json.loads(_get(url))
        for a in page["results"]:
            m = a["metadata"]
            rows.append(dict(path=a["path"], size=a["size"],
                             url=[u for u in m["contentUrl"] if "s3" in u][0],
                             sha256=m["digest"].get("dandi:sha2-256")))
        url = page["next"]
    return pd.DataFrame(rows).sort_values("path").reset_index(drop=True)


def open_nwb(url):
    """The file as an h5py object, read into memory over http (files are 7 to 94 MB)."""
    return h5py.File(io.BytesIO(_get(url)), "r")


def _txt(d):
    v = d[()]
    if isinstance(v, np.ndarray):
        v = v.ravel()[0] if v.size else b""
    return v.decode(errors="replace").strip() if isinstance(v, bytes) else str(v).strip()


def extract_all(assets, workers=4, keep_close=False):
    """process_url over every file, in parallel. Each file is held in memory only while it is reduced."""
    import multiprocessing as mp
    with mp.get_context("fork").Pool(workers, maxtasksperchild=40) as p:
        out = p.map(_job, [(p_, u, keep_close) for p_, u in zip(assets.path, assets.url)], chunksize=2)
    return out


def _job(a):
    r = process_url(a[1], a[2])
    r["path"] = a[0]
    return r


def classify_many(data, seeds, workers=4):
    """classify_once for every seed, in parallel."""
    import multiprocessing as mp
    with mp.get_context("spawn").Pool(workers, initializer=classifier_init, initargs=(data,)) as p:
        return p.map(classify_once, [int(s) for s in seeds], chunksize=2)


# ---------------------------------------------------------------- filters

def _butter_stop(fp=7500., fs_=8500., ap=1., as_=60., sr=50000.):
    """utilities/lowPassFilt.m: Butterworth of the smallest order, matched at the stopband."""
    wp, ws = math.tan(math.pi * fp / sr), math.tan(math.pi * fs_ / sr)
    n = math.ceil(math.log10((10 ** (as_ / 10) - 1) / (10 ** (ap / 10) - 1)) / (2 * math.log10(ws / wp)))
    wc = ws / (10 ** (as_ / 10) - 1) ** (1 / (2 * n))
    return signal.butter(n, math.atan(wc) / math.pi * 2, output="sos")


_SOS = _butter_stop()
# MATLAB lowpass(x, 10000, 50000) with its defaults (steepness 0.85, 60 dB): a Kaiser FIR filter.
_N, _BETA = signal.kaiserord(60, 0.15 * 15000 / 25000)
_FIR = signal.firwin(_N | 1, 11125, window=("kaiser", _BETA), fs=50000.)


def _ff(x):
    return signal.sosfiltfilt(_SOS, x) if len(x) > 153 else x


# ---------------------------------------------------------------- spikes (indices are 1-based, as in MATLAB)

def _spikes(v, on, off, sr, keep_close=False):
    """processSpikes.m, int4APs.m, estimatePeak.m and getSpikeParameter.m. v in mV. keep_close leaves out one rule of
    int4APs.m, the removal of events under 1 ms after the one before (to show what the rule changes)."""
    dt = 1000 / sr
    seg = v[on - 1: off + round(sr * 0.005)]
    ev = np.flatnonzero(seg >= -15) + on                       # PS.thresholdV
    if not len(ev):
        return None
    st = np.r_[0, np.flatnonzero(np.diff(ev) != 1) + 1]
    runs = []
    for i, s in enumerate(st):
        n = (len(ev) - 1 - (s + 1)) if i == len(st) - 1 else st[i + 1] - s
        if n > 0.125 / dt:                                     # PS.ThresHFNoise
            runs.append((ev[s], ev[-1] if i == len(st) - 1 else ev[st[i + 1] - 1]))
    if not runs:
        return None
    a0 = np.array([r[0] for r in runs])
    close = np.r_[False, np.diff(a0) < 1 / dt]                 # PS.minISI: events under 1 ms after the one before
    if keep_close:
        close[:] = False
    runs, a0 = [r for r, c in zip(runs, close) if not c], a0[~close]
    cut = round(np.mean(np.diff(a0)) * .25) if len(a0) > 1 else None
    pk = []
    for a, b in runs:
        if cut is None:
            w = v[a - 2: b - 1]
        elif b - a > cut:
            w = v[a - 2: b - cut]
        else:
            w = v[a - 2: b]
        if not len(w):
            w = v[a - 2: b]
        pk.append(a + int(np.argmax(w)) + 1 - 2)
    pk = np.array(pk)
    # dV/dt is needed around each spike only, so the FIR filter runs on that stretch.
    lo, hi = max(on - 1000, 1), min(pk[-1] + 2000, len(v) - 1)
    d = signal.fftconvolve(np.diff(v[lo - 1: hi + 1]) / dt, _FIR, mode="same")
    D = lambda i, j: d[i - lo: j - lo + 1]                     # dVdt(i:j), 1-based inclusive
    V = lambda i, j: v[i - 1: j]
    w2 = int(2 / dt)                                           # PS.maxDiffThreshold2PeakT
    out = []
    for i, p in enumerate(pk):
        x = D(p - w2, p)
        k = int(np.argmax(x)) + 1
        mx = x[k - 1]
        mt = int(k + p - 2 / dt - 1)
        vec = D(p - w2, mt)
        for lim in (0.1 * mx, 2.9, 5):                         # PS.pcentMaxdVdt, PS.absdVdt
            f = np.flatnonzero(vec < lim)
            if len(f):
                break
        if not len(f):
            continue
        t = int(round(f[-1] + 1 + p - 2 / dt - 1))
        thr, peak = v[t - 1], v[p - 1]
        if abs(peak - thr) <= 5:
            continue
        w = V(p, p + int(15 * sr / 1000))
        trt = p + int(np.argmin(w))
        half = peak - (peak - thr) / 2
        width = np.nan
        up = np.flatnonzero(V(t, p) < half)
        if len(up):
            dn = np.flatnonzero(V(p, trt) < half)
            if len(dn):
                width = ((p + dn[0] + 1) - (t + up[-1] + 1)) * dt
        ups = D(t, p).max()
        dws = D(p, trt - 1).min() if trt - 1 >= p else np.nan
        end = pk[i + 1] if i < len(pk) - 1 else off + int(5 / dt)
        # Supplementary Table 2's fast trough: within 1.5 ms after the spike is back at its threshold (a variant)
        back = np.flatnonzero(V(p, p + int(15 / dt)) <= thr)
        ftr15 = V(p + back[0], p + back[0] + int(1.5 / dt)).min() if len(back) else np.nan
        out.append((t, p, thr, peak, w.min(), ups, dws, V(p, p + int(5 / dt)).min(), V(p, end).min(), width, ftr15,
                    close.sum()))
    if not out:
        return None
    return dict(zip("ti pki thr peak trgh up down ftr str wid ftr15 n_close".split(), np.array(out).T))


# ---------------------------------------------------------------- subthreshold sweeps

def _tau(y, sr):
    """The fit of subThresFeatures.m from onset to highest deflection: one exponential, or two
    (rates not positive) when its R2 is below 0.85; tau is the time to 63% of the fitted drop. Also returns
    the time to 66%, which is the wording of Supplementary Table 2 (a variant).
    Fitted on every q-th sample, at most 1000, which changes nothing the claims rest on."""
    n = len(y)
    if n < 4:
        return np.nan, np.nan, np.nan
    y = _ff(y)
    q = max(1, n // 1000)
    x, z = np.linspace(1, n - 1, n)[::q], y[::q]
    sst = np.sum((z - z.mean()) ** 2)
    if sst == 0:
        return np.nan, np.nan, np.nan
    s = n / 5.
    e1 = lambda p, x: p[0] * np.exp(p[1] * x / s)
    e2 = lambda p, x: p[0] * np.exp(p[1] * x / s) + p[2] * np.exp(p[3] * x / s)
    r = optimize.least_squares(lambda p: e1(p, x) - z, [z.mean(), 0.])
    f, p, r2 = e1, r.x, 1 - 2 * r.cost / sst
    if r2 < .85:
        best = None
        for k in (-1., -4.):
            r = optimize.least_squares(lambda p: e2(p, x) - z, [z[-1], -1e-4, z[0] - z[-1], k],
                                       bounds=([-np.inf] * 4, [np.inf, 0, np.inf, 0]), x_scale=[10, .1, 5, 1])
            if best is None or r.cost < best.cost:
                best = r
        f, p, r2 = e2, best.x, 1 - 2 * best.cost / sst
    xx = np.arange(1., n)
    fx = f(p, xx)
    k, k66 = (np.flatnonzero(fx < fx[0] - q_ * abs(fx[0] - fx[-1])) for q_ in (.63, .66))
    at = lambda k: round((k[0] + 1) * 1000 / sr, 3) if len(k) else np.nan
    return at(k), at(k66), r2


def _sub(v, on, off, sr, amp):
    """subThresFeatures.m."""
    base = v[:on].mean()
    w = v[on - 1: on + int(.2 * sr)]                           # PS.WinHD
    k = int(np.argmax(w) if amp > 0 else np.argmin(w)) + 1
    hd = w[k - 1]
    tau, tau66, gof = _tau(v[on - 1: k + on], sr) if amp < 0 else (np.nan,) * 3   # used for amp < 0 only
    m, q = [], []
    for j in range(1, 21):
        x = v[off - round((.075 + .025 * j) * sr) - 1: off - round(.025 * j * sr) - 1]
        m.append(x.mean()), q.append(x.std())
    q = np.array(q)
    ss = m[np.flatnonzero(q == q.min())[-1]] if q.min() < .75 * .65 and q.all() else np.nan
    return dict(base=base, defl=hd - base, ss=ss, sag=abs(ss - hd),
                sagRat=(hd - base) / (ss - base), tau=tau, tau66=tau66, gof=gof)


def process_url(url, keep_close=False):
    """Stream one file and reduce it to its metadata, one row per sweep, and its spikes (keep_close: see _spikes)."""
    f = open_nwb(url)
    g = f["general/intracellular_ephys"]
    tab = g["intracellular_recordings"]
    el = [k for k in g if k != "intracellular_recordings" and isinstance(g[k], h5py.Group)]
    e = g[el[0]]
    h = f.get("processing/misc/histology")
    dev = f["general/devices"]
    meta = dict(cell=_txt(f["identifier"]), n_electrodes=len(el), start=_txt(f["session_start_time"]),
                experimenter=_txt(f["general/experimenter"]) if "general/experimenter" in f else "",
                institution=_txt(f["general/institution"]), lab=_txt(f["general/lab"]),
                location=_txt(e["location"]) if "location" in e else "",
                iRa=_txt(e["initial_access_resistance"]) if "initial_access_resistance" in e else "",
                devices="; ".join(f"{k}: {dev[k].attrs.get('description', '')} | {dev[k].attrs.get('manufacturer', '')}"
                                  f" | {dev[k].attrs.get('model_name', '')}" for k in dev),
                amp_desc=" ".join(str(dev[k].attrs.get(a, "")) for k in dev if "mpl" in k
                                  for a in ("description", "manufacturer", "model_name")),
                processing=" ".join(sorted(f["processing"])) if "processing" in f else "")
    for k in ("age", "sex", "species", "subject_id", "weight"):
        meta[k] = _txt(f[f"general/subject/{k}"]) if f"general/subject/{k}" in f else ""
    if h is not None:
        for k in h:
            if k != "id":
                meta["hist_" + k] = _txt(h[k])
    resp, prot = tab["responses/response"][:], [p.decode().strip() for p in tab["protocol_type"][:]]
    amps = tab["stimuli/current_amplitude"][:].astype(float)
    sweeps, spikes = [], {}
    for r in range(len(resp)):
        on, cnt, ref = int(resp[r][0]), int(resp[r][1]), resp[r][2]
        s = f[ref]
        name = s.name.split("/")[-1]
        sr = float(s["starting_time"].attrs["rate"])
        d = s["data"]
        row = dict(row=r, sweep=name, num=int(re.findall(r"\d+", name)[0]), proto=prot[r], amp=amps[r], on=on,
                   count=cnt, sr=sr, n=d.shape[0], t0=float(s["starting_time"][()]),
                   unit=str(d.attrs["unit"]), desc=str(s.attrs.get("stimulus_description", "")),
                   hold=float(s["bias_current"][()]) if "bias_current" in s else np.nan,
                   bridge=float(s["bridge_balance"][()]) if "bridge_balance" in s else np.nan)
        lp = prot[r] == "LP"
        wind, rec, ln = (.375, 4.75, 1) if lp else (.25, .65, .003)   # PS.LPqc_*, PS.SPqc_*
        row["long_enough"] = (rec + ln) * sr < d.shape[0]
        sweeps.append(row)
        if not row["long_enough"] or prot[r] not in ("LP", "SP"):
            continue
        off = on + cnt
        v = d[:] * float(d.attrs.get("conversion", 1.)) * 1000.
        row["vmin"], row["vmax"] = np.nanmin(v), np.nanmax(v)
        # SweepwiseQC.m
        pre = v[max(on - int(wind * sr) - 1, 0): on - 1]
        a = off + int(rec * sr)
        post = v[a: a + int(wind * sr)]
        if len(post) < 200 or len(pre) < 200 or np.isnan(v).any():
            row["long_enough"] = False
            continue
        w = round(1.5 * sr / 1000)
        st = lambda x, i: x[i: i + w + 1].std()
        starts = range(0, len(pre) - w, round(w / 2))
        row.update(vpre=pre.mean(), vpost=post.mean(),
                   lt_pre=np.sqrt(np.mean((_ff(pre) - pre.mean()) ** 2)),
                   lt_post=np.sqrt(np.mean((_ff(post) - post.mean()) ** 2)),
                   st_pre=st(pre, starts[-1]),                 # the code keeps the last window only
                   st_post=np.mean([st(post, i) for i in range(0, len(post) - w, round(w / 2))]))
        if not lp:
            continue
        stim = f["stimulus/presentation/" + name + "/data"] if name in f["stimulus/presentation"] else None
        if stim is not None and r % 5 == 0:                    # check of the table against the stimulus trace
            x = stim[:]
            mid = np.median(x[on + cnt // 4: on + 3 * cnt // 4])
            nz = np.flatnonzero(np.abs(x[on - 200: on + 200] - np.median(x[on - 200: on - 100])) > abs(mid) / 2)
            row.update(stim_mid=mid, stim_on=(nz[0] - 200 if len(nz) and mid else np.nan))
        sp = _spikes(v, on, off, sr, keep_close) if amps[r] > 0 else None
        if sp is not None:
            row["nsp"], row["n_close"] = len(sp["ti"]), sp["n_close"][0]
            spikes[r] = sp
        else:
            row["nsp"] = 0
            row.update(_sub(v, on, off, sr, amps[r]))
    swc = {}
    if "processing/morphology" in f:
        def grab(n, o):
            if isinstance(o, h5py.Dataset):
                swc[n] = (o[()], {k: str(x) for k, x in o.attrs.items()})
        f["processing/morphology"].visititems(grab)
    return dict(meta=meta, sweeps=pd.DataFrame(sweeps), spikes=spikes, swc=swc)


# ---------------------------------------------------------------- features of a cell (LPsummary.m)

def robust_line(x, y):
    """MATLAB robustfit with its defaults: bisquare weights, tuning constant 4.685."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    X = np.c_[np.ones(len(x)), x]
    if np.linalg.matrix_rank(X) < 2:
        return np.nan
    q, _ = np.linalg.qr(X)
    h = np.minimum(.9999, (q ** 2).sum(1))
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    tiny = 1e-6 * y.std(ddof=1) or 1.
    for _ in range(50):
        r = (y - X @ b) / np.sqrt(1 - h)
        s = max(np.median(np.sort(abs(r))[1:]) / .6745, tiny) * 4.685
        w = np.where(abs(r) < s, (1 - (r / s) ** 2) ** 2, 0)
        sw = np.sqrt(w)
        new = np.linalg.lstsq(X * sw[:, None], y * sw, rcond=None)[0]
        done = np.all(abs(new - b) <= 1e-8 * np.maximum(abs(new), abs(b)))
        b = new
        if done:
            break
    return b[1]


def in_pA(x):
    """Holding current in pA. bias_current is in amperes in one institution's files and in pA in the others'."""
    return np.where(x.abs() < 1e-6, x * 1e12, x)


def quality(s, hold_pA=False):
    """SweepwiseQC.m and BetweenSweepQC.m, with the limits of Example_loadParams.m (which are those of
    Methods, "Analysis of electrophysiological features", plus the short-term noise limit 0.3 mV
    and the holding current limit 300). The code compares bias_current with 300 whatever its unit, so the limit
    never acts in the files that give amperes; with hold_pA it acts on pA everywhere (a variant)."""
    ok = s.long_enough & s.vpre.notna() if "vpre" in s else s.long_enough & False
    if not ok.any():
        return ok, pd.DataFrame()
    med = round(np.median(s.vpre[ok & (s.vpre <= -40)]), 2) if (ok & (s.vpre <= -40)).any() else np.nan
    c = pd.DataFrame(dict(short_noise=(s.st_pre < .3) & (s.st_post < .3), long_noise=(s.lt_pre < .65) & (s.lt_post < .65),
                          drift=(s.vpre - s.vpost).abs() < 2.5, too_depolarized=s.vpre < -52.5,
                          holding=~(np.abs(in_pA(s.hold) if hold_pA else s.hold) >= 300), between=(s.vpre - med).abs() <= 6))
    return ok & c.all(axis=1), c[ok]


def _fit3(x, y):
    k = np.argsort(abs(x), kind="stable")[:3]
    return round(np.polyfit(x[k], y[k], 1)[0] * 1000, 1)


def input_resistance(sub, ok):
    """getRin.m: slope of the I-V relation over the three smallest usable steps (MOhm)."""
    s = sub[ok[sub.index] & (sub.amp < 11) & (sub.amp != 0)]
    if not len(s):
        return np.nan, np.nan
    ss = np.where(s.amp < 0, s.defl + s.sag, s.defl - s.sag)
    g = pd.DataFrame(dict(amp=s.amp, hd=s.defl, ss=ss)).groupby("amp").agg(lambda v: v.mean(skipna=False))
    x, hd, ssv = g.index.to_numpy(), g.hd.to_numpy(), g.ss.to_numpy()
    bad = (x > 11) | (abs(x) < 9) | (abs(x) > 55) | (hd < -11) | (hd > 5.5)
    X, H, S = x[~bad], hd[~bad], ssv[~bad]
    if len(X) > 2:
        k = ~np.isnan(S)
        return _fit3(X, H), (_fit3(X[k], S[k]) if k.sum() > 2 else np.nan)
    if len(X):
        X, H, S = np.r_[X, 0], np.r_[H, 0], np.r_[S, 0]
        return (round(np.polyfit(X, H, 1)[0] * 1000, 1),
                round(np.polyfit(X, S, 1)[0] * 1000, 1) if not np.isnan(S).any() else np.nan)
    k = np.argmin(abs(x))
    return round(hd[k] / x[k] * 1000, 1), (round(ssv[k] / x[k] * 1000, 1) if not np.isnan(ssv[k]) else np.nan)


def iv_points(rec):
    """The steps that enter getRin.m for one cell: every subthreshold long pulse below 11 pA, whether it passed the
    quality control, and whether its step is among the (at most three) that the line is fitted to."""
    s = rec["sweeps"]
    ok, c = quality(s)
    x = s[(s.proto == "LP") & s.long_enough & (s.nsp == 0) & (s.amp < 11) & (s.amp != 0)]
    x = x.assign(passed=ok[x.index], fails=[", ".join(c.columns[~c.loc[i]]) if i in c.index else "too short" for i in x.index])
    m = x[x.passed].groupby("amp").defl.mean()
    m = m[(abs(m.index) >= 9) & (abs(m.index) <= 55) & (m >= -11) & (m <= 5.5)]
    x["fitted"] = x.passed & x.amp.isin(sorted(m.index, key=abs)[:3])
    return x[["sweep", "amp", "defl", "sag", "vpre", "hold", "passed", "fails", "fitted"]]


def cell_features(rec, hold_pA=False):
    """All long-pulse features of one cell, named as in the paper's Source Data. A name ending in _65 uses the hero
    sweep as Supplementary Table 2 words it; tau_s2 and fTrgh15 are that table's time constant and fast trough."""
    s = rec["sweeps"].copy()
    if "nsp" not in s or "vpre" not in s:
        return {}
    for c in ("base", "defl", "ss", "sag", "sagRat", "tau", "tau66", "gof"):
        if c not in s:
            s[c] = np.nan
    ok, _ = quality(s, hold_pA)
    o = dict(n_sweeps=len(s), n_lp=int((s.proto == "LP").sum()), n_pass=int(ok.sum()))
    lp = s[(s.proto == "LP") & s.long_enough]
    sub, sup = lp[lp.nsp == 0], lp[lp.nsp > 0]
    if not ok.any() or not len(sub):
        return o
    o["RinHD"], o["RinSS"] = input_resistance(sub, ok)
    o["Vrest"] = round(s.vpre[ok].mean(), 2)
    # time constant: the code takes it at the smallest step whose deflection is between -11 and -2 mV
    k = (sub.gof > .85) & (sub.amp < 0) & (sub.defl > -11) & (sub.defl < -2)
    if k.any():
        o["tau"] = round(sub.tau[sub.amp == sub.amp[k].max()].mean(skipna=False), 2)
        o["tau_max"] = round(sub.tau[k].max(), 2)
        o["tau_s2"] = round(sub.tau66[k].max(), 2)             # Supplementary Table 2: "Maximum tau", at 66%
    # rectification at the most hyperpolarizing sweep (getRect.m)
    h = sub[ok[sub.index] & (sub.amp != 0)]
    n_all = h.amp.nunique()
    h = h[h.amp < 0]
    if n_all > 1 and h.amp.nunique() > 1:
        a = h.amp.min()
        e = o["RinHD"] / 1000 * a
        x = h[h.amp == a]
        o["HypRectDelay"] = round((x.ss - x.base).mean(skipna=False) / e, 2)
        o["HypRectInsta"] = round(x.defl.mean() / e, 2)
    # sag sweep
    c = sub[ok[sub.index] & (sub.amp.round() < 0) & (sub.defl < -11)]
    if len(c) > 1:
        x = c.loc[c.amp.idxmax()]
    else:                                                      # the code's fallback: first nonzero passing sweep
        j = ((sub.amp.round() != 0) & ok[sub.index]).to_numpy()
        x = sub.iloc[int(np.argmin(j))]
        x = None if x.amp > 0 else x
    if x is not None:
        o.update(sagAmp=round(x.amp), sag=round(x.sag, 2), sagRat=round(x.sagRat, 2), sagVrest=round(x.base, 2))
    # firing pattern
    sr = sup.sr.to_numpy(float)                               # files mix sampling rates across protocols
    keep = ok[sup.index].to_numpy()
    if not len(sup) or not keep.any():
        return o
    ti = [rec["spikes"][r]["ti"] for r in sup.index]
    isi = [np.diff(t) * 1000 / z for t, z in zip(ti, sr)]
    allisi = np.concatenate(isi)                               # the code pools every sweep with spikes
    bins = np.array([[np.sum((z / 13 * b < t - on) & (t - on <= z / 13 * (b + 1))) for b in range(13)]
                     for t, on, z in zip(ti, sup.on, sr)])
    rates = sup.nsp.to_numpy(float)[keep]
    amps = np.round(sup.amp.to_numpy()[keep])
    o["maxRt"] = rates.max()
    mi = np.flatnonzero(rates == rates.max())[-1] + 1
    if len(allisi) > 7 and 1000 / np.median(allisi) > 2:
        f = 1000 / allisi
        p = lambda q: np.percentile(f, q, method="hazen")
        o.update(medInstaRt=round(1000 / np.median(allisi), 2), DFR_P90=round(p(90), 2), DFR_P10=round(p(10), 2),
                 DFR_IQR=round(p(75) - p(25), 2))
    if len(allisi):
        b = bins[:mi].sum(0)
        with np.errstate(all="ignore"):
            o["AdaRatB1B2"] = round(b[1] / b[0], 2)
            o["AdaRatB1BLast"] = round(b[np.flatnonzero(b)[-1]] / b[0], 2) if b.any() else np.nan
        order = np.argsort(amps, kind="stable")
        rs = rates[order]
        m = np.flatnonzero(rs == rs.max())[0] + 1
        if m > 2:
            o["fIslope"] = round(robust_line(amps[order][:m], rs[:m]), 3)
    # rheobase sweep
    idx = np.flatnonzero((rates <= np.median(rates)) & (amps <= amps.max() / 2))
    if len(idx) and len(np.unique(rates[idx])) > 1:
        idx = list(idx)
        while True:
            mxr = max(rates[idx])
            if not (mxr > 1 and (amps[rates < mxr] < amps[rates == mxr].min()).any()):
                break
            idx.pop(int(np.argmax(rates[idx])))
        r = idx[0]
    elif len(rates) == 1:
        r = 0
    elif len(idx):
        r = idx[int(np.argmin(amps[idx]))]
    else:
        r = int(np.argmin(amps))
    row = sup.index[keep][r]
    q = {k: v[0] for k, v in rec["spikes"][row].items()}
    dt = 1000 / s.sr[row]
    o.update(Rheo=amps[rates == rates[r]].min(), rheoRt=rates[r], lat=round((q["ti"] - s.on[row]) * dt, 2),
             widTP_LP=round(q["wid"], 2), thresLP=round(q["thr"], 2), peakLP=round(q["peak"], 2),
             fTrghLP=round(q["ftr"], 2), fTrgh15=round(q["ftr15"], 2), sTrghLP=round(q["str"], 2), peakUpStrkLP=round(q["up"], 2),
             peakDwStrkLP=round(q["down"], 2), peakStrkRatLP=round(q["up"] / q["down"], 2),
             htTP_LP=round(q["peak"] - q["thr"], 2))
    t = rec["spikes"][row]["ti"]
    i = np.diff(t) * dt
    o["rheo_burst"] = bool(len(i) > 1 and i[0] < i[1:].mean())
    o["rheo_isi1"] = i[0] if len(i) else np.nan
    # hero sweep
    if len(rates) > 3 and (rates > 1).any() and rates.max() > 2:
        m = int(np.argmax(rates)) + 1
        x = rates[:m]
        h = int(np.argmin(abs(x - x.min() - .5 * (x.max() - x.min())))) if rates[r] < 10 \
            else int(np.argmin(abs(x - .65 * np.ptp(x))))
    elif rates.max() == 2:
        h = int(np.flatnonzero(rates == 2)[0])
    else:
        h = int(np.argmin(abs(amps - (amps.min() + .6 * np.ptp(amps)))))
    # the literal wording of Supplementary Table 2: the sweep closest to 65% of the maximal rate
    h65 = int(np.argmin(abs(rates - .65 * rates.max())))
    o["HeroAmp"], o["HeroRt"] = amps[h], rates[h]
    for tag, j in (("", h), ("_65", h65)):
        row = sup.index[keep][j]
        sp = rec["spikes"][row]
        dt = 1000 / s.sr[row]
        i = np.diff(sp["ti"]) * dt
        if len(i):
            cv = i.std(ddof=1) / i.mean() if len(i) > 1 else 0
            o["cvISI" + tag] = round(cv, 3) if cv else np.nan
            o["heroLat" + tag] = round((sp["ti"].min() - s.on[row]) * dt, 2)
            if len(i) > 1:
                o["burst_matfx" + tag] = round(1 - i[0] / 2 / i[1:].mean(), 3)   # getAPTrainParams.m
                o["burst" + tag] = round(1 - i[0] / i[1:].mean(), 3)             # Methods
            if len(i) > 2:
                o["AdaIdx" + tag] = np.sum((i[2:] - i[1:-1]) / (i[2:] + i[1:-1])) / (len(i) - 2)
        if tag == "":
            # Not a reading of the paper. This mean of the Methods' index, over the passing sweeps with 4 or
            # more spikes and a current up to the hero sweep's, was found by trying formulas until one gave
            # the Source Data's values. It contradicts the Methods, so it is shown and never decides.
            b = []
            for rr, a in zip(sup.index[keep], amps):
                z = np.diff(rec["spikes"][rr]["ti"])
                if a <= amps[h] and len(z) > 2:
                    b.append(round(1 - z[0] / z[1:].mean(), 3))
            o["burst_mean"] = np.mean(b) if b else np.nan
        if tag == "" and len(sp["trgh"]) > 1:
            # against the second-last spike, as Supplementary Table 2 says (the code takes the last)
            t2 = sp["trgh"][-2]
            o["TrghDiff"] = sp["trgh"][0] - t2
            o["TrghRatio"] = (sp["trgh"][0] - s.vpre[row]) / (t2 - s.vpre[row])
    return o


# ---------------------------------------------------------------- statistics

def bh(p):
    """Benjamini-Hochberg adjusted p-values (Methods, Statistical analysis)."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    a = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    r = np.empty(len(p))
    r[o] = np.minimum(a, 1)
    return r


def ranksum(a, b, exact=False):
    """Two-sided rank-sum test of a (LPFC) against b (V1), as MATLAB's ranksum: normal
    approximation with tie and continuity correction, or exact. Returns p, and two effect sizes,
    positive when b is higher. r_paper is the correlation of the ranks with the group, which is what
    the paper's table holds (Supplementary Table 1, Rin of EXC: z = 9.404, n = 193, r = 0.679 =
    z / sqrt(n - 1)); r_rb is the rank-biserial correlation 2U/(n1 n2) - 1."""
    from scipy import stats
    a, b = (np.asarray(x, float) for x in (a, b))
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    if len(a) < 2 or len(b) < 2:
        return dict(p=np.nan, r_paper=np.nan, r_rb=np.nan, n1=len(a), n2=len(b), m1=np.nan, m2=np.nan)
    u = stats.mannwhitneyu(b, a, alternative="two-sided", method="exact" if exact else "asymptotic")
    k = stats.rankdata(np.r_[a, b])
    g = np.r_[np.zeros(len(a)), np.ones(len(b))]
    return dict(p=u.pvalue, r_paper=np.corrcoef(k, g)[0, 1], r_rb=2 * u.statistic / len(a) / len(b) - 1,
                n1=len(a), n2=len(b), m1=np.median(a), m2=np.median(b))


TYPES = ("EXC", "NFSI", "FSI")


def compare_areas(d, feature, label="etype", area="area"):
    """One row per cell type: medians, p, Benjamini-Hochberg p over the three types, effect sizes."""
    x = d[feature]
    rows = [ranksum(x[(d[label] == t) & (d[area] == "LPFC")], x[(d[label] == t) & (d[area] == "V1")]) for t in TYPES]
    r = pd.DataFrame(rows, index=TYPES)
    r["p_bh"] = bh(r.p) if r.p.notna().all() else np.nan
    return r.rename(columns=dict(n1="n_LPFC", n2="n_V1", m1="LPFC", m2="V1"))


def mixed_model(y, x, v1, group):
    """AP half-width ~ 1 + area * log(capacitance) + (1 | group) by maximum likelihood, as MATLAB's fitlme
    (Supplementary Table 4; statsmodels cannot return a fit whose random variance is zero). Returns
    a table of the V1, log capacitance and interaction terms (t tests on n - 4 degrees of freedom), and the
    log likelihood, adjusted R2 of the conditional fit, random and residual standard deviations."""
    from scipy import stats
    y, x, v1 = (np.asarray(v, float) for v in (y, x, v1))
    X = np.c_[np.ones(len(y)), v1, x, v1 * x]
    Z = pd.get_dummies(pd.Series(np.asarray(group))).to_numpy(float)
    n, k = X.shape

    def fit(theta):
        Vi = np.linalg.inv(np.eye(n) + theta * Z @ Z.T)
        A = np.linalg.inv(X.T @ Vi @ X)
        b = A @ X.T @ Vi @ y
        r = y - X @ b
        s2 = r @ Vi @ r / n
        ll = -.5 * (n * np.log(2 * np.pi * s2) - np.linalg.slogdet(Vi)[1] + n)
        return ll, b, A, s2, Vi, r

    m = optimize.minimize_scalar(lambda q: -fit(np.exp(q))[0], bounds=(-14, 5), method="bounded")
    th = np.exp(m.x) if -m.fun > fit(0)[0] + 1e-9 else 0.
    ll, b, A, s2, Vi, r = fit(th)
    se = np.sqrt(np.diag(A) * s2)
    e = r - th * Z @ Z.T @ Vi @ r
    r2 = 1 - (n - 1) / (n - k) * (e @ e) / ((y - y.mean()) ** 2).sum()
    t = pd.DataFrame(dict(beta=b, se=se, t=b / se, p=2 * stats.t.sf(abs(b / se), n - k)),
                     index=["intercept", "V1", "log C", "V1 x log C"])
    return t, dict(n=n, levels=Z.shape[1], loglik=ll, adj_R2=r2, sd_group=np.sqrt(th * s2), sd_resid=np.sqrt(s2))


def cell_table(records):
    """Metadata and features of every cell, one row per file."""
    rows = []
    for r in records:
        m = dict(path=r["path"], **r["meta"])
        m.update(cell_features(r))
        m["swc"] = bool(r["swc"])
        rows.append(m)
    d = pd.DataFrame(rows).sort_values("path").reset_index(drop=True)
    d["area"] = d.location.map(lambda x: "V1" if x.startswith("V1") else ("LPFC" if x.startswith("PFC") else x))
    d["age_y"] = pd.to_numeric(d.age.str.extract(r"P([\d.]+)Y")[0])
    d["dend"] = d.get("hist_DendriticType", "")
    d["layer"] = d.get("hist_SomaLayerLoc", "")
    a = d.amp_desc.str.lower()
    d["amplifier"] = np.select([a.str.contains("multiclamp"), a.str.contains("heka|epc"), a.str.contains("npi|sec")],
                               ["MC700B", "HEKA", "NPI"], "?")
    return d


# ---------------------------------------------------------------- the paper's Source Data file

def _num(s):
    return pd.to_numeric(s, errors="coerce")


def load_source_data():
    """The sheets of the paper's Source Data (MOESM4) used here, as frames."""
    import openpyxl
    wb = openpyxl.load_workbook(io.BytesIO(_get(SOURCE_DATA)), data_only=True, read_only=True)

    def sheet(name, c0, c1, header=0):
        rows = [list(r[c0:c1]) + [None] * (c1 - c0 - len(r[c0:c1])) for r in wb[name].iter_rows(values_only=True)]
        d = pd.DataFrame(rows[header + 1:], columns=[str(x) for x in rows[header]])
        for c in d:
            if d[c].map(lambda v: isinstance(v, str)).any():
                d[c] = d[c].map(lambda v: v.strip("'") if isinstance(v, str) else v)
        return d

    o = dict(fig1_animals=sheet("Figure 1", 1, 4, 1).dropna(how="all"), fig1_cells=sheet("Figure 1", 6, 9, 1),
             table1=sheet("Table 1", 2, 18), fig2=sheet("Figure 2", 1, 10), fig4=sheet("Figure 4", 2, 5),
             fig4b=sheet("Figure 4", 7, 13), fig5=sheet("Figure 5", 2, 11), sfig2=sheet("Suppl. Figure 2", 2, 12),
             sfig3=sheet("Suppl. Figure 3", 2, 40), sfig1=sheet("Suppl. Figure 1", 2, 7), stab4=sheet("Suppl. Table 4", 5, 11),
             fig3a=sheet("Figure 3", 2, 73), human=sheet("Suppl. Figure 4", 2, 72).dropna(how="all"),
             fig6=sheet("Figure 6", 2, 9), perf=sheet("Figure 3", 76, 577), perf_human=sheet("Suppl. Figure 4", 82, 583))
    wb.close()
    return o


def paper_cells(sd):
    """The paper's per-cell table: 464 marmoset cells, one row each, joined over the sheets that list
    them in the same order, with the label of Table 1's sheet (label_forest, as Figure 3E) and the label of
    Figures 4 and 5 and Supplementary Table 1 (label, 450 cells of layers I to III)."""
    t = sd["table1"].dropna(how="all").reset_index(drop=True)
    n = len(t)
    f2, s2, s3 = (sd[k].iloc[:n].reset_index(drop=True) for k in ("fig2", "sfig2", "sfig3"))
    assert np.allclose(_num(t.AP_half_width), _num(f2["AP_half-width"])) and np.allclose(_num(t.AP_half_width), _num(s2.AP_half_width))
    P = pd.DataFrame(dict(
        area=t.Area.replace("PFC", "LPFC"), label_forest=t.ClassifierLabel.map(dict(pEXC="EXC", FSpI="FSI", NFSpI="NFSI")),
        dend=f2.dendriticType, amplifier=s2.Amplifier.replace("MC700", "MC700B"), RinHD=_num(t.Rin), RinSS=_num(f2.Rin),
        sagRat=_num(t.SagRatio), Rheo=_num(t.Rheo), widTP_LP=_num(t.AP_half_width), tau=_num(t.Tau),
        burst=_num(t.BurstIndex), AdaIdx=_num(t.AdaptationIndex), Vrest=_num(t.RestingMembranePotential),
        lat=_num(t.latency), medInstaRt=_num(t.MedianInstantaneousFiringRate), DFR_P90=_num(t.DFRP90),
        DFR_IQR=_num(t.DFRIQR), fIslope=_num(t.fI_slope), peakLP=_num(s2.APPeak), htTP_LP=_num(s2.APHeight),
        peakUpStrkLP=_num(s2.PeakUpstroke), peakDwStrkLP=_num(s3.peakDwStrkLP), maxRt=_num(s3.maxRt)))
    # Figures 4 and 5 list 450 cells in one order; each is found in the table by Rin, AP width and latency.
    f4, f5 = sd["fig4"].dropna(how="all").reset_index(drop=True), sd["fig5"].dropna(how="all").reset_index(drop=True)
    P["label"], P["fig5_row"] = None, -1
    for r in range(len(f5)):
        k = np.flatnonzero((abs(P.RinHD - float(f4.Rin[r])) < 1e-6) & (abs(P.widTP_LP - float(f4.AP_half_width[r])) < 1e-6)
                           & (abs(P.lat - float(f5.latency[r])) < 1e-3))
        assert len(k) == 1
        P.loc[k[0], ["label", "fig5_row"]] = [str(f5.Label[r]).replace("pEXC", "EXC"), r]
    P["adaptation"] = [float(f5.AdaptationRate[r]) if r >= 0 else np.nan for r in P.fig5_row]
    P["residual"] = [float(_num(f5.RheoResidual)[r]) if r >= 0 else np.nan for r in P.fig5_row]
    P["ahp"] = [float(_num(f5.AHP_amplitude)[r]) if r >= 0 else np.nan for r in P.fig5_row]
    P["fsi_split"] = [f5.FSGroup_SplitLabel[r] if r >= 0 else None for r in P.fig5_row]
    # the 70 named test cells of Figure 3A, for a check of the match
    m = sd["fig3a"]
    m = m[m.Species.astype(str).str.contains("jacch")].reset_index(drop=True)
    P["cell_name"], P["name_age"], P["test_label"] = None, np.nan, None
    for r in range(len(m)):
        k = np.flatnonzero((abs(P.Vrest - float(m.Vrest[r])) < 1e-6) & (abs(P.RinHD - float(m.RinHD[r])) < 1e-6))
        assert len(k) == 1
        P.loc[k[0], "cell_name"], P.loc[k[0], "test_label"] = m.Cell[r], m.labels[r]
        P.loc[k[0], "name_age"] = float(re.search(r"P([\d.]+)Y", m.Age[r])[1])
    return P


# How close two values are to count as the same: about the rounding of the Source Data. These serve to
# identify a cell, and no result depends on them.
SAME = dict(RinHD=.5, RinSS=.5, sagRat=.015, Rheo=.5, widTP_LP=.021, tau=.3, Vrest=.03, lat=.05, medInstaRt=.05,
            DFR_P90=.1, DFR_IQR=.1, fIslope=.002, peakLP=.02, htTP_LP=.2, peakUpStrkLP=3, peakDwStrkLP=2, maxRt=.1,
            AdaIdx=5e-4)


def match_cells(P, d, neighbours=True):
    """Match the paper's cells to the dataset's by the number of features that agree (of 18), as a
    one-to-one assignment. The paper's rows run subject by subject, so in a second pass a candidate gets
    2 points for being of the subject of the nearest clearly matched row above or below. Returns the
    dataset row, the score without those points, and the best score of any other cell. With neighbours=False
    the match stops after the first pass and rests on feature values alone."""
    A = np.zeros((len(P), len(d)))
    for c, t in SAME.items():
        A += abs(P[c].to_numpy(float)[:, None] - d[c].to_numpy(float)[None]) <= t
    i, j = optimize.linear_sum_assignment(-A)
    B = A.copy()
    B[i, j] = -1
    if not neighbours:
        return j, A[i, j].astype(int), B.max(1).astype(int)
    sure = np.flatnonzero(A[i, j] - B.max(1) >= 5)
    sub = d.subject_id.to_numpy()
    C = A.copy()
    for r in range(len(P)):
        k = [sub[j[q]] for q in (sure[sure < r][-1:], sure[sure > r][:1]) for q in q]
        C[r] += 2 * np.isin(sub, k)
    i, j = optimize.linear_sum_assignment(-C)
    B = A.copy()
    B[i, j] = -1
    return j, A[i, j].astype(int), B.max(1).astype(int)


# ---------------------------------------------------------------- classification (Methods, UMAP and cross-species classification)

# The 29 features marked "UMAP input" in Supplementary Table 2, in the order of the Source Data.
UMAP_FEATURES = ("RinHD RinSS tau Rheo sag sagRat lat rheoRt medInstaRt DFR_P90 DFR_P10 DFR_IQR AdaRatB1BLast fIslope "
                 "cvISI HeroAmp heroLat TrghRatio Vrest sagVrest HypRectDelay HypRectInsta widTP_LP thresLP fTrghLP "
                 "sTrghLP peakStrkRatLP AdaRatB1B2 TrghDiff").split()


def scaling(raw, scaled):
    """The linear map from a feature to the paper's scaled value, from cells that have both: the line
    through two cells that the most cells lie on (within 0.01). Scaled values are cut at +-2.5 where the
    paper's are. Returns slope, intercept, lower and upper limit, and the share of cells on the line."""
    ok = np.isfinite(raw) & np.isfinite(scaled)
    x, z = raw[ok], scaled[ok]
    u = abs(z) < 2.499
    xu, zu = x[u], z[u]
    rng = np.random.default_rng(0)                             # which pairs are tried; no result depends on it
    best = (0, 0, 0)
    for _ in range(3000):
        a, b = rng.integers(0, len(xu), 2)
        if xu[a] == xu[b]:
            continue
        s = (zu[a] - zu[b]) / (xu[a] - xu[b])
        c = zu[a] - s * xu[a]
        n = np.sum(abs(zu - s * xu - c) < .01)
        if n > best[0]:
            best = (n, s, c)
    g = abs(zu - best[1] * xu - best[2]) < .02
    s, c = np.polyfit(xu[g], zu[g], 1)
    return s, c, scaled[ok].min(), scaled[ok].max(), g.mean()


def ppca(X, k=16, iters=200, other=None):
    """Probabilistic PCA scores with missing values, by EM (missing values filled from the model), and the share of
    the variance kept. With `other`, also the scores of rows that the model is not fitted on."""
    M = np.isnan(X)
    Y = np.where(M, np.nanmean(X, 0), X)
    for _ in range(iters):
        mu = Y.mean(0)
        U, S, V = np.linalg.svd(Y - mu, full_matrices=False)
        new = np.where(M, mu + (U[:, :k] * S[:k]) @ V[:k], X)
        done = np.max(abs(new - Y)) < 1e-5
        Y = new
        if done:
            break
    var = (S[:k] ** 2).sum() / (S ** 2).sum()
    if other is None:
        return U[:, :k] * S[:k], var
    N = np.where(np.isnan(other), mu, other)
    for _ in range(iters):
        N = np.where(np.isnan(other), mu + (N - mu) @ V[:k].T @ V[:k], other)
    return U[:, :k] * S[:k], var, (N - mu) @ V[:k].T


def embed(Y, fit, new, dims, min_dist, seed, epochs=200):
    """UMAP (199 neighbours) fitted on the rows `fit`; the rows `new` are transformed into it."""
    import umap
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        u = umap.UMAP(n_neighbors=199, min_dist=min_dist, n_components=dims, n_epochs=epochs, random_state=seed, n_jobs=1)
        E = np.empty((len(Y), dims))
        E[fit] = u.fit_transform(Y[fit])
        if len(new):
            E[new] = u.transform(Y[new])
    return E


_C = {}


def classifier_init(data):
    """Give a worker process the arrays of classify_once."""
    _C.update(data)


def classify_once(seed):
    """One repetition of Methods, "UMAP and cross-species classification". Draws the test sets, fits the
    3-component UMAP without them, trains a random forest with equal class priors on the remaining
    labelled mouse cells, and tests it, on the UMAP features and on the raw features. The forest's
    settings are not in the paper: 100 trees and the library's defaults are an assumption. With
    `variants` in the data, forests with other settings, and a UMAP on components fitted without the test cells,
    are tested on the same splits. With `fixed` in the data (mouse and marmoset test cells), no test set is drawn."""
    from sklearn.ensemble import RandomForestClassifier
    c = _C
    rng = np.random.default_rng(seed)
    pick = lambda pools: np.concatenate([rng.choice(p, n, replace=False) for p, n in pools])
    te_m, te_c = c["fixed"] if "fixed" in c else (pick(c["mouse_pools"]), pick(c["marmoset_pools"]))
    te_h, lab = c["human"], c["truth"]
    tr = np.setdiff1d(c["mouse_labelled"], te_m)
    held = np.concatenate([te_m, te_c, te_h])
    s = int(rng.integers(2 ** 31))
    E = embed(c["Y"], np.setdiff1d(np.arange(len(c["Y"])), held), held, 3, .25, s, c.get("epochs", 200))
    out = {}
    runs = [("umap", E, {}), ("raw", c["raw"], {})]
    if c.get("variants"):
        fit = np.setdiff1d(np.arange(len(c["Y"])), held)
        Y2 = np.empty_like(c["Y"])
        Y2[fit], _, Y2[held] = ppca(c["Z"][fit], other=c["Z"][held])
        runs += [("umap, components fitted without the test cells", embed(Y2, fit, held, 3, .25, s), {})]
        filled = np.where(np.isnan(c["raw"]), np.nanmedian(c["raw"][tr], axis=0), c["raw"])
        runs += [("raw, missing values as the training median", filled, {})]
        for tag, kw in (("5 cells per leaf", dict(min_samples_leaf=5)), ("no class weights", dict(class_weight=None)),
                        ("bagged trees, all features at each split", dict(max_features=None))):
            runs += [("umap, " + tag, E, kw), ("raw, " + tag, c["raw"], kw)]
    for name, X, kw in runs:
        f = RandomForestClassifier(**{**dict(n_estimators=100, class_weight="balanced", random_state=s, n_jobs=1), **kw})
        f.fit(X[tr], lab[tr])
        p = f.predict(X)
        out[name] = [np.mean(p[t] == lab[t]) for t in (te_m, te_c, te_h)]
        out[name + "_conf"] = np.array([[np.sum((lab[te_c] == a) & (p[te_c] == b)) for b in range(3)] for a in range(3)])
        out[name + "_pred"] = p[c["marmoset"]].astype(np.int8)
    return out


# ---------------------------------------------------------------- morphology

def morphology(swc):
    """Length, endings and surface by SWC type (2 axon, 3 basal, 4 apical dendrite), with the two readings
    of a "median length": over endings, the path distance to the soma (path), and over the segments between
    branch points, ends and roots, the segment length (seg)."""
    w = {k.split("/")[-1]: np.asarray(v[0]).astype(float) for k, v in swc.items()}
    X = np.c_[w["X"], w["Y"], w["Z"]]
    idx, par, ty = (w[k].astype(int) for k in ("Index", "Parent", "Type"))
    r = w["Radius"]
    pos = {q: i for i, q in enumerate(idx)}
    pi = np.array([pos.get(q, -1) for q in par])
    has = pi >= 0
    L = np.where(has, np.linalg.norm(X - X[pi], axis=1), 0)
    S = np.where(has, np.pi * (r + r[pi]) * np.sqrt(L ** 2 + (r - r[pi]) ** 2), 0)   # frustum
    kids = np.bincount(pi[has], minlength=len(idx))
    o = dict(types=" ".join(map(str, np.unique(ty))))
    todo, dist, seg = list(np.flatnonzero(~has)), np.zeros(len(idx)), np.zeros(len(idx))
    child = pd.Series(np.arange(len(idx))[has]).groupby(pi[has]).apply(list).to_dict()
    while todo:                                                # from the roots outwards
        i = todo.pop()
        for q in child.get(i, []):
            dist[q] = dist[i] + L[q]
            seg[q] = L[q] + (seg[i] if kids[i] == 1 and has[i] and ty[i] == ty[q] else 0)
            todo.append(q)
    for t, n in ((2, "axon"), (3, "basal"), (4, "apical")):
        k = ty == t
        o[n + "_len"], o[n + "_surf"], o[n + "_ends"] = L[k].sum(), S[k].sum(), int((k & (kids == 0)).sum())
        e = k & (kids == 0)
        o[n + "_path"] = np.median(dist[e]) if e.any() else np.nan
        e = k & (kids != 1)
        o[n + "_seg"] = np.median(seg[e]) if e.any() else np.nan
    return o


def named_split(sd, P, data, row, features):
    """The one split the Source Data name (Figure 3A: 1191 training, 151 mouse test and 70 marmoset test cells) with
    that sheet's own labels. features "here": the marmoset features computed from the files. "paper": the paper's
    scaled values for the UMAP and its raw values for the 70 cells (it gives raw values for no other cell)."""
    m, F = sd["fig3a"], UMAP_FEATURES
    a = m.index[m.Cell == "Cell"]
    tm = m.loc[a[0] + 1:a[1] - 1].dropna(how="all")
    key = lambda t: [tuple(np.round(v, 2)) for v in t[["htTP_LP", "peakUpStrkLP", "peakDwStrkLP"]].apply(_num).to_numpy()]
    z = sd["sfig3"].dropna(how="all")
    zm, zc = (z[z.Species.astype(str).str.contains(k)] for k in ("Mus", "jacch"))
    at = {k: i for i, k in enumerate(key(zm))}
    te_m = np.array([at[k] for k in key(tm)])
    code = dict(pEXC=0, NFSpI=1, FSpI=2)
    named = np.flatnonzero(P.cell_name.notna())
    nm, o = len(zm), dict(data)
    if features == "here":
        te_c = nm + np.searchsorted(data["keep"], np.asarray(row)[named])
        assert (data["keep"][te_c - nm] == np.asarray(row)[named]).all()
        o["raw"] = data["raw"].copy()
    else:
        te_c, nh = nm + named, len(data["human"])
        o["Z"] = np.r_[data["Z"][:nm], zc[F].apply(_num).to_numpy(), data["Z"][data["human"]]]
        o["Y"] = ppca(o["Z"])[0]
        o["raw"] = np.full((len(o["Z"]), len(F)), np.nan)
        o["raw"][:nm], o["raw"][-nh:] = data["raw"][:nm], data["raw"][data["human"]]
        rows = m.loc[a[1] + 1:].dropna(how="all").set_index("Cell").loc[P.cell_name[named]]
        o["raw"][te_c] = rows[F].apply(_num).replace([np.inf, -np.inf], np.nan).to_numpy()
        o["marmoset"], o["human"] = np.arange(nm, nm + len(zc)), np.arange(nm + len(zc), len(o["Z"]))
    t = np.full(len(o["Y"]), -1)
    t[:nm], t[o["human"]] = data["truth"][:nm], data["truth"][data["human"]]
    t[te_c] = P.test_label[named].map(code)
    o.update(truth=t, fixed=(te_m, te_c), variants=False)
    return o


def classifier_data(sd, P, d, row):
    """Arrays for the classification: mouse cells (features and labels from the Source Data), the
    dataset's cells (features computed here) and the 68 human test cells (Source Data). The Source Data give
    scaled features for the 1909 mouse cells and raw features only for the 1342 labelled ones and for 68
    of the 401 human cells, so the other 333 human cells are not in the embedding."""
    F = UMAP_FEATURES
    z = sd["sfig3"].dropna(how="all")
    zm = z[z.Species.astype(str).str.contains("Mus")]
    zc = z[z.Species.astype(str).str.contains("jacch")]
    m = sd["fig3a"]
    m = m[m.Species.astype(str).str.contains("Mus")].reset_index(drop=True)
    X = d[F].astype(float).replace([np.inf, -np.inf], np.nan)
    keep = np.flatnonzero(X.isna().sum(axis=1) <= .25 * len(F))    # Methods: more than 25% missing excluded
    Xc, H = X.iloc[keep].to_numpy(), sd["human"][F].apply(_num).to_numpy()
    info, Zc, Zh = [], np.empty_like(Xc), np.empty_like(H)
    for q, f in enumerate(F):
        s, c, lo, hi, g = scaling(X[f].to_numpy()[row], _num(zc[f]).to_numpy())
        info.append((f, s, c, g))
        Zc[:, q], Zh[:, q] = np.clip(s * Xc[:, q] + c, -2.5 if lo <= -2.499 else None, 2.5 if hi >= 2.499 else None), \
            np.clip(s * H[:, q] + c, -2.5, 2.5)
    Zm = zm[F].apply(_num).to_numpy()
    # labelled mouse cells: found among the 1909 by three columns that both sheets hold unscaled
    key = lambda t: [tuple(np.round(v, 2)) for v in t[["htTP_LP", "peakUpStrkLP", "peakDwStrkLP"]].apply(_num).to_numpy()]
    at = {k: i for i, k in enumerate(key(zm))}
    im = np.array([at[k] for k in key(m)])
    _, first = np.unique(im, return_index=True)
    m, im = m.iloc[np.sort(first)], im[np.sort(first)]
    code = dict(pEXC=0, NFSpI=1, FSpI=2)
    nm, nc = len(Zm), len(Zc)
    n = nm + nc + len(Zh)
    truth = np.full(n, -1)
    truth[im] = m.labels.map(code)
    raw = np.full((n, len(F)), np.nan)
    raw[im] = m[F].apply(_num).to_numpy()
    raw[nm:nm + nc], raw[nm + nc:] = Xc, H
    raw[~np.isfinite(raw)] = np.nan
    truth[nm + nc:] = sd["human"].labels.map(code)
    # marmoset truth: spiny cells are EXC; aspiny cells with the paper's label FSI or NFSI (assumption)
    lab = pd.Series(None, index=d.index, dtype=object)
    lab.iloc[row] = P.label.where(P.label.notna(), P.label_forest).to_numpy()
    den = pd.Series("NA", index=d.index)
    den.iloc[row] = P.dend.to_numpy()
    tc = np.full(len(d), -1)
    tc[(den == "S").to_numpy()] = 0
    tc[((den == "A") & (lab == "NFSI")).to_numpy()] = 1
    tc[((den == "A") & (lab == "FSI")).to_numpy()] = 2
    truth[nm:nm + nc] = tc[keep]
    Z = np.r_[Zm, Zc, Zh]
    Y, var = ppca(Z)
    mt = sd["fig3a"]
    a = mt.index[mt.Cell == "Cell"]                            # the sheet's test blocks: mouse, then marmoset
    comp = lambda t: [int((t.labels == k).sum()) for k in code]
    mix_m = comp(mt.loc[a[0] + 1:a[1] - 1].dropna(how="all"))
    mix_c = comp(mt.loc[a[1] + 1:].dropna(how="all"))
    ix = np.arange(n)
    pools = lambda lo, hi, mix: [(ix[(ix >= lo) & (ix < hi) & (truth == k)], mix[k]) for k in range(3)]
    return dict(Y=Y, Z=Z, raw=raw, truth=truth, mouse_labelled=np.sort(im), human=ix[nm + nc:], marmoset=ix[nm:nm + nc],
                keep=keep, mouse_pools=pools(0, nm, mix_m), marmoset_pools=pools(nm, nm + nc, mix_c)), \
        pd.DataFrame(info, columns=["feature", "slope", "intercept", "share_on_line"]), var
