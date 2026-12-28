"""Loading and measures for DANDI:001510 (Glassburn et al. 2026): slice recordings and puncta counts of
the supramammillary area (SuM).

Everything is streamed from the DANDI archive at the version below; nothing is written to disk. The light
files are long (10 s per sweep) and only the 200 ms around the light pulses is used, so the HDF5 chunks that
hold those windows are fetched directly, several at a time.

Where the parameters come from
------------------------------
From the paper (doi:10.1113/jp291809):
- 500 ms current steps, "starting at -150 pA and increasing in steps of 25 or 5 pA" (Slice
  electrophysiology recordings, paragraph 4). Used to give a current to the sweeps of the 2022 and early
  2023 files, whose command current is not in the dataset.
- Light every 10 s, 5 ms pulses, cell clamped at -60 mV (same paragraph).
- A response is "repeatedly evoked on at least five separate sweeps" with "consistent onset latency"
  (Electrophysiology analysis, paragraph 1).
- Paired pulse ratio (A2 - A1) / (A2 + A1) on amplitudes including failed release (same paragraph).
- Sweeps used for amplitudes: the authors' own notes in sourcedata/file_organization.xlsx (FileNotes).
Taken from the data, and checked in the notebook:
- sweep length 1.0 s (2022 and 2023) or 1.5 s (2025) in current-clamp files, and the step's position.
- sweep length of light files (200,008 or 200,006 samples; 300,006 and 100,003 in one file each), the one
  at which the light command repeats at the same place.
Assumptions, as neither the paper nor the claims file gives them (the notebook varies those that matter):
- an action potential is a peak above -20 mV that stands at least 20 mV above the trace within 5 ms.
- the first current-clamp recording of a cell is the one from its resting potential, and the one from "around
  -60 mV" is a later one, with a baseline within 4 mV of -60 mV and at least one positive step: the recordings were
  done "both at the cell's resting potential and then with baseline current injected" (Slice electrophysiology
  recordings, paragraph 4). A recording broken off before its first positive step holds no evoked firing.
- a rebound spike is any spike from the end of a hyperpolarizing step to the end of the sweep: the paper gives no
  time limit (Results, burst-wave section, paragraph 4).
- the amplitude window, the detection threshold and the onset rule in the functions below.
"""
import http.client
import io
import json
import os
import re
import threading
import time
import urllib.error
import urllib.request
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from functools import partial
from urllib.parse import urlsplit

import h5py
import numpy as np
import pandas as pd
import remfile
from scipy import stats
from scipy.signal import find_peaks

DANDISET, VERSION = "001510", "0.260915.2135"
API = "https://api.dandiarchive.org/api"
RATE = 20000.0        # Hz, of every light file (checked in the notebook)
PRE, WIN = 1000, 4000  # samples kept before the light, and in all (50 ms and 200 ms)


# ---------------------------------------------------------------- streaming

def _open(url, **kw):
    for k in range(8):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, **kw), timeout=60)
        except Exception as e:
            err = f"{type(e).__name__}: {e} ({url.split('?')[0]})"   # an HTTPError cannot be sent between processes
            time.sleep(0.5 * 2 ** k + os.getpid() % 10 / 10)
    raise IOError(err)


def _plain_errors(fn, x):
    """fn(x) in a worker process, with an error that can be sent back whatever its type."""
    try:
        return fn(x)
    except Exception as e:
        raise RuntimeError(f"{fn.__name__}({x}): {type(e).__name__}: {e}") from None


def assets():
    """path -> (asset id, size) for every file of the pinned version."""
    url, out = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000", {}
    while url:
        page = json.load(_open(url))
        out.update({a["path"]: (a["asset_id"], a["size"]) for a in page["results"]})
        url = page["next"]
    return out


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kw):
        return None


def asset_url(asset_id):
    """The signed address the archive redirects to. It is signed for GET, so the redirect is read, not followed."""
    err = None
    for k in range(8):
        try:
            urllib.request.build_opener(_NoRedirect).open(f"{API}/assets/{asset_id}/download/", timeout=60)
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308):
                return e.headers["Location"]
            err = e
        except Exception as e:
            err = e
        time.sleep(0.5 * 2 ** k + os.getpid() % 10 / 10)
    raise IOError(f"{type(err).__name__}: {err} (asset {asset_id})")


def read_excel(asset_id, **kw):
    return pd.read_excel(io.BytesIO(_open(f"{API}/assets/{asset_id}/download/").read()), **kw)


def open_nwb(asset_id):
    return h5py.File(remfile.File(asset_url(asset_id)), "r")


_local = threading.local()


def _range(url, a, b):
    u, err = urlsplit(url), None
    for k in range(7):
        try:
            if getattr(_local, "conn", None) is None:
                _local.conn = http.client.HTTPSConnection(u.netloc, timeout=30)
            _local.conn.request("GET", f"{u.path}?{u.query}", headers={"Range": f"bytes={a}-{b - 1}"})
            r = _local.conn.getresponse()
            x = r.read()
            if r.status == 206 and len(x) == b - a:
                return x
            raise IOError(f"status {r.status}")
        except Exception as e:
            err, _local.conn = e, None
            time.sleep(0.3 * 2 ** k)
    raise IOError(f"{type(err).__name__}: {err}")


def _chunk(url, off, size, dtype):
    return np.frombuffer(zlib.decompress(_range(url, off, off + size)), dtype)


def windows(url, pool, d, starts, length):
    """d[s:s+length] for each start, from a 1-D gzip dataset; returns a function that waits for the result."""
    plist = d.id.get_create_plist()
    assert [plist.get_filter(i)[0] for i in range(plist.get_nfilters())] == [1]
    sz = d.chunks[0]
    ids = sorted({i for s in starts for i in range(s // sz, (s + length - 1) // sz + 1)})
    info = {i: d.id.get_chunk_info_by_coord((i * sz,)) for i in ids}
    jobs = {i: pool.submit(_chunk, url, q.byte_offset, q.size, d.dtype) for i, q in info.items()}

    def result():
        c = {i: j.result() for i, j in jobs.items()}
        out = np.empty((len(starts), length), "f4")
        for k, s in enumerate(starts):
            i0, i1 = s // sz, (s + length - 1) // sz
            out[k] = np.concatenate([c[i] for i in range(i0, i1 + 1)])[s - i0 * sz:s - i0 * sz + length]
        return out
    return result


def table(g):
    dec = lambda x: x.decode() if isinstance(x, bytes) else x
    return pd.DataFrame({c: [dec(x) for x in g[c][()]] for c in g.attrs["colnames"]})


# ---------------------------------------------------------------- one session

def spike_times(v, rate):
    """Peaks above -20 mV that stand 20 mV above the trace within 5 ms, in seconds."""
    pk, _ = find_peaks(v, height=-0.020, prominence=0.020, wlen=int(0.010 * rate) | 1,
                       distance=int(0.001 * rate))
    return pk / rate


def protocol(year):
    """Sweep length and step onset (s) of the current-clamp files."""
    return (1.0, 0.2655) if year < 2024 else (1.5, 0.2735)


def current_clamp(v, i, rate, year):
    """One row per sweep. v in V, i in A or None. Spike times are in s from the start of the step
    (st), from its end (post), or before it (pre). step_pA is the measured step, rounded to 25 pA, or,
    where the current is not in the file, 25 pA per sweep counted from the sweep whose voltage the step
    leaves nearest its baseline, with no first step below the paper's -150 pA."""
    L, on = protocol(year)
    n = int(round(len(v) / rate / L))
    assert abs(len(v) / rate / L - n) < 1e-6
    v = v.reshape(n, -1) * 1e3
    i = None if i is None else i.reshape(n, -1) * 1e12
    base, step = slice(0, int((on - 0.01) * rate)), slice(int((on + 0.1) * rate), int((on + 0.49) * rate))
    vb, vs = np.median(v[:, base], 1), np.median(v[:, step], 1)
    if i is None:
        ib, di = np.full(n, np.nan), np.full(n, np.nan)
        pa = 25.0 * (np.arange(n) - min(np.abs(vs - vb).argmin(), 6))     # the first step is not below -150 pA
    else:
        ib = np.median(i[:, base], 1)
        di = np.median(i[:, step], 1) - ib
        pa = np.round(di / 25) * 25
    rows, kept = [], False
    for k in range(n):
        s = spike_times(v[k] * 1e-3, rate) - on
        row = dict(sweep=k, sweep_s=L, vbase=vb[k], vstep=vs[k], ibase=ib[k], istep=di[k], step_pA=pa[k],
                   pre=s[s < 0], st=s[(s >= 0) & (s <= 0.5)], post=s[s > 0.5] - 0.5, trace=None, trace_rate=np.nan)
        if pa[k] > 0 and len(row["st"]) >= 2 and not kept:   # the first positive step with two or more spikes
            q = int(rate // 2000)
            row.update(trace=v[k][::q].copy(), trace_rate=rate / q)
            kept = True
        rows.append(row)
    return rows


def _rises(t):
    h = t.max() / 2
    return np.flatnonzero((t[1:] > h) & (t[:-1] <= h)) + 1 if t.max() > 1 else np.array([], int)


def load_session(asset_id):
    """(series, current-clamp sweeps, light files) of one icephys file."""
    url = asset_url(asset_id)
    f = h5py.File(remfile.File(url), "r")
    acq, stim = f["acquisition"], f["stimulus/presentation"]
    get = lambda k: acq.get(k) or stim.get(k)
    m = table(f["processing/metadata/cell_channel_map"])
    series = []
    for r in m.itertuples():
        g = get(r.nwb_series) if r.nwb_series else None
        series.append(dict(cell=r.cell_code, file=r.abf_file, file_type=r.file_type, channel=r.channel,
                           unit=r.unit, role=r.role, series=r.nwb_series,
                           type=None if g is None else g.attrs["neurodata_type"],
                           n=0 if g is None else g["data"].shape[0],
                           rate=np.nan if g is None else g["starting_time"].attrs["rate"],
                           nwb_unit=None if g is None else g["data"].attrs["unit"]))
    m = m[m.nwb_series != ""]
    sweeps, light = [], {}
    with ThreadPoolExecutor(12) as pool:
        # current clamp: whole traces, reduced to spikes and medians
        cc = m[m.file_type == "current-voltage recording"]
        data = {s: windows(url, pool, get(s)["data"], [0], get(s)["data"].shape[0]) for s in cc.nwb_series}
        for (cell, fn), g in cc.groupby(["cell_code", "abf_file"], sort=False):
            sec = g.channel.str.contains("sec")
            vr, ir = g[~sec].iloc[0], g[sec].iloc[0]
            v, i = data[vr.nwb_series]()[0], data[ir.nwb_series]()[0]
            rate, year = get(vr.nwb_series)["starting_time"].attrs["rate"], int(fn[:4])
            if vr.unit != "mV":       # the cell's amplifier was in voltage clamp during this file
                sweeps.append(dict(cell=cell, file=fn, usable=False, has_current=False, p2p_mV=np.ptp(i) * 1e3))
                continue
            has = ir.unit == "pA"
            for row in current_clamp(v, i if has else None, rate, year):
                sweeps.append(dict(cell=cell, file=fn, usable=True, has_current=has,
                                   constant_mV=np.nan if has else float(np.ptp(i) * 1e3), **row))
        # light files: 200 ms around the first pulse of every sweep
        lt, ttl, todo = m[m.file_type != "current-voltage recording"], {}, {}
        for s in lt[lt.unit == "TTL"].nwb_series.unique():
            d = get(s)["data"]
            n = d.shape[0]
            for L in (100003, 200008, 200006, 300006):   # sweep length: the light must repeat at its place
                if n % L == 0:
                    first, last = [_rises(windows(url, pool, d, [k * L], L)()[0]) for k in (0, n // L - 1)]
                    if len(first) and np.array_equal(first, last) and first[-1] - first[0] < L - first[0]:
                        ttl[s] = (L, first)
                        break
        for (cell, fn), g in lt.groupby(["cell_code", "abf_file"], sort=False):
            s = g[g.unit == "TTL"].nwb_series.iloc[0]
            light[cell, fn] = r = dict(file_type=g.file_type.iloc[0], found=s in ttl)
            if s not in ttl:
                continue
            L, on = ttl[s]
            n = get(s)["data"].shape[0] // L
            r.update(sweeps=n, sweep_samples=L, ttl_ms=(on - on[0]) / RATE * 1e3)
            for unit, series_name in zip(g.unit, g.nwb_series):
                key = {"pA": "i", "V": "i_volts", "mV": "hold"}.get(unit)
                if key:
                    todo[cell, fn, key] = windows(url, pool, get(series_name)["data"],
                                                  [k * L + int(on[0]) - PRE for k in range(n)],
                                                  200 if key == "hold" else WIN)
        for (cell, fn, key), w in todo.items():
            light[cell, fn][key] = np.median(w(), axis=1) * 1e3 if key == "hold" else w() * 1e12
    return series, sweeps, light


def load_ephys(files, processes=6):
    """All sessions: (series table, sweep table, {(cell, file): light windows in pA})."""
    order = sorted((p for p in files if p.endswith("_icephys.nwb")), key=lambda p: -files[p][1])
    with ProcessPoolExecutor(processes) as ex:
        out = list(ex.map(partial(_plain_errors, load_session), [files[p][0] for p in order]))
    light = {}
    for _, _, x in out:
        light.update(x)
    sweeps = pd.DataFrame([r for _, s, _ in out for r in s]).sort_values(["cell", "file", "sweep"])
    return pd.DataFrame([r for s, _, _ in out for r in s]), sweeps.reset_index(drop=True), light


# ---------------------------------------------------------------- the authors' notes on sweeps

_LIST = r"(\d+(?:\.\.\d+)?(?:\s*,\s*\d+(?:\.\.\d+)?)*)"


def _expand(t):
    return [k for a, b in re.findall(r"(\d+)(?:\.\.(\d+))?", t) for k in range(int(a), int(b or a) + 1)]


def parse_note(t):
    """FileNotes -> sweeps used for the amplitude including failed release, sweeps used excluding it, and the
    sweep gabazine was applied at (all counted from 1; None where the note does not say)."""
    if not isinstance(t, str):
        return None, None, None
    t, inc, exc = t.lower(), None, None
    if "failed release" in t or "amplitude" in t:
        a = re.search(r"(?:including failed release data from sweeps|including failed release is sweeps) " + _LIST, t)
        b = re.search(r"first (\d+) (?:sweeps|traces)", t)
        inc = _expand(a[1]) if a else list(range(1, int(b[1]) + 1)) if b else None
        a = (re.search(r"excluding failed release(?: data)?(?: for amplitude)?(?: is| uses)?(?: pulled)?(?: from)?"
                       r"(?: sweeps| traces)? " + _LIST, t)
             or re.search(_LIST + " excluding failed release", t))
        exc = _expand(a[1]) if a else inc
    g = re.search(r"gabazine (?:on|applied)[^;]*?sweep (\d+)", t)
    return inc, exc, int(g[1]) if g else None


def near(hold, target=-60, tol=4):
    return np.abs(hold - target) < tol


class Light:
    """The light files of all cells, with the index workbook."""

    def __init__(self, light, index):
        self.x = {k: r for k, r in light.items() if r["found"] and "i" in r}
        n = index.FileNotes.map(parse_note)
        self.notes = index.assign(inc=[q[0] for q in n], exc=[q[1] for q in n], gab=[q[2] for q in n])
        g = self.notes[self.notes.gab.notna()]
        self.gab = g.groupby("Filename").gab.min().astype(int).to_dict()   # the bath is shared by both cells
        self.type = index.drop_duplicates("CellCode").set_index("CellCode").LightResponseType

    def files(self, cell):
        return [f for c, f in self.x if c == cell]

    def source(self, cell):
        """(where the sweeps come from, sweeps with failed release, sweeps without) as (file, sweep) pairs."""
        q = self.notes[(self.notes.CellCode == cell) & self.notes.inc.notna()]
        if len(q):
            r = q.iloc[0]
            if (cell, r.Filename) in self.x:
                f, how = r.Filename, "note"
            else:   # the note is about a concatenation that is not in the dataset: its first file
                f, how = re.findall(r"\d{4}_\d\d_\d\d_\d{4}", r.Filename)[0] + ".abf", "note on concatenation"
            if (cell, f) not in self.x:
                return "no current trace", [], []
            keep = lambda s: [(f, k) for k in s if k <= self.x[cell, f]["sweeps"]]
            return how, keep(r.inc), keep(r.exc)
        fs = sorted(self.files(cell), key=lambda f: self.x[cell, f]["file_type"] != "paired light pulse file")
        s = [(f, int(k) + 1) for f in fs for k in np.flatnonzero(near(self.x[cell, f]["hold"]))
             if k + 1 < self.gab.get(f, 1e9)][:10]
        return ("first at -60 mV" if s else "no current trace"), s, s

    def sweeps(self, cell, pairs):
        y = np.array([self.x[cell, f]["i"][k - 1] for f, k in pairs])
        return y - np.median(y[:, 600:PRE], axis=1)[:, None]

    def before_gabazine(self, cell):
        """All sweeps near -60 mV without gabazine."""
        y = [self.x[cell, f]["i"][near(self.x[cell, f]["hold"]) & (np.arange(1, self.x[cell, f]["sweeps"] + 1)
                                                                  < self.gab.get(f, 1e9))] for f in self.files(cell)]
        return np.concatenate(y) if y else np.empty((0, WIN), "f4")


def smooth(y, ms=0.5):
    k = int(ms * RATE / 1e3) | 1
    y = np.pad(np.atleast_2d(y).astype("f8"), ((0, 0), (k // 2 + 1, k // 2)), "edge")
    c = np.cumsum(y, axis=1)
    return (c[:, k:] - c[:, :-k]) / k


def at(ms):
    """Sample of a time in ms after the light command."""
    return PRE + int(round(ms * RATE / 1e3))


def back(z, pk, th):
    """Going back from sample pk, when (ms after the light command) the trace falls to th or below."""
    j = pk
    while j > PRE - 100 and z[j] > th:
        j -= 1
    return (j + 1 - PRE) / RATE * 1e3


def onset(z, share=0.1):
    """Onset at a share of the peak of an averaged, smoothed trace whose response is upwards."""
    pk = at(2) + z[at(2):at(16)].argmax()
    return back(z, pk, share * z[pk])


def response(lt, cell, smooth_ms=0.5, onset_sweeps="exc", sign=None):
    """Amplitudes (pA), paired pulse ratios and onset latencies (ms) of a responding cell, on the authors' sweeps.

    Sign: the authors' LightResponseType; "inward and outward" is given the sign of the larger deflection of
    the averaged trace, unless sign (1 outward, -1 inward) is given. Amplitude: the largest deflection of that sign in the averaged trace, 2 to 25 ms after
    the light command and before the second pulse, from the 20 ms before the light; the second amplitude is read
    over a window of the same length after the second pulse. Onset: going back from the
    peak (searched up to 16 ms), where the averaged trace of the sweeps with a current (or of all, onset_sweeps="inc") falls below a fraction of
    the peak, or a multiple of the baseline SD, or where a line through 20% and 80% of the rise meets the
    baseline."""
    how, inc, exc = lt.source(cell)
    if not exc:
        return dict(cell=cell, how=how)
    yi, ye = (smooth(lt.sweeps(cell, p).mean(0), smooth_ms)[0] for p in (inc, exc))
    kind = str(lt.type[cell])
    w = ye[at(2):at(26)]
    s = (1 if w.max() > -w.min() else -1) if kind == "inward and outward" else 1 if kind.startswith("outward") else -1
    s = sign or s
    ttl = lt.x[cell, exc[0][0]]["ttl_ms"]
    paired = len(ttl) >= 4
    end = min(at(25), at(ttl[2])) if paired else at(25)
    out = dict(cell=cell, how=how, sign=s, n_inc=len(inc), n_exc=len(exc),
               hold=float(np.median([lt.x[cell, f]["hold"][k - 1] for f, k in inc])),
               amp_inc=(s * yi[at(2):end]).max(), amp_exc=(s * ye[at(2):end]).max())
    if paired:
        o2 = at(ttl[2])
        pk = at(2) + (s * ye[at(2):end]).argmax() - PRE      # latency of the first peak
        w2, loc = s * yi[o2 + 40:o2 + end - PRE], np.median(yi[o2 - 20:o2 + 20])
        fix = lambda o: (s * yi[o + pk - 10:o + pk + 11]).mean()
        for k, a1, a2 in (("ppr", out["amp_inc"], w2.max()), ("ppr_local", out["amp_inc"], w2.max() - s * loc),
                          ("ppr_fixed", fix(PRE), fix(o2))):
            out[k] = (a2 - a1) / (a2 + a1)
        out["amp2"] = w2.max()
    z = s * (ye if onset_sweeps == "exc" else yi)
    pk = at(2) + z[at(2):at(16)].argmax()
    sd = z[600:PRE].std()
    t2, t8 = back(z, pk, 0.2 * z[pk]), back(z, pk, 0.8 * z[pk])
    out.update(on_10=back(z, pk, 0.1 * z[pk]), on_5=back(z, pk, 0.05 * z[pk]), on_20=t2,
               on_2sd=back(z, pk, 2 * sd), on_3sd=back(z, pk, 3 * sd),
               on_line=t2 - (t8 - t2) / 3, noise_sd=sd)
    return out


def crossings(y, shift_ms=0, thr=4.0, window=(2, 15)):
    """Per sweep, when (ms) the trace first leaves its baseline by thr times the noise, upwards and downwards.
    shift_ms moves the whole measurement before the light: a sham."""
    y = smooth(y, 1.0)
    l0 = at(-shift_ms)
    b = y[:, l0 - 460:l0 - 20]
    m = np.median(b, axis=1)
    sd = 1.4826 * np.median(np.abs(b - m[:, None]), axis=1)
    w = (y[:, l0 + int(window[0] * 20):l0 + int(window[1] * 20)] - m[:, None]) / sd[:, None]
    return [np.where((s * w > thr).any(1), (s * w > thr).argmax(1) / 20 + window[0], np.nan) for s in (1, -1)]


def consistent(y, shift_ms=0, thr=4.0, span=3.0):
    """The largest number of sweeps with a crossing of one sign whose times fall within span ms."""
    best = 0
    for t in crossings(y, shift_ms, thr):
        t = t[~np.isnan(t)]
        best = max([best] + [int(((t >= a) & (t <= a + span)).sum()) for a in t])
    return best


def responds(y, shift_ms=0, thr=4.0, share=0.25):
    """R2: consistent crossings in at least five sweeps (the paper) and a share of the sweeps (assumption)."""
    return len(y) >= 5 and consistent(y, shift_ms, thr) >= max(5, share * len(y))


# ---------------------------------------------------------------- firing

class Firing:
    """Sweeps of the current-clamp recordings, with a cell's recording from rest (the first) and the one from -60 mV:
    the recording with a baseline nearest -60 mV, within tol, among those that reach a positive step (cut=True
    allows the others too). It is a later one than the first, or, with held_from="any", may be the first one too.
    With "changed" it is a later one whose measured baseline current differs from that of the cell's first
    recording by at least 5 pA. "above 5 pA" takes any recording with more than 5 pA of measured baseline current,
    which is not a sign of injected current: channel 1 reads 7 to 9 pA in most first recordings (see the notebook)."""

    def __init__(self, sweeps, tol=4.0, held_from="later", cut=False):
        self.s = sweeps[sweeps.usable.astype(bool)].copy()
        self.g = {k: g for k, g in self.s.groupby(["cell", "file"], sort=False)}
        self.files = self.s.groupby("cell").file.unique().map(sorted).to_dict()
        self.rest = {c: f[0] for c, f in self.files.items()}
        self.held = self.near60(tol, held_from, cut)

    def current(self, cell, f):
        """Median measured baseline current (pA) of a recording; nan where it is not in the file."""
        return self.g[cell, f].ibase.median()

    def change(self, cell, f):
        """Its difference (pA) from the baseline current of the cell's first recording."""
        return self.current(cell, f) - self.current(cell, self.rest[cell])

    def near60(self, tol, held_from, cut):
        out = {}
        for c, fs in self.files.items():
            if held_from in ("later", "changed"):
                fs = fs[1:]
            if held_from == "changed":
                fs = [f for f in fs if abs(self.change(c, f)) >= 5]
            elif held_from == "above 5 pA":
                fs = [f for f in fs if abs(self.current(c, f)) > 5]
            if not cut:
                fs = [f for f in fs if self.g[c, f].step_pA.max() > 0]
            d = {f: abs(self.g[c, f].vbase.median() + 60) for f in fs}
            if d and min(d.values()) <= tol:
                out[c] = min(d, key=d.get)
        return out

    def get(self, cell, which):
        f = getattr(self, which).get(cell) if isinstance(which, str) else which.get(cell)
        return None if f is None else self.g[cell, f]

    def first_burst(self, cell, which, isi_ms=20.0, quiet_ms=100.0):
        """First positive step with two or more spikes: first interval (ms), and the B2 call: a first interval of
        at most isi_ms, and after the initial run of such intervals no spike for quiet_ms."""
        g = self.get(cell, which)
        if g is None:
            return None
        q = g[(g.step_pA > 0) & (g.st.map(len) >= 2)]
        if not len(q):
            return dict(cell=cell, isi=np.nan, b2=False)
        r = q.iloc[0]
        isi, n = np.diff(r.st) * 1e3, 0
        while n < len(isi) and isi[n] <= isi_ms:
            n += 1
        quiet = isi[n] if n < len(isi) else (0.5 - r.st[-1]) * 1e3
        return dict(cell=cell, isi=isi[0], step_pA=r.step_pA, spikes=len(r.st), b2=bool(n and quiet >= quiet_ms))

    def rebound(self, cell, which, steps="any", limit=np.inf, quiet=False, more=False):
        """Any spike after the end of a hyperpolarizing step (any, or the -100 pA one), up to limit seconds after
        it or to the end of the sweep. nan without such a step. quiet: only sweeps without a spike before the step.
        more: the rate in the 0.23 s after the step must also exceed the rate before it."""
        g = self.get(cell, which)
        if g is None:
            return np.nan
        q = g[g.step_pA < 0] if steps == "any" else g[g.step_pA == -100]
        if quiet:
            q = q[q.pre.map(len) == 0]
        if more:
            on = protocol(int(q.file.iloc[0][:4]))[1] if len(q) else 1
            return float(any((b < 0.23).sum() / 0.23 > len(a) / on for a, b in zip(q.pre, q.post))) if len(q) else np.nan
        return float(any((t <= limit).any() for t in q.post)) if len(q) else np.nan

    def max_rate(self, cell, which):
        gs = [self.g[cell, f] for f in self.files.get(cell, [])] if which == "all" else [self.get(cell, which)]
        gs = [g for g in gs if g is not None]
        if not gs:
            return np.nan, np.nan
        st = [s for g in gs for s in g.st]
        return max(len(s) for s in st) / 0.5, max([1 / np.diff(s).min() for s in st if len(s) > 1] or [0.0])

    def rate_table(self, cells, which):
        """Cells by step (pA): spikes over the 500 ms step, in Hz."""
        d = {}
        for c in cells:
            g = self.get(c, which)
            if g is not None:
                d[c] = pd.Series(g.st.map(len).values / 0.5, index=g.step_pA.values).groupby(level=0).mean()
        return pd.DataFrame(d).T.sort_index(axis=1)


def group_effect(a, b, cols):
    """Group effect of a repeated-measures ANOVA with a between-cell factor and one within-cell factor: with every
    cell measured at every step it is the one-way ANOVA of the cells' means over the steps."""
    x, y = a[cols].dropna().mean(axis=1), b[cols].dropna().mean(axis=1)
    f, p = stats.f_oneway(x, y)
    return dict(steps=f"{cols[0]:.0f} to {cols[-1]:.0f}", n1=len(x), n2=len(y), mean1=x.mean(), mean2=y.mean(), F=f,
                df=len(x) + len(y) - 2, p=p)


def proportions(k1, n1, k2, n2):
    """Two shares with the paper's tests: chi-square without and with continuity correction, and Fisher's."""
    t = np.array([[k1, n1 - k1], [k2, n2 - k2]])
    chi, p = stats.chi2_contingency(t, correction=False)[:2]
    return dict(a=f"{k1}/{n1} ({100 * k1 / n1:.1f}%)", b=f"{k2}/{n2} ({100 * k2 / n2:.1f}%)", chi2=chi, p_chi2=p,
                p_chi2_corrected=stats.chi2_contingency(t, correction=True)[1], p_fisher=stats.fisher_exact(t)[1])


# ---------------------------------------------------------------- puncta

def puncta_table(raw):
    """One row per ROI of a puncta workbook (ROI_i, most ipsilateral, to ROI_v; anterior ROIs are 1 to 5)."""
    h = int(np.flatnonzero(raw[0] == "MouseID")[0])
    d = raw.iloc[h + 1:].copy()
    d.columns = [str(c).strip() for c in raw.iloc[h]]
    d, rows = d[d.MouseID.notna()], []
    for r in d.to_dict("records"):
        for j, c in enumerate(["ROI_i", "ROI_ii", "ROI_iii", "ROI_iv", "ROI_v"]):
            rows.append(dict(mouse=r["MouseID"], line={"SOM-Cre": "SST", "NOS-Cre": "NOS"}[r["Mouse_Line"]],
                             sex=r["Sex"], site={"dorsal": "dHi", "ventral": "vHi"}[r["Injection_Location"]],
                             virus="phSyn1" if "phSyn1" in r["Virus"] else "mDlx", ap=r["Anterior_Posterior"],
                             roi=j + 1 + 5 * (r["Anterior_Posterior"] == "posterior"),
                             region=["ipsi", "ipsi", "medial", "contra", "contra"][j],
                             threshold=r["ThresholdUsed"], n=float(r[f"PunctaCounts_CleanedPuncta_{c}"])))
    return pd.DataFrame(rows)


REGION = np.array(["ipsi", "ipsi", "medial", "contra", "contra"] * 2)
WEIGHTS = {r: (REGION == r) / (REGION == r).sum() for r in ("ipsi", "medial", "contra")}
CELL6 = np.array([0, 0, 1, 2, 2, 3, 3, 4, 5, 5])


def puncta_wide(d):
    w = d.pivot(index="mouse", columns="roi", values="n")
    return w.values.astype(float), d.drop_duplicates("mouse").set_index("mouse").loc[w.index]


def between(m, full=True):
    """Between-mouse design. full: sex, virus, line, site, line by site (Terminal quantification, paragraph 2),
    effect coded. Otherwise line, site and line by site only."""
    e = lambda c, a: np.where(m[c] == a, 1.0, -1.0)
    li, si = e("line", "SST"), e("site", "dHi")
    x = {"intercept": np.ones(len(m)), "line": li, "site": si, "line x site": li * si}
    if full:
        x.update(sex=e("sex", "F"), virus=e("virus", "mDlx"))
    return pd.DataFrame(x, index=m.index)


def orth(c):
    return np.linalg.qr(c)[0]


def contrasts(rois=10, matlab=False):
    """Within-mouse contrasts: the mean, anterior against posterior, and the mediolateral factor. The latter is
    orthogonal to the mean, or, with matlab=True, effect coded over the unequal numbers of ROIs, which is not."""
    reg = REGION if rois == 10 else np.array(["ipsi", "medial", "contra"] * 2)
    ap = np.r_[np.ones(rois // 2), -np.ones(rois // 2)][:, None]
    d = np.stack([(reg == "ipsi") * 1.0 - (reg == "contra"), (reg == "medial") * 1.0 - (reg == "contra")], 1)
    ml = orth(d) if matlab else orth(np.c_[np.ones(rois), d])[:, 1:]
    return {"mean": orth(np.ones((rois, 1))), "anterior-posterior": orth(ap), "mediolateral": ml}


def rm_anova(y, x, c):
    """Repeated-measures ANOVA for one within-mouse contrast matrix: F, dfs and P of each between-mouse term."""
    z, xv = y @ c, x.values
    b = np.linalg.lstsq(xv, z, rcond=None)[0]
    sse, k = ((z - xv @ b) ** 2).sum(), c.shape[1]
    df = (len(xv) - xv.shape[1]) * k
    inv = np.linalg.inv(xv.T @ xv)
    ss = {n: (b[j] ** 2).sum() / inv[j, j] for j, n in enumerate(x.columns)}
    out = pd.DataFrame({"SS": ss})
    out["F"] = out.SS / k / (sse / df)
    out["p"] = stats.f.sf(out.F, k, df)
    return out.assign(df1=k, df2=df, SSE=sse)


def tukey(y, x, row, k):
    """Tukey-Kramer P for a contrast of marginal means: row over the between-mouse terms, on y per mouse, among
    k means."""
    xv = x.values
    b = np.linalg.lstsq(xv, y, rcond=None)[0]
    df = len(y) - xv.shape[1]
    s2 = ((y - xv @ b) ** 2).sum() / df
    row = pd.Series(row).reindex(x.columns).fillna(0).values
    t = row @ b / np.sqrt(s2 * row @ np.linalg.inv(xv.T @ xv) @ row)
    return float(stats.studentized_range.sf(abs(t) * np.sqrt(2), k, df))


def scheme_row(line, site):
    a, b = 1 if line == "SST" else -1, 1 if site == "dHi" else -1
    return {"intercept": 1, "line": a, "site": b, "line x site": a * b}


# ---------------------------------------------------------------- puncta recounted from the masks in the images

def _components(url, d, pool):
    """Connected puncta (26 neighbours) of a mask channel: first and last plane of each. Only the chunks that
    are not empty are read."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    ch = []
    d.id.chunk_iter(lambda q: ch.append((q.chunk_offset, q.byte_offset, q.size)))
    small = min(q[2] for q in ch)

    def get(q):
        return np.argwhere(_chunk(url, q[1], q[2], d.dtype).reshape(d.chunks)) + np.array(q[0])
    full = [q for q in ch if q[2] > small]
    if len(full) == 0:   # all chunks alike: read one to see that it is empty
        assert len(get(ch[0])) == 0
        return np.empty((0, 2), int)
    p = np.concatenate(list(pool.map(get, full)))
    p = p[(p < np.array(d.shape)).all(1)]
    key = np.sort(p[:, 0] << 24 | p[:, 1] << 12 | p[:, 2])
    ii, jj = [], []
    for dz in (0, 1):
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                off = dz * (1 << 24) + dy * (1 << 12) + dx
                if off > 0:
                    q = np.minimum(np.searchsorted(key, key + off), len(key) - 1)
                    hit = key[q] == key + off
                    ii.append(np.flatnonzero(hit))
                    jj.append(q[hit])
    ii, jj = np.concatenate(ii), np.concatenate(jj)
    n, lab = connected_components(coo_matrix((np.ones(len(ii)), (ii, jj)), shape=(len(key),) * 2), directed=False)
    z = pd.Series(key >> 24).groupby(lab).agg(["min", "max"])
    return z.values


def load_image(asset_id):
    """Identity, recorded counts and mask puncta of one image."""
    url = asset_url(asset_id)
    f = h5py.File(remfile.File(url), "r")
    t = table(f["processing/metadata/image_roi_info"])
    r0 = t.iloc[0]
    acq = {k.replace("OnePhotonSeries_", ""): g["data"] for k, g in f["acquisition"].items()}
    out = dict(mouse=r0.mouse_id, roi=int(r0.roi_index), planes=next(iter(acq.values())).shape[0], channels=len(acq),
               threshold=float(r0.threshold_used),
               grid_spacing=any("grid_spacing" in g for g in f["general/optophysiology"].values()))
    out.update({f"recorded_{q.quant_method}": float(q.puncta_count_cleaned) for q in t.itertuples()})
    with ThreadPoolExecutor(12) as pool:
        for k, d in acq.items():
            if k == "EGFP_Puncta_1":
                out["auto_z"] = _components(url, d, pool)
            elif k.startswith("Added"):
                out["added_z"] = _components(url, d, pool)
    return out


def load_images(files, processes=6):
    with ProcessPoolExecutor(processes) as ex:
        return pd.DataFrame(list(ex.map(partial(_plain_errors, load_image), [files[p][0] for p in sorted(files)
                                                     if p.endswith("_ophys.nwb")])))


def in_slab(z, first=24, planes=201):
    """Puncta that reach into a 20 um slab of 0.1 um planes."""
    return 0 if not isinstance(z, np.ndarray) else int(((z[:, 1] >= first) & (z[:, 0] < first + planes)).sum())
