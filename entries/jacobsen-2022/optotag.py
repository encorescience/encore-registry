"""Loading and measures for the optogenetic tagging recordings of Jacobsen et al. (2022).

Jacobsen, Nair, Obenhaus, Donato, Slettmoen, Moser & Moser (2022), "All-viral tracing of
monosynaptic inputs to single birthdate-defined neurons in the intact brain", Cell Reports
Methods 2, 100221, doi:10.1016/j.crmeth.2022.100221.

The recordings are in two deposits: dandiset 000230, version 0.220506.1516 (the version the
paper cites), and EBRAINS dataset PH62-JRD, version v1, whose file list repeats the dandiset's
nine NWB files. `load_session` streams a file from DANDI (remfile and h5py) and reads the same
file from the EBRAINS data proxy into memory (fsspec), and returns the SHA-256 of the EBRAINS
bytes so that the notebook can compare it with the digest DANDI records. Nothing is written to
disk.

Each file holds one session: an open-field part (tracking at 50 Hz, position in cm, head
direction in radians), one or two laser epochs in a holding box (`epochs`), TTL onset and offset
times (`task_events`, codes 0 and 1), and a curated subset of units ("Only a curated subset of
tasks and/or units are exported", the session description says).

Where the parameters come from:

- Latency and fidelity, with a 10 ms window after the pulse: the claims file's opening comment,
  from the STAR Methods, "Analysis of electrophysiology data". The pulse time is the TTL onset
  (claims file, reading a) or offset (reading b).
- Which TTL events are light pulses: the STAR Methods, "In vivo electrophysiology", say the
  laser delivered "1 ms light pulses at 10 Hz". `pulses` keeps the onset and offset pairs whose
  duration is within 0.5 to 2 ms. In every file the first event of a laser epoch falls on the
  epoch's start time and lasts 45 ms to 1.9 s; it is left out by this rule.
- Responsiveness (R-a): latency within 2 to 4 ms (widened to 1.8 to 4.4 ms where a claim says
  so) and fidelity of at least 11.64%, as printed: claims file, opening comment.
- Open-field rate: spikes over the duration of the open-field part, claims file. The files do
  not mark the open-field part in `epochs`, which hold only the laser epochs. It is taken as
  the first 1800 s of the position series (an assumption): the STAR Methods, "In vivo
  electrophysiology", say the mouse "explored an open field environment ... for approximately
  30 min", and eight of the nine position series last 1800 or 1801 s, while one (sub-70375 day
  14 session 2) runs 2722 s. The spatial scores use the same 1800 s. `OPEN_FIELD_S = None`
  gives the whole tracked period, the other reading.
- Rate maps: 2.5 cm bins (Rowland et al. 2018, eLife 7, e36664, Methods, "Gridness score":
  "steps of 1 bin (2.5 cm)"); Gaussian smoothing of spike and time maps with sigma 2 bins and a
  speed filter of 5 cm/s, from the code Rowland et al. (2018) link
  (github.com/davidcrowland/archdata at commit 945226315bafe6ce68fcbd4c75a589fba0a8eca1,
  analysis_helpers/spatial_maps.py `ratemap` and parameters/params_davidcr). The Jacobsen
  STAR Methods say the analysis was done "with custom Python code ... as reported in Rowland et
  al. (2018)".
- Grid score: Rowland et al. (2018), Methods, "Gridness score": expanding circular samples of
  the autocorrelogram from 10 cm beyond the central peak's radius to 90 cm, in 1-bin steps; the
  central peak's radius is the first local minimum of the radial profile or the first radius
  where the correlation falls under 0.2; score is min(r60, r120) - max(r30, r90, r150),
  maximised over the samples. The autocorrelogram is the Pearson correlation of the rate map
  with itself at each lag over visited bins, needing at least 20 overlapping bins (a standard
  choice; Sargolini et al. 2006).
- Head direction tuning and mean vector length: archdata `hd_tuning_curve` and
  `resultant_vector_length` (180 bins of 2 degrees, spike counts over time, circular Gaussian
  smoothing with sigma 2 bins); a head direction cell also needs an inter-trial stability (the
  correlation between the tuning curves of the first and second half) above 0.6 (Rowland et
  al. 2018, Methods, "Mean vector length").
- Border score: Solstad et al. (2008) as Rowland et al. (2018) describe it ("Border score"):
  fields are contiguous bins above 20% of the peak rate covering at least 200 cm2; CM is the
  largest fraction of one wall touched by a single field, DM the rate-weighted mean distance of
  field bins to the nearest wall, normalised by half the arena's width;
  b = (CM - DM) / (CM + DM). The normalisation of DM is Solstad's; Rowland's text does not
  give it.
- Shuffling: Rowland et al. (2018), Methods, "Shuffling": 200 shifts of the spike train along
  the path, wrapped at the end, and the 95th percentile of the shuffled scores as threshold.
  The text says the shift is "a random interval between +/- 20 s". Reading (a) takes this
  literally (uniform in -20 to 20 s); reading (b) is the Moser lab's usual shift of at least
  20 s (uniform in 20 s to the session length minus 20 s). Both are run.
"""

from __future__ import annotations

import hashlib
import io
import re

import fsspec
import h5py
import numpy as np
import pynwb
import remfile
import requests
from scipy import ndimage

DANDISET = "000230"
VERSION = "0.220506.1516"
EBRAINS_DOI = "10.25493/PH62-JRD"
EBRAINS_VERSION = "v1"
EBRAINS_KG = "a1f4563e-2c7f-4412-a83e-730e70875b30"
API = "https://api.dandiarchive.org/api"
PROXY = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{EBRAINS_KG}"

PULSE_WINDOW = 0.010  # s, STAR Methods
FIDELITY_FLOOR = 11.64  # percent, claims file (R-a)
BIN_CM = 2.5
SIGMA_BINS = 2.0
SPEED_CUTOFF = 5.0  # cm/s
TRACKING_HZ = 50.0
N_SHUFFLES = 200
OPEN_FIELD_S = 1800.0  # s, STAR Methods "approximately 30 min" (assumption, see above)


def list_assets():
    """The dandiset's assets at the pinned version: path, asset id, SHA-256."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=100"
    out = []
    for a in requests.get(url, timeout=60).json()["results"]:
        md = requests.get(
            f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/{a['asset_id']}/", timeout=60
        ).json()
        s3 = [u for u in md["contentUrl"] if "s3" in u][0]
        out.append({"path": a["path"], "asset_id": a["asset_id"], "size": a["size"],
                    "sha256": md["digest"]["dandi:sha2-256"], "s3": s3})
    return sorted(out, key=lambda a: a["path"])


def list_ebrains():
    """The EBRAINS dataset's files as the data proxy lists them."""
    r = requests.get(f"{PROXY}?limit=500", timeout=60).json()
    return [{"path": o["name"], "size": o["bytes"], "etag": o.get("hash")} for o in r["objects"]]


def _read(nwb):
    desc = nwb.session_description
    m = re.match(r"Day (\d+) after rabies injection, session (\d+)", desc)
    te = nwb.acquisition["task_events"]
    codes = te.data[:]
    times = te.timestamps[:]
    beh = nwb.processing["behavior"]
    pos = beh["position"]["animal_position"]
    hd = beh["direction"]["head_direction"]
    spd = beh["speed"]["movement_speed"]
    units = []
    for i in range(len(nwb.units)):
        uid = int(nwb.units.id[i])
        units.append({
            "id": uid,
            "tetrode": uid // 1000,
            "cell": uid % 1000,
            "electrodes": list(nwb.units["electrodes"][i].index),
            "spike_times": np.asarray(nwb.units.get_unit_spike_times(i)),
            "waveform": np.asarray(nwb.units["waveform_mean"][i]),
            "quality": nwb.units["cluster_quality"][i],
        })
    ep = nwb.epochs.to_dataframe()
    return {
        "subject": nwb.subject.subject_id,
        "description": desc,
        "day": int(m.group(1)),
        "session": int(m.group(2)),
        "start": nwb.session_start_time,
        "event_codes": codes,
        "event_times": times,
        "epochs": ep[["start_time", "stop_time", "task", "task_desc", "arena",
                      "arena_dimensions"]].reset_index(drop=True),
        "pos": pos.data[:] * 1.0,  # cm, as stored (conversion 0.01 to m)
        "pos_unit": (pos.unit, pos.conversion),
        "pos_rate": pos.rate,
        "pos_start": pos.starting_time,
        "hd": hd.data[:][:, 0],
        "hd_unit": hd.unit,
        "speed": spd.data[:] * 1.0,  # cm/s, as stored (conversion 0.01 to m/s)
        "units": units,
        "lfp_timestamps": nwb.processing["ecephys"]["probe_0 - LFP"]["LFP"].timestamps[:],
    }


def load_session(asset):
    """Read one session from DANDI (streamed) and from EBRAINS (into memory).

    Returns the session read from DANDI, the session read from EBRAINS, and the SHA-256 of the
    EBRAINS bytes.
    """
    with h5py.File(remfile.File(asset["s3"]), "r") as f:
        with pynwb.NWBHDF5IO(file=f, load_namespaces=True) as io_:
            dandi = _read(io_.read())
    with fsspec.open(f"{PROXY}/{DANDISET}/{asset['path']}", "rb") as fh:
        raw = fh.read()
    sha = hashlib.sha256(raw).hexdigest()
    with h5py.File(io.BytesIO(raw), "r") as f:
        with pynwb.NWBHDF5IO(file=f, load_namespaces=True) as io_:
            ebrains = _read(io_.read())
    return dandi, ebrains, sha


def same_session(a, b):
    """True when two reads of a session hold the same arrays and unit labels."""
    keys = ["event_codes", "event_times", "pos", "hd", "speed"]
    ok = all(np.array_equal(a[k], b[k]) for k in keys)
    ok &= [u["id"] for u in a["units"]] == [u["id"] for u in b["units"]]
    ok &= all(np.array_equal(u["spike_times"], v["spike_times"])
              for u, v in zip(a["units"], b["units"]))
    return bool(ok)


def tracking_end(s):
    """End of the open-field part: the end of the position series (s)."""
    return s["pos_start"] + len(s["pos"]) / s["pos_rate"]


def pulses(s, epoch=None, min_dur=0.0005, max_dur=0.002):
    """TTL onsets and offsets of the 1 ms light pulses, optionally within one laser epoch.

    Returns onsets, offsets and the number of events left out for their duration.
    """
    c, t = s["event_codes"], s["event_times"]
    on, off = t[c == 0], t[c == 1]
    assert len(on) == len(off) and np.all(off >= on)
    if epoch is not None:
        e = s["epochs"].iloc[epoch]
        m = (on >= e.start_time) & (on <= e.stop_time)
        on, off = on[m], off[m]
    dur = off - on
    good = (dur >= min_dur) & (dur <= max_dur)
    return on[good], off[good], int((~good).sum())


def first_spike_after(st, times, window=PULSE_WINDOW):
    """Delay (s) from each time to the first spike within `window`; NaN when there is none."""
    idx = np.searchsorted(st, times, side="left")
    nxt = np.full(len(times), np.inf)
    ok = idx < len(st)
    nxt[ok] = st[idx[ok]] - times[ok]
    nxt[nxt > window] = np.nan
    return nxt


def latency_fidelity(st, times, window=PULSE_WINDOW):
    """Mean latency (ms) over pulses followed by a spike within `window`, and fidelity (%)."""
    d = first_spike_after(st, times, window)
    hit = ~np.isnan(d)
    lat = float(np.nanmean(d) * 1000) if hit.any() else float("nan")
    return lat, float(100 * hit.mean()), int(hit.sum()), len(times)


def pre_pulse_fidelity(st, times, window=PULSE_WINDOW):
    """Percent of pulses preceded by a spike in the `window` before them (a baseline)."""
    idx = np.searchsorted(st, times, side="left")
    prev = np.full(len(times), np.inf)
    ok = idx > 0
    prev[ok] = times[ok] - st[idx[ok] - 1]
    return float(100 * np.mean(prev <= window))


def responsive(lat, fid, lo=2.0, hi=4.0, floor=FIDELITY_FLOOR):
    """R-a: latency within lo to hi ms and fidelity at least the floor (as printed, 2 decimals)."""
    return bool(np.isfinite(lat) and lo <= lat <= hi and round(fid, 2) >= floor)


def open_field_end(s, max_s=OPEN_FIELD_S):
    """End of the open-field part (s): the end of the tracking, or `max_s` after its start."""
    end = tracking_end(s)
    return end if max_s is None else min(end, s["pos_start"] + max_s)


def open_field_rate(st, s, max_s=OPEN_FIELD_S):
    """Spikes over the open-field duration (Hz)."""
    end = open_field_end(s, max_s)
    return float(np.sum((st >= s["pos_start"]) & (st < end)) / (end - s["pos_start"]))


# --- spatial measures ------------------------------------------------------------------------

def open_field(s, max_s=OPEN_FIELD_S):
    """Position, head direction, speed and their times over the open-field part."""
    n = len(s["pos"]) if max_s is None else min(len(s["pos"]), int(round(max_s * s["pos_rate"])))
    t = s["pos_start"] + np.arange(n) / s["pos_rate"]
    return t, s["pos"][:n, 0], s["pos"][:n, 1], s["hd"][:n], s["speed"][:n]


def spike_samples(st, t):
    """Tracking sample index of each spike inside the tracked period."""
    st = st[(st >= t[0]) & (st < t[-1] + 1 / TRACKING_HZ)]
    return np.clip(np.round((st - t[0]) * TRACKING_HZ).astype(int), 0, len(t) - 1)


def edges(x, y, bin_cm=BIN_CM):
    """Bin edges spanning the tracked area."""
    def e(v):
        lo, hi = np.nanmin(v), np.nanmax(v)
        n = max(int(np.ceil((hi - lo) / bin_cm)), 1)
        return lo + bin_cm * np.arange(n + 1)
    return e(x), e(y)


def rate_map(x, y, speed, idx, ex, ey, sigma=SIGMA_BINS, speed_cutoff=SPEED_CUTOFF):
    """Smoothed rate map (Hz) with unvisited bins NaN, as archdata's `ratemap`."""
    keep = speed > speed_cutoff
    occ, _, _ = np.histogram2d(x[keep], y[keep], bins=[ex, ey])
    sk = keep[idx]
    spk, _, _ = np.histogram2d(x[idx][sk], y[idx][sk], bins=[ex, ey])
    occ_s = ndimage.gaussian_filter(occ / TRACKING_HZ, sigma, mode="constant")
    spk_s = ndimage.gaussian_filter(spk, sigma, mode="constant")
    with np.errstate(invalid="ignore", divide="ignore"):
        rm = spk_s / occ_s
    rm[occ == 0] = np.nan
    return rm


def autocorr(rm, min_overlap=20):
    """Pearson spatial autocorrelogram over visited bins (NaN where the overlap is small)."""
    v = np.isfinite(rm).astype(float)
    r = np.where(np.isfinite(rm), rm, 0.0)
    from scipy.signal import fftconvolve

    def xc(a, b):
        return fftconvolve(a, b[::-1, ::-1], mode="full")
    n = np.round(xc(v, v))
    sx = xc(r, v)
    sy = xc(v, r)
    sxy = xc(r, r)
    sxx = xc(r * r, v)
    syy = xc(v, r * r)
    with np.errstate(invalid="ignore", divide="ignore"):
        num = n * sxy - sx * sy
        den = np.sqrt(n * sxx - sx ** 2) * np.sqrt(n * syy - sy ** 2)
        ac = num / den
    ac[n < min_overlap] = np.nan
    return ac


def grid_score(rm, bin_cm=BIN_CM, detail=False):
    """Gridness score of Rowland et al. (2018), Methods (expanding circular samples).

    With `detail`, also returns the autocorrelogram, the central peak's radius, and the outer
    radius and the five rotation correlations of the sample that gives the score."""
    ac = autocorr(rm)
    cy, cx = (np.array(ac.shape) - 1) / 2
    yy, xx = np.indices(ac.shape)
    dist = np.hypot(yy - cy, xx - cx) * bin_cm
    # radial profile in 1-bin steps
    rmax = 90.0
    radii = np.arange(0, rmax + bin_cm, bin_cm)
    prof = np.array([np.nanmean(ac[(dist >= r) & (dist < r + bin_cm)]) for r in radii])
    peak = None
    for i in range(1, len(prof) - 1):
        if prof[i] < 0.2 or (prof[i] < prof[i - 1] and prof[i] <= prof[i + 1]):
            peak = radii[i]
            break
    if peak is None:
        return (float("nan"), {"ac": ac}) if detail else float("nan")
    rots = {}
    for ang in (30, 60, 90, 120, 150):
        rots[ang] = ndimage.rotate(np.nan_to_num(ac, nan=np.nan), ang, reshape=False, order=1,
                                   mode="constant", cval=np.nan)
    scores, corrs = [], []
    outers = np.arange(peak + 10.0, rmax + 1e-9, bin_cm)
    for outer in outers:
        ring = (dist > peak) & (dist <= outer)
        c = {}
        for ang, rot in rots.items():
            m = ring & np.isfinite(ac) & np.isfinite(rot)
            if m.sum() < 20:
                c[ang] = np.nan
            else:
                c[ang] = np.corrcoef(ac[m], rot[m])[0, 1]
        scores.append(min(c[60], c[120]) - max(c[30], c[90], c[150]))
        corrs.append(c)
    scores = np.array(scores, dtype=float)
    score = float(np.nanmax(scores)) if np.isfinite(scores).any() else float("nan")
    if not detail:
        return score
    best = int(np.nanargmax(scores)) if np.isfinite(scores).any() else None
    return score, {"ac": ac, "peak_cm": float(peak),
                   "outer_cm": float(outers[best]) if best is not None else float("nan"),
                   "corr": corrs[best] if best is not None else {}}


def border_score(rm, bin_cm=BIN_CM, frac=0.2, min_area_cm2=200.0):
    """Border score of Solstad et al. (2008), as Rowland et al. (2018) describe it."""
    rate = np.where(np.isfinite(rm), rm, 0.0)
    peak = rate.max()
    if peak <= 0:
        return float("nan")
    lab, n = ndimage.label(rate > frac * peak)
    min_bins = min_area_cm2 / bin_cm ** 2
    nx, ny = rate.shape
    fields = [lab == k for k in range(1, n + 1) if (lab == k).sum() >= min_bins]
    if not fields:
        return float("nan")
    walls = {"x0": lambda f: f[0, :], "x1": lambda f: f[-1, :],
             "y0": lambda f: f[:, 0], "y1": lambda f: f[:, -1]}
    cm = max(walls[w](f).mean() for f in fields for w in walls)
    ix, iy = np.indices(rate.shape)
    dwall = np.minimum.reduce([ix + 0.5, nx - 0.5 - ix, iy + 0.5, ny - 0.5 - iy])
    allf = np.any(fields, axis=0)
    dm = np.sum(rate[allf] * dwall[allf]) / np.sum(rate[allf]) / (min(nx, ny) / 2)
    return float((cm - dm) / (cm + dm))


def hd_curve(hd, idx, keep=None, nbins=180, sigma=2.0):
    """Head direction tuning curve (Hz), archdata `hd_tuning_curve`: 2-degree bins, smoothed."""
    if keep is None:
        keep = np.ones(len(hd), bool)
    edges_ = np.linspace(0, 2 * np.pi, nbins + 1)
    a = np.mod(hd, 2 * np.pi)
    occ, _ = np.histogram(a[keep], bins=edges_)
    spk, _ = np.histogram(a[idx[keep[idx]]], bins=edges_)
    with np.errstate(invalid="ignore", divide="ignore"):
        rate = spk / (occ / TRACKING_HZ)
    rate = np.where(occ > 0, rate, 0.0)
    if sigma:
        rate = ndimage.gaussian_filter1d(np.tile(rate, 3), sigma, mode="nearest")[nbins:2 * nbins]
    centres = (edges_[:-1] + edges_[1:]) / 2
    return centres, rate


def mvl(centres, rate):
    """Mean vector length of a tuning curve."""
    return float(np.abs(np.sum(rate * np.exp(1j * centres))) / np.sum(rate))


def hd_stability(hd, idx, n):
    """Correlation between the tuning curves of the first and second half of the session."""
    half = n // 2
    k1 = np.arange(n) < half
    c, r1 = hd_curve(hd, idx, k1)
    _, r2 = hd_curve(hd, idx, ~k1)
    return float(np.corrcoef(r1, r2)[0, 1])


def scores(s, st, shift=0.0):
    """Grid, border and head direction scores of one unit, with its spikes shifted by `shift` s
    along the path (wrapped at the end of the open-field part)."""
    t, x, y, hd, speed = open_field(s)
    T = len(t) / TRACKING_HZ
    st = st[(st >= t[0]) & (st < t[0] + T)]
    if shift:
        st = t[0] + np.mod(st - t[0] + shift, T)
        st = np.sort(st)
    idx = spike_samples(st, t)
    ex, ey = edges(x, y)
    rm = rate_map(x, y, speed, idx, ex, ey)
    c, r = hd_curve(hd, idx)
    return {"grid": grid_score(rm), "border": border_score(rm), "mvl": mvl(c, r),
            "hd_peak": float(r.max())}


def shuffle_thresholds(s, st, rng, reading="a", n=N_SHUFFLES, q=95, return_scores=False):
    """95th percentile of shuffled scores; reading (a) shifts in -20..20 s, (b) in 20..T-20 s.

    Shuffles whose score is NaN (no field of 200 cm2 for the border score, no central peak or
    too little overlap for the grid score) are left out of the percentile; with
    `return_scores`, the shifts and the shuffled scores are returned too, so that the number
    left out can be reported."""
    t = open_field(s)[0]
    T = len(t) / TRACKING_HZ
    if reading == "a":
        shifts = rng.uniform(-20, 20, n)
    else:
        shifts = rng.uniform(20, T - 20, n)
    sh = [scores(s, st, d) for d in shifts]
    keys = ("grid", "border", "mvl")
    th = {k: float(np.nanpercentile([d[k] for d in sh], q)) for k in keys}
    if return_scores:
        return th, {"shift": shifts, **{k: np.array([d[k] for d in sh]) for k in keys}}
    return th
