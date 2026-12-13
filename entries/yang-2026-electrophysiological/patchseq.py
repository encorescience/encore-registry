"""Loading and response features for Yang & Xiao (2026) on DANDI:000020.

Streams the Allen Institute Patch-seq NWB files of dandiset 000020 (one file per cell) at the
pinned version, reads the current-clamp sweeps of the three protocol families the paper uses,
and reduces each sweep to a few numbers as it loads. Cell-level features follow the list of
Supplementary Table 1 of the paper.

Where each parameter comes from:

- Protocol families. Methods 1 assigns sweeps to protocols "using stimulus descriptions,
  current-command waveform structure, and recording mode" and names X5SP_Search_DA_0 as the
  brief-pulse protocol. The long-pulse and ramp descriptions are not named. Here long pulse is
  every long square-step family of the dataset, X1PS_SubThresh, X2LP_Search, X3LP_Rheo and
  X4PS_SupraThresh in the newer files and subthreshold_171, C1LSCOARSE and C1LSFINEST in the older
  ones (reading "all"), or the suprathreshold step family, the two readings of the claim
  fig1c-cells-per-protocol. The suprathreshold family is run two ways: X4PS_SupraThresh alone
  (reading "supra", which holds no cell of the older files), or X4PS_SupraThresh with the older
  files' coarse long-step family C1LSCOARSE and its MICRO variant (reading "supra+coarse", the
  family of the older protocol named for coarse steps; added after the first verification), or
  X4PS_SupraThresh with the older files' fine long-step family C1LSFINEST and its MICRO variant
  (reading "supra+finest", the long-step family most of the older files hold; added after the
  second verification). The notebook prints the command range and spiking share of each family.
  Ramp is X7Ramp and the older C1RP25PR1S; brief pulse is
  X5SP_Search_DA_0 (Methods 1).
  Recording mode: only CurrentClampSeries are read (Methods 1 and 2, "current-clamp recording
  mode").
- Spike detection is not given in the paper (claims fig3d-ramp-loadings and
  fig3e-ramp-recruitment-current-order name two readings). Both are computed: "dvdt", an upward
  crossing of dV/dt = 20 V/s whose peak within 2 ms reaches -20 mV (a refractory period of 1 ms);
  and "zero", an upward crossing of 0 mV (1 ms refractory). The -20 mV peak check and the 1 ms
  refractory period are standard choices of this attempt.
- Quality control (Methods 2 lists the criteria without thresholds). Assumptions of this
  attempt: the trace holds no NaN and is at least as long as the command; a stimulus epoch is
  found; the pre-stimulus baseline lies between -100 and -40 mV; the baseline SD is below 1 mV;
  every voltage sample of the read window lies between -150 and +100 mV (outside it the trace is
  not a membrane potential; added after the first verification, which found windows down to
  -7714 mV);
  for the long pulse, a nonzero step of at least 0.5 s that ends before the trace does (which
  drops the truncated X2LP_Search sweeps);
  for the ramp, the command rises over at least 1 s with a linear fit R^2 above 0.95 on its rising
  part; for the brief pulse, one pulse of 0.5 to 10 ms with a nonzero amplitude.
- Response windows. Long pulse and ramp, the stimulus epoch. Brief pulse, peak and mean response
  from pulse onset to pulse offset + 10 ms (reading "w10") or + 50 ms ("w50"), the readings of the
  claim fig4f-brief-gain-vip-cck-high; the fast response is the window from onset to offset + 2 ms
  (a choice of this attempt; the paper gives no window), with offset + 1 ms ("f1") and + 5 ms
  ("f5") run as variants. Baseline, the 100 ms before the stimulus
  epoch for long pulse and ramp (after the test pulse), the 40 ms before onset for the brief
  pulse.
- Response fractions (Supplementary Table 1 names them without thresholds). A sweep is spiking with
  at least one spike in the epoch, subthreshold with none; "strong depolarization" is a
  depolarizing sweep whose median voltage over the last half of the step is 20 mV or more above
  baseline; "high spiking" is a rate of 20 Hz or more. Command-amplitude bins are 50 pA wide from
  0 to 300 pA (depolarizing commands only). These thresholds are choices of this attempt and are
  stated as assumptions in the record.
"""
from __future__ import annotations

import json
import time
import urllib.request

import h5py
import numpy as np
import pandas as pd
import remfile

DANDISET = "000020"
VERSION = "0.210913.1639"
API = f"https://api.dandiarchive.org/api/dandisets/{DANDISET}/versions/{VERSION}"

LONG_X = ("X1PS_SubThresh", "X2LP_Search", "X3LP_Rheo", "X4PS_SupraThresh")
LONG_C1 = ("subthreshold_171", "C1LSCOARSE", "C1LSFINEST")
LONG_ALL = LONG_X + LONG_C1
LONG_SUPRA = ("X4PS_SupraThresh",)
LONG_SUPRA_COARSE = ("X4PS_SupraThresh", "C1LSCOARSE")  # C1LSCOARSE also matches C1LSCOARSEMICRO
LONG_SUPRA_FINEST = ("X4PS_SupraThresh", "C1LSFINEST")  # C1LSFINEST also matches C1LSFINESTMICRO
LONG_SETS = {"all": LONG_ALL, "supra": LONG_SUPRA, "supra+coarse": LONG_SUPRA_COARSE,
             "supra+finest": LONG_SUPRA_FINEST}
VMIN, VMAX = -150.0, 100.0  # bounds on the voltage of the read window, mV (an assumption)
RAMP = ("X7Ramp", "C1RP25PR1S")
BRIEF = ("X5SP_Search_DA_0",)
DETECT = ("dvdt", "zero")


def family(stim: str) -> str | None:
    """Protocol family of a stimulus description (see the module docstring)."""
    if stim.startswith(BRIEF):
        return "brief"
    if stim.startswith(RAMP):
        return "ramp"
    if stim.startswith(LONG_ALL):
        return "long"
    return None


def list_assets() -> list[dict]:
    """All assets of the pinned version, from the DANDI API."""
    url, out = f"{API}/assets/?page_size=1000", []
    while url:
        with urllib.request.urlopen(url, timeout=60) as r:
            page = json.load(r)
        out += page["results"]
        url = page["next"]
    return out


def s3_url(asset: dict) -> str:
    b = asset["blob"]
    return f"https://dandiarchive.s3.amazonaws.com/blobs/{b[:3]}/{b[3:6]}/{b}"


def driver_line(genotype: str) -> str:
    """Marker gene of the first transgene of the genotype (the driver), e.g. Sst-IRES-Cre -> Sst.

    The paper uses "Cre-line labels ... abbreviated by primary marker genes" (Methods 1; Figure 2
    legend); its Sncg group is a FlpO driver, so the first transgene, not only a Cre, is read as
    the driver.
    """
    first = genotype.split(";")[0].strip()
    return first.split("-")[0].split("/")[0]


# ---------------------------------------------------------------- spike detection

def detect_spikes(v: np.ndarray, rate: float, how: str) -> np.ndarray:
    """Indices of spikes in voltage trace v (mV) sampled at `rate` Hz."""
    ref = max(1, int(0.001 * rate))
    if how == "zero":
        idx = np.flatnonzero((v[:-1] < 0) & (v[1:] >= 0)) + 1
    else:
        dv = np.diff(v) * rate / 1000.0  # mV/ms = V/s
        idx = np.flatnonzero((dv[:-1] < 20) & (dv[1:] >= 20)) + 1
        if idx.size:
            w = int(0.002 * rate)
            keep = [i for i in idx if v[i:i + w].max() >= -20]
            idx = np.asarray(keep, dtype=int)
    if idx.size < 2:
        return idx
    out = [idx[0]]
    for i in idx[1:]:
        if i - out[-1] >= ref:
            out.append(i)
    return np.asarray(out, dtype=int)


# ---------------------------------------------------------------- sweep features

def _epoch(i: np.ndarray, rate: float, start_after: float = 0.0):
    """First and last (exclusive) index of the longest run of nonzero command.

    The test pulse at the start of most sweeps (10 ms) is shorter than the stimulus, so the
    longest run is the stimulus epoch. `start_after` is kept for the brief pulse, which has no
    test pulse.
    """
    s0 = int(start_after * rate)
    nz = np.flatnonzero(i[s0:] != 0) + s0
    if nz.size == 0:
        return None
    brk = np.flatnonzero(np.diff(nz) > 1)
    starts = np.r_[nz[0], nz[brk + 1]]
    ends = np.r_[nz[brk], nz[-1]] + 1
    k = int(np.argmax(ends - starts))
    return int(starts[k]), int(ends[k])


def _baseline(v, a, b):
    seg = v[max(a, 0):b]
    if seg.size < 10:
        return np.nan, np.nan
    return float(np.median(seg)), float(np.std(seg))


def long_sweep(v, i, rate):
    ep = _epoch(i, rate)
    if ep is None:
        return None
    a, b = ep
    amp = float(np.median(i[a:b]))
    base, noise = _baseline(v, a - int(0.1 * rate), a)
    seg = v[a:b] - base
    dur = (b - a) / rate
    k = int(np.argmax(np.abs(seg)))
    late = float(np.median(seg[len(seg) // 2:]))
    f = dict(amp=amp, dur=dur, base=base, noise=noise, peak=float(seg[k]), late=late,
             complete=bool(b < i.size))
    for how in DETECT:
        sp = detect_spikes(v[a:b], rate, how)
        f[f"n_{how}"] = int(sp.size)
    return f


def ramp_sweep(v, i, rate):
    ep = _epoch(i, rate)
    if ep is None:
        return None
    a, b = ep
    base, noise = _baseline(v, a - int(0.1 * rate), a)
    cmd = i[a:b]
    k_max = int(np.argmax(cmd))
    rise = cmd[:k_max + 1]
    t = np.arange(rise.size) / rate
    if rise.size > rate:  # at least 1 s of rising command
        step = max(1, rise.size // 2000)
        tt, cc = t[::step], rise[::step]
        p = np.polyfit(tt, cc, 1)
        r2 = 1 - np.sum((cc - np.polyval(p, tt)) ** 2) / max(np.sum((cc - cc.mean()) ** 2), 1e-12)
        slope = float(p[0])
    else:
        r2, slope = np.nan, np.nan
    seg = v[a:b] - base
    f = dict(base=base, noise=noise, ramp_r2=float(r2), ramp_slope=slope,
             ramp_dur=rise.size / rate, max_cmd=float(cmd.max()),
             peak=float(seg.max()), mean=float(seg.mean()), abs_peak=float(v[a:b].max()))
    for how in DETECT:
        sp = detect_spikes(v[a:b], rate, how)
        f[f"n_{how}"] = int(sp.size)
        if sp.size:
            f[f"rec_{how}"] = float(cmd[sp[0]])
            f[f"lat_{how}"] = sp[0] / rate
            # post-recruitment rate: spikes over the time from the first spike to the end of
            # the command (a choice of this attempt)
            f[f"rate_{how}"] = sp.size / max((b - a - sp[0]) / rate, 1e-3)
        else:
            f[f"rec_{how}"] = np.nan
            f[f"lat_{how}"] = np.nan
            f[f"rate_{how}"] = 0.0
    return f


def brief_sweep(v, i, rate):
    nz = np.flatnonzero(i != 0)
    if nz.size == 0:
        return None
    a = nz[0]
    # pulse = the first contiguous run of nonzero command
    brk = np.flatnonzero(np.diff(nz) > 1)
    b = (nz[brk[0]] if brk.size else nz[-1]) + 1
    amp = float(np.median(i[a:b]))
    base, noise = _baseline(v, a - int(0.04 * rate), a)
    f = dict(amp=amp, pulse_ms=(b - a) / rate * 1000, base=base, noise=noise,
             n_pulses=int(brk.size + 1))
    for name, w in (("w10", 0.010), ("w50", 0.050)):
        seg = v[a:min(b + int(w * rate), v.size)] - base
        k = int(np.argmax(seg))
        f[f"peak_{name}"] = float(seg[k])
        f[f"mean_{name}"] = float(seg.mean())
        f[f"peaklat_{name}"] = k / rate * 1000
    for name, w in (("", 0.002), ("_f1", 0.001), ("_f5", 0.005)):
        fseg = v[a:min(b + int(w * rate), v.size)] - base
        kf = int(np.argmax(fseg))
        f[f"fpeak{name}"] = float(fseg[kf])
        f[f"fmean{name}"] = float(fseg.mean())
        f[f"fpeaklat{name}"] = kf / rate * 1000
    for how in DETECT:
        sp = detect_spikes(v[a:], rate, how)
        f[f"n_{how}"] = int(sp.size)
        f[f"lat_{how}"] = sp[0] / rate * 1000 if sp.size else np.nan
    return f


def read_cell(asset: dict, retries: int = 3) -> dict:
    """Stream one NWB file and return its metadata, sweep inventory and sweep features."""
    err = None
    for attempt in range(retries):
        try:
            return _read_cell(asset)
        except Exception as e:  # network errors: retry
            err = repr(e)
            time.sleep(2 * (attempt + 1))
    return dict(path=asset["path"], error=err)


def _read_cell(asset: dict) -> dict:
    rf = remfile.File(s3_url(asset))
    with h5py.File(rf, "r") as f:
        g = f["general/subject"]
        geno = g["genotype"][()].decode() if "genotype" in g else ""
        out = dict(path=asset["path"], genotype=geno,
                   subject=g["subject_id"][()].decode(),
                   session=f["general/session_id"][()].decode(), inventory=[], sweeps=[])
        acq, stim = f["acquisition"], f["stimulus/presentation"]
        stim_by_sweep = {int(stim[k].attrs["sweep_number"]): k for k in stim}
        for k in acq:
            s = acq[k]
            ntype = s.attrs.get("neurodata_type")
            ntype = ntype.decode() if isinstance(ntype, bytes) else ntype
            sd = s.attrs.get("stimulus_description", b"")
            sd = sd.decode() if isinstance(sd, bytes) else str(sd)
            sw = int(s.attrs["sweep_number"])
            n = int(s["data"].shape[0])
            rate = float(s["starting_time"].attrs["rate"])
            out["inventory"].append((sw, ntype, sd, n, rate))
            fam = family(sd)
            if fam is None or ntype != "CurrentClampSeries" or sw not in stim_by_sweep:
                continue
            ss = stim[stim_by_sweep[sw]]
            i = ss["data"][:].astype(np.float64) * float(ss["data"].attrs["conversion"]) * 1e12
            rec = dict(sweep=sw, stim=sd, family=fam, rate=rate, n=n, n_cmd=int(i.size))
            if n == 0 or n < i.size:
                out["sweeps"].append(rec)
                continue
            # read the voltage only where the features need it: from 150 ms before the
            # stimulus epoch to 60 ms after its end (the whole sweep for the brief pulse)
            ep = _epoch(i, rate)
            if ep is None:
                out["sweeps"].append(rec)
                continue
            lo = 0 if fam == "brief" else max(ep[0] - int(0.15 * rate), 0)
            hi = min(ep[1] + int(0.06 * rate), n)
            v = np.full(i.size, np.nan)
            v[lo:hi] = s["data"][lo:hi].astype(np.float64) * float(s["data"].attrs["conversion"]) * 1e3
            seg = v[lo:hi]
            rec.update(nan=bool(np.isnan(seg).any()), vmin=float(np.nanmin(seg)),
                       vmax=float(np.nanmax(seg)))
            if rec["nan"]:
                out["sweeps"].append(rec)
                continue
            fn = {"long": long_sweep, "ramp": ramp_sweep, "brief": brief_sweep}[fam]
            feats = fn(v, i, rate)
            if feats is not None:
                rec.update(feats)
            out["sweeps"].append(rec)
    return out


def read_cells(assets: list[dict], workers: int = 12) -> list[dict]:
    """Read many cells in parallel processes (the work is mostly waiting on the network)."""
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(read_cell, assets, chunksize=4))


# ---------------------------------------------------------------- sweep table and QC

def sweep_table(cells: list[dict]) -> pd.DataFrame:
    """One row per sweep of the three families, with the cell's path and driver line."""
    rows = []
    for c in cells:
        line = driver_line(c.get("genotype", ""))
        for s in c.get("sweeps", []):
            rows.append(dict(path=c["path"], line=line, **s))
    return pd.DataFrame(rows)


def qc(sw: pd.DataFrame) -> pd.Series:
    """Sweep-level quality control (Methods 2; thresholds are assumptions, module docstring)."""
    ok = sw["n"].ge(sw["n_cmd"]) & sw["nan"].eq(False) & sw["base"].notna()
    ok &= sw["base"].between(-100, -40) & sw["noise"].lt(1.0)
    ok &= sw["vmin"].ge(VMIN) & sw["vmax"].le(VMAX)
    long_ok = sw["complete"].eq(True) & sw["dur"].ge(0.5) & sw["amp"].abs().gt(0)
    ramp_ok = sw["ramp_r2"].gt(0.95) & sw["ramp_dur"].ge(1.0)
    brief_ok = sw["n_pulses"].eq(1) & sw["pulse_ms"].between(0.5, 10) & sw["amp"].abs().gt(0)
    fam = sw["family"]
    ok &= np.where(fam.eq("long"), long_ok, np.where(fam.eq("ramp"), ramp_ok, brief_ok))
    return ok.astype(bool)


# ---------------------------------------------------------------- cell-level features

def _slope(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    m = np.isfinite(x) & np.isfinite(y)
    x, y = x[m], y[m]
    if np.unique(x).size < 2:
        return np.nan, np.nan
    p = np.polyfit(x, y, 1)
    ss = np.sum((y - y.mean()) ** 2)
    r2 = 1 - np.sum((y - np.polyval(p, x)) ** 2) / ss if ss > 0 else np.nan
    return float(p[0]), float(r2)


BINS = np.arange(0, 301, 50)  # depolarizing command bins, pA (a choice of this attempt)


def long_cell(g: pd.DataFrame, how: str) -> dict:
    n = g[f"n_{how}"].to_numpy()
    rate = n / g["dur"].to_numpy()
    amp = g["amp"].to_numpy()
    dep = amp > 0
    f = {
        "spiking fraction": np.mean(n > 0),
        "subthreshold fraction": np.mean(n == 0),
        "strong depolarization fraction": np.mean(g["late"].to_numpy() >= 20),
        "high spiking fraction": np.mean(rate >= 20),
        "median firing rate": np.median(rate),
        "mean firing rate": np.mean(rate),
        "max firing rate": np.max(rate),
        "median spike count": np.median(n),
        "max spike count": np.max(n),
        "first-spiking current": np.min(amp[n > 0]) if (n > 0).any() else np.nan,
        "firing-rate slope": _slope(amp[dep], rate[dep])[0],
        "peak-response slope": _slope(amp, g["peak"])[0],
        "median peak response": np.median(g["peak"]),
        "median baseline potential": np.median(g["base"]),
        "baseline variability": np.median(g["noise"]),
    }
    for lo, hi in zip(BINS[:-1], BINS[1:]):
        m = (amp > lo) & (amp <= hi)
        lab = f"{lo}-{hi} pA"
        f[f"spiking fraction {lab}"] = np.mean(n[m] > 0) if m.any() else np.nan
        f[f"median peak response {lab}"] = np.median(g["peak"].to_numpy()[m]) if m.any() else np.nan
        f[f"median firing rate {lab}"] = np.median(rate[m]) if m.any() else np.nan
    return f


LONG_BINNED = [f"{k} {lo}-{hi} pA" for lo, hi in zip(BINS[:-1], BINS[1:])
               for k in ("spiking fraction", "median peak response", "median firing rate")]


def ramp_cell(g: pd.DataFrame, how: str) -> dict:
    n = g[f"n_{how}"].to_numpy()
    sp = n > 0
    rec, lat, rate = g[f"rec_{how}"].to_numpy(), g[f"lat_{how}"].to_numpy(), g[f"rate_{how}"].to_numpy()
    return {
        "median recruitment current": np.median(rec[sp]) if sp.any() else np.nan,
        "minimum recruitment current": np.min(rec[sp]) if sp.any() else np.nan,
        "spiking fraction": np.mean(sp),
        "median first-spike latency": np.median(lat[sp]) if sp.any() else np.nan,
        "minimum first-spike latency": np.min(lat[sp]) if sp.any() else np.nan,
        "median spike count": np.median(n),
        "max spike count": np.max(n),
        "median firing rate": np.median(rate),
        "max firing rate": np.max(rate),
        "median peak response": np.median(g["peak"]),
        "median mean response": np.median(g["mean"]),
        "median absolute peak voltage": np.median(g["abs_peak"]),
        "median baseline potential": np.median(g["base"]),
        "median baseline noise": np.median(g["noise"]),
    }


RAMP_RECRUIT = ["minimum recruitment current", "median recruitment current",
                "minimum first-spike latency", "median first-spike latency",
                "median spike count", "max spike count", "median firing rate", "max firing rate"]


def brief_cell(g: pd.DataFrame, how: str, win: str, fwin: str = "") -> dict:
    """fwin: the fast-response window, "" (offset + 2 ms), "_f1" (+ 1 ms) or "_f5" (+ 5 ms)."""
    amp = g["amp"].to_numpy()
    peak, mean = g[f"peak_{win}"].to_numpy(), g[f"mean_{win}"].to_numpy()
    fpeak, fmean = g[f"fpeak{fwin}"].to_numpy(), g[f"fmean{fwin}"].to_numpy()
    n = g[f"n_{how}"].to_numpy()
    sl, r2 = _slope(amp, peak)
    return {
        "sweep count": len(g),
        "unique command levels": np.unique(amp).size,
        "median command": np.median(amp),
        "max command": np.max(amp),
        "command range": np.ptp(amp),
        "median baseline potential": np.median(g["base"]),
        "median baseline noise": np.median(g["noise"]),
        "median peak response": np.median(peak),
        "max peak response": np.max(peak),
        "median mean response": np.median(mean),
        "median fast peak response": np.median(fpeak),
        "max fast peak response": np.max(fpeak),
        "median fast response mean": np.median(fmean),
        "median peak-response gain": np.median(peak / amp),
        "median mean-response gain": np.median(mean / amp),
        "peak-response command slope": sl,
        "peak-response slope fit": r2,
        "median peak-response latency": np.median(g[f"peaklat_{win}"]),
        "median fast-response peak latency": np.median(g[f"fpeaklat{fwin}"]),
        "spike fraction": np.mean(n > 0),
        "max spike count (brief)": np.max(n),
        "first-spiking command": np.min(amp[n > 0]) if (n > 0).any() else np.nan,
        "median first-spike latency": np.nanmedian(g[f"lat_{how}"]) if (n > 0).any() else np.nan,
        # features named in Figure 4C that Supplementary Table 1 does not list
        "max fast response mean": np.max(fmean),
        "lower-quartile peak response": np.quantile(peak, 0.25),
        "mean peak response": np.mean(peak),
        "mean response amplitude": np.mean(mean),
        "max response amplitude": np.max(mean),
    }


BRIEF_TABLE = ["sweep count", "unique command levels", "median command", "max command",
               "command range", "median baseline potential", "median baseline noise",
               "median peak response", "max peak response", "median mean response",
               "median fast peak response", "max fast peak response", "median fast response mean",
               "median peak-response gain", "median mean-response gain",
               "peak-response command slope", "peak-response slope fit",
               "median peak-response latency", "median fast-response peak latency",
               "spike fraction", "max spike count (brief)", "first-spiking command",
               "median first-spike latency"]
BRIEF_GAIN2 = ["median peak-response gain", "median mean-response gain"]
BRIEF_RESP_A = ["median peak response", "max peak response", "median mean response",
                "median fast peak response", "max fast peak response", "median fast response mean"]
BRIEF_RESP_B = ["median fast response mean", "mean response amplitude", "median mean response",
                "max fast response mean", "max response amplitude", "median peak response",
                "median fast peak response", "lower-quartile peak response", "mean peak response",
                "max peak response"]
BRIEF_GAIN_SET = BRIEF_GAIN2 + ["peak-response command slope", "peak-response slope fit"]


def cell_table(sw: pd.DataFrame, fn, **kw) -> pd.DataFrame:
    rows = []
    for (path, line), g in sw.groupby(["path", "line"], sort=True):
        rows.append(dict(path=path, line=line, **fn(g, **kw)))
    return pd.DataFrame(rows).set_index("path")


# ---------------------------------------------------------------- PCA geometry

def geometry(table: pd.DataFrame, features: list[str], impute: str = "median",
             max_missing: float = 0.5):
    """Missingness filter, imputation, standardization and PCA (Methods 4, scikit-learn).

    The missingness threshold (features with more than 50% missing dropped) is the standard
    choice of the claim fig2a-longpulse-low-dimensional; the imputation statistic is a reading.
    Constant features are dropped, as standardization cannot scale them.
    """
    from sklearn.decomposition import PCA
    from sklearn.impute import SimpleImputer
    from sklearn.preprocessing import StandardScaler
    X = table[features].astype(float)
    keep = [c for c in features if X[c].isna().mean() <= max_missing]
    X = X[keep]
    X = pd.DataFrame(SimpleImputer(strategy=impute).fit_transform(X), index=X.index, columns=keep)
    keep = [c for c in keep if X[c].std() > 0]
    X = X[keep]
    Z = StandardScaler().fit_transform(X)
    pca = PCA().fit(Z)
    scores = pd.DataFrame(pca.transform(Z), index=X.index,
                          columns=[f"PC{k + 1}" for k in range(Z.shape[1])])
    loadings = pd.DataFrame(pca.components_.T, index=keep, columns=scores.columns)
    return dict(scores=scores, loadings=loadings, evr=pca.explained_variance_ratio_,
                features=keep, dropped=[c for c in features if c not in keep])


def orient(geo: dict, pc: str, feature: str) -> dict:
    """Flip the sign of a PC so that `feature` loads positively on it (PC signs are arbitrary,
    Methods 4)."""
    if geo["loadings"].loc[feature, pc] < 0:
        geo["loadings"][pc] *= -1
        geo["scores"][pc] *= -1
    return geo


def centroids(scores: pd.DataFrame, lines: pd.Series, keep: list[str], npc) -> pd.DataFrame:
    cols = scores.columns if npc is None else scores.columns[:npc]
    s = scores[cols]
    lab = lines.reindex(s.index)
    return s[lab.isin(keep)].groupby(lab[lab.isin(keep)]).mean().loc[keep]


def distances(cent: pd.DataFrame) -> pd.DataFrame:
    from scipy.spatial.distance import pdist, squareform
    return pd.DataFrame(squareform(pdist(cent.to_numpy())), index=cent.index, columns=cent.index)


def upper(d: pd.DataFrame, lines: list[str]) -> np.ndarray:
    m = d.loc[lines, lines].to_numpy()
    return m[np.triu_indices(len(lines), 1)]


# ---------------------------------------------------------------- permutation and balanced tests

def mean_centroid_distance(S: np.ndarray, codes: np.ndarray, k: int) -> float:
    """Mean pairwise Euclidean distance between the centroids of k labelled groups."""
    from scipy.spatial.distance import pdist
    cnt = np.bincount(codes, minlength=k)
    cent = np.zeros((k, S.shape[1]))
    np.add.at(cent, codes, S)
    cent /= cnt[:, None]
    return float(pdist(cent).mean())


def label_permutation_test(S: np.ndarray, codes: np.ndarray, k: int, rng, n_perm: int = 1000):
    """Mean centroid distance and its distribution under shuffles of the line labels."""
    obs = mean_centroid_distance(S, codes, k)
    null = np.array([mean_centroid_distance(S, rng.permutation(codes), k) for _ in range(n_perm)])
    return obs, null, float(np.mean(null >= obs))


def _cent_dist(S, codes, k):
    from scipy.spatial.distance import pdist
    cent = np.zeros((k, S.shape[1]))
    np.add.at(cent, codes, S)
    cent /= np.bincount(codes, minlength=k)[:, None]
    return pdist(cent)


def balanced(SA, la, SB, lb, lines, n_per, rng, n_iter=1000, shuffle="none"):
    """Balanced resampling of Methods 6 for one pair of geometries.

    SA, SB: PC scores (cells x PCs) of the two geometries; la, lb: their cells' line labels;
    lines: the shared lines kept. In each iteration n_per cells are drawn without replacement from
    each line in each geometry, centroids and distance vectors are recomputed, and their Spearman
    correlation is returned. shuffle = "A", "B" or "both" permutes the line labels within the
    balanced sample of that geometry (the label-shuffle null).
    """
    from scipy.stats import spearmanr
    k = len(lines)
    ia = [np.flatnonzero(la == L) for L in lines]
    ib = [np.flatnonzero(lb == L) for L in lines]
    codes = np.repeat(np.arange(k), n_per)
    out = np.empty(n_iter)
    for t in range(n_iter):
        sa = np.concatenate([rng.choice(x, n_per, replace=False) for x in ia])
        sb = np.concatenate([rng.choice(x, n_per, replace=False) for x in ib])
        ca = rng.permutation(codes) if shuffle in ("A", "both") else codes
        cb = rng.permutation(codes) if shuffle in ("B", "both") else codes
        out[t] = spearmanr(_cent_dist(SA[sa], ca, k), _cent_dist(SB[sb], cb, k))[0]
    return out
