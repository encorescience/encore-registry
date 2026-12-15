"""Loading and measures for the CA1 network simulations of Bezaire et al. (2016), eLife 5:e18566.

Data. CRCNS sim-1 (doi:10.6080/K05H7D60), read anonymously from the public S3 bucket
`crcnsarchive` under `sim-1/live/data/`. Each simulation is one gzipped tar archive. The 4 s
control run of Figures 3 to 5 is not in that bucket; the paper's own deposit of its results on
OSF (project v4ceh, doi:10.17605/OSF.IO/V4CEH, cited in the paper's Methods, Accessibility)
holds a 4000 ms control run, `ca1_centerlfp_long_exc_065_01`, which is read from there.

Every archive is streamed with one HTTP GET and read member by member (`tarfile` in stream
mode); nothing is written to disk. The MD5 of the whole stream is computed while reading and
compared with the data set's `checksums.md5` (CRCNS) or the file's OSF hashes.

Measures follow the paper's Methods and the code it links, SimTracker (GitHub
mbezaire/SimTracker, commit 94fd13983d2aceb9ebc6d77a2ae337d71cca486f), as cited in the claims
file's header:

- `sdf`: outputtypes/plot_spectral.m, compfft. Spikes with crop < t < window end, counted with
  histc on edges crop:1:end (so the last bin is empty), convolved ('same') with mynormpdf(-9:9,
  0, 3), mean subtracted. crop = 50 ms (Methods, Firing rates and Spike phases).
- `welch`: MATLAB pwelch(sdf,[],[],[],1000,'onesided','power'): segment length fix(N/4.5),
  50% overlap, symmetric Hamming window, nfft = max(256, next power of 2), no detrending,
  power scaling. Peaks: theta 5 <= f <= 10, gamma 25 <= f <= 80, overall 2 < f <= 100
  (plot_spectral.m, 'table' output).
- `mikkofilter`: outputtypes/mikkofilter.m. Mean removed, signal trimmed as in the code,
  decimated by 100 (theta) or 50 (gamma), Kaiser-window FIR band-pass with 1 Hz transition
  bands designed for the code's ripple (35 dB stopband, passband ripple 0.0575), applied
  forwards and backwards, and resampled up again. Decimation is done in two stages here (10 x 10
  or 10 x 5) where MATLAB's decimate does one; a standard choice for numerical stability that
  does not change the filtered theta or gamma band.
- `spike_phases`: plot_phasemod.m and getspikephase.m. Troughs are the local minima of the
  theta-filtered LFP (findpeaks of max - signal); a trough one mean period before the first and
  troughs after the last are added as the code does; each spike's phase is 360 (t - trough_i) /
  (trough_i+1 - trough_i). Preferred phase is the angle of the mean resultant vector,
  modulation its length; Rayleigh test as circ_rtest (Zar's approximation).
- `phase_amp`: getoscphaseamp.m. Hilbert phase of the theta-filtered LFP in degrees + 180
  (trough = 0/360) and Hilbert envelope of the gamma-filtered LFP.
- Local cells: NearElectrode.m. Distance in the longitudinal-transverse (XY) plane from soma
  position to the electrode point (strict <). The claims file's open detail 4 gives the radius and
  point two readings: (i) 100 um (Figure 5 and Figure 6 legends) around the Methods' point (LFP
  analog: longitudinal 200 um, transverse 500 um, height 120 um); (ii) the run's own MaxEDist and
  ElectrodePoint, which NearElectrode.m uses when SimTracker calls it without a radius
  ("maxdist = RunArray(ind).MaxEDist"). Under (ii) the radius and point come from each run's
  receipt (`own_key`). Several runs' receipts record no ElectrodePoint; for them the point is a
  reading of its own: the model code's default 200;100;120 (SimTracker @SimRun/SimRun.m line 64,
  mbezaire/ca1 setupfiles/parameters.hoc line 42), the point 2000;500;120 that the other runs
  record, or the Methods' point. The three-dimensional distance, with the electrode height of
  120 um, is reading (b) of open detail 4.
"""

import hashlib
import io
import re
import tarfile
import time
import urllib.request

import numpy as np
import pandas as pd
from scipy import signal

DATASET = "sim-1"
DATASET_VERSION = "unversioned"  # CRCNS data sets are not versioned (docs/archives/crcns.md)
DATASET_DOI = "10.6080/K05H7D60"
CRCNS_BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/sim-1/live/"
OSF_NODE = "v4ceh"
OSF_CONTROL = {
    "name": "ca1_centerlfp_long_exc_065_01",
    "file": "ca1_centerlfp_long_exc_065_01.tgz",
    "url": "https://osf.io/download/wzjs5/?version=1",
    "version": 1,
    "size": 793649261,
    "md5": "c32420e7cc7a40241e023c813795ce9b",
    "sha256": "a6ca075d9269d0b4a056b0db9908936e440b3e5e0c85741d9a1da5382f50d736",
}

CROP = 50.0  # ms; Methods, Firing rates and Spike phases ("first 50 ms")
LOCAL_RADIUS = 100.0  # um; Figure 5 and Figure 6 legends

# Electrode points (x longitudinal, y transverse, z height), in um. See module docstring.
ELECTRODES = {
    "methods": (200.0, 500.0, 120.0),  # Methods, LFP analog
    "run": (2000.0, 500.0, 120.0),  # recorded by the 4 s control and the Figure 6C and 6D runs
    "default": (200.0, 100.0, 120.0),  # code default; recorded by ca1oVgH_PV_04_rmp8
}
POINT_NAME = {"2000;500;120": "run", "200;100;120": "default", "200;500;120": "methods"}
# Local-cell readings: (electrode point, radius in um, distance in the XY plane or in 3D).
# 100 um around the Methods' point is open detail 4 (i); the run's own MaxEDist (100 or 500 um in
# the receipts) around its own ElectrodePoint is (ii), resolved per run by `own_key`.
LOCAL_READINGS = [(e, r, d) for e, r in (("methods", 100.0), ("run", 100.0), ("run", 500.0),
                                         ("methods", 500.0), ("default", 500.0))
                  for d in ("xy", "3d")]


def own_key(receipt, dist="xy", unrecorded="default"):
    """Reading (ii) of open detail 4 for a run: its receipt's MaxEDist and ElectrodePoint.

    A run whose receipt records no ElectrodePoint takes the point named by `unrecorded`.
    """
    radius = float(receipt["MaxEDist"])
    ep = receipt.get("ElectrodePoint")
    point = POINT_NAME[str(ep).strip()] if ep else unrecorded
    return (point, radius, dist)

TYPE_ORDER = ["axoaxoniccell", "bistratifiedcell", "cckcell", "ivycell", "ngfcell", "olmcell",
              "pyramidalcell", "pvbasketcell", "scacell", "ca3cell", "eccell"]
ABBREV = {"axoaxoniccell": "Axo", "bistratifiedcell": "Bis", "cckcell": "CCK+B", "ivycell": "Ivy",
          "ngfcell": "NGF", "olmcell": "O-LM", "pyramidalcell": "Pyr", "pvbasketcell": "PV+B",
          "scacell": "SC-A", "ca3cell": "CA3", "eccell": "ECIII"}
CA1_TYPES = TYPE_ORDER[:9]

SMALL_MEMBERS = {"runreceipt.txt", "sumnumout.txt", "celltype.dat", "memory.dat", "runtimes.dat",
                 "MaxHighIndex.txt", "topoutput.dat"}


class _HashingReader(io.RawIOBase):
    """Wraps a response so that the MD5 of every byte read is computed on the way."""

    def __init__(self, raw):
        self.raw = raw
        self.md5 = hashlib.md5()
        self.nbytes = 0

    def readable(self):
        return True

    def readinto(self, b):
        data = self.raw.read(len(b))
        n = len(data)
        b[:n] = data
        self.md5.update(data)
        self.nbytes += n
        return n

    def drain(self):
        while True:
            data = self.raw.read(1 << 22)
            if not data:
                break
            self.md5.update(data)
            self.nbytes += len(data)


def checksums():
    """The data set's checksums.md5, as {path under live/: md5}."""
    text = urllib.request.urlopen(CRCNS_BASE + "checksums.md5", timeout=120).read().decode()
    out = {}
    for line in text.splitlines():
        parts = line.split()
        if len(parts) == 2:
            out[parts[1]] = parts[0]
    return out


def file_list():
    """Every object under sim-1/ in the bucket, as a DataFrame (key, size, modified)."""
    import xml.etree.ElementTree as ET
    ns = {"s": "http://s3.amazonaws.com/doc/2006-03-01/"}
    rows, token = [], None
    while True:
        url = "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=sim-1/"
        if token:
            url += "&continuation-token=" + urllib.parse.quote(token)
        root = ET.fromstring(urllib.request.urlopen(url, timeout=120).read())
        for c in root.findall("s:Contents", ns):
            rows.append({"key": c.find("s:Key", ns).text, "size": int(c.find("s:Size", ns).text),
                         "modified": c.find("s:LastModified", ns).text})
        if root.find("s:IsTruncated", ns).text == "true":
            token = root.find("s:NextContinuationToken", ns).text
        else:
            break
    return pd.DataFrame(rows)


def _parse_kv(text):
    out = {}
    for line in text.splitlines():
        m = re.match(r"\s*(\w+)\s*=\s*(.*?);?\s*$", line)
        if m:
            v = m.group(2).strip().strip("'")
            try:
                v = float(v)
            except ValueError:
                pass
            out[m.group(1)] = v
    return out


def _read_table(data, **kw):
    return pd.read_csv(io.BytesIO(data), sep=r"\s+", engine="c", **kw)


def stream_run(url, keep=("spikeraster.dat", "position.dat", "lfp.dat", "numcons.dat")):
    """Stream one run archive and return its parsed members.

    Returns a dict with the small text members (runreceipt, sumnumout, celltype, memory,
    runtimes, MaxHighIndex), the spike raster as arrays `spike_t` (ms, float64) and `spike_gid`
    (int32), `positions` (gid, x, y, z, host), `lfp` (t ms, value), `numcons` summed over
    processors by (pretype, posttype), the member list, the MD5 of the whole archive and the
    time taken. Cell traces, per-cell LFP traces, cell_syns.dat and MATLAB figures are skipped.
    """
    t0 = time.time()
    req = urllib.request.Request(url, headers={"User-Agent": "encore-registry"})
    resp = urllib.request.urlopen(req, timeout=600)
    hr = _HashingReader(resp)
    buf = io.BufferedReader(hr, buffer_size=1 << 22)
    out = {"members": []}
    chunks = []
    with tarfile.open(fileobj=buf, mode="r|gz") as tf:
        for m in tf:
            base = m.name.split("/")[-1]
            out["members"].append((base, m.size))
            if not m.isfile():
                continue
            if base in SMALL_MEMBERS:
                out[base] = tf.extractfile(m).read()
            elif "spikeraster.dat" in keep and re.fullmatch(r"spikeraster_\d+\.dat", base):
                # Some runs keep one raster per processor, not merged (ca1_1x_exc_*).
                chunks.append(tf.extractfile(m).read())
            elif base in keep:
                data = tf.extractfile(m).read()
                if base == "spikeraster.dat":
                    df = _read_table(data, header=None, names=["t", "gid"],
                                     dtype={"t": np.float64, "gid": np.int32})
                    out["spike_t"] = df["t"].to_numpy()
                    out["spike_gid"] = df["gid"].to_numpy()
                elif base == "position.dat":
                    out["positions"] = _read_table(data)
                elif base == "lfp.dat":
                    out["lfp"] = _read_table(data, header=None).to_numpy(dtype=np.float64)
                elif base == "cell_syns.dat" and m.size > 1000:
                    cs = _read_table(data, dtype=np.int32)
                    out["syns_per_conn"] = cs.groupby(["source", "target"]).size().rename("nsyn").reset_index()
                    del cs
                elif base == "numcons.dat":
                    nc = _read_table(data)
                    out["numcons_hosts"] = int(nc["host"].nunique())
                    out["numcons"] = nc.groupby(["pretype", "posttype"])["numCons"].sum()
                del data
    buf.read()
    hr.drain()
    out["raster_chunks"] = len(chunks)
    if chunks and "spike_t" not in out:
        df = _read_table(b"".join(chunks), header=None, names=["t", "gid"],
                         dtype={"t": np.float64, "gid": np.int32})
        df = df.sort_values(["t", "gid"], kind="stable")
        out["spike_t"] = df["t"].to_numpy()
        out["spike_gid"] = df["gid"].to_numpy()
    out["md5"] = hr.md5.hexdigest()
    out["nbytes"] = hr.nbytes
    out["seconds"] = time.time() - t0
    for key in ("runreceipt.txt", "sumnumout.txt", "MaxHighIndex.txt"):
        if key in out:
            out[key.split(".")[0]] = _parse_kv(out[key].decode())
    if "celltype.dat" in out:
        # The header row lacks the 'techtype' label (data descriptor, note under Table 2).
        rows = [ln.split() for ln in out["celltype.dat"].decode().splitlines()[1:] if ln.strip()]
        out["celltypes"] = pd.DataFrame(rows, columns=["celltype", "techtype", "typeIndex",
                                                       "rangeStart", "rangeEnd"]).astype(
            {"typeIndex": int, "rangeStart": int, "rangeEnd": int})
        out["celltype_header"] = out["celltype.dat"].decode().splitlines()[0]
    if "memory.dat" in out:
        rows = [ln.rsplit("\t", 3) for ln in out["memory.dat"].decode().splitlines() if ln.strip()]
        out["memory"] = pd.DataFrame(rows, columns=["step", "time_s", "bytes", "delta"]).astype(
            {"time_s": float, "bytes": float, "delta": float})
    if "runtimes.dat" in out:
        out["runtimes"] = pd.read_csv(io.BytesIO(out["runtimes.dat"]), sep="\t").dropna(axis=1, how="all")
    return out


def crcns_url(fname):
    return CRCNS_BASE + "data/" + fname


# --------------------------------------------------------------------------- measures

def type_of_gid(celltypes, gids):
    """Cell type name of each gid, from the run's celltype.dat ranges."""
    starts = celltypes["rangeStart"].to_numpy()
    idx = np.searchsorted(starts, gids, side="right") - 1
    return celltypes["celltype"].to_numpy()[idx]


def local_gids(positions, point, radius=LOCAL_RADIUS, three_d=False):
    """Gids whose soma lies within `radius` of `point` (NearElectrode.m: XY plane, strict <)."""
    dx = positions["x"].to_numpy() - point[0]
    dy = positions["y"].to_numpy() - point[1]
    d2 = dx * dx + dy * dy
    if three_d:
        dz = positions["z"].to_numpy() - point[2]
        d2 = d2 + dz * dz
    return positions["cell"].to_numpy()[d2 < radius * radius]


def sdf(spike_times, tend=2000.0, crop=CROP):
    """Spike density function as plot_spectral.m compfft (see module docstring)."""
    t = np.asarray(spike_times, dtype=float)
    t = t[(t > crop) & (t < tend)]
    nbins = int(round(tend - crop)) + 1  # histc on edges crop:1:tend
    binned = np.bincount(np.floor(t - crop).astype(int), minlength=nbins)[:nbins].astype(float)
    x = np.arange(-9, 10)
    kernel = 1.0 / (3 * np.sqrt(2 * np.pi)) * np.exp(-(x ** 2) / (2 * 3.0 ** 2))
    s = np.convolve(binned, kernel, mode="same")
    return s - s.sum() / len(s)


def welch(x, fs=1000.0):
    """MATLAB pwelch(x,[],[],[],fs,'onesided','power')."""
    n = len(x)
    seg = int(np.fix(n / 4.5))
    nfft = max(256, int(2 ** np.ceil(np.log2(seg))))
    f, p = signal.welch(x, fs=fs, window=signal.windows.hamming(seg, sym=True), nperseg=seg,
                        noverlap=int(np.fix(seg / 2)), nfft=nfft, detrend=False,
                        return_onesided=True, scaling="spectrum")
    return f, p


def peaks(f, p):
    """Theta (5-10 Hz), gamma (25-80 Hz) and overall (above 2 to 100 Hz) peaks of a spectrum.

    Frequencies are None when the spectrum is all zero (no spikes), as Table 7 lists 'n/a'.
    """
    out = {}
    for name, sel in (("theta", (f >= 5) & (f <= 10)), ("gamma", (f >= 25) & (f <= 80)),
                      ("overall", (f > 2) & (f <= 100))):
        idx = np.flatnonzero(sel)
        k = idx[np.argmax(p[idx])]
        out[name + "_f"] = float(f[k]) if p[idx].max() > 0 else None
        out[name + "_p"] = float(p[k])
    return out


def spectrum_peaks(spike_times, tend=2000.0, crop=CROP):
    s = sdf(spike_times, tend=tend, crop=crop)
    f, p = welch(s)
    return peaks(f, p), f, p


def _decimate(x, q):
    stages = {100: (10, 10), 50: (10, 5), 25: (5, 5)}.get(q, (q,))
    for s in stages:
        x = signal.decimate(x, s, ftype="iir", zero_phase=True)
    return x


def mikkofilter(lfp, fs, band=(5.0, 10.0)):
    """Band-pass of the LFP analog as SimTracker mikkofilter.m. `lfp` is (n, 2): t ms, value."""
    t = lfp[:, 0] / 1000.0
    s = lfp[:, 1] - lfp[:, 1].sum() / len(lfp)
    s, t = s[:-1], t[:-1]
    ll1 = len(s) % 1000
    if ll1 == 0:
        ll1 = 200
    if ll1 > 1:
        s, t = s[: -(ll1 - 1)], t[: -(ll1 - 1)]
    f1, f2, f3, f4 = band[0] - 1, band[0], band[1], band[1] + 1
    q = 100
    fsf = fs / q
    while fsf / 2 <= max(f1, f2, f3, f4):
        q = q // 2
        fsf = fs / q
    att = 35.0
    dstop = 10 ** (-att / 2 / 20)
    dpass = 0.057501127785
    ripple_db = -20 * np.log10(min(dstop, dpass))
    width = 1.0 / (fsf / 2)
    ntaps, beta = signal.kaiserord(ripple_db, width)
    if ntaps % 2 == 0:
        ntaps += 1
    b = signal.firwin(ntaps, [(f1 + f2) / 2, (f3 + f4) / 2], window=("kaiser", beta),
                      pass_zero=False, scale=True, fs=fsf)
    sl = _decimate(s, q)
    slf = signal.filtfilt(b, [1.0], sl)
    sf = signal.resample_poly(slf, q, 1)[: len(s)]
    return np.column_stack([t * 1000.0, sf])


def troughs(filtered):
    """Times of the local minima of a filtered LFP (findpeaks of max - signal)."""
    y = filtered[:, 1]
    idx, _ = signal.find_peaks(y.max() - y)
    return filtered[idx, 0]


def spike_phases(spike_times, trough_times, tend):
    """Phase (degrees, trough = 0) of each spike, as getspikephase.m with the troughs of plot_phasemod.m."""
    tr = np.asarray(trough_times, dtype=float)
    per = np.mean(np.diff(tr))
    extra = np.arange(tr[-1] + per, tend + per + per, per)
    edges = np.concatenate([[tr[0] - per], tr, extra])
    t = np.asarray(spike_times, dtype=float)
    k = np.searchsorted(edges, t, side="right") - 1
    ok = (k >= 0) & (k < len(edges) - 1)
    ph = np.full(len(t), np.nan)
    ph[ok] = 360.0 * (t[ok] - edges[k[ok]]) / (edges[k[ok] + 1] - edges[k[ok]])
    return ph


def circ_stats(phases_deg):
    """Preferred phase (deg), resultant length and Rayleigh p (circ_rtest, Zar's approximation)."""
    a = np.deg2rad(np.asarray(phases_deg, dtype=float))
    a = a[np.isfinite(a)]
    n = len(a)
    if n == 0:
        return np.nan, np.nan, np.nan, 0
    C, S = np.cos(a).mean(), np.sin(a).mean()
    r = np.hypot(C, S)
    ang = np.rad2deg(np.arctan2(S, C)) % 360
    R = n * r
    z = R ** 2 / n
    p = np.exp(np.sqrt(1 + 4 * n + 4 * (n ** 2 - R ** 2)) - (1 + 2 * n))
    return ang, r, p, n


def circ_diff(a, b):
    """Absolute circular difference of two angles in degrees (0 to 180)."""
    d = (np.asarray(a) - np.asarray(b)) % 360
    return np.minimum(d, 360 - d)


def phase_amp(lfp, fs):
    """Theta phase (deg, trough 0/360) and gamma envelope of the LFP analog (getoscphaseamp.m)."""
    th = mikkofilter(lfp, fs, (5.0, 10.0))
    ga = mikkofilter(lfp, fs, (25.0, 80.0))
    n = min(len(th), len(ga))
    phase = np.angle(signal.hilbert(th[:n, 1])) * 180 / np.pi + 180
    env = np.abs(signal.hilbert(ga[:n, 1]))
    return th[:n, 0], phase, env


# --------------------------------------------------------------------------- run summary

def summarize(run, tend=None, readings=LOCAL_READINGS, keep_all_spikes=False):
    """Reduce a streamed run to what the claims use, so the raster can be dropped.

    For each cell type: number of cells, spikes after the crop, active cells (at least one spike
    after the crop), and for each local-cell reading (LOCAL_READINGS) the number of local cells
    and the peaks and power of the Welch spectrum of each type's SDF, and the peaks of the SDF of
    all local cells pooled, over 50 ms to the run's end or 2000 ms, whichever is earlier
    (plot_spectral.m's fixed window). Also the run's LFP, receipt, sums and
    connection counts. With keep_all_spikes, the raster and the local spike times are kept too.
    """
    ct = run["celltypes"]
    rec = run.get("runreceipt", {})
    dur = float(rec.get("SimDuration", np.nan))
    if tend is None:
        tend = dur
    t, g = run["spike_t"], run["spike_gid"]
    after = t > CROP
    types = type_of_gid(ct, g)
    counts = {}
    for _, row in ct.iterrows():
        sel = after & (g >= row.rangeStart) & (g <= row.rangeEnd)
        ncell = row.rangeEnd - row.rangeStart + 1
        nact = len(np.unique(g[sel]))
        counts[row.celltype] = {"cells": int(ncell), "spikes_after_crop": int(sel.sum()),
                                "spikes_total": int(((g >= row.rangeStart) & (g <= row.rangeEnd)).sum()),
                                "active": int(nact)}
    local = {}
    pos = run["positions"]
    for key in readings:
        ename, radius, dist = key
        lg = local_gids(pos, ELECTRODES[ename], radius=radius, three_d=(dist == "3d"))
        mask = np.isin(g, lg)
        lt, lgid = t[mask], g[mask]
        ltype = types[mask]
        ncell = pd.Series(type_of_gid(ct, lg)).value_counts().to_dict()
        spec, power = {}, {}
        for ty in CA1_TYPES:
            pk, f, p = spectrum_peaks(lt[ltype == ty], tend=min(tend, 2000.0))
            spec[ty] = pk
            power[ty] = p
            if ty == "pyramidalcell":
                spec["pyramidal_spectrum"] = (f, p)
        pooled = spectrum_peaks(lt[np.isin(ltype, CA1_TYPES)], tend=min(tend, 2000.0))[0]
        local[key] = {"ncells": ncell, "spectra": spec, "freqs": f, "type_power": power, "pooled": pooled,
                      "nspikes": {ty: int(((ltype == ty) & (lt > CROP)).sum()) for ty in CA1_TYPES},
                      "pyr_sdf": sdf(lt[ltype == "pyramidalcell"], tend=min(tend, 2000.0))}
        if keep_all_spikes:
            local[key]["spikes"] = {ty: (lt[ltype == ty], lgid[ltype == ty]) for ty in CA1_TYPES}
    last_spike = float(t.max()) if len(t) else np.nan
    fp = hashlib.md5(np.round(t, 3).tobytes() + g.tobytes()).hexdigest()
    out = {"name": rec.get("RunName"), "receipt": rec, "raster_md5": fp, "nspikes": len(t), "last_spike": last_spike,
           "syns_per_conn": run.get("syns_per_conn"), "sum": run.get("sumnumout", {}),
           "duration": dur, "counts": counts, "local": local, "lfp": run.get("lfp"),
           "numcons": run.get("numcons"), "numcons_hosts": run.get("numcons_hosts"),
           "celltypes": ct, "memory": run.get("memory"), "runtimes": run.get("runtimes"),
           "md5": run["md5"], "nbytes": run["nbytes"], "seconds": run["seconds"],
           "members": run["members"], "raster_chunks": run.get("raster_chunks", 0),
           "celltype_header": run.get("celltype_header"),
           "n_positions": len(pos), "positions": pos if keep_all_spikes else None}
    if keep_all_spikes:
        out["spike_t"], out["spike_gid"] = t, g
    return out


# --------------------------------------------------------------------------- runs

# Run name -> (archive file under sim-1/live/data/, group, label). Groups and labels are those
# of the data descriptor's Table 1 (paper/sim-1.data-description.txt); the stimulation rate is
# checked against each run's receipt (DegreeStim) in the notebook.
RUNS = {
    "ca1_1x_exc_02": ("ca1_1x_exc_02.tar.gz", "exc", "0.20"),
    "ca1_1x_exc_04": ("ca1_1x_exc_04.tar.gz", "exc", "0.40"),
    "ca1_1x_exc_05": ("ca1_1x_exc_05.tar.gz", "exc", "0.50"),
    "ca1_1x_exc_08": ("ca1_1x_exc_08.tar.gz", "exc", "0.80"),
    "ca1_1x_exc_1": ("ca1_1x_exc_1.tar.gz", "exc", "1.00"),
    "ca1_1x_exc_12": ("ca1_1x_exc_12.tar.gz", "exc", "1.20"),
    "ca1_1x_exc_14": ("ca1_1x_exc_14.tar.gz", "exc", "1.40"),
    "ca1_50alldis_PV": ("ca1_50alldis_PV.tgz", "disinhibition", "PV"),
    "ca1_50alldis_SOM": ("ca1_50alldis_SOM.tgz", "disinhibition", "SOM"),
    "ca1_centerctrl_2xPC": ("ca1_centerctrl_2xPC.tgz", "pyrpyr", "2.0x"),
    "ca1_centerctrl_halfPC": ("ca1_centerctrl_halfPC.tgz", "pyrpyr", "0.5x"),
    "ca1oVgH_NGF_01": ("ca1oVgH_NGF_01.tgz", "ephys", "NGF"),
    "ca1oVgH_OLM_01": ("ca1oVgH_OLM_01.tgz", "ephys", "O-LM"),
    "ca1oVgH_CCK_01": ("ca1oVgH_CCK_01.tgz", "ephys", "CCK+B"),
    "ca1oVgH_PV_01": ("ca1oVgH_PV_01.tgz", "ephys", "PV+B"),
    "ca1oVgH_PV_02": ("ca1oVgH_PV_02.tgz", "converge", "PV_02"),
    "ca1oVgH_PV_03": ("ca1oVgH_PV_03.tgz", "converge", "PV_03"),
    "ca1oVgH_PV_04": ("ca1oVgH_PV_04.tgz", "converge", "All PV+B"),
    "ca1oVgH_PV_04_rmp8": ("ca1oVgH_PV_04_rmp8.tgz", "converge", "Var. PV+B"),
    "ca1oVgH_PV_10": ("ca1oVgH_PV_10.tar.gz", "pvexc", "0.01"),
    "ca1oVgH_PV_09": ("ca1oVgH_PV_09.tar.gz", "pvexc", "0.05"),
    "ca1oVgH_PV_11": ("ca1oVgH_PV_11.tar.gz", "pvexc", "0.10"),
    "ca1oVgH_PV_07": ("ca1oVgH_PV_07.tar.gz", "pvexc", "0.20"),
    "ca1oVgH_PV_08": ("ca1oVgH_PV_08.tar.gz", "pvexc", "0.40"),
    "ca1oVgH_PV_06": ("ca1oVgH_PV_06.tar.gz", "pvexc", "0.80"),
    "ca1oVgH_PV_05": ("ca1oVgH_PV_05.tar.gz", "pvexc", "1.20"),
    "ca1oVgH_MutedLong_01": ("ca1oVgH_MutedLong_01.tgz", "muted", "Pyr"),
    "ca1oVgH_MutedLong_02": ("ca1oVgH_MutedLong_02.tgz", "muted", "PV+B"),
    "ca1oVgH_MutedLong_03": ("ca1oVgH_MutedLong_03.tgz", "muted", "SC-A"),
    "ca1oVgH_MutedLong_04": ("ca1oVgH_MutedLong_04.tgz", "muted", "O-LM"),
    "ca1oVgH_MutedLong_05": ("ca1oVgH_MutedLong_05.tgz", "muted", "NGF"),
    "ca1oVgH_MutedLong_06": ("ca1oVgH_MutedLong_06.tgz", "muted", "Ivy"),
    "ca1oVgH_MutedLong_07": ("ca1oVgH_MutedLong_07.tgz", "muted", "CCK+B"),
    "ca1oVgH_MutedLong_08": ("ca1oVgH_MutedLong_08.tgz", "muted", "Bis"),
    "ca1oVgH_MutedLong_09": ("ca1oVgH_MutedLong_09.tgz", "muted", "Axo"),
    "ca1oVgH_GABAa_01": ("ca1oVgH_GABAa_01.tgz", "gaba", "GABAA only"),
    "ca1oVgH_GABAa_02": ("ca1oVgH_GABAa_02.tgz", "gaba", "GABAA only"),
    "ca1oVgH_GABAa_03": ("ca1oVgH_GABAa_03.tgz", "gaba", "GABAA only"),
    "ca1oVgH_GABAw_01": ("ca1oVgH_GABAw_01.tgz", "gaba", "GABAA strong"),
    "ca1oVgH_GABAw_02": ("ca1oVgH_GABAw_02.tgz", "gaba", "GABAA strong"),
    "ca1oVgH_GABAw_03": ("ca1oVgH_GABAw_03.tgz", "gaba", "GABAA strong"),
    "ca1oVgH_ctrl_02": ("ca1oVgH_ctrl_02.tgz", "gaba", "Control"),
    "ca1oVgH_ctrl_03": ("ca1oVgH_ctrl_03.tgz", "gaba", "Control"),
    "ca1_olmVar_gH_30_03": ("ca1_olmVar_gH_30_03.tar.gz", "bench4s", "4000 ms benchmark"),
}
BENCH = {f"ca1oVgH_bench_0{i}": (f"ca1oVgH_bench_0{i}.tar.gz", "bench", "Benchmarking")
         for i in range(1, 10)}


def load_all(log=print):
    """Stream every run and return {name: summary}. The 4 s control comes from OSF."""
    out = {}
    raw = stream_run(OSF_CONTROL["url"], keep=("spikeraster.dat", "position.dat", "lfp.dat",
                                                "numcons.dat", "cell_syns.dat"))
    out[OSF_CONTROL["name"]] = summarize(raw, keep_all_spikes=True)
    out[OSF_CONTROL["name"]]["file"] = OSF_CONTROL["file"]
    log(f"{OSF_CONTROL['name']}: {raw['nbytes'] / 1e6:.0f} MB in {raw['seconds']:.0f} s")
    del raw
    for name, (fname, group, label) in RUNS.items():
        raw = stream_run(crcns_url(fname))
        s = summarize(raw)
        s["file"], s["group"], s["label"] = fname, group, label
        out[name] = s
        log(f"{name}: {raw['nbytes'] / 1e6:.0f} MB in {raw['seconds']:.0f} s")
        del raw
    for name, (fname, group, label) in BENCH.items():
        raw = stream_run(crcns_url(fname), keep=("numcons.dat",))
        out[name] = {"name": name, "receipt": raw.get("runreceipt", {}), "sum": raw.get("sumnumout", {}),
                     "memory": raw.get("memory"), "runtimes": raw.get("runtimes"), "file": fname,
                     "group": group, "label": label, "md5": raw["md5"], "nbytes": raw["nbytes"],
                     "seconds": raw["seconds"], "members": raw["members"]}
        log(f"{name}: {raw['nbytes'] / 1e6:.0f} MB in {raw['seconds']:.0f} s")
        del raw
    return out
