"""Loading and measures for the thalamic and post-subicular recordings of Peyrache et al. (2015).

Peyrache, Lacroix, Petersen & Buzsaki (2015), Nature Neuroscience 18, 569-575, doi:10.1038/nn.3968.
Data: DANDI:000056 at version 0.261106.1949 (NWB, streamed) and CRCNS:th-1 (unversioned, streamed from the
public bucket crcnsarchive). Nothing is written to disk.

What comes from where:

- Spikes, unit tables, waveforms, LFP, epochs and brain states: DANDI:000056.
- Head direction: DANDI:000056 (the lab's .ang files) where a file has it. Mouse28-140314 and Mouse32-140822
  have none there, and take it from th-1 (PositionFiles.tar.gz and Mouse32-140822.zip). Mouse32-140820 has it
  in neither dataset: it is computed here from the raw LED positions (assumption, `load_session`).
- Brain states: the paper's scoring (`sleep_states`) where the file has it, th-1's .states files for
  Mouse25-140131, Mouse25-140204 and Mouse32-140822, whose NWB files lack it, and for Mouse28-140314 the lab's later buzcode scoring inside the sleep epochs
  (assumption: no other scoring is public). Mouse32-140820 has no scoring at all.

Where the parameters come from. "Methods" is the paper's Methods, "criterion" the claims file:

- Tuning curves: 1 degree bins, 6 degree s.d. smoothing, times without both LEDs left out (Methods, Head
  direction cells). HD cell: concentration > 1, peak > 1 Hz, Rayleigh p < 0.001 (same). The two readings of the
  fit, (hd-a) and (hd-b), are the criterion's.
- Pair correlations: 300 ms bins in waking and REM, 50 ms in SWS (Figure 3a legend). Decoder: 10 ms bins,
  300 ms and 50 ms s.d. windows, at least 6 HD cells (Methods, Bayesian reconstruction), flat prior (criterion).
- Speed fit: chi-squared with 3 degrees of freedom (Methods, Estimation of angular velocity). The average over
  speeds is taken analytically: with r(theta) = sum_k c_k exp(i k theta) and speed s = v x / 3, x ~ chi2(3),
  the mean of exp(i k s tau) is (1 - 2 i k v tau / 3)^(-3/2). It is the same model without a numerical average.
- Information: 10 segments, bits per spike (Methods, Information measures).
- GLM: link exp(x) below 0 and 1 + x above (criterion, after ref 36). The Methods use a derivative-free search;
  the training log-likelihood is concave in the weights for this link, so it has one maximum, and Newton steps
  find the same weights faster (a change of optimiser, not of model).
- Monosynaptic connections: 0.5 ms bins, 10 ms s.d. baseline, 99.9th Poisson percentile, two consecutive
  bins at 1 to 10 ms (Methods, Detection of mono-synaptic connections).
- HD sets (`HD_SETS`): the criterion's readings (hd-a) and (hd-b) decide the outcomes. The lab's stored flags
  (`is_hd_cell`, "lab") are the lab's own result and not a reading of the criterion. They are shown as a variant,
  and settle only which of (hd-a) and (hd-b) to follow where the two disagree on a claim of absence.
- Rate rule: "In all cross-correlation analyses, only cells firing at least at 0.5 Hz in any of the three brain
  states were included" (Methods, Head direction cells). It is applied to pair correlations, noise correlations,
  the correlograms at 0.5 ms and the connections, as "rate-a" (each state) and "rate-b" (at least one).
- Waveform classes (`waveform_features`). The Methods give the duration as "the inverse of the maximum power
  associated frequency in its power spectrum (obtained from a wavelet transform)" and no wavelet. Assumption: a complex
  Morlet wavelet (w0 = 6) with the usual 1/sqrt(scale) normalisation, which conserves energy across scales. Without that factor
  most broad spikes fall below 0.9 ms and few cells are pyramidal, which the notebook shows. The search range,
  400 to 3000 Hz (0.33 to 2.5 ms), and the tapered padding are standard choices; 200 to 5000 Hz is shown too.
- Assumptions, each also stated with the claims that rest on it: the reading of the rate rule where the outcome
  depends on it; the prediction of spike trains has no constant term (`predict_targets`), as the Methods name
  none; the optimal linear estimator, which the paper does not describe, is the criterion's (`waking_decoders`).
- Standard choices that cannot change a result: spikes take the head direction of the nearest video sample;
  the floor of 1e-3 Hz under tuning curves before a logarithm.
"""

from __future__ import annotations

import io
import time
import multiprocessing as mp
import tarfile
import zipfile
import zlib

import fsspec
import h5py
import numba as nb
import numpy as np
import pandas as pd
import remfile
import requests
from dandi.dandiapi import DandiAPIClient
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import brentq, curve_fit, minimize
from scipy.special import i0e, i1e
from scipy.stats import poisson

DANDISET_ID = "000056"
DANDISET_VERSION = "0.261106.1949"
CRCNS_ID = "th-1"
CRCNS_URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/th-1/live/"
PAPER_KEY = "peyrache-2015"

VIDEO_HZ = 39.0625
BIN_S = 0.01
STATES = ("wake", "SWS", "REM")
SMOOTH_S = {"wake": 0.3, "REM": 0.3, "SWS": 0.05}      # decoder windows; also the pair-correlation bins
FLOOR_HZ = 1e-3
TWO_PI = 2 * np.pi
THETA = np.deg2rad(np.arange(360) + 0.5)               # centres of the 1 degree bins


def seed(claim: str, extra: int = 0) -> int:
    """The seed of a claim's generator (docs/protocol.md, "Take every random seed from the claim")."""
    return zlib.crc32(f"{PAPER_KEY}/{claim}".encode()) + extra


def pmap(fn, items, workers=4):
    """Map over items in forked processes, which share the loaded data."""
    items = list(items)
    with mp.get_context("fork").Pool(workers) as pool:
        return pool.map(fn, items, chunksize=1)


def pmap_remote(fn, items, workers=8, patience=45):
    """pmap for short functions that mostly wait for the network. Some connections deliver a few kB/s without ever
    timing out, so an item without a result after `patience` seconds is started again, up to four times, and the
    first copy to finish is used. `fn` must be deterministic."""
    items = list(items)
    with mp.get_context("fork").Pool(workers) as pool:
        runs, out = [[pool.apply_async(fn, (x,))] for x in items], []
        for x, r in zip(items, runs):
            t = time.time()
            while not any(q.ready() for q in r):
                time.sleep(.2)
                if time.time() - t > patience and len(r) < 5:
                    r.append(pool.apply_async(fn, (x,)))
                    t = time.time()
            out.append(next(q for q in r if q.ready()).get())
    return out


# ---------------------------------------------------------------- loading

def _text(x):
    return np.array([v.decode() if isinstance(v, bytes) else v for v in x])


def asset_urls():
    """{session: S3 address} of the pinned version's files."""
    ds = DandiAPIClient().get_dandiset(DANDISET_ID, DANDISET_VERSION)
    out = {a.path.split("ses-")[1].split("_")[0]: a.get_content_url(follow_redirects=1, strip_query=True)
           for a in ds.get_assets()}
    return dict(sorted(out.items()))


def open_nwb(url):
    # a stalled connection is given up after 15 s and tried again (the default waits 60 s each time)
    return h5py.File(remfile.File(url, timeout=(10, 15)), "r")


def crcns_table():
    """th-1's session table: per session, the thalamic and post-subicular electrode groups and depths (mm)."""
    raw = pd.read_excel(io.BytesIO(requests.get(CRCNS_URL + "docs/crcns_th-1_session_info.xls").content), header=None)
    raw = raw.iloc[1:].dropna(subset=[1])

    def groups(x):
        if not isinstance(x, str):
            return ()
        a, b = [int(v) for v in x.split("-")]
        return tuple(range(a, b + 1))
    return pd.DataFrame({"session": raw[1], "thal_groups": raw[3].map(groups), "thal_depth": raw[4].astype(float),
                         "pos_groups": raw[6].map(groups), "pos_depth": raw[7].astype(float)}).set_index("session")


def crcns_md5():
    """{file: MD5} of th-1's checksums.md5."""
    lines = requests.get(CRCNS_URL + "checksums.md5").text.split("\n")
    return {p.split()[1]: p.split()[0] for p in lines if len(p.split()) == 2}


def _numbers(raw):
    return np.array(raw.split(), dtype=float)


def read_ang(raw):
    """A .ang file: time (s) and head direction (rad), the direction NaN where the lab gives -1. Some of th-1's
    copies hold the direction alone, one value per video sample from time 0."""
    columns = len(raw[:raw.index(b"\n")].split())
    x = _numbers(raw).reshape(-1, columns)
    t = x[:, 0] if columns == 2 else np.arange(len(x)) / VIDEO_HZ
    a = x[:, -1].copy()
    a[a < 0] = np.nan
    return t, a


def crcns_ang_files(wanted=None):
    """{session: (time, head direction)} from th-1's PositionFiles.tar.gz, read as a stream."""
    out = {}
    with requests.get(CRCNS_URL + "data/PositionFiles.tar.gz", stream=True) as r:
        with tarfile.open(fileobj=r.raw, mode="r|gz") as tar:
            for m in tar:
                name = m.name.split("/")[-1]
                if name.endswith(".ang") and (wanted is None or name[:-4] in wanted):
                    out[name[:-4]] = read_ang(tar.extractfile(m).read())
    return out


def crcns_ang_tar():
    """{session: (time, head direction)} from th-1's AngFiles.tar."""
    raw = requests.get(CRCNS_URL + "data/AngFiles.tar").content
    with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
        return {m.name[:-4]: read_ang(tar.extractfile(m).read()) for m in tar if m.name.endswith(".ang")}


def crcns_zip(name="Mouse32-140822"):
    """The members of th-1's one zip file, read in place: head direction, states and spikes as text arrays."""
    z = zipfile.ZipFile(fsspec.open(CRCNS_URL + f"data/{name}.zip", block_size=2**20).open())
    get = lambda ext: z.read(f"{name}/{name}.{ext}")
    return {"ang": read_ang(get("ang")), "spikes_raw": get("spikes"), "shanks_raw": get("shanks"),
            **{s: _numbers(get(f"states.{s}")).reshape(-1, 2) for s in ("SWS", "REM", "Wake")}}


def crcns_members(name, wanted):
    """Members of one of th-1's session archives (`wanted`: endings such as "states.SWS"), read as a stream from
    the start of the file until all are found (the archives are compressed whole, so there is no seeking)."""
    out = {}
    with requests.get(CRCNS_URL + f"data/{name}.tar.gz", stream=True) as r:
        with tarfile.open(fileobj=r.raw, mode="r|gz", bufsize=2**20) as tar:
            for m in tar:
                end = m.name.split("/")[-1][len(name) + 1:]
                if end in wanted:
                    out[end] = tar.extractfile(m).read()
                    if len(out) == len(wanted):
                        break
    return out


def crcns_states(name):
    m = crcns_members(name, {f"states.{k}" for k in ("SWS", "REM", "Wake")})
    return {k.split(".")[1]: _numbers(v).reshape(-1, 2) for k, v in m.items()}


def _clip(iv, bounds):
    out = [(max(a, c), min(b, d)) for a, b in iv for c, d in bounds if min(b, d) > max(a, c)]
    return np.array(out).reshape(-1, 2)


def led_direction(f):
    """Direction of the blue-to-red LED axis from the raw LED positions (pixels), without the lab's offset."""
    red = f["acquisition/red_led_position_pixels/data"][:]
    blue = f["acquisition/blue_led_position_pixels/data"][:]
    d = red - blue
    return np.arctan2(d[:, 1], d[:, 0]) % TWO_PI


def load_session(args):
    """One session: its units with spike times, head direction, epochs and brain states.

    `structure` is ADn or PoS by the lab's region labels, except in Mouse20, where th-1's session table gives
    electrode groups 1 to 8 as thalamus and no post-subicular probe (and so does Supplementary Table 1)."""
    name, url, extra = args
    f = open_nwb(url)
    g = f["units"]
    region = _text(g["region"][:])
    u = pd.DataFrame({"session": name, "mouse": name[:7], "unit": np.arange(len(region)), "region": region,
                      "shank": g["shank"][:], "cluster": g["cluster_id"][:], "in_list": g["in_lab_cell_list"][:],
                      "lab_hd": g["is_hd_cell"][:], "lab_kappa": g["hd_kappa"][:], "lab_peak": g["hd_peak_rate"][:],
                      "lab_pd": g["hd_preferred_direction"][:]})
    u["structure"] = u.region.map({"Anterodorsal nucleus": "ADn", "Postsubiculum": "PoS"}).fillna("other")
    if name.startswith("Mouse20"):
        u["structure"] = np.where(u.shank <= 8, "ADn", "other")
    ends = g["spike_times_index"][:].astype(int)
    starts = np.r_[0, ends[:-1]]
    allspk = g["spike_times"][:]
    spikes = [allspk[a:b].copy() for a, b in zip(starts, ends)]
    del allspk
    for k in ("buzcode_mean_waveform", "lab_mean_waveform"):
        if k in g:
            u[k] = list(g[k][:])
    out = {"name": name, "units": u, "spikes": spikes, "hd_source": None, "state_source": None}
    sub = f["intervals/sub_recordings"]
    out["sub"] = np.c_[sub["start_time"][:], sub["stop_time"][:]]
    ep = f.get("intervals/epochs")
    out["epochs"] = [] if ep is None else list(zip(_text(ep["tags"][:]), ep["start_time"][:], ep["stop_time"][:]))
    b = f["processing/behavior"] if "processing/behavior" in f else {}
    st = {}
    if "sleep_states" in b:
        s = b["sleep_states"]
        lab, iv = _text(s["label"][:]), np.c_[s["start_time"][:], s["stop_time"][:]]
        st = {k: iv[lab == k] for k in STATES}
        out["state_source"] = "paper scoring (DANDI)"
    if "head_direction" in b:
        s = b["head_direction/head_direction"]
        out["hd"] = s["data"][:].astype(np.float32)
        out["hd_t0"] = float(s["starting_time"][()])
        out["hd_source"] = "DANDI"
    elif extra is not None and "ang" in extra:
        t, a = extra["ang"]
        out["hd"], out["hd_t0"], out["hd_source"] = a.astype(np.float32), float(t[0]), "th-1"
    else:                                       # Mouse32-140820: from the LEDs, up to a constant offset
        out["hd"], out["hd_t0"], out["hd_source"] = led_direction(f).astype(np.float32), 0.0, "raw LEDs"
    if not st:
        rest = [(a, c) for t, a, c in out["epochs"] if t.startswith("sleep")]
        if extra is not None and "SWS" in extra:
            st = {"wake": extra["Wake"], "SWS": extra["SWS"], "REM": extra["REM"]}
            out["state_source"] = "paper scoring (th-1)"
        elif "sleep_states_buzcode" in b:
            s = b["sleep_states_buzcode"]
            lab, iv = _text(s["label"][:]), np.c_[s["start_time"][:], s["stop_time"][:]]
            st = {"wake": np.array([(a, c) for t, a, c in out["epochs"] if t == "open_field"]),
                  "SWS": _clip(iv[lab == "NREMstate"], rest), "REM": _clip(iv[lab == "REMstate"], rest)}
            out["state_source"] = "buzcode scoring in sleep epochs (DANDI)"
        else:                                   # Mouse32-140820: sub-recording 02 taken as the open field
            st = {"wake": out["sub"][1:2], "SWS": np.zeros((0, 2)), "REM": np.zeros((0, 2))}
            out["state_source"] = "none"
    out["states"] = {k: np.asarray(v, float).reshape(-1, 2) for k, v in st.items()}
    return out


# ---------------------------------------------------------------- tuning and HD cells

def in_intervals(t, iv):
    keep = np.zeros(len(t), bool)
    for a, b in iv:
        keep[np.searchsorted(t, a):np.searchsorted(t, b)] = True
    return keep


def hd_samples(s, iv=None):
    """Times and head directions of the video samples in the intervals (default waking) with both LEDs seen."""
    t = s["hd_t0"] + np.arange(len(s["hd"])) / VIDEO_HZ
    ok = in_intervals(t, s["states"]["wake"] if iv is None else iv) & np.isfinite(s["hd"])
    return t[ok], s["hd"][ok].astype(float)


def hd_at(s, t):
    i = np.rint((t - s["hd_t0"]) * VIDEO_HZ).astype(int)
    ok = (i >= 0) & (i < len(s["hd"]))
    out = np.full(len(t), np.nan)
    out[ok] = s["hd"][i[ok]]
    return out


def deg_bin(a):
    return np.minimum((np.mod(a, TWO_PI) * 180 / np.pi).astype(int), 359)


def tuning(spike_bins, occ_bins, dt, smooth=6.0):
    """Rate (Hz) per degree: spike histogram over time histogram, then circular Gaussian smoothing."""
    n = np.bincount(spike_bins, minlength=360).astype(float)
    t = np.bincount(occ_bins, minlength=360) * dt
    w = (t > 0).astype(float)
    r = np.divide(n, t, out=np.zeros(360), where=t > 0)
    num, den = (gaussian_filter1d(x, smooth, mode="wrap") for x in (r, w))
    return np.divide(num, den, out=np.zeros(360), where=den > 1e-9)


def _kappa(R):
    if not np.isfinite(R) or R <= 1e-6:
        return 0.0
    return brentq(lambda k: i1e(k) / i0e(k) - R, 1e-9, 5e3) if R < 0.9998 else 5e3


def _rayleigh(R, n):
    return float(np.exp(np.sqrt(1 + 4 * n + 4 * (n * n - (n * R) ** 2)) - (1 + 2 * n))) if n > 0 else 1.0


def hd_fit(tc, spk_dir):
    """Preferred direction, concentration, peak and Rayleigh p under the two readings of the criterion."""
    out = {"n_spk": len(spk_dir)}
    z = (tc * np.exp(1j * THETA)).sum() / max(tc.sum(), 1e-12)
    out.update(pd_a=np.angle(z) % TWO_PI, kappa_a=_kappa(abs(z)), peak_a=tc.max(), p_a=_rayleigh(abs(z), len(spk_dir)))
    try:
        fun = lambda th, a, m, k: a * np.exp(k * (np.cos(th - m) - 1))
        (a, m, k), _ = curve_fit(fun, THETA, tc, p0=[max(tc.max(), 1e-3), out["pd_a"], max(out["kappa_a"], .1)],
                                 maxfev=4000)
        if k < 0:
            k, m = 0.0, m
    except (RuntimeError, ValueError):
        a, m, k = np.nan, np.nan, np.nan
    R = abs(np.exp(1j * spk_dir).mean()) if len(spk_dir) else 0.0
    out.update(pd_b=m % TWO_PI if np.isfinite(m) else np.nan, kappa_b=k, peak_b=a, p_b=_rayleigh(R, len(spk_dir)))
    for r in "ab":
        out[f"hd_{r}"] = bool(out[f"kappa_{r}"] > 1 and out[f"peak_{r}"] > 1 and out[f"p_{r}"] < 0.001)
    return out


def classify(s):
    """Waking tuning curves (units x 360) and HD-cell measures for the ADn and PoS units of a session."""
    u = s["units"]
    _, th = hd_samples(s)
    occ = deg_bin(th)
    curves, rows = np.zeros((len(u), 360)), []
    for i in range(len(u)):
        if u.structure.iloc[i] == "other":
            rows.append({})
            continue
        t = s["spikes"][i]
        d = hd_at(s, t[in_intervals(t, s["states"]["wake"])])
        d = d[np.isfinite(d)]
        curves[i] = tuning(deg_bin(d), occ, 1 / VIDEO_HZ)
        rows.append(hd_fit(curves[i], d))
        for k in STATES:
            iv = s["states"][k]
            dur = (iv[:, 1] - iv[:, 0]).sum()
            rows[-1][f"rate_{k}"] = in_intervals(t, iv).sum() / dur if dur else np.nan
    return pd.concat([u.reset_index(drop=True), pd.DataFrame(rows)], axis=1), curves


# ---------------------------------------------------------------- binned activity and correlations

def binned(s, idx, iv, dt):
    """Spike counts (cells x bins) in whole bins inside each interval, bin centres, and the bin ranges of the
    intervals (so that nothing is smoothed or correlated across a gap without saying so)."""
    parts, centres, edges, n = [], [], [], 0
    for a, b in iv:
        m = int((b - a) / dt)
        if m < 1:
            continue
        x = np.zeros((len(idx), m), np.float32)
        for r, i in enumerate(idx):
            t = s["spikes"][i]
            k = ((t[np.searchsorted(t, a):np.searchsorted(t, a + m * dt)] - a) / dt).astype(int)
            x[r] = np.bincount(np.minimum(k, m - 1), minlength=m)
        parts.append(x)
        centres.append(a + (np.arange(m) + .5) * dt)
        edges.append((n, n + m))
        n += m
    if not parts:
        return np.zeros((len(idx), 0), np.float32), np.zeros(0), []
    return np.concatenate(parts, 1), np.concatenate(centres), edges


def smooth(x, edges, sd_bins):
    out = np.empty_like(x)
    for a, b in edges:
        out[:, a:b] = gaussian_filter1d(x[:, a:b], sd_bins, axis=1, mode="reflect", truncate=4)
    return out


def ccg_binned(x, edges, maxlag, block=8192, valid=None):
    """sum_t x_i(t) x_j(t + lag) for all pairs and lags -maxlag..maxlag, within intervals; and, per lag, the
    number of bin pairs summed. Computed exactly, by blocks, through Fourier transforms."""
    n = block + 2 * maxlag
    nfft = int(2 ** np.ceil(np.log2(n + maxlag)))
    c = len(x)
    S = np.zeros((nfft // 2 + 1, c + 1, c + 1), np.complex128)
    y = np.concatenate([x, np.ones((1, x.shape[1]), x.dtype) if valid is None else valid[None].astype(x.dtype)])
    A, B = [], []

    def flush():
        a, b = (np.fft.rfft(np.stack(v, 1), nfft, axis=2).transpose(2, 0, 1) for v in (A, B))
        np.add(S, np.matmul(a.conj(), b.transpose(0, 2, 1)), out=S)
        A.clear(), B.clear()
    for lo, hi in edges:
        for p in range(lo, hi, block):
            q = min(p + block, hi)
            a = np.zeros((c + 1, n), np.float32)
            a[:, :q - p] = y[:, p:q]
            b = np.zeros((c + 1, n), np.float32)
            u, v = max(p - maxlag, lo), min(q + maxlag, hi)
            b[:, u - (p - maxlag):v - (p - maxlag)] = y[:, u:v]
            A.append(a), B.append(b)
            if len(A) == 16:
                flush()
    if A:
        flush()
    C = np.fft.irfft(S.transpose(1, 2, 0), nfft, axis=2)[:, :, :2 * maxlag + 1]
    return C[:c, :c], np.maximum(np.rint(C[c, c]), 1)


def pearson_binned(x):
    """Pearson correlation matrix of the rows."""
    if x.shape[1] < 3:
        return np.full((len(x), len(x)), np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.corrcoef(x)


def pair_bins(s, idx, state):
    """Counts in the pair-correlation bins: 300 ms in waking and REM, 50 ms in SWS (Figure 3a legend)."""
    return binned(s, idx, s["states"][state], SMOOTH_S[state])[0]


def angular_correlation(h1, h2):
    """Fourier coefficients (k = 0..359) of the angular correlation mean_phi h1(phi) h2(phi + theta), divided
    by the product of the means, so that 1 is chance (Supplementary Figure 4 legend)."""
    c = np.conj(np.fft.fft(h1)) * np.fft.fft(h2)
    return c / c[0].real


KMAX = 20                         # harmonics kept; with 6 degree smoothing the rest are below 1e-3 of the first
V_GRID = np.geomspace(0.5, 20000, 120)


def speed_kernel(v, tau):
    """Mean over speeds of exp(i k s tau) for k = 1..KMAX (rows) and lags tau >= 0 (columns); mean speed v in
    deg/s, speeds from a chi-squared distribution with 3 degrees of freedom scaled to mean v."""
    k = np.arange(1, KMAX + 1)[:, None]
    z = 1 - (2j / 3) * np.deg2rad(v) * k * tau[None]
    return 1 / (z * np.sqrt(z))


def expected_ccg(c, v, tau, signed=False):
    """Expected correlogram at lags -tau..tau: the angular correlation averaged over speeds. Turning in both
    directions is averaged; `signed` keeps one direction (criterion, v-b)."""
    K = speed_kernel(v, tau)
    even = 1 + 2 * (c[1:KMAX + 1].real @ K.real)
    odd = 2 * (c[1:KMAX + 1].imag @ K.imag) if signed else 0 * even
    return np.r_[(even + odd)[:0:-1], even - odd]


_GRID = {}


def fit_speed(ccg, tau, c, signed=False):
    """Mean speed (deg/s) that minimises the squared difference to the observed correlogram (lags -tau..tau):
    a coarse grid, then Nelder-Mead from its best point (Methods, Estimation of angular velocity). Also whether
    the grid's best point is at its end, where the speed is not determined."""
    key = (len(tau), tau[-1])
    if key not in _GRID:
        _GRID[key] = np.stack([speed_kernel(v, tau) for v in V_GRID])
    K = _GRID[key]
    even = 1 + 2 * np.tensordot(K.real, c[1:KMAX + 1].real, (1, 0))
    odd = 2 * np.tensordot(K.imag, c[1:KMAX + 1].imag, (1, 0)) if signed else 0 * even
    g = ((np.c_[(even + odd)[:, :0:-1], even - odd] - ccg) ** 2).sum(1)
    cost = lambda lv: float(((expected_ccg(c, np.exp(lv[0]), tau, signed) - ccg) ** 2).sum())
    r = minimize(cost, [np.log(V_GRID[g.argmin()])], method="Nelder-Mead", options={"xatol": 1e-2, "fatol": 1e-9})
    return float(np.exp(r.x[0])), g.argmin() in (0, len(V_GRID) - 1)


MAXLAG_S = {"wake": 2.0, "REM": 2.0, "SWS": 0.5}


def session_pairs(args):
    """Every pair of the given cells of a session: correlations per state, speeds from the correlograms, and
    the waking noise correlations. `cells` are row numbers in the session's unit table."""
    s, cells, curves, meta = args
    c = len(cells)
    iu = np.triu_indices(c, 1)
    out = {"session": s["name"], "i": cells[iu[0]], "j": cells[iu[1]]}
    for state in STATES:
        out[f"r_{state}"] = pearson_binned(pair_bins(s, cells, state))[iu]
    ang = [angular_correlation(curves[a], curves[b]) for a, b in zip(*[cells[k] for k in iu])]
    for state in STATES:
        out[f"v_{state}"], out[f"vs_{state}"] = np.full(len(ang), np.nan), np.full(len(ang), np.nan)
        out[f"edge_{state}"] = np.zeros(len(ang), bool)
        x, _, edges = binned(s, cells, s["states"][state], BIN_S)
        if x.shape[1] < 1000:
            continue
        L = int(round(MAXLAG_S[state] / BIN_S))
        C, N = ccg_binned(x, edges, L)
        m = x.mean(1)
        tau = np.arange(L + 1) * BIN_S
        for p, (a, b) in enumerate(zip(*iu)):
            if m[a] > 0 and m[b] > 0:
                g = C[a, b] / N / (m[a] * m[b])
                out[f"v_{state}"][p], out[f"edge_{state}"][p] = fit_speed(g, tau, ang[p])
                out[f"vs_{state}"][p], _ = fit_speed(g, tau, ang[p], signed=True)
    # noise correlations: spike trains minus intensities, waking, bins with a head direction
    x, t, edges = binned(s, cells, s["states"]["wake"], BIN_S)
    d = hd_at(s, t)
    ok = np.isfinite(d)
    f = np.zeros_like(x)
    f[:, ok] = curves[cells][:, deg_bin(d[ok])] * BIN_S
    x[:, ~ok] = 0
    n = ok.sum()
    mx, mf = x.sum(1) / n, f.sum(1) / n
    Cx, N = ccg_binned(x, edges, 5, valid=ok.astype(np.float32))
    Cf, _ = ccg_binned(f, edges, 5, valid=ok.astype(np.float32))
    for key, lags in (("0", slice(5, 6)), ("50", slice(0, 11))):
        a = Cx[..., lags] / N[lags]
        b = Cf[..., lags] / N[lags]
        with np.errstate(divide="ignore", invalid="ignore"):
            out[f"noise_raw_{key}"] = (a - b).mean(-1)[iu]
            out[f"noise_norm_{key}"] = (a / (mx[:, None, None] * mx[None, :, None])
                                        - b / (mf[:, None, None] * mf[None, :, None])).mean(-1)[iu]
            out[f"obs_{key}"] = (a / (mx[:, None, None] * mx[None, :, None])).mean(-1)[iu]
            out[f"exp_{key}"] = (b / (mf[:, None, None] * mf[None, :, None])).mean(-1)[iu]
    return pd.DataFrame(out)


# ---------------------------------------------------------------- information about head direction

def segments(iv, n=10):
    """The epoch cut into n parts of equal duration, each a list of intervals."""
    dur = np.r_[0, np.cumsum(iv[:, 1] - iv[:, 0])]
    cuts = np.linspace(0, dur[-1], n + 1)
    out = []
    for a, b in zip(cuts[:-1], cuts[1:]):
        lo, hi = np.maximum(a - dur[:-1], 0), np.minimum(b - dur[:-1], iv[:, 1] - iv[:, 0])
        k = hi > lo
        out.append(np.c_[iv[k, 0] + lo[k], iv[k, 0] + hi[k]])
    return out


def hd_information(s, idx, folds=10):
    """Cross-validated head-direction information (bits per spike) of the units: the log-likelihood of the test
    spikes under the training tuning curve read at the head direction, against the training mean rate."""
    seg = segments(s["states"]["wake"], folds)
    ts, th = hd_samples(s)
    tb = deg_bin(th)
    fold_t = np.full(len(ts), -1)
    for k, iv in enumerate(seg):
        fold_t[in_intervals(ts, iv)] = k
    occ = np.array([np.bincount(tb[fold_t == k], minlength=360) for k in range(folds)]) / VIDEO_HZ
    out = []
    for i in idx:
        t = s["spikes"][i]
        n = np.zeros((folds, 360))
        for k, iv in enumerate(seg):
            d = hd_at(s, t[in_intervals(t, iv)])
            n[k] = np.bincount(deg_bin(d[np.isfinite(d)]), minlength=360)
        L = 0.0
        for k in range(folds):
            nt, ot = n.sum(0) - n[k], occ.sum(0) - occ[k]
            w = (ot > 0).astype(float)
            r = np.divide(nt, ot, out=np.zeros(360), where=ot > 0)
            num, den = (gaussian_filter1d(v, 6.0, mode="wrap") for v in (r, w))
            f = np.maximum(np.divide(num, den, out=np.zeros(360), where=den > 1e-9), FLOOR_HZ)
            f0 = max(nt.sum() / ot.sum(), FLOOR_HZ)
            L += (n[k] * np.log(f / f0)).sum() - ((f - f0) * occ[k]).sum()
        out.append(L / np.log(2) / n.sum() if n.sum() else np.nan)
    return np.array(out)


def second_peak(tc, trough):
    """Whether the tuning curve has another local maximum of at least half the maximum, (trough) separated from
    the main peak by a point below half the maximum on both sides."""
    m, top = tc.argmax(), tc.max()
    peaks = np.flatnonzero((tc > np.roll(tc, 1)) & (tc >= np.roll(tc, -1)) & (tc >= top / 2))
    for p in peaks:
        if p == m:
            continue
        if not trough:
            return True
        a, b = sorted((p, m))
        if tc[a:b + 1].min() < top / 2 and np.r_[tc[b:], tc[:a + 1]].min() < top / 2:
            return True
    return False


# ---------------------------------------------------------------- smoothing and decoding

def gauss_smooth(x, edges, sd_bins):
    """Gaussian smoothing within intervals (weights renormalised at their ends), through FFTs for wide windows."""
    from scipy.signal import oaconvolve
    if sd_bins < 6:
        return smooth(x, edges, sd_bins)
    h = int(4 * sd_bins)
    k = np.exp(-.5 * (np.arange(-h, h + 1) / sd_bins) ** 2).astype(np.float32)
    k /= k.sum()
    out = np.empty_like(x)
    for a, b in edges:
        num = oaconvolve(x[:, a:b], k[None], mode="full", axes=1)[:, h:h + b - a]
        den = oaconvolve(np.ones(b - a, np.float32), k, mode="full")[h:h + b - a]
        out[:, a:b] = np.maximum(num, 0) / den
    return out


def decode(counts, curves):
    """Bayesian decoded head direction (rad) per bin from smoothed counts: Poisson likelihood, flat prior, the
    maximum over 1 degree bins refined by a parabola through its neighbours (standard: without it, the median
    step between 10 ms bins would be 0, as steps are far below 1 degree)."""
    f = np.maximum(curves, FLOOR_HZ)
    lf, tot = np.log(f).astype(np.float32), (f.sum(0) * BIN_S).astype(np.float32)
    out = np.empty(counts.shape[1])
    for a in range(0, counts.shape[1], 50000):
        lp = counts[:, a:a + 50000].T @ lf - tot
        m = lp.argmax(1)
        r = np.arange(len(m))
        y0, y1, y2 = lp[r, (m - 1) % 360], lp[r, m], lp[r, (m + 1) % 360]
        c = y0 - 2 * y1 + y2
        d = np.where(c < 0, .5 * (y0 - y2) / np.where(c < 0, c, 1), 0)
        out[a:a + 50000] = THETA[m] + np.deg2rad(np.clip(d, -.5, .5))
    return out % TWO_PI


def adiff(a, b):
    """Absolute circular difference, degrees."""
    return np.rad2deg(np.abs(np.angle(np.exp(1j * (a - b)))))


def step_speeds(angle, edges, step, dt=BIN_S):
    """Angular speed (deg/s) between bins `step` apart, sampled every `step` bins, within intervals."""
    return np.concatenate([adiff(angle[a:b:step][1:], angle[a:b:step][:-1]) for a, b in edges]) / (step * dt)


def fold_curves(s, idx, folds=10):
    """Waking tuning curves with each tenth of the epoch left out (folds x units x 360), and the segments."""
    seg = segments(s["states"]["wake"], folds)
    ts, th = hd_samples(s)
    tb = deg_bin(th)
    parts = [in_intervals(ts, iv) for iv in seg]
    curves = np.zeros((folds, len(idx), 360))
    for r, i in enumerate(idx):
        t = s["spikes"][i]
        d = [hd_at(s, t[in_intervals(t, iv)]) for iv in seg]
        d = [deg_bin(v[np.isfinite(v)]) for v in d]
        for k in range(folds):
            curves[k, r] = tuning(np.concatenate([v for j, v in enumerate(d) if j != k]), tb[~parts[k]], 1 / VIDEO_HZ)
    return curves, seg


DECODE_WINDOWS_S = (0.01, 0.03, 0.05, 0.1, 0.15, 0.2, 0.3, 0.45, 0.7, 1.0)


def waking_decoders(s, idx, curves):
    """Median absolute error (deg) in waking of the Bayesian decoder and of the optimal linear estimators, by
    window. OLE (criterion, after Salinas & Abbott 1994): weights Q^-1 L, L the product of smoothed counts and
    (cos, sin) of the head direction. `cov` and `signal` take Q as the raw second-moment matrix, sum of x x' over
    time without removing the mean (the correlation matrix of Salinas & Abbott), of the smoothed counts or of the tuning
    curves read at the head direction. `cov_c` and `signal_c` remove the means first, so that Q and L are covariances. `signal_d`
    is `signal` with its diagonal replaced by the actual second moment of each cell's smoothed counts, so that it
    differs from `cov` only off the diagonal, that is by the noise correlations between cells.

    The moments are summed per segment and added up for each training set, the same sums as over the training bins."""
    x, t, edges = binned(s, idx, s["states"]["wake"], BIN_S)
    d = hd_at(s, t)
    ok = np.isfinite(d)
    fc, seg = fold_curves(s, idx)
    nf = len(seg)
    fold = np.full(len(t), -1)
    for k, iv in enumerate(seg):
        fold[in_intervals(t, iv)] = k
    B = np.c_[np.cos(d), np.sin(d)]
    bins = [np.flatnonzero(ok & (fold == k)) for k in range(nf)]
    n = np.array([len(b) for b in bins])
    sb = np.array([B[b].sum(0) for b in bins])
    occ = np.array([np.bincount(deg_bin(d[b]), minlength=360) for b in bins]).astype(float)        # segments x degrees
    signal = []                                      # the tuning curves' moments, which no window changes
    for k in range(nf):
        f, o = fc[k] * BIN_S, occ.sum(0) - occ[k]
        signal.append(((f * o) @ f.T, f @ o))
    out = {}
    for w in DECODE_WINDOWS_S:
        y = gauss_smooth(x, edges, w / BIN_S)
        out["bayes_full", w] = np.median(adiff(decode(y, curves[idx])[ok], d[ok]))
        Y = [y[:, b].astype(float) for b in bins]
        yy, yb, sy = (np.array(v) for v in ([a @ a.T for a in Y], [a @ B[b] for a, b in zip(Y, bins)], [a.sum(1) for a in Y]))
        err = {k: [] for k in ("bayes", "cov", "signal", "cov_c", "signal_c", "signal_d")}
        for k in range(nf):
            m, te = n.sum() - n[k], d[bins[k]]
            err["bayes"].append(adiff(decode(y[:, bins[k]], fc[k]), te))
            Qy, L, my, mb = (yy.sum(0) - yy[k]) / m, (yb.sum(0) - yb[k]) / m, (sy.sum(0) - sy[k]) / m, (sb.sum(0) - sb[k]) / m
            Qf, mf = signal[k][0] / m, signal[k][1] / m
            Qd = Qf.copy()
            np.fill_diagonal(Qd, np.diag(Qy))
            Lc = L - np.outer(my, mb)
            for name, Q, l, a, b in (("cov", Qy, L, 0, 0), ("signal", Qf, L, 0, 0), ("signal_d", Qd, L, 0, 0),
                                     ("cov_c", Qy - np.outer(my, my), Lc, my, mb), ("signal_c", Qf - np.outer(mf, mf), Lc, my, mb)):
                e = (Y[k].T - a) @ np.linalg.lstsq(Q, l, rcond=None)[0] + b
                err[name].append(adiff(np.arctan2(e[:, 1], e[:, 0]), te))
        for k, v in err.items():
            out[k, w] = np.median(np.concatenate(v))
    return out


def decoded_speeds(s, idx, curves):
    """Median decoded angular speed (deg/s) per state, between 10 ms bins (`a`) and between bins one smoothing
    window apart (`b`); and the same for the actual head direction in waking (video samples)."""
    out = {}
    for state in STATES:
        if not len(s["states"][state]):
            continue
        x, t, edges = binned(s, idx, s["states"][state], BIN_S)
        w = int(round(SMOOTH_S[state] / BIN_S))
        dec = decode(gauss_smooth(x, edges, w), curves[idx])
        out[state, "a"] = np.median(step_speeds(dec, edges, 1))
        out[state, "b"] = np.median(step_speeds(dec, edges, w))
        if state == "wake":
            d = hd_at(s, t)
            v = np.concatenate([step_speeds(d, [(a, b)], w) for a, b in edges])
            out["actual", "b"] = np.nanmedian(v)
            k = s["hd"][in_intervals(s["hd_t0"] + np.arange(len(s["hd"])) / VIDEO_HZ, s["states"]["wake"])].astype(float)
            out["actual", "a"] = np.nanmedian(adiff(k[1:], k[:-1])) * VIDEO_HZ
    return out


def cross_tuning(s, source, target, curves):
    """Correlation of each target cell's waking tuning curve with its tuning to the direction decoded from the
    source cells, per state; decoded direction in 10 ms bins (`a`) or in bins of the smoothing window (`b`)."""
    out = {}
    for state in STATES:
        if not len(s["states"][state]):
            continue
        iv = s["states"][state]
        x, _, edges = binned(s, np.r_[source, target], iv, BIN_S)
        w = int(round(SMOOTH_S[state] / BIN_S))
        dec = decode(gauss_smooth(x[:len(source)], edges, w), curves[source])
        y = x[len(source):]
        cut = np.concatenate([np.arange(a, b - w + 1, w) for a, b in edges])
        coarse = np.cumsum(np.c_[np.zeros(len(y)), y], axis=1, dtype=float)
        coarse = coarse[:, cut + w] - coarse[:, cut]
        for key, a, n, dt in (("a", dec, y, BIN_S), ("b", dec[cut + w // 2], coarse, w * BIN_S)):
            b = deg_bin(a)
            r = []
            for c in range(len(target)):
                tc = tuning(np.repeat(b, n[c].astype(int)), b, dt)
                r.append(np.corrcoef(tc, curves[target[c]])[0, 1] if tc.std() > 0 else np.nan)
            out[state, key] = np.array(r)
    return out


COHERENCE_WINDOWS_S = (.05, .1, .3, 1.0)


def coherence(s, idx, curves, rngs, n_ref=5000, stride=10, windows=COHERENCE_WINDOWS_S):
    """Ensemble coherence (Methods, after ref 34) per state, window, distance and reference distribution: the
    fraction of n_ref waking packets at least as far from the expected packet at the decoded angle as the actual
    packet is. Every `stride`-th 10 ms bin is scored. The reference "null" is the "decoded" one with the expected
    packets taken at the decoded angles of other, randomly chosen, bins of the same state (this attempt's null: the
    paper gives none). `rngs` is {name: (generator, windows)}: each generator draws its own reference vectors, at its
    windows. Returns {name: {(state, window, distance, reference): (mean, median)}}."""
    norm = curves[idx] / curves[idx].max(1, keepdims=True)
    x = {k: binned(s, idx, s["states"][k], BIN_S) for k in STATES if len(s["states"][k])}
    d = hd_at(s, x["wake"][1])
    out = {key: {} for key in rngs}
    for w in windows:
        y = {k: gauss_smooth(v[0], v[2], w / BIN_S) / BIN_S for k, v in x.items()}
        dec = {k: deg_bin(decode(v * BIN_S, curves[idx])) for k, v in y.items()}
        for dist in ("euclid", "corr"):
            P = norm - norm.mean(1, keepdims=True) if dist == "corr" else norm
            lam, V = np.linalg.eigh(P @ P.T)
            root = (V * np.sqrt(np.maximum(lam, 0))).T          # |root r| is the length of the packet sum r_i P_i

            def feature(r):
                z = root @ r
                return z / np.maximum(np.linalg.norm(z, axis=0), 1e-9) if dist == "corr" else z
            E = feature(curves[idx])                            # expected packet at each degree
            Z = {k: feature(v) for k, v in y.items()}
            pools = {"decoded": dec["wake"], "actual": np.where(np.isfinite(d), deg_bin(np.nan_to_num(d)), -1)}
            for key, (rng, wanted) in rngs.items():
                if w not in wanted:
                    continue
                for ref in ("decoded", "actual", "random"):
                    R = np.empty((360, n_ref))
                    order = None if ref == "random" else np.argsort(pools[ref], kind="stable")
                    for q in range(360):
                        if order is None:
                            pick = rng.integers(0, Z["wake"].shape[1], n_ref)
                        else:
                            a, b = np.searchsorted(pools[ref][order], [q, q + 1])
                            if a == b:
                                R[q] = np.nan
                                continue
                            pick = order[rng.integers(a, b, n_ref)]
                        R[q] = np.sort(((Z["wake"][:, pick] - E[:, [q]]) ** 2).sum(0))
                    for k in y:
                        z, true = Z[k][:, ::stride], dec[k][::stride]
                        for name, q in ((ref, true), ("null", rng.permutation(true) if ref == "decoded" else None)):
                            if q is None:
                                continue
                            v = ((z - E[:, q]) ** 2).sum(0)
                            c = np.full(len(q), np.nan)
                            o = np.argsort(q, kind="stable")
                            lim = np.searchsorted(q[o], np.arange(361))
                            for g in range(360):
                                m = o[lim[g]:lim[g + 1]]
                                if len(m) and np.isfinite(R[g, 0]):
                                    c[m] = 1 - np.searchsorted(R[g], v[m]) / n_ref
                            out[key][k, w, dist, name] = (np.nanmean(c), np.nanmedian(c))
    return out


# ---------------------------------------------------------------- prediction of spike trains from an assembly

@nb.njit(fastmath=True, cache=False)
def _glm_terms(r, y, dt, d, h):
    """Negative log-likelihood of one block with g(r) = exp(r) below 0 and 1 + r above; fills the first derivative
    in r (d) and the square root of the second (h)."""
    f = 0.0
    for t in range(len(r)):
        v = r[t]
        if v < 0:
            e = np.exp(v) * dt
            f += e - y[t] * v
            d[t], h[t] = e - y[t], np.sqrt(e)
        else:
            q = y[t] / (1 + v)
            f += (1 + v) * dt - (y[t] * np.log(1 + v) if y[t] else 0.0)
            d[t], h[t] = dt - q, np.sqrt(q / (1 + v))
    return f


def _glm_pass(X, y, fold, w, dt, nf, block=8192):
    """Per fold (contiguous): negative log-likelihood, gradient and Hessian of the GLM."""
    c = X.shape[1]
    f, g, H = np.zeros(nf), np.zeros((nf, c)), np.zeros((nf, c, c))
    lim, w = np.searchsorted(fold, np.arange(nf + 1)), w.astype(np.float32)
    d, h = np.empty(block, np.float32), np.empty(block, np.float32)
    for k in range(nf):
        for a in range(lim[k], lim[k + 1], block):
            x = X[a:min(a + block, lim[k + 1])]
            n = len(x)
            f[k] += _glm_terms(x @ w, y[a:a + n], dt, d[:n], h[:n])
            g[k] += d[:n] @ x
            z = x * h[:n, None]
            H[k] += z.T @ z
    return f, g, H


@nb.njit(fastmath=True, cache=False)
def _glm_test(X, y, fold, W, dt, nf):
    f = np.zeros(nf)
    for t in range(X.shape[0]):
        k = fold[t]
        r = 0.0
        for a in range(X.shape[1]):
            r += X[t, a] * W[k, a]
        if r < 0:
            f[k] += np.exp(r) * dt - y[t] * r
        else:
            f[k] += (1 + r) * dt - (y[t] * np.log(1 + r) if y[t] else 0.0)
    return f


def glm_predict(X, y, fold, w0=None, nf=10, dt=BIN_S, tol=1e-4, exact=False):
    """Cross-validated predictability (bits per spike) of counts y from assembly rates X (bins x cells, Hz).

    The weights of the whole epoch are found by Newton's method; those of each training set are one Newton step
    from them, using that training set's gradient and Hessian (`exact` iterates each to convergence instead)."""
    c = X.shape[1]
    w = np.zeros(c) if w0 is None else w0.copy()
    F, G, H = _glm_pass(X, y, fold, w, dt, nf)
    eye = np.eye(c)

    def solve(h, g):
        return np.linalg.solve(h + 1e-8 * max(np.trace(h) / c, 1e-9) * eye, g)
    for it in range(40):
        step = solve(H.sum(0), G.sum(0))
        a = 1.0
        while True:
            F2, G2, H2 = _glm_pass(X, y, fold, w - a * step, dt, nf)
            if F2.sum() <= F.sum() + 1e-9 or a < 1e-3:
                break
            a /= 3
        gain = F.sum() - F2.sum()
        w, F, G, H = w - a * step, F2, G2, H2
        if gain < tol * max(y.sum(), 1):
            break
    W = np.stack([w - solve(H.sum(0) - H[k], G.sum(0) - G[k]) for k in range(nf)])
    if exact:
        for k in range(nf):
            m = fold != k
            v = W[k]
            for _ in range(15):
                f, g, h = _glm_pass(X[m], y[m], np.zeros(m.sum(), np.int64), v, dt, 1)
                v = v - solve(h[0], g[0])
            W[k] = v
    nll = _glm_test(X, y, fold, W, dt, nf)
    n = np.bincount(fold, y, minlength=nf)
    T = np.bincount(fold, minlength=nf) * dt
    r0 = np.maximum((n.sum() - n) / (T.sum() - T), FLOOR_HZ)
    return ((r0 * T - n * np.log(r0)) - nll).sum() / np.log(2) / max(n.sum(), 1), w


def predict_targets(s, source, target, state, windows, intercept=False, exact=False):
    """Bits per spike (targets x windows) of each target predicted from the source cells, one state."""
    x, t, edges = binned(s, np.r_[source, target], s["states"][state], BIN_S)
    fold = np.minimum((np.arange(x.shape[1]) * 10) // x.shape[1], 9).astype(np.int64)
    Y = x[len(source):].astype(np.float64)
    out = np.full((len(target), len(windows)), np.nan)
    w = [None] * len(target)
    for j, sd in enumerate(windows):
        X = gauss_smooth(x[:len(source)], edges, sd / BIN_S) / BIN_S
        if intercept:
            X = np.concatenate([X, np.ones((1, X.shape[1]), np.float32)])
        X = np.ascontiguousarray(X.T, dtype=np.float32)
        for k in range(len(target)):
            if Y[k].sum() > 20:
                out[k, j], w[k] = glm_predict(X, Y[k], fold, w[k], exact=exact)
    return out


# ---------------------------------------------------------------- fine-timescale correlograms

FINE_S = 0.0005


@nb.njit(cache=False)
def ccg_spikes(a, b, half, width):
    """Counts of b - a in bins of `width` centred on 0, from -half to half bins (sorted times, s)."""
    out = np.zeros(2 * half + 1, np.int64)
    lim = (half + .5) * width
    lo = 0
    for t in a:
        while lo < len(b) and b[lo] < t - lim:
            lo += 1
        k = lo
        while k < len(b) and b[k] < t + lim:
            i = int(np.floor((b[k] - t) / width + half + .5))
            if 0 <= i <= 2 * half:
                out[i] += 1
            k += 1
    return out


def jitter_z(args):
    """For the pairs of one session and state: the correlograms (0.5 ms bins, +-50 ms) in z-values from 100
    correlograms of spike trains jittered uniformly within +-10 ms (Figure 6a legend)."""
    trains, pairs, sd, n = args
    rng = np.random.default_rng(sd)
    obs = np.array([ccg_spikes(trains[a], trains[b], 100, FINE_S) for a, b in pairs], float)
    m, m2 = np.zeros_like(obs), np.zeros_like(obs)
    for _ in range(n):
        j = [np.sort(t + rng.uniform(-.01, .01, len(t))) for t in trains]
        c = np.array([ccg_spikes(j[a], j[b], 100, FINE_S) for a, b in pairs], float)
        m += c
        m2 += c * c
    m /= n
    sdv = np.sqrt(np.maximum(m2 / n - m * m, 0) * n / (n - 1))
    return np.divide(obs - m, sdv, out=np.zeros_like(obs), where=sdv > 0)


FREQS = np.arange(20, 401, 2.0)


def morlet_power(z, freqs=FREQS, dt=FINE_S, w0=6.0):
    """Power of the complex Morlet transform of each row (rows x freqs x lags)."""
    n = z.shape[1]
    t = (np.arange(n) - n // 2) * dt
    out = np.empty((len(z), len(freqs), n))
    Z = np.fft.fft(z, 2 * n, axis=1)
    for i, f in enumerate(freqs):
        s = w0 / (2 * np.pi * f)
        k = np.exp(1j * w0 * t / s - .5 * (t / s) ** 2) * np.pi ** -.25 * np.sqrt(dt / s)
        c = np.fft.ifft(Z * np.fft.fft(k, 2 * n), axis=1)[:, n // 2:n // 2 + n]
        out[:, i] = np.abs(c) ** 2
    return out


def connections(args):
    """Putative excitatory connections between ADn and PoS cells of a session (Methods, Detection of
    mono-synaptic connections). For each pair and each baseline: whether two consecutive 0.5 ms bins at 1 to 10
    ms exceed the 99.9th Poisson percentile, for positive (ADn to PoS) and negative lags."""
    s, A, B, iv, sd = args
    get = lambda i: s["spikes"][i] if iv is None else s["spikes"][i][in_intervals(s["spikes"][i], iv)]
    a, b = [get(i) for i in A], [get(i) for i in B]
    half = 200
    k = np.exp(-.5 * (np.arange(-80, 81) / 20) ** 2)
    hollow = k.copy()
    hollow[80] = 0
    draws = []
    if sd is not None:
        rng = np.random.default_rng(sd)
        jit = lambda x: np.sort(x + rng.uniform(-.01, .01, len(x)))
        draws = [([jit(x) for x in a], [jit(y) for y in b]) for _ in range(10)]
    lag = np.arange(-half, half + 1) * FINE_S
    pos, neg = (lag > .00075) & (lag < .01025), (lag < -.00075) & (lag > -.01025)
    rows = []
    for p1, (i, x) in enumerate(zip(A, a)):
        for p2, (j, y) in enumerate(zip(B, b)):
            c = ccg_spikes(x, y, half, FINE_S)
            row = {"session": s["name"], "adn": i, "pos": j, "n": c.sum()}
            base = {}
            for key, w in (("full", k), ("hollow", hollow)):
                base[key] = np.convolve(c, w / w.sum(), mode="same")
            if draws:
                base["jitter"] = sum(ccg_spikes(u[p1], v[p2], half, FINE_S) for u, v in draws) / len(draws)
            for key, v in base.items():
                over = c > poisson.ppf(.999, np.maximum(v, 1e-9))
                two = over[1:] & over[:-1]
                p, q = two & pos[1:] & pos[:-1], two & neg[1:] & neg[:-1]
                row[f"up_{key}"], row[f"down_{key}"] = p.any(), q.any()
                if key == "full":
                    row["up_lag"] = lag[1:][p][0] * 1e3 if p.any() else np.nan
                    row["down_lag"] = lag[1:][q][-1] * 1e3 if q.any() else np.nan
            rows.append(row)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- waveforms

def waveform_features(w, fs=20000.0, normalised=True, band=(400, 3000)):
    """Spike duration (ms), the inverse of the frequency of maximum power of the waveform's wavelet transform,
    and trough-to-peak time (ms), from the mean waveform on the largest channel, upsampled ten times (Methods,
    Classification of PoS neurons). `normalised` gives the wavelets equal energy at every scale (see above)."""
    if not np.isfinite(w).all() or np.ptp(w) == 0:
        return np.nan, np.nan
    n, up = len(w), 10
    from scipy.interpolate import CubicSpline
    x = CubicSpline(np.arange(n), w)(np.arange(0, n - 1 + 1e-9, 1 / up))
    x = x - np.median(np.r_[w[:6]])
    m = x.argmin()
    t2p = x[m:].argmax() / up / fs * 1e3
    pad = np.r_[np.full(1000, x[0]) * np.linspace(0, 1, 1000), x, np.full(1000, x[-1]) * np.linspace(1, 0, 1000)]
    f = np.geomspace(*band, 200)
    dt = 1 / fs / up
    P = []
    F = np.fft.fft(pad)
    om = 2 * np.pi * np.fft.fftfreq(len(pad), dt)
    for v in f:
        s = 6 / (2 * np.pi * v)
        P.append((np.abs(np.fft.ifft(F * (np.sqrt(s) if normalised else 1) * np.exp(-.5 * (s * om - 6) ** 2) * (om > 0))) ** 2).max())
    return 1e3 / f[int(np.argmax(P))], t2p


def cell_class(duration, t2p):
    if duration < .9 and t2p < .42:
        return "interneuron"
    if duration > .95 and t2p > .42:
        return "pyramidal"
    return "undetermined"


# ---------------------------------------------------------------- LFP

LFP_HZ = 1250.0


def triggered_lfp(args):
    """The PoS LFP around the spikes of each ADn HD cell of a session (Figure 7c legend).

    Three storage chunks of 14 min are read: the first that begins in waking, and those a quarter and three
    quarters into the recording, before and after it. The channel is the PoS channel with the largest 80 to 250 Hz
    power at the start of the waking chunk (criterion, l-b). Per cell and brain state, the average LFP in +-20 ms
    around its spikes, the same around spikes jittered by +-10 ms, and around as many random times drawn from the
    same chunk and state. `avg` holds {(seed, cell, control, state): (spikes, LFP, band-passed LFP)}."""
    from scipy.signal import butter, sosfiltfilt
    s, url, cells, sd, seeds = args
    f = open_nwb(url)
    if "LFP" not in f["processing/ecephys"]:
        return None
    g = f["processing/ecephys/LFP/lfp"]
    e = f["general/extracellular_ephys/electrodes"]
    loc = _text(e["location"][:])[g["electrodes"][:]]
    bad = e["bad_channel"][:][g["electrodes"][:]] if "bad_channel" in e else np.zeros(len(loc), bool)
    d, N = g["data"], g["data"].chunks[0]
    uv = float(d.attrs["conversion"]) * 1e6
    sos = butter(4, [80, 250], "bandpass", fs=LFP_HZ, output="sos")
    chans = np.flatnonzero((loc == "Postsubiculum") & ~bad)
    nch = d.shape[0] // N
    c0 = min(int(np.ceil(s["states"]["wake"][0, 0] * LFP_HZ / N)), nch - 1)
    first = d[c0 * N:(c0 + 1) * N, chans.min():chans.max() + 1][:, chans - chans.min()]
    ch = int(sosfiltfilt(sos, first[:200000].astype(np.float32), axis=0).var(0).argmax())
    first, ch = first[:, ch].copy(), int(chans[ch])
    H = 25
    win = np.arange(-H, H + 1)
    acc = {}
    use = sorted({nch // 4, c0, 3 * nch // 4})
    for q in use:
        x = (first if q == c0 else d[q * N:(q + 1) * N, ch]).astype(np.float32) * uv
        band = sosfiltfilt(sos, x).astype(np.float32)
        t0 = q * N / LFP_HZ
        ivs = {k: _clip(s["states"][k], [(t0 + .1, t0 + len(x) / LFP_HZ - .1)]) for k in STATES}
        for sdx in seeds:
            rng = np.random.default_rng(sd + sdx + 7 * q)
            for c in cells:
                for k in STATES:
                    t = s["spikes"][c]
                    t = t[in_intervals(t, ivs[k])] - t0
                    if not len(t):
                        continue
                    L = np.cumsum(ivs[k][:, 1] - ivs[k][:, 0])
                    r = rng.uniform(0, L[-1], len(t))
                    i = np.searchsorted(L, r, side="right").clip(max=len(L) - 1)
                    rand = ivs[k][i, 0] + r - np.r_[0, L][i] - t0
                    for key, tt in (("spike", t), ("jitter", t + rng.uniform(-.01, .01, len(t))), ("random", rand)):
                        i = np.rint(tt * LFP_HZ).astype(int)
                        i = i[(i > H) & (i < len(x) - H)]
                        a = acc.setdefault((sdx, c, key, k), [0, np.zeros(len(win)), np.zeros(len(win))])
                        a[0] += len(i)
                        for p in range(0, len(i), 20000):
                            m = i[p:p + 20000, None] + win
                            a[1] += x[m].sum(0)
                            a[2] += band[m].sum(0)
    return {"session": s["name"], "channel": ch, "chunks": use, "waking chunk": c0, "of": nch,
            "avg": {k: (n, a / max(n, 1), b / max(n, 1)) for k, (n, a, b) in acc.items()}}


# ---------------------------------------------------------------- tables

HD_SETS = {"hd-a": ("hd_a", "pd_a", "peak_a"), "hd-b": ("hd_b", "pd_b", "peak_b"), "lab": ("lab_hd", "pd_a", "peak_a")}
TYPES = {"ADn-ADn": ("ADn", "ADn"), "PoS-PoS": ("PoS", "PoS"), "ADn-PoS": ("ADn", "PoS")}


def pair_frame(P, U):
    """The pairs with their cells' structure, shank, HD classification, rates and preferred-direction offsets."""
    V = U.set_index(["session", "unit"])
    P = P.copy()
    cols = ["structure", "shank", "hd_a", "hd_b", "lab_hd", "pd_a", "pd_b", "peak_a", "rate_wake", "rate_SWS", "rate_REM"]
    q = {e: V.loc[pd.MultiIndex.from_arrays([P.session, P[e]]), cols].reset_index(drop=True) for e in "ij"}
    P["mouse"] = P.session.str[:7]
    P["type"] = [a if a == b else "ADn-PoS" for a, b in zip(q["i"].structure, q["j"].structure)]
    P["type"] = P["type"].replace({"ADn": "ADn-ADn", "PoS": "PoS-PoS"})
    P["same_shank"] = (q["i"].shank == q["j"].shank).values
    r = {e: q[e][["rate_wake", "rate_SWS", "rate_REM"]].astype(float).values for e in "ij"}
    P["rate-a"] = (np.nan_to_num(r["i"]).min(1) >= .5) & (np.nan_to_num(r["j"]).min(1) >= .5)
    P["rate-b"] = (np.nan_to_num(r["i"]).max(1) >= .5) & (np.nan_to_num(r["j"]).max(1) >= .5)
    P["mean_rate"] = (r["i"][:, 0] + r["j"][:, 0]) / 2
    P["geo_peak"] = np.sqrt((q["i"].peak_a * q["j"].peak_a).astype(float)).values
    for name, (flag, pdir, _) in HD_SETS.items():
        P[name] = ((q["i"][flag] == True) & (q["j"][flag] == True)).values
        P["offset " + name] = adiff(q["i"][pdir].astype(float).values, q["j"][pdir].astype(float).values)
    return P


def crossing(offset, r, width):
    """Offset (deg) at which the mean correlation in bins of absolute offset first changes from + to -."""
    k = (offset // width).astype(int)
    g = pd.Series(r).groupby(k).mean()
    x, y = (g.index.values + .5) * width, g.values
    i = np.flatnonzero((y[:-1] > 0) & (y[1:] <= 0))
    return x[i[0]] + (x[i[0] + 1] - x[i[0]]) * y[i[0]] / (y[i[0]] - y[i[0] + 1]) if len(i) else np.nan


def rayleigh(angles):
    R = abs(np.exp(1j * np.asarray(angles)).mean()) if len(angles) else 0
    return R, _rayleigh(R, len(angles))
