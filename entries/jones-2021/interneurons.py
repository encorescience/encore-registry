"""Loading and measures for Aery Jones et al. (2021), Cell Reports 37, 110159, on DANDI:000165.

Each NWB file holds one session: 1 kHz LFP (0.1-300 Hz) on 32 sites, MUA spike times per site
(the units table), the mouse's position, and electrode labels (`location`) that name each site's
layer. `process_session` reads one file, streamed, and reduces it to the per-event, per-bin and
per-session values the claims use; `lmm_*` fit the paper's linear mixed models.

Where each parameter comes from:
- Sites. The SWR site is the CA1-pyr site labelled "pyr 1" (code getvalidrips.m and ripdescript.m
  select `contains($layer,'pyr 1')`; only a label whose region is CA1-pyr is taken, so that a
  "ca3-pyr 1" label cannot match). The MUA site of a region is the cell-layer site with the most
  spikes (Methods, "The site closest to the center of the cell layer, as determined by highest
  MUA, was used for MUA analysis"); the files' "mua" labels (code runRTMUA.m,
  `contains($layer,'mua')`) often mark another site, and the labelled site is run as a variant.
  CA3 SWRs are detected on the CA3 pyramidal-layer site with the most spikes (Methods, paragraph
  5, the centre of a layer is the site with the highest MUA), and on the labelled CA3 "mua" site
  as a variant. Regions: CA1-pyr, CA1-sr; CA3 = pyr and sr;
  DG = hilus and granule cell layer (Methods, paragraphs 3 and 7).
- Velocity. Position smoothed by filtfilt with a Gaussian of sigma 15 samples over 60 points, then
  distance over the mean frame interval (code extract_pos.m, gaussian(30*0.5, 60), and
  ag_addvelocity.m). Rest is time after velocity has been below 1 cm/s for more than 30 s (Methods,
  paragraph 2; code get2dstate immobilecutoff 1, immobilitytime > 30). Run is velocity above 1
  cm/s (Methods, paragraph 7). LFP time outside the span of the position timestamps has no
  velocity and is neither rest nor run.
- SWRs. 125-200 Hz band, Hilbert envelope smoothed with a 4 ms Gaussian, above mean + 3 SD of the
  whole session's envelope for at least 15 ms, start and end where the envelope returns to the
  mean (Methods, paragraph 2; code ag_extractripples.m). Events whose start or end is outside rest,
  within 0.4 s of the session's edges, or with envelope peaks above the trigger site's 5 SD
  threshold on 16 or more sites are dropped (code getvalidrips.m, which compares each site's
  events with the trigger site's absolute 5 SD level, `r.std*5+r.baseline`). Size is (peak -
  mean) / SD (code, maxthresh). SWR-locked windows (SG power, coherence, CSD) start at the
  threshold crossing (code RTspecgram3.m, RTcoh.m and RTCSD.m use `threshind`; Methods, "0-100 ms
  after ripple detection").
- Chains. A SWR is in a chain when another starts within 200 ms of its end, intervals running
  into excluded time not counted (claims file; code ripdescript.m, interriptimes < 0.2). The
  two-sided indicator (either neighbour within 200 ms) is kept as a variant.
- MUA clock. Spike times are not on the LFP clock in most sessions (`mua_clock`). Variants move a
  session's spikes by its estimated lag, only where the lag has a clear peak (r > 0.1).
- Filters. The paper uses equiripple FIR filters whose coefficients are not published; a 4th-order
  Butterworth filter applied forwards and backwards is used here (a standard choice).
- Multitaper estimates use tapers [3 5] (time-bandwidth 3, 5 tapers; code continuous_specgram.m,
  RTcoh.m), 1 s windows during run (Methods, paragraph 7) and 100 ms windows around SWRs
  (Methods, paragraph 3).
- Comodulation. Tort's modulation index of the band amplitude over 5-11 Hz theta phase, 35 phase
  bins (claim fig5g-sg-theta-modulation, from code comod.m), per 1 s bin of run.
"""
import json
import os
import socket
import time
import urllib.request

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")  # many small fits and FFTs run in parallel processes
socket.setdefaulttimeout(120)  # a stalled read raises and is retried, never hangs the run

import h5py
import numpy as np
import pandas as pd
import remfile
from scipy import fft, signal, stats, optimize
from scipy.ndimage import gaussian_filter1d

DANDISET = "000165"
VERSION = "0.211118.1526"
API = "https://api.dandiarchive.org/api"
FS = 1000.0

BANDS = {"ripple": (125, 200), "sw": (None, 30), "sg_rest": (30, 50), "theta": (5, 11),
         "sg": (20, 50), "fg": (50, 110), "ds": (5, 100)}


# ---------------------------------------------------------------- archive access
def _get(url):
    for k in range(5):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return json.load(r)
        except Exception:
            if k == 4:
                raise
            time.sleep(2 * (k + 1))


def list_assets():
    """All assets of the pinned version, with subject, session number and session kind."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    rows = []
    while url:
        d = _get(url)
        rows += [dict(path=a["path"], asset_id=a["asset_id"], size=a["size"]) for a in d["results"]]
        url = d["next"]
    df = pd.DataFrame(rows)
    df["subject"] = df.path.str.extract(r"sub-([^/]+)/")[0]
    df["kind"] = df.path.str.extract(r"(HomeCage|LinearTrack)")[0]
    df["sesn"] = df.path.str.extract(r"ses-[A-Za-z]+(\d+)")[0].astype(int)
    return df.sort_values(["subject", "kind", "sesn", "path"]).reset_index(drop=True)


def open_asset(asset_id):
    url = f"{API}/assets/{asset_id}/download/"
    req = urllib.request.Request(url, headers={"Range": "bytes=0-0"})  # the S3 URL refuses HEAD
    for k in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                s3 = r.geturl()
            return h5py.File(remfile.File(s3), "r")
        except Exception:
            if k == 4:
                raise
            time.sleep(2 * (k + 1))


def _s(x):
    return x.decode() if isinstance(x, bytes) else str(x)


def read_meta(f):
    g = f["general"]
    e = g["extracellular_ephys/electrodes"]
    return dict(
        subject=_s(g["subject/subject_id"][()]), genotype=_s(g["subject/genotype"][()]),
        sex=_s(g["subject/sex"][()]), virus=_s(g["virus"][()]), pharm=_s(g["pharmacology"][()]),
        session_id=_s(g["session_id"][()]), description=_s(f["session_description"][()]),
        start=_s(f["session_start_time"][()]), device=_s(g["devices/array"].attrs["description"]),
        locations=[_s(x) for x in e["location"][()]],
        shank=[_s(x) for x in e["group_name"][()]],
        rel_y=e["rel_y"][()], rel_z=e["rel_z"][()],
    )


# ---------------------------------------------------------------- sites
def site_role(label):
    """Region of an electrode label: CA1-pyr, CA1-sr, CA1-slm, CA3-pyr, CA3-sr, DG-hil, DG-gc."""
    w = label.split()
    if not w:
        return None
    a = w[0]
    if a.startswith("ca1-pyr"):
        return "CA1-pyr"
    if a == "ca1-sr":
        return "CA1-sr"
    if a == "ca1-slm":
        return "CA1-slm"
    if a.startswith("ca3-pyr"):
        return "CA3-pyr"
    if a == "ca3-sr":
        return "CA3-sr"
    if a in ("dg-hil",) or (a == "dg-val" and len(w) > 1 and w[1] == "hil"):
        return "DG-hil"
    if a in ("dg-gc", "dg-low") and (a == "dg-gc" or (len(w) > 1 and w[1] == "gc")):
        return "DG-gc"
    if a == "dg-val" and len(w) > 1 and (w[1] == "gc" or (w[1] == "low" and len(w) > 2 and w[2] == "gc")):
        return "DG-gc"
    return None


def region_of(role):
    if role is None:
        return None
    return {"CA1-pyr": "CA1", "CA1-sr": "CA1", "CA1-slm": "CA1", "CA3-pyr": "CA3", "CA3-sr": "CA3",
            "DG-hil": "DG", "DG-gc": "DG"}[role]


def sites(locations):
    roles = [site_role(x) for x in locations]
    out = {"roles": roles}
    out["swr"] = [i for i, x in enumerate(locations) if "pyr 1" in x and roles[i] == "CA1-pyr"]
    mua = [i for i, x in enumerate(locations) if "mua" in x]
    out["mua"] = {}
    for i in mua:
        w = locations[i].split()[0]
        reg = "CA1" if w.startswith("ca1") else "CA3" if w.startswith("ca3") else "DG" if w.startswith("dg") else None
        out["mua"][reg] = i
    out["CA1-pyr"] = [i for i, r in enumerate(roles) if r == "CA1-pyr"]
    out["CA1-sr"] = [i for i, r in enumerate(roles) if r == "CA1-sr"]
    out["CA3"] = [i for i, r in enumerate(roles) if r in ("CA3-pyr", "CA3-sr")]
    out["CA3-pyr"] = [i for i, r in enumerate(roles) if r == "CA3-pyr"]
    out["DG"] = [i for i, r in enumerate(roles) if r in ("DG-hil", "DG-gc")]
    out["DG-gc"] = [i for i, r in enumerate(roles) if r == "DG-gc"]
    return out


# ---------------------------------------------------------------- signal tools
_SOS = {}


def bandpass(x, band, axis=-1):
    """4th-order Butterworth, forwards and backwards (standard choice; the paper's equiripple
    coefficients are not published)."""
    if band not in _SOS:
        lo, hi = band
        if lo is None:
            _SOS[band] = signal.butter(4, hi, "lowpass", fs=FS, output="sos")
        else:
            _SOS[band] = signal.butter(4, [lo, hi], "bandpass", fs=FS, output="sos")
    return signal.sosfiltfilt(_SOS[band], x, axis=axis)


def envelope(x):
    n = x.shape[-1]
    return np.abs(signal.hilbert(x, fft.next_fast_len(n), axis=-1)[..., :n])


def smooth4ms(env):
    return gaussian_filter1d(env, 4.0, mode="nearest")  # 4 ms at 1 kHz


def velocity(ts, xy):
    """Smoothed speed (cm/s) on the position clock (code extract_pos.m, ag_addvelocity.m)."""
    k = signal.windows.gaussian(60, 15)
    k = k / k.sum()
    p = xy.copy()
    if len(p) > 3 * len(k):
        p = signal.filtfilt(k, [1.0], p, axis=0)
    frametime = (ts[-1] - ts[0]) / len(ts)
    v = np.zeros(len(ts))
    v[1:] = np.sqrt((np.diff(p, axis=0) ** 2).sum(1)) / frametime
    v[0] = v[1]
    return v


def rest_mask(ts, vel, n, cutoff=1.0, mintime=30.0):
    """Boolean mask on the 1 kHz LFP clock: velocity below cutoff for more than `mintime` s."""
    t = np.arange(n) / FS
    v = np.interp(t, ts, vel, left=np.nan, right=np.nan)  # no velocity outside the tracked span
    still = v < cutoff
    out = np.zeros(n, bool)
    d = np.diff(np.r_[0, still.astype(int), 0])
    starts, ends = np.where(d == 1)[0], np.where(d == -1)[0]
    m = int(mintime * FS)
    for s, e in zip(starts, ends):
        if e - s > m:
            out[s + m:e] = True
    return out


def run_mask(ts, vel, n, cutoff=1.0):
    t = np.arange(n) / FS
    return np.interp(t, ts, vel, left=np.nan, right=np.nan) > cutoff


def detect(env, thresh, base, mindur):
    """Events where env exceeds thresh for >= mindur samples, extended to where env crosses base
    (code extracteventsnew as called in ag_extractripples.m). Returns start, end (exclusive),
    peak index and peak value, and sets `detect.thresh` to each event's first threshold crossing."""
    above = env > thresh
    d = np.diff(np.r_[0, above.astype(np.int8), 0])
    s, e = np.where(d == 1)[0], np.where(d == -1)[0]
    keep = (e - s) >= mindur
    s, e = s[keep], e[keep]
    if len(s) == 0:
        z = np.zeros(0, int)
        detect.thresh = z
        return z, z, z, np.zeros(0)
    below = np.where(env <= base)[0]
    i = np.searchsorted(below, s) - 1
    st = np.where(i >= 0, below[np.clip(i, 0, None)] + 1, 0)
    j = np.searchsorted(below, e)
    en = np.where(j < len(below), below[np.clip(j, 0, len(below) - 1)], len(env))
    # merge events that share an extended span
    keep = np.r_[True, st[1:] >= en[:-1]]
    grp = np.cumsum(keep) - 1
    ust = st[keep]
    uen = np.zeros(len(ust), int)
    pk = np.zeros(len(ust), int)
    for g in range(len(ust)):
        m = grp == g
        uen[g] = en[m].max()
    for g in range(len(ust)):
        seg = env[ust[g]:uen[g]]
        pk[g] = ust[g] + int(np.argmax(seg))
    detect.thresh = s[keep]  # first crossing of each merged event
    return ust, uen, pk, env[pk]


def _dpss(n, nw=3, k=5):
    return signal.windows.dpss(n, nw, k)


def mt_power(segs, band, nw=3, k=5):
    """Multitaper power (per Hz, uV^2/Hz) of each row of `segs`, mean over `band`."""
    n = segs.shape[-1]
    tap = _dpss(n, nw, k)
    fr = np.fft.rfftfreq(n, 1 / FS)
    sel = (fr >= band[0]) & (fr <= band[1])
    X = np.fft.rfft(segs[..., None, :] * tap, axis=-1)[..., sel]
    return (np.abs(X) ** 2).mean(-2).mean(-1) / FS * 2


def mt_power_bands(segs, bands, nw=3, k=5):
    n = segs.shape[-1]
    tap = _dpss(n, nw, k)
    fr = np.fft.rfftfreq(n, 1 / FS)
    X = np.fft.rfft(segs[..., None, :] * tap, axis=-1)
    S = (np.abs(X) ** 2).mean(-2) / FS * 2
    return {b: S[..., (fr >= lo) & (fr <= hi)].mean(-1) for b, (lo, hi) in bands.items()}, X, fr


def mt_coherence(X1, X2, fr, band):
    """Multitaper coherence from taper spectra (..., tapers, freqs), mean over band."""
    sel = (fr >= band[0]) & (fr <= band[1])
    a, b = X1[..., sel], X2[..., sel]
    s12 = (a * np.conj(b)).mean(-2)
    s11 = (np.abs(a) ** 2).mean(-2)
    s22 = (np.abs(b) ** 2).mean(-2)
    return (np.abs(s12) / np.sqrt(s11 * s22)).mean(-1)


def modulation_index(phase, amp, nbin=35):
    """Tort modulation index: normalized KL divergence of mean amplitude over phase bins."""
    edges = np.linspace(-np.pi, np.pi, nbin + 1)
    idx = np.clip(np.digitize(phase, edges) - 1, 0, nbin - 1)
    m = np.bincount(idx, weights=amp, minlength=nbin) / np.maximum(np.bincount(idx, minlength=nbin), 1)
    p = m / m.sum()
    p = p[p > 0]
    return (np.log(nbin) + (p * np.log(p)).sum()) / np.log(nbin)


def peak_freqs(x):
    """Instantaneous frequencies (Hz) from intervals between successive peaks (code
    calcRUNinstfreq.m, findpeaks)."""
    pk = signal.find_peaks(x)[0]
    return FS / np.diff(pk)


def moments(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    lv = np.log(v[v > 0])
    return dict(n=len(v), s1=v.sum(), s2=(v ** 2).sum(), s3=(v ** 3).sum(), min=v.min() if len(v) else np.nan,
                ln=len(lv), l1=lv.sum(), l2=(lv ** 2).sum(), l3=(lv ** 3).sum())


# ---------------------------------------------------------------- per session
def _mua(f, nsites):
    idx = f["units/spike_times_index"][()]
    st = f["units/spike_times"][()]
    el = f["units/electrodes"][()]
    out = [np.zeros(0)] * nsites
    lo = 0
    for k, hi in enumerate(idx):
        out[el[k]] = np.sort(st[lo:hi])
        lo = hi
    return out


def _bins_rate(spk, mask, binsize):
    """Spike rate in consecutive bins of `binsize` s over valid samples (code contMUA.m and
    RTMUA.m: bins whose start is valid)."""
    n = len(mask)
    step = int(binsize * FS)
    starts = np.arange(0, n - step + 1, step)
    ok = mask[starts]
    counts = np.histogram(spk, bins=np.r_[starts, starts[-1] + step] / FS)[0]
    return counts[ok] / binsize


def _concat_bins(mask, binlen=1000):
    """Indices of consecutive valid samples, cut into bins of binlen (code: validtimes(1:1000:end))."""
    idx = np.where(mask)[0]
    nb = len(idx) // binlen
    return idx[:nb * binlen].reshape(nb, binlen)


def process_session(asset_id, kind):
    t0 = time.time()
    f = open_asset(asset_id)
    meta = read_meta(f)
    lfp_ds = f["processing/ecephys/LFP/ElectricalSeries/data"]
    meta["rate"] = float(f["processing/ecephys/LFP/ElectricalSeries/starting_time"].attrs["rate"])
    meta["lfp_t0"] = float(f["processing/ecephys/LFP/ElectricalSeries/starting_time"][()])
    meta["conversion"] = float(lfp_ds.attrs["conversion"])
    meta["lfp_unit"] = _s(lfp_ds.attrs["unit"])
    pos = f["processing/behavior/Position/SpatialSeries"]
    ts = pos["timestamps"][()]
    xy = pos["data"][()]
    lfp = lfp_ds[()]  # (n, 32) int16, microvolts (conversion 1.0 in every file; checked in the notebook)
    mua = _mua(f, lfp.shape[1])
    f.close()
    meta["read_s"] = time.time() - t0
    n = lfp.shape[0]
    meta["n"] = n
    meta["pos_t"] = (float(ts[0]), float(ts[-1]), len(ts))
    sw = sites(meta["locations"])["swr"]
    meta["swr_label"] = meta["locations"][sw[0]] if sw else None
    meta["mua_t"] = (float(min([s[0] for s in mua if len(s)] or [np.nan])), float(max([s[-1] for s in mua if len(s)] or [np.nan])))
    vel = velocity(ts, xy)
    meta["xy_range"] = (np.nanmin(xy, 0).tolist(), np.nanmax(xy, 0).tolist())
    st = sites(meta["locations"])
    # MUA site per region: the cell-layer site with the highest MUA (Methods, paragraph 5, and
    # Table S2, which names CA1-pyr, CA3-pyr and DG-gc); the files' "mua" labels are kept apart
    meta["n_spikes"] = [int(len(x)) for x in mua]
    st["mua_label"] = st["mua"]
    st["mua"] = {}
    for reg, key in (("CA1", "CA1-pyr"), ("CA3", "CA3-pyr"), ("DG", "DG-gc")):
        if st[key]:
            st["mua"][reg] = max(st[key], key=lambda c: len(mua[c]))
    meta["sites"] = {k: v for k, v in st.items() if k != "roles"}
    meta["fingerprint"] = (int(n), float(np.abs(lfp[:200000].astype(np.int64)).sum()), float(lfp[n // 2:n // 2 + 200000].astype(np.int64).sum()))
    mua_clock(lfp, mua, st, meta)
    position_clock(lfp, ts, vel, st, meta)
    if kind == "HomeCage":
        out = _rest(lfp, mua, ts, vel, st, meta)
    else:
        out = _run(lfp, mua, ts, vel, st, meta)
    out["meta"] = meta
    meta["proc_s"] = time.time() - t0
    return out


def mua_clock(lfp, mua, st, meta, maxlag=1500):
    """Lag (ms) at which the CA1 MUA rate best follows the CA1 ripple envelope. The correlation of
    the ripple envelope at t with the MUA rate at t + lag is largest at this lag; 0 means the two
    share a clock. The peak correlation, and that at lag 0, are kept."""
    meta["mua_lag_ms"] = np.nan
    if not st["swr"] or "CA1" not in st["mua"]:
        return
    n = lfp.shape[0]
    x = lfp[:, st["swr"][0]].astype(float)
    env = smooth4ms(envelope(bandpass(x, BANDS["ripple"])))
    z = (env - env.mean()) / env.std()
    spk = mua[st["mua"]["CA1"]]
    if len(spk) < 100:
        return
    r = np.bincount(np.clip((spk * FS).astype(int), 0, n - 1), minlength=n).astype(float)
    r = gaussian_filter1d(r, 5)
    r = (r - r.mean()) / r.std()
    cc = signal.fftconvolve(r, z[::-1], mode="full") / n  # index n-1+l is sum z(t) r(t+l)
    lags = np.arange(-maxlag, maxlag + 1)
    seg = cc[n - 1 - maxlag:n + maxlag]
    i = int(np.argmax(seg))
    meta["mua_lag_ms"] = int(lags[i])
    meta["mua_lag_r"] = float(seg[i])
    meta["mua_lag_r0"] = float(seg[maxlag])


def position_clock(lfp, ts, vel, st, meta, maxlag=120):
    """Lag (s) at which CA1 theta (5-11 Hz) amplitude best follows speed, on 0.1 s bins: theta
    rises with running, so a lag far from 0 means position and LFP are on different clocks."""
    meta["pos_lag_s"] = np.nan
    if not st["CA1-pyr"]:
        return
    n = lfp.shape[0]
    x = lfp[:, st["CA1-pyr"][0]].astype(float)
    th = envelope(bandpass(x, BANDS["theta"]))
    nb = n // 100
    th = th[:nb * 100].reshape(nb, 100).mean(1)
    t = (np.arange(nb) + 0.5) * 0.1
    sp = np.interp(t, ts, vel, left=np.nan, right=np.nan)
    ok = np.isfinite(sp)
    if ok.sum() < 600:
        return
    th = gaussian_filter1d(th, 10.0)  # 1 s smoothing of both series
    sp = np.where(ok, gaussian_filter1d(np.nan_to_num(sp), 10.0), np.nan)
    a = (th - th[ok].mean()) / th[ok].std()
    b = np.where(ok, (sp - np.nanmean(sp)) / np.nanstd(sp), 0.0)
    a = np.where(ok, a, 0.0)
    cc = signal.fftconvolve(a, b[::-1], mode="full") / ok.sum()  # index nb-1+l: sum b(t) a(t+l)
    L = int(maxlag / 0.1)
    seg = cc[nb - 1 - L:nb + L]
    i = int(np.argmax(seg))
    meta["pos_lag_s"] = (i - L) * 0.1
    meta["pos_lag_r"] = float(seg[i])
    meta["pos_lag_r0"] = float(seg[L])


def _swr_detect(x, mask, nsd=3.0, mindur=15):
    env = smooth4ms(envelope(bandpass(x.astype(float), BANDS["ripple"])))
    base, sd = env.mean(), env.std()
    s, e, pk, pv = detect(env, base + nsd * sd, base, mindur)
    return env, base, sd, s, e, pk, pv, detect.thresh


def _aligned(spk, meta):
    """Spike times moved onto the LFP clock by the session's lag; all NaN when the lag has no clear
    peak (r <= 0.1), so that the variant drops the session."""
    if not np.isfinite(meta.get("mua_lag_ms", np.nan)) or meta.get("mua_lag_r", 0) <= 0.1:
        return np.full(len(spk), np.nan)
    return spk - meta["mua_lag_ms"] / FS


def _ca3_swrs(lfp, mask, c3, mid1, edges, edge, mua, st, meta, rest_bins):
    """CA3 SWRs at site c3 (detection as for CA1), with overlap with CA1 SWR midpoints, length,
    frequency, size and CA3 MUA (as deposited and realigned), and their rate per 1 min bin."""
    n = lfp.shape[0]
    env3, b3, sd3, s3, e3, pk3, pv3, _ = _swr_detect(lfp[:, c3], mask)
    ok3 = mask[s3] & mask[np.minimum(e3, n - 1)] & (s3 >= edge) & (e3 <= n - edge)
    s3, e3, pv3 = s3[ok3], e3[ok3], pv3[ok3]
    ov = np.array([((mid1 >= a) & (mid1 < b)).any() for a, b in zip(s3, e3)], bool)
    r3 = bandpass(lfp[:, c3].astype(float), BANDS["ripple"])
    if3 = np.array([np.mean(FS / np.diff(signal.find_peaks(r3[a:b])[0])) if b - a > 5 else np.nan for a, b in zip(s3, e3)])
    d3 = pd.DataFrame(dict(start=s3 / FS, end=e3 / FS, length_ms=(e3 - s3).astype(float), ifreq=if3, overlap=ov,
                           size=(pv3 - b3) / sd3))
    if "CA3" in st["mua"]:
        spk = mua[st["mua"]["CA3"]]
        sdb = rest_bins["CA3"].std(ddof=1)
        for col, sp in (("mua_CA3", spk), ("mua_CA3_aligned", _aligned(spk, meta))):
            cnt = np.searchsorted(sp, e3 / FS) - np.searchsorted(sp, s3 / FS, side="right")
            v = (cnt / ((e3 - s3) / FS) - meta["rest_mua_CA3"]) / sdb
            d3[col] = np.nan if (len(sp) and np.isnan(sp).all()) else v
    rate = pd.DataFrame(dict(rate_all=np.histogram(s3, edges)[0] / 60.0, rate_ov=np.histogram(s3[ov], edges)[0] / 60.0))
    return d3, rate


def _nsite(lfp, s, e, thr5):
    """Sites whose ripple envelope exceeds the trigger site's 5 SD level during each event, for the
    16-site noise rule (code getvalidrips.m); each event's sites filtered on a segment padded by
    250 ms, which the 4th-order filter's impulse response does not outlast."""
    n = lfp.shape[0]
    nsite = np.zeros(len(s), int)
    pad = 250
    for k, (a, b) in enumerate(zip(s, e)):
        lo, hi = max(a - pad, 0), min(b + pad, n)
        seg = bandpass(lfp[lo:hi].astype(float), BANDS["ripple"], axis=0)
        en = gaussian_filter1d(np.abs(signal.hilbert(seg, axis=0)), 4.0, axis=0, mode="nearest")
        nsite[k] = int((en[a - lo:max(b - lo, a - lo + 1)].max(0) > thr5).sum())
    return nsite


def _swr_whole(lfp, x, c0):
    """Variant for the position clock: SWRs over the whole session, with no rest criterion and so
    no use of position, detected and validated as in rest; length, size, frequency, chains, SW
    amplitude at site c0 and the rate per 1 min bin."""
    n = lfp.shape[0]
    mask = np.ones(n, bool)
    env, base, sd, s, e, pk, pv, tc = _swr_detect(x, mask)
    edge = int(0.4 * FS)
    valid = (_nsite(lfp, s, e, base + 5 * sd) < 16) & (s >= edge) & (e <= n - edge)
    s, e, pv = s[valid], e[valid], pv[valid]
    rip = bandpass(x, BANDS["ripple"])
    ifreq = np.array([np.mean(FS / np.diff(signal.find_peaks(rip[a:b])[0])) if b - a > 5 else np.nan for a, b in zip(s, e)])
    nxt = np.r_[s[1:], -1]
    chain = np.where(nxt < 0, np.nan, ((nxt - e) / FS < 0.2).astype(float))
    df = pd.DataFrame(dict(start=s / FS, length_ms=(e - s).astype(float), size=(pv - base) / sd, ifreq=ifreq, chain=chain))
    if c0 is not None and len(s):
        sw = envelope(bandpass(lfp[:, c0].astype(float), BANDS["sw"]))
        df["sw_amp"] = np.maximum.reduceat(sw, np.c_[s, np.minimum(e, n - 1)].ravel())[::2]
    else:
        df["sw_amp"] = np.nan
    edges = np.r_[np.arange(0, n, 60000), n]
    rate = pd.DataFrame(dict(rate3=np.histogram(s, edges)[0] / 60.0))
    return df, rate


def _rest(lfp, mua, ts, vel, st, meta):
    n = lfp.shape[0]
    mask = rest_mask(ts, vel, n)
    meta["rest_s"] = mask.sum() / FS
    out = {}
    if not st["swr"] or mask.sum() < 60 * FS:
        out["swr"] = pd.DataFrame()
        return out
    trig = st["swr"][0]
    x = lfp[:, trig].astype(float)
    env, base, sd, s, e, pk, pv, tc = _swr_detect(x, mask)
    nsite = _nsite(lfp, s, e, base + 5 * sd)
    edge = int(0.4 * FS)
    ok = mask[s] & mask[np.minimum(e, n - 1)] & (s >= edge) & (e <= n - edge)
    valid = ok & (nsite < 16)
    meta["swr_detected"] = int(len(s))
    meta["swr_in_rest"] = int(ok.sum())
    meta["swr_noise"] = int((ok & (nsite >= 16)).sum())
    meta["ripple_base_all"] = base
    meta["ripple_sd_all"] = sd
    meta["ripple_base_rest"] = env[mask].mean()
    meta["ripple_sd_rest"] = env[mask].std()
    s, e, pk, pv, tc = s[valid], e[valid], pk[valid], pv[valid], tc[valid]
    size = (pv - base) / sd
    rip = bandpass(x, BANDS["ripple"])
    ifreq = np.array([np.mean(FS / np.diff(signal.find_peaks(rip[a:b])[0])) if b - a > 5 else np.nan for a, b in zip(s, e)])
    # chains: another SWR starts within 200 ms of this one's end, interval not entering excluded time
    nxt = np.r_[s[1:], -1]
    gap = (nxt - e) / FS
    cross = np.array([not mask[a:b].all() if b > a else False for a, b in zip(e, np.maximum(nxt, e))])
    chain_next = np.where((nxt < 0) | cross, np.nan, (gap < 0.2).astype(float))
    prev_gap = np.r_[np.nan, (s[1:] - e[:-1]) / FS]
    prev_cross = np.r_[True, [not mask[a:b].all() if b > a else False for a, b in zip(e[:-1], s[1:])]]
    in_chain2 = np.where(np.isnan(chain_next) & prev_cross, np.nan,
                         ((np.nan_to_num(chain_next) > 0) | ((~prev_cross) & (prev_gap < 0.2))).astype(float))
    df = pd.DataFrame(dict(start=s / FS, end=e / FS, thresh=tc / FS, length_ms=(e - s).astype(float), size=size,
                           ifreq=ifreq, chain=chain_next, chain_two_sided=in_chain2))
    # SW amplitude: max |Hilbert envelope| of the 0-30 Hz trace during the SWR, CA1-sr sites
    swamp = {}
    for c in st["CA1-sr"]:
        sw = envelope(bandpass(lfp[:, c].astype(float), BANDS["sw"]))
        swamp[c] = np.maximum.reduceat(sw, np.c_[s, np.minimum(e, n - 1)].ravel())[::2] if len(s) else np.zeros(0)
    if swamp:
        # reading (a): the CA1-sr site nearest the SWR site on its shank (else the first)
        same = [c for c in st["CA1-sr"] if meta["shank"][c] == meta["shank"][trig]]
        c0 = min(same, key=lambda c: abs(meta["rel_y"][c] - meta["rel_y"][trig])) if same else st["CA1-sr"][0]
        df["sw_amp"] = swamp[c0]
        out["sw_amp_all"] = pd.DataFrame({str(c): v for c, v in swamp.items()})
    else:
        df["sw_amp"] = np.nan
    # MUA during SWRs (code RTMUA.m normrate), and baseline MUA over rest
    rest_bins = {}
    for reg, c in st["mua"].items():
        spk = mua[c]
        inrest = mask[np.clip((spk * FS).astype(int), 0, n - 1)]
        base_rate = inrest.sum() / (mask.sum() / FS)
        r100 = _bins_rate(spk[inrest], mask, 0.1)
        sdb = r100.std(ddof=1)
        cnt = np.searchsorted(spk, e / FS) - np.searchsorted(spk, s / FS, side="right")
        df[f"mua_{reg}"] = (cnt / ((e - s) / FS) - base_rate) / sdb
        sh = _aligned(spk, meta)
        cnt = np.searchsorted(sh, e / FS) - np.searchsorted(sh, s / FS, side="right")
        df[f"mua_{reg}_aligned"] = np.where(np.isnan(sh).all() and len(sh), np.nan, (cnt / ((e - s) / FS) - base_rate) / sdb)
        meta[f"rest_mua_{reg}"] = base_rate
        rest_bins[reg] = r100
    # variant: the site the file labels "mua" in each region
    for reg, c in st.get("mua_label", {}).items():
        if reg is None:
            continue
        spk = mua[c]
        inrest = mask[np.clip((spk * FS).astype(int), 0, n - 1)]
        base_rate = inrest.sum() / (mask.sum() / FS)
        sdb = _bins_rate(spk[inrest], mask, 0.1).std(ddof=1)
        cnt = np.searchsorted(spk, e / FS) - np.searchsorted(spk, s / FS, side="right")
        df[f"mua_{reg}_label"] = (cnt / ((e - s) / FS) - base_rate) / sdb if sdb > 0 else np.nan
    # SWR-triggered SG power (multitaper, 100 ms from detection) per site, and immobility
    # reference windows for z-scoring
    sgp = {}
    sgref = {}
    rest_idx = _concat_bins(mask, 100)
    for c in st["CA1-sr"] + st["CA3"] + st["DG"]:
        xc = lfp[:, c].astype(float)
        segs = np.stack([xc[a:a + 100] for a in tc]) if len(tc) else np.zeros((0, 100))
        sgp[c] = mt_power(segs, BANDS["sg_rest"])
        ref = mt_power(xc[rest_idx], BANDS["sg_rest"])
        sgref[c] = (ref.mean(), ref.std())
    out["sg_swr"] = pd.DataFrame({str(c): v for c, v in sgp.items()})
    out["sg_ref"] = {str(c): v for c, v in sgref.items()}
    # SWR-triggered SG coherence: CA1-sr against CA3 and DG sites; 0-100 ms minus -400 to -300 ms
    # around threshold crossing; SWRs preceded by another within 400 ms excluded (Methods, para 3)
    prev_ok = np.r_[True, (tc[1:] - e[:-1]) > 400] & (tc >= 400)
    coh = {}
    if st["CA1-sr"] and len(s):
        tap = _dpss(100)
        fr = np.fft.rfftfreq(100, 1 / FS)

        def spec(c, off):
            xc = lfp[:, c].astype(float)
            segs = np.stack([xc[a + off:a + off + 100] for a in tc[prev_ok]]) if prev_ok.any() else np.zeros((0, 100))
            return np.fft.rfft(segs[:, None, :] * tap, axis=-1)

        S = {}
        for c in set(st["CA1-sr"] + st["CA3"] + st["DG"]):
            S[c] = (spec(c, 0), spec(c, -400))
        for reg in ("CA3", "DG"):
            vals = []
            for a in st["CA1-sr"]:
                for b in st[reg]:
                    d = mt_coherence(S[a][0], S[b][0], fr, BANDS["sg_rest"]) - mt_coherence(S[a][1], S[b][1], fr, BANDS["sg_rest"])
                    vals.append(d)
            if vals:
                coh[reg] = np.vstack(vals)  # site pairs x SWRs
    out["coh_swr"] = coh
    out["coh_keep"] = prev_ok
    # rest SG power (Table S2): squared envelope of 30-50 Hz signal, and 1 s multitaper power
    restsg = {}
    idx1 = _concat_bins(mask, 1000)
    for reg, cs in (("CA1", st["CA1-sr"]), ("CA3", st["CA3"]), ("DG", st["DG"])):
        if not cs:
            continue
        m_env, s_env, m_mt, s_mt = [], [], [], []
        for c in cs:
            xc = lfp[:, c].astype(float)
            p = envelope(bandpass(xc, BANDS["sg_rest"]))[mask] ** 2
            m_env.append(p.mean())
            s_env.append(p.std())
            q = mt_power(xc[idx1], BANDS["sg_rest"])
            m_mt.append(q.mean())
            s_mt.append(q.std())
        restsg[reg] = dict(env_mean=np.mean(m_env), env_sd=np.mean(s_env), mt_mean=np.mean(m_mt), mt_sd=np.mean(s_mt))
    meta["rest_sg"] = restsg
    # SWR rate per 1 min of rest (code calcriprates2.m timecounts, which divides every bin by 60,
    # the last and shorter one included), 3 SD and 5 SD sets
    vidx = np.where(mask)[0]
    edges = np.r_[vidx[::60000], vidx[-1]]
    out["rate"] = pd.DataFrame(dict(rate3=np.histogram(s, edges)[0] / 60.0,
                                    rate5=np.histogram(s[size >= 5], edges)[0] / 60.0))
    # all-detected denominator for % > 100 ms (code ripdescript.m riplong)
    meta["n_detected_all"] = int(meta["swr_detected"])
    # CA3 SWRs on the CA3-pyr site with the highest MUA; variant on the site labelled "mua" in CA3
    mid1 = (s + e) // 2
    c3 = [c for c in st["CA3-pyr"]]
    if c3:
        c3 = c3[int(np.argmax([len(mua[c]) for c in c3]))]
        out["ca3"], out["rate_ca3"] = _ca3_swrs(lfp, mask, c3, mid1, edges, edge, mua, st, meta, rest_bins)
        meta["ca3_site"] = int(c3)
    c3l = st.get("mua_label", {}).get("CA3")
    if c3l is not None:
        out["ca3_label"], out["rate_ca3_label"] = _ca3_swrs(lfp, mask, c3l, mid1, edges, edge, mua, st, meta, rest_bins)
        meta["ca3_label_site"] = int(c3l)
    # dentate spikes at the DG MUA site (Methods, paragraph 6)
    if "DG" in st["mua"]:
        c = st["mua"]["DG"]
        z = bandpass(lfp[:, c].astype(float), BANDS["ds"])
        z = (z - z.mean()) / z.std()
        pks = signal.find_peaks(z)[0]
        mins = signal.find_peaks(-z)[0]
        i = np.searchsorted(mins, pks)
        okp = (i > 0) & (i < len(mins))
        pks, i = pks[okp], i[okp]
        lm, rm = mins[i - 1], mins[i]
        amp = z[pks] - np.where(np.abs(pks - lm) <= np.abs(rm - pks), z[lm], z[rm])
        la = np.log(np.maximum(amp, 1e-9))
        za = (la - la.mean()) / la.std()
        dur = (rm - lm).astype(float)
        isds = (za > 0.75) & (dur >= 5) & (dur <= 25) & mask[pks]
        ds = pd.DataFrame(dict(peak=pks[isds] / FS, length_ms=dur[isds], amplitude=amp[isds]))
        spk = mua[c]
        cnt = np.searchsorted(spk, rm[isds] / FS) - np.searchsorted(spk, lm[isds] / FS, side="right")
        ds["mua_DG"] = (cnt / (dur[isds] / FS) - meta["rest_mua_DG"]) / rest_bins["DG"].std(ddof=1)
        sh = _aligned(spk, meta)
        cnt = np.searchsorted(sh, rm[isds] / FS) - np.searchsorted(sh, lm[isds] / FS, side="right")
        ds["mua_DG_aligned"] = np.where(np.isnan(sh).all() and len(sh), np.nan,
                                        (cnt / (dur[isds] / FS) - meta["rest_mua_DG"]) / rest_bins["DG"].std(ddof=1))
        out["ds"] = ds
        out["rate_ds"] = pd.DataFrame(dict(rate=np.histogram(pks[isds], edges)[0] / 60.0))
    # CSD on single-shank probes: smooth each site (a + 2b + c)/4 (code RTCSD.m), second spatial
    # difference, sign so that a source is positive; peak source and sink over CA1-sr sites in the
    # 100 ms after SWR onset
    if meta["device"].startswith("A1x32") and st["CA1-sr"] and len(s):
        order = np.argsort(meta["rel_y"])
        srpos = [int(np.where(order == c)[0][0]) for c in st["CA1-sr"]]
        lo_i, hi_i = max(min(srpos), 2), min(max(srpos), lfp.shape[1] - 3)
        src, snk = [], []
        for a in tc:
            seg = lfp[a:a + 100][:, order].astype(float)
            sm = seg.copy()
            sm[:, 1:-1] = (seg[:, :-2] + 2 * seg[:, 1:-1] + seg[:, 2:]) / 4
            csd = -(sm[:, :-2] - 2 * sm[:, 1:-1] + sm[:, 2:])  # column j is site j+1
            part = csd[:, lo_i - 1:hi_i]
            src.append(part.max())
            snk.append(-part.min())
        df["csd_source"] = src
        df["csd_sink"] = snk
    out["swr"] = df
    meta["n_swr"] = len(df)
    out["swr_whole"], out["rate_whole"] = _swr_whole(lfp, x, c0 if swamp else None)
    return out


def _run(lfp, mua, ts, vel, st, meta):
    n = lfp.shape[0]
    mask = run_mask(ts, vel, n)
    meta["run_s"] = mask.sum() / FS
    t = np.arange(n) / FS
    v = np.interp(t, ts, vel, left=np.nan, right=np.nan)
    meta["speed_run"] = v[mask].mean() if mask.any() else np.nan
    meta["speed_all"] = np.nanmean(v)
    out = {}
    idx = _concat_bins(mask, 1000)
    meta["run_bins"] = len(idx)
    if len(idx) < 5:
        return out
    bands = {"theta": BANDS["theta"], "sg": BANDS["sg"], "fg": BANDS["fg"]}
    regs = {"CA1": st["CA1-pyr"], "CA3": st["CA3"], "DG": st["DG"]}
    feats = {}
    X = {}
    fr = None
    for reg, cs in regs.items():
        if not cs:
            continue
        pw = {b: [] for b in bands}
        ratio = []
        mi_sg, mi_fg = [], []
        for c in cs:
            xc = lfp[:, c].astype(float)
            P, Xc, fr = mt_power_bands(xc[idx], bands)
            X[c] = Xc
            for b in bands:
                pw[b].append(P[b])
            ratio.append(P["sg"] / P["fg"])
            ph = np.angle(signal.hilbert(bandpass(xc, BANDS["theta"])[idx], axis=-1))
            asg = np.abs(signal.hilbert(bandpass(xc, BANDS["sg"])[idx], axis=-1))
            afg = np.abs(signal.hilbert(bandpass(xc, BANDS["fg"])[idx], axis=-1))
            mi_sg.append([modulation_index(p, a) for p, a in zip(ph, asg)])
            mi_fg.append([modulation_index(p, a) for p, a in zip(ph, afg)])
        for b in bands:
            feats[f"{b}_pow_{reg}"] = np.mean(pw[b], 0)
        feats[f"sgfg_ratio_{reg}"] = np.mean(ratio, 0)
        feats[f"sg_mi_{reg}"] = np.mean(mi_sg, 0)
        feats[f"fg_mi_{reg}"] = np.mean(mi_fg, 0)
    # coherence CA1-pyr against CA3 and DG sites, per 1 s bin (mean over site pairs) and over all run
    whole = {}
    for reg in ("CA3", "DG"):
        if not regs["CA1"] or not regs[reg]:
            continue
        for b in bands:
            vals = []
            wv = []
            for a in regs["CA1"]:
                for c in regs[reg]:
                    vals.append(mt_coherence(X[a], X[c], fr, bands[b]))
                    sel = (fr >= bands[b][0]) & (fr <= bands[b][1])
                    A, B = X[a][..., sel], X[c][..., sel]
                    s12 = (A * np.conj(B)).mean((0, 1))
                    wv.append((np.abs(s12) / np.sqrt((np.abs(A) ** 2).mean((0, 1)) * (np.abs(B) ** 2).mean((0, 1)))).mean())
            feats[f"{b}_coh_CA1{reg}"] = np.mean(vals, 0)
            whole[f"{b}_coh_CA1{reg}"] = wv
    out["bins"] = pd.DataFrame(feats)
    out["coh_whole"] = whole
    # instantaneous frequency per peak at each region's MUA site (or first site), concatenated run
    freq = {}
    for reg, cs in regs.items():
        if not cs:
            continue
        c = st["mua"].get(reg, cs[0])
        c = c if c in cs else cs[0]
        xc = lfp[:, c].astype(float)
        for b in bands:
            freq[f"{b}_freq_{reg}"] = moments(peak_freqs(bandpass(xc, bands[b])[mask]))
            freq[f"{b}_freq_{reg}"]["mean_session"] = freq[f"{b}_freq_{reg}"]["s1"] / max(freq[f"{b}_freq_{reg}"]["n"], 1)
    out["freq"] = freq
    # MUA in 100 ms bins of run
    mb = {}
    for reg, c in st["mua"].items():
        if reg:
            mb[reg] = _bins_rate(mua[c], mask, 0.1)
    out["mua"] = mb
    return out


# ---------------------------------------------------------------- statistics
def cells_from_values(df, value, log=False, shift=None):
    """Sufficient statistics per animal and treatment cell (n, sum, sum of squares)."""
    v = df[value].astype(float)
    if log:
        v = np.log(v + (shift or 0.0))
    d = df.assign(_v=v)[["animal", "treat", "geno", "_v"]].dropna()
    g = d.groupby(["animal", "treat", "geno"])["_v"]
    return pd.DataFrame(dict(n=g.size(), s1=g.sum(), s2=(d._v ** 2).groupby([d.animal, d.treat, d.geno]).sum())).reset_index()


def log_shift(values):
    """The code's shift before a log (calcLMM.m): when the minimum is <= 0, add -min + 0.001."""
    m = np.nanmin(values)
    return (-m + 0.001) if m <= 0 else 0.0


def _cell_arrays(cells, genos=None):
    """Per animal: cell sizes, means and within-cell sums of squares for vehicle (column 0) and
    CNO (column 1); a missing cell has n = 0."""
    c = cells[cells.n > 0]
    animals = list(dict.fromkeys(c.animal))
    ai = {a: i for i, a in enumerate(animals)}
    A = len(animals)
    n = np.zeros((A, 2))
    s1 = np.zeros((A, 2))
    s2 = np.zeros((A, 2))
    geno = [None] * A
    for row in c.itertuples():
        i, t = ai[row.animal], int(row.treat)
        n[i, t] += row.n
        s1[i, t] += row.s1
        s2[i, t] += row.s2
        geno[i] = row.geno
    mean = np.divide(s1, n, out=np.zeros_like(s1), where=n > 0)
    ssw = np.maximum((s2 - n * mean ** 2).sum(1), 0.0)
    genos = genos or sorted(set(geno))
    gi = np.array([genos.index(g) for g in geno])
    return dict(animals=animals, n=n, mean=mean, ssw=ssw, gi=gi, genos=genos)


_Z = np.array([[1.0, 0.0], [1.0, 1.0]])


def _loglik(theta, d, X, ngeno):
    """Exact ML log-likelihood of y = X beta + Z b + e with b ~ N(0, G_g) per animal, from cell
    statistics (each cell's mean and within-cell sum of squares are sufficient), beta profiled
    by GLS. X is (animals, 2 cells, p) and already scaled by sqrt(n)."""
    ls2 = theta[0]
    s2 = np.exp(ls2)
    Gs = []
    for g in range(ngeno):
        L = np.zeros((2, 2))
        L[np.tril_indices(2)] = theta[1 + 3 * g:4 + 3 * g]
        Gs.append(L @ L.T)
    G = np.stack(Gs)[d["gi"]]
    D = np.sqrt(d["n"])
    Z = D[:, :, None] * _Z[None]
    V = np.einsum("aij,ajk,alk->ail", Z, G, Z) + s2 * np.eye(2)[None]
    Vi = np.linalg.inv(V)
    u = D * d["mean"]
    XtVX = np.einsum("aip,aij,ajq->pq", X, Vi, X)
    XtVy = np.einsum("aip,aij,aj->p", X, Vi, u)
    beta = np.linalg.solve(XtVX, XtVy)
    r = u - X @ beta
    ld = np.linalg.slogdet(V)[1]
    N = d["n"].sum(1)
    k = (d["n"] > 0).sum(1)
    ll = -0.5 * (N * np.log(2 * np.pi) + (N - k) * ls2 + d["ssw"] / s2 + ld - (2 - k) * ls2
                 + np.einsum("ai,aij,aj->a", r, Vi, r))
    return ll.sum(), beta, np.linalg.inv(XtVX), Gs, s2, Vi, r


def _fit(d, X, ngeno):
    N = d["n"].sum()
    k = (d["n"] > 0).sum()
    s2_0 = max(d["ssw"].sum() / max(N - k, 1), 1e-12)
    sd0 = max(np.std(d["mean"][d["n"] > 0]), 1e-6)
    best = None
    for f0 in (1.0, 0.1):
        th0 = np.r_[np.log(s2_0), np.tile([sd0 * f0, 0.0, sd0 * f0], ngeno)]
        r = optimize.minimize(lambda th: -_loglik(th, d, X, ngeno)[0], th0, method="L-BFGS-B")
        if best is None or r.fun < best.fun:
            best = r
    ll, beta, cov, Gs, s2, Vi, res = _loglik(best.x, d, X, ngeno)
    return dict(ll=ll, beta=beta, cov=cov, G=Gs, s2=s2, Vi=Vi, r=res, ok=bool(best.success))


def lmm_treatment(cells):
    """feature ~ treatment + (treatment|animal), ML; F test of the treatment coefficient with
    residual degrees of freedom (code calcLMM.m fitlme, coefTest). Returns coefficient, F, p,
    the number of observations and of animals, and each animal's fitted conditional responses."""
    d = _cell_arrays(cells)
    d["gi"] = np.zeros(len(d["animals"]), int)
    X = np.sqrt(d["n"])[:, :, None] * _Z[None]
    res = _fit(d, X, 1)
    b1 = res["beta"][1]
    F = b1 ** 2 / res["cov"][1, 1]
    N = int(d["n"].sum())
    p = stats.f.sf(F, 1, N - 2)
    # conditional responses: b_a = G Z' V^-1 (u - X beta)
    G = res["G"][0]
    b = np.einsum("jk,alk,alm,am->aj", G, X, res["Vi"], res["r"])
    cond = pd.DataFrame(dict(animal=d["animals"], veh=res["beta"][0] + b[:, 0],
                             cno=res["beta"][0] + res["beta"][1] + b[:, 0] + b[:, 1]))
    return dict(coef=b1, intercept=res["beta"][0], F=F, p=p, N=N, animals=len(d["animals"]), ll=res["ll"],
                cond=cond, converged=res["ok"])


def lmm_genotype(cells):
    """Likelihood ratio test of feature ~ treatment + (treatment|animal) against feature ~
    treatment:genotype + (treatment:genotype|animal) on two pooled genotypes (Quantification,
    paragraph 2). The second model has a mean per genotype and treatment cell and, as each animal
    has one genotype, a separate random-effect covariance per genotype. Chi-square with 9 degrees
    of freedom, as Table S3 gives; the models differ by 5 identifiable parameters (2 fixed effects
    and 3 covariance terms), also returned as `p_df5`."""
    d = _cell_arrays(cells)
    genos = d["genos"]
    gi = d["gi"].copy()
    D = np.sqrt(d["n"])
    X1 = D[:, :, None] * _Z[None]
    d["gi"] = np.zeros(len(gi), int)
    m1 = _fit(d, X1, 1)
    d["gi"] = gi
    X2 = np.zeros((len(gi), 2, 4))
    for a in range(len(gi)):
        X2[a, :, 2 * gi[a]:2 * gi[a] + 2] = X1[a]
    m2 = _fit(d, X2, 2)
    lr = max(2 * (m2["ll"] - m1["ll"]), 0.0)
    return dict(LR=lr, p=stats.chi2.sf(lr, 9), p_df5=stats.chi2.sf(lr, 5),
                coef={genos[0]: m2["beta"][1], genos[1]: m2["beta"][3]})


def lmm_group(cells):
    """feature ~ group + (group|animal) for an unpaired comparison (vehicle baselines, sex), each
    animal contributing one cell: the random slope is not identifiable when each animal is in one
    group, so only the intercept varies by animal. F test of the group coefficient. `cells` has
    one row per animal with n, s1, s2 and x (0 or 1)."""
    n = cells.n.values.astype(float)
    m = cells.s1.values / n
    ssw = np.maximum(cells.s2.values - n * m ** 2, 0).sum()
    x = cells.x.values.astype(float)
    Xr = np.c_[np.ones(len(n)), x]

    def ll(th, full=False):
        s2, tau = np.exp(th[0]), th[1] ** 2
        v = n * tau + s2  # variance of sqrt(n) * mean
        Xs = Xr * np.sqrt(n)[:, None]
        u = np.sqrt(n) * m
        A = Xs.T @ (Xs / v[:, None])
        beta = np.linalg.solve(A, Xs.T @ (u / v))
        r = u - Xs @ beta
        val = -0.5 * (n.sum() * np.log(2 * np.pi) + (n.sum() - len(n)) * th[0] + ssw / s2 + np.log(v).sum() + (r ** 2 / v).sum())
        return (val, beta, np.linalg.inv(A)) if full else val
    s2_0 = max(ssw / max(n.sum() - len(n), 1), 1e-12)
    r = optimize.minimize(lambda th: -ll(th), [np.log(s2_0), np.std(m) + 1e-6], method="L-BFGS-B")
    val, beta, cov = ll(r.x, True)
    F = beta[1] ** 2 / cov[1, 1]
    N = int(n.sum())
    return dict(coef=beta[1], F=F, p=stats.f.sf(F, 1, N - 2), N=N)


def holm(pvals, alpha=0.05):
    """Holm-Bonferroni: boolean significance for each p in a family."""
    p = np.asarray(pvals, float)
    order = np.argsort(p)
    sig = np.zeros(len(p), bool)
    m = len(p)
    for k, i in enumerate(order):
        if p[i] < alpha / (m - k):
            sig[i] = True
        else:
            break
    return sig


def skewness_within(df, value):
    """Skewness of the residuals from animal-and-treatment cell means (reading (a) of the log
    transform: a feature is logged when its residuals are right skewed)."""
    d = df[["animal", "treat", value]].dropna()
    r = d[value] - d.groupby(["animal", "treat"])[value].transform("mean")
    return stats.skew(r)


# ---------------------------------------------------------------- assembling sessions
GROUPS = {"PV-Cre": "PV", "SST-Cre": "SST", "PV-Cre/SST-Cre": "PS"}


def session_table(results):
    """One row per session, from the files' own metadata."""
    rows = []
    for r in results:
        m = r["meta"]
        rows.append(dict(path=r["path"], kind=r["kind"], sesn=r["sesn"], subject=m["subject"], genotype=m["genotype"],
                         virus=m["virus"], sex=m["sex"], pharm=m["pharm"], device=m["device"], start=m["start"],
                         minutes=m["n"] / FS / 60, rest_min=m.get("rest_s", np.nan) / 60, run_min=m.get("run_s", np.nan) / 60,
                         n_swr=m.get("n_swr", np.nan), mua_lag_ms=m.get("mua_lag_ms", np.nan), mua_lag_r=m.get("mua_lag_r", np.nan),
                         mua_lag_r0=m.get("mua_lag_r0", np.nan), pos_lag_s=m.get("pos_lag_s", np.nan), pos_lag_r=m.get("pos_lag_r", np.nan),
                         pos_lag_r0=m.get("pos_lag_r0", np.nan), pos_end_minus_lfp=m["pos_t"][1] - m["n"] / FS, speed_run=m.get("speed_run", np.nan), speed_all=m.get("speed_all", np.nan),
                         fingerprint=m["fingerprint"], description=m["description"], lfp_t0=m["lfp_t0"], conversion=m["conversion"],
                         lfp_unit=m["lfp_unit"], pos_t0=m["pos_t"][0], spike_t0=m["mua_t"][0], swr_label=m["swr_label"],
                         swr_detected=m.get("swr_detected", np.nan), swr_in_rest=m.get("swr_in_rest", np.nan), swr_noise=m.get("swr_noise", np.nan)))
    s = pd.DataFrame(rows)
    s["group"] = np.where(s.virus == "Empty Vector", "EV", s.genotype.map(GROUPS))
    s["treat"] = (s.pharm == "CNO").astype(int)
    s["cohort"] = np.where(s.device.str.startswith("A1x32"), 1,
                           np.where(s.subject.isin(s[s.kind == "LinearTrack"].subject), 3, 2))
    s["duplicate_of"] = None
    seen = {}
    for i, fp in s.fingerprint.items():
        if fp in seen:
            s.loc[i, "duplicate_of"] = s.path[seen[fp]]
        else:
            seen[fp] = i
    return s


def stack(results, sessions, key, keep=None):
    """Concatenate a per-session table with the session's animal, group and treatment."""
    parts = []
    for r, (_, srow) in zip(results, sessions.iterrows()):
        d = r.get(key)
        if d is None or not isinstance(d, pd.DataFrame) or len(d) == 0:
            continue
        d = d.copy()
        d["animal"], d["group"], d["treat"], d["session"], d["cohort"] = srow.subject, srow.group, srow.treat, srow.path, srow.cohort
        d["sex"] = srow.sex
        parts.append(d)
    return pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()


def cells(df, value, groups, log=False, shift=0.0):
    """Animal x treatment sufficient statistics for the groups named, geno coded by group."""
    d = df[df.group.isin(groups)][["animal", "group", "treat", value]].dropna()
    v = d[value].astype(float)
    if log:
        v = np.log(v + shift)
    d = d.assign(_v=v, _v2=v ** 2)
    c = d.groupby(["animal", "group", "treat"]).agg(n=("_v", "size"), s1=("_v", "sum"), s2=("_v2", "sum")).reset_index()
    c["geno"] = c.group
    return c


def cells_from_moments(mom, groups, log=False):
    """Same from per-session moment sums (per-peak frequencies)."""
    m = mom[mom.group.isin(groups)]
    if log:
        c = m.groupby(["animal", "group", "treat"]).agg(n=("ln", "sum"), s1=("l1", "sum"), s2=("l2", "sum")).reset_index()
    else:
        c = m.groupby(["animal", "group", "treat"]).agg(n=("n", "sum"), s1=("s1", "sum"), s2=("s2", "sum")).reset_index()
    c["geno"] = c.group
    return c


def skew_moments(mom, groups, log=False):
    """Skewness of residuals from animal x treatment means, from moment sums."""
    m = mom[mom.group.isin(groups)]
    k = ("ln", "l1", "l2", "l3") if log else ("n", "s1", "s2", "s3")
    c = m.groupby(["animal", "treat"])[list(k)].sum()
    n, s1, s2, s3 = (c[x].values for x in k)
    mu = s1 / n
    m2 = (s2 - 2 * mu * s1 + n * mu ** 2).sum()
    m3 = (s3 - 3 * mu * s2 + 3 * mu ** 2 * s1 - n * mu ** 3).sum()
    N = n.sum()
    return (m3 / N) / (m2 / N) ** 1.5


def process_row(args):
    """Worker for a process pool: (path, asset_id, kind, sesn) -> outputs, retried on network
    errors; a session that still fails is returned with its error, never dropped silently."""
    path, asset_id, kind, sesn = args
    err = None
    for k in range(3):
        try:
            out = process_session(asset_id, kind)
            out.update(path=path, kind=kind, sesn=sesn)
            return out
        except Exception as ex:
            err = repr(ex)
            time.sleep(5 * (k + 1))
    return dict(path=path, kind=kind, sesn=sesn, error=err)


def process_all(assets, workers=4, report_every=50):
    """Process every asset in a pool, largest first; prints progress as it goes."""
    from concurrent.futures import ProcessPoolExecutor, as_completed
    order = assets.sort_values("size", ascending=False)
    args = list(zip(order.path, order.asset_id, order.kind, order.sesn))
    out = {}
    t0 = time.time()
    with ProcessPoolExecutor(workers) as ex:
        futs = {ex.submit(process_row, a): a[0] for a in args}
        for k, fu in enumerate(as_completed(futs), 1):
            out[futs[fu]] = fu.result()
            if k % report_every == 0 or k == len(args):
                print(f"{k} of {len(args)} files after {(time.time() - t0) / 60:.1f} min", flush=True)
    return [out[p] for p in assets.path]
