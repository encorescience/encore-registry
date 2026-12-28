"""Loading and measures for the human recordings of EBRAINS dataset AXTS-EN0 (v1),
Obermayer, Heistek et al. (2018), Nat Commun 9, 4101.

Reading. Files are streamed from the EBRAINS data proxy with fsspec into memory. The
public dataset endpoint (`/public/datasets/<kg_id>/<file>`, docs/archives/ebrains.md) is
tried first; on 2026-12-16 it answered 504 or 500 ("Error accessing KG"), so the loader
falls back to the dataset's public bucket on the same proxy, the bucket that the dataset's
data-descriptor link names. pyabf only opens paths, so the bytes are put in an anonymous
in-memory file (`os.memfd_create`) and opened through `/proc/self/fd/<n>`; nothing is
written to disk.

File layout (data descriptor, "DATA RECORDS"): `H<patient>_cell<cluster>_0001.abf` is the
cell-properties recording (current steps) and `_0002.abf` the connectivity recording of the
same cluster of up to four cells, channels IN 0 to IN 3. Same cluster and channel is taken as
the same cell (an assumption; the descriptor implies it but no identifier says so).

Where the parameters come from:
- Train timing, 15 pulses at 100 Hz from 200 ms, and the rotation of the stimulated channel
  (sweep index modulo 4) are read from the files and checked against the spikes (notebook).
- Baseline of 100 ms before stimulation onset, onset and offset at 20% of the maximum,
  amplitude as peak minus baseline: paper, Methods, Electrophysiology ("Amplitudes were
  calculated as the difference between the peak value and the average baseline of 100 ms
  before the stimulation onset ... at 20% of the maximum amplitude").
- Spike detection at an upward crossing of -20 mV, AP threshold at dV/dt = 20 V/s, a 1 ms
  moving average before measuring the slow IPSP, the windows of the per-AP PSP measure
  (0.5 ms before to the AP peak as baseline, peak within 0.5 to 5 ms after the AP peak,
  windows in which the postsynaptic cell fires left out), sag
  ratio (peak minus steady state, over peak minus baseline, at the most negative step down
  to -250 pA), a rebound AP within 300 ms of the end of a hyperpolarizing step of -250 pA or
  less in size, and accommodation as last over first ISI: standard
  choices; the paper names the features (Fig. 8c) but defines none of them.
- A channel holds a cell when its median potential is between -90 and -40 mV and it fires
  at least 5 APs in the trains it is driven with: a standard choice; empty channels read
  near 0 mV or clip at +/-200 mV.
- Detection of a connection at 3 noise SDs: standard choice, the paper gives none.
"""
import io
import os

import fsspec
import numpy as np
import pyabf
import requests

DATASET = "AXTS-EN0"   # EBRAINS:AXTS-EN0, doi:10.25493/AXTS-EN0
VERSION = "v1"         # the only published version
KG_ID = "5aaf9b0e-8c55-4c75-823a-204834a4b8e1"   # EBRAINS:AXTS-EN0, version v1
PUBLIC = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
BUCKET = "https://data-proxy.ebrains.eu/api/v1/buckets/p22717-hbp-d000039_LateralInhibitionConnectivity_pub"

_source = {}

TRAIN_START_MS = 200.0
N_TRAIN = 15
TRAIN_ISI_MS = 10.0


def listing():
    """Return the file listing and the endpoint that served it."""
    try:
        r = requests.get(PUBLIC, params={"limit": 500}, timeout=30)
        r.raise_for_status()
        _source["base"] = PUBLIC
        return r.json()["objects"], PUBLIC
    except Exception as err:  # the public endpoint failed; use the bucket
        _source["error"] = repr(err)[:200]
    r = requests.get(BUCKET, params={"limit": 500}, timeout=60)
    r.raise_for_status()
    _source["base"] = BUCKET
    return r.json()["objects"], BUCKET


def read_bytes(name):
    base = _source.get("base") or listing()[1]
    url = requests.get(f"{base}/{name}", params={"redirect": "false"}, timeout=60).json()["url"]
    with fsspec.open(url, "rb") as f:
        return f.read()


def open_abf(name, load_data=True):
    """Open an ABF file from the archive, held in memory only."""
    data = read_bytes(name)
    fd = os.memfd_create(name)
    try:
        os.write(fd, data)
        return pyabf.ABF(f"/proc/self/fd/{fd}", loadData=load_data)
    finally:
        os.close(fd)


def sweeps(abf, channels=range(4)):
    """Array (sweep, channel, sample) in mV, and the time base in ms."""
    n = len(abf.sweepX)
    channels = list(channels)
    out = np.zeros((abf.sweepCount, len(channels), n), np.float32)
    for s in range(abf.sweepCount):
        for i, c in enumerate(channels):
            abf.setSweep(s, channel=c)
            out[s, i] = abf.sweepY
    return out, np.arange(n) / abf.sampleRate * 1000.0


def spike_times(y, t, thr=-20.0):
    """Times (ms) of upward crossings of thr mV."""
    i = np.where((y[1:] >= thr) & (y[:-1] < thr))[0] + 1
    return t[i]


def ap_peaks(y, t, thr=-20.0):
    """Times (ms) of AP peaks: the maximum within 2 ms after each crossing."""
    fs = 1.0 / (t[1] - t[0])
    out = []
    for i in np.where((y[1:] >= thr) & (y[:-1] < thr))[0] + 1:
        j = i + int(np.argmax(y[i:i + int(2 * fs)]))
        out.append(t[j])
    return np.array(out)


def channel_ok(Y, t, ch):
    """True when the channel holds a cell (see module docstring)."""
    med = float(np.median(Y[:, ch]))
    driven = Y[ch::4, ch]
    n = np.median([len(spike_times(y, t)) for y in driven]) if len(driven) else 0
    return (-90 < med < -40) and n >= 5, med, n


def smooth(y, fs_khz, ms=1.0):
    k = max(1, int(ms * fs_khz))
    return np.convolve(y, np.ones(k) / k, mode="same")


def slow_psp(m, t, sign=-1, window=(200.0, 845.0)):
    """Measures of a slow PSP in the averaged trace m (Methods, Electrophysiology).

    Baseline: mean of the 100 ms before stimulation onset (100 to 200 ms). Peak: extreme of
    the 1 ms smoothed trace in `window`, which ends before the recovery pulse at 847 ms, in the
    direction `sign` (-1 for an IPSP). Onset: start of the run above 20% of the peak that
    contains the peak; offset: its end, searched only within `window`, so that the recovery
    pulse and the -100 pA step at 949 ms are never included. Delay is onset minus the train
    start, duration is offset minus onset; `truncated` is True when the response is still
    above 20% at the end of the window. Returns a dict.
    """
    fs_khz = 1.0 / (t[1] - t[0])
    base = m[(t >= TRAIN_START_MS - 100) & (t < TRAIN_START_MS)].mean()
    s = sign * (smooth(m, fs_khz) - base)
    idx = np.where((t >= window[0]) & (t < window[1]))[0]
    ipk = idx[np.argmax(s[idx])]
    amp = s[ipk]
    thr = 0.2 * amp
    on = ipk
    while on > idx[0] and s[on - 1] >= thr:
        on -= 1
    off = ipk
    while off < idx[-1] and s[off + 1] >= thr:
        off += 1
    return dict(amplitude=float(amp), delay=float(t[on] - TRAIN_START_MS),
                duration=float(t[off] - t[on]), peak_time=float(t[ipk] - TRAIN_START_MS),
                baseline=float(base), truncated=bool(off == idx[-1]))


def per_ap_psp(post, t, pre_peaks, sign=None, spike_thr=-20.0):
    """Per presynaptic AP: peak within 0.5 to 5 ms after the AP peak minus the mean from
    0.5 ms before to the AP peak, on one postsynaptic sweep. With sign None the larger
    excursion is used (positive for depolarization). A window in which the postsynaptic cell
    reaches spike_thr (it fires) gives NaN, so that its own APs are not read as PSPs."""
    out = []
    for tp in pre_peaks:
        if post[(t >= tp - 0.5) & (t < tp + 5.0)].max() >= spike_thr:
            out.append(np.nan)
            continue
        b = post[(t >= tp - 0.5) & (t < tp)].mean()
        w = post[(t >= tp + 0.5) & (t < tp + 5.0)] - b
        if sign is None:
            v = w.max() if w.max() >= -w.min() else w.min()
        else:
            v = w.max() if sign > 0 else w.min()
        out.append(float(v))
    return np.array(out)


def step_features(abf, ch):
    """Intrinsic features of one channel in a cell-properties file (standard choices; see
    module docstring). Returns a dict, or None for an empty channel."""
    rows = []
    for s in range(abf.sweepCount):
        abf.setSweep(s, channel=ch)
        e = abf.sweepEpochs
        # the step is the epoch whose level varies over sweeps: the third epoch here
        lev = e.levels[2]
        p1, p2 = e.p1s[2], e.p2s[2]
        rows.append((s, lev, p1, p2, abf.sweepY.copy(), abf.sweepX * 1000))
    t = rows[0][5]
    t0, t1 = t[rows[0][2]], t[rows[0][3]]
    vb = np.median([np.median(r[4][(t >= t0 - 100) & (t < t0)]) for r in rows])
    if not (-90 < vb < -40):
        return None
    # hyperpolarizing steps down to -250 pA, the range every protocol shares (Step_Antonio,
    # H114_cell1_0001, goes to -1000 pA; Human_step to -250 pA), so that sag and rebound are
    # measured at the same currents in every cell
    neg = [r for r in rows if -250 <= r[1] < 0]
    pos = [r for r in rows if r[1] > 0]
    f = dict(v_base=float(vb), min_step_pA=float(min(r[1] for r in rows)))
    if neg:
        r = min(neg, key=lambda r: r[1])
        y = r[4]
        base = y[(t >= t0 - 100) & (t < t0)].mean()
        seg = y[(t >= t0) & (t < t1)]
        vmin = smooth(seg, 1.0 / (t[1] - t[0]), 2.0).min()
        vss = y[(t >= t1 - 50) & (t < t1)].mean()
        f["sag_step_pA"] = float(r[1])
        f["sag_ratio"] = float((vss - vmin) / (base - vmin)) if base > vmin else np.nan
        reb = [len(spike_times(rr[4][(t >= t1) & (t < t1 + 300)], t[(t >= t1) & (t < t1 + 300)]))
               for rr in neg]
        spont = [len(spike_times(rr[4][(t >= t0 - 300) & (t < t0)], t[(t >= t0 - 300) & (t < t0)]))
                 for rr in neg]
        f["rebound_aps"] = int(max(reb))
        f["rebound_steps"] = int(sum(1 for x in reb if x > 0))
        # APs in the 300 ms before the step in the same sweeps: the spontaneous control
        f["spont_aps_before"] = int(sum(spont))
        f["rebound_in_excess"] = bool(sum(reb) > sum(spont) and max(reb) > 0)
    rate, ratio, rheo, thr_v, hw = [], np.nan, np.nan, np.nan, np.nan
    for r in sorted(pos, key=lambda r: r[1]):
        y = r[4]
        st = spike_times(y[(t >= t0) & (t < t1)], t[(t >= t0) & (t < t1)])
        rate.append((r[1], len(st)))
        if np.isnan(rheo) and len(st) > 0:
            rheo = r[1]
            thr_v, hw = ap_shape(y, t, st[0])
        if np.isnan(ratio) and len(st) >= 5:
            isi = np.diff(st)
            ratio = float(isi[-1] / isi[0])
            f["accommodation_step_pA"] = float(r[1])
    f.update(rheobase_pA=float(rheo), ap_threshold=float(thr_v), ap_halfwidth_ms=float(hw),
             isi_ratio=float(ratio), max_aps=int(max([n for _, n in rate], default=0)))
    return f


def ap_shape(y, t, t_cross):
    """Threshold (dV/dt crossing 20 V/s, i.e. 20 mV/ms, before the AP) and half-width of the
    AP whose -20 mV crossing is at t_cross."""
    dt = t[1] - t[0]
    i = int(np.searchsorted(t, t_cross))
    lo = max(0, i - int(5 / dt))
    dv = np.diff(y[lo:i + int(3 / dt)]) / dt
    k = np.where(dv[: i - lo] >= 20)[0]
    if not len(k):
        return np.nan, np.nan
    j = lo + k[0]
    vthr = y[j]
    seg = y[j:j + int(5 / dt)]
    ipk = int(np.argmax(seg))
    half = vthr + (seg[ipk] - vthr) / 2
    up = np.where(seg[:ipk] >= half)[0]
    dn = np.where(seg[ipk:] <= half)[0]
    if not len(up) or not len(dn):
        return float(vthr), np.nan
    return float(vthr), float((ipk + dn[0] - up[0]) * dt)


def train_peaks(y, t):
    """AP peaks of the presynaptic train (195 to 360 ms), at most 15."""
    pk = ap_peaks(y, t)
    return pk[(pk > 195) & (pk < 360)][:N_TRAIN]


def pair_measures(Y, t, pre, post):
    """Responses of `post` in the sweeps that drive `pre` (sweep index modulo 4 == pre).

    Per-AP PSPs (per_ap_psp) are measured sweep by sweep at that sweep's presynaptic AP
    peaks and averaged over sweeps, leaving out the AP windows in which the postsynaptic
    cell fires (counted in `excluded`, of `windows`); the null SD is that of the same
    measure at every 1 ms of the baseline. The slow IPSP is measured on the trace averaged over the same sweeps
    (slow_psp). Also returns the postsynaptic APs per sweep from 200 to 845 ms.
    """
    sw = np.arange(pre, Y.shape[0], 4)
    R, N, used = [], [], []
    n_win = n_excl = 0
    for s in sw:
        pk = train_peaks(Y[s, pre], t)
        if len(pk) < 5:
            continue
        r = np.full(N_TRAIN, np.nan)
        r[:len(pk)] = per_ap_psp(Y[s, post], t, pk)
        R.append(r)
        n_win += len(pk)
        n_excl += int(np.isnan(r[:len(pk)]).sum())
        N.append(per_ap_psp(Y[s, post], t, np.arange(5.0, 190.0, 1.0)))
        used.append(s)
    if not R:
        return None
    with np.errstate(all="ignore"):
        R = np.array([np.nan if np.all(np.isnan(c)) else np.nanmean(c) for c in np.array(R).T])
    with np.errstate(all="ignore"):
        noise = float(np.nanstd(np.nanmean(N, 0)))
    m = Y[used, post].mean(0)
    win = (t >= 200) & (t < 845)
    nap = [len(spike_times(Y[s, post][win], t[win])) for s in used]
    return dict(per_ap=R, noise=noise, slow=slow_psp(m, t, -1), sweeps=len(used),
                post_aps=float(np.mean(nap)), post_aps_sweeps=int(sum(n > 0 for n in nap)),
                windows=n_win, excluded=n_excl)


def spontaneous_aps(Y, t, ch):
    """APs of `ch` per 645 ms, from the 0 to 190 ms baseline of the sweeps that do not drive it."""
    sw = [s for s in range(Y.shape[0]) if s % 4 != ch]
    n = sum(len(spike_times(Y[s, ch][t < 190], t[t < 190])) for s in sw)
    return n / len(sw) / 190.0 * 645.0


def spike_triggered(Y, t, drive, cell, target, shift=0, pre_ms=10.0, post_ms=50.0, offset_ms=0.0, window=None):
    """Average of `target` around the APs of `cell` in the sweeps that drive `drive`, each
    segment referred to its mean over the pre_ms before the AP. With shift k the AP times
    of sweep j are applied to sweep j+k of the same condition (the shift predictor, which
    keeps the relation to the train and breaks the locking to the APs). With offset_ms the
    trigger is moved that far from each AP (negative: before it), a control for a slow
    trend that is not locked to the AP. With window (start, end) in ms, only the APs of
    `cell` in that part of the sweep are used. Returns the time
    base (ms from the AP), the average, and the number of APs."""
    fs = int(round(1.0 / (t[1] - t[0])))
    sw = list(np.arange(drive, Y.shape[0], 4))
    segs = []
    for j, s in enumerate(sw):
        src = sw[(j + shift) % len(sw)]
        for ts in ap_peaks(Y[src, cell], t):
            if window is not None and not (window[0] <= ts < window[1]):
                continue
            i = int(np.searchsorted(t, ts + offset_ms))
            if i - int(pre_ms * fs) < 0 or i + int(post_ms * fs) > Y.shape[2]:
                continue
            seg = Y[s, target][i - int(pre_ms * fs): i + int(post_ms * fs)]
            segs.append(seg - seg[: int(pre_ms * fs)].mean())
    tt = np.arange(int((pre_ms + post_ms) * fs)) / fs - pre_ms
    return tt, (np.mean(segs, 0) if segs else None), len(segs)
