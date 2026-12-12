"""Loading and measures for Gou, Matulis and Clark (2024) on DANDI:001205.

Two parts.

Dataset. The dandiset is read at one pinned version (VERSION) by streaming
each NWB file from the archive with remfile and h5py; nothing is downloaded to
disk. `list_assets` reads the file list from the DANDI API, `survey_file`
reads the metadata and the array shape of one file and a hash of one storage
chunk near the centre of the field of view (the first 409 frames of rows 120
to 127 and columns 48 to 63 in most files), and
`mean_trace` reads the mean of a central 64 x 64 pixel block over every frame.
The block and the chunk are standard choices that cannot change a result; they
only keep the reads small.

Models. The paper's linear-nonlinear (LN) and linear-nonlinear-linear (LNL)
models (STAR Methods, "Linear-nonlinear (LN) model ..." and
"Linear-nonlinear-linear (LNL) model for sparsity adaptation"), run on the
full-field ternary noise of the STAR Methods table ("Full field ternary noise
sparsity sweeping stimulus": 30 Hz frames, fill fractions 1/30 to 30/30, light
and dark with equal probability), and the measures the claims file names:
OLS filters (M3), impulse responses (M5) and the shape index (M6).

Where each parameter comes from:
- tau = 80 ms (LN and LNL f1), tau2 = 150 ms (LNL f2), gamma = 1/12, the
  nonlinearity x / (1 + x), and the filter forms
  f1(t) = 2 tau^(-3/2) (tau - t) exp(-t / tau) and
  f2(t) = 2 tau^(-3/2) t exp(-t / tau): STAR Methods, model sections, as the
  claims file's criterion for figs3-lnl-model gives them. Both forms have unit
  L2 norm, taken as an integral, in any time unit shared by t and tau (the
  Methods' "normalized so that their L2-norm is equal to 1"), so the norm does
  not pick the unit.
- The time unit and the discretization of the convolution are not given by
  the paper, and they set how strongly the LNL nonlinearity saturates (the
  rectified f1 output is scaled by 1/gamma before x / (1 + x)). SCALES lists
  the readings run: continuous time in seconds, continuous time in
  milliseconds (the unit in which the Methods print tau), and a discrete
  filter at the 30 Hz frame rate with unit vector norm. The LN model is
  positively homogeneous, so the scale cannot change its filters.
- 60 lags (2 s at 30 Hz) and an intercept in the OLS fit: claims file, M3
  (the intercept is a standard choice the claims file names).
- N = 3600 frames per fill fraction: STAR Methods, "Computing the temporal
  filter ...", "usually 3600 for each sparsity condition". A longer stimulus
  (N_LONG) is run as a second reading, since the paper does not say how long
  its model stimulus was.
- Simulation step DT = 1/360 s (12 steps per stimulus frame) and the response
  of a frame taken as its mean over the frame: standard choices; at this step
  the filters are resolved to 3% of tau1.
- A burn-in of 60 frames of the same stimulus before each epoch, discarded:
  a standard choice, so that each epoch starts from a steady state.
- Impulse response window -0.3 to 2 s (9 frames before, 60 after): claims
  file, M5, which reads it from the figures.
- Shape index lobes: readings (a) and (b) of the claims file, M6. The first
  lobe is the first run of one sign, between zero crossings, whose largest
  absolute value reaches 20% of the filter's largest absolute value (rule
  "lobe"). The claims file counts a lobe as present when it exceeds 0.2 of
  the peak in figs4a-l3-amplitude-not-shape; here it is a standard choice that
  keeps a small value of the other sign at lag 0 from being taken as the
  first lobe. The rule of the first version, the first sample above 5% of
  the largest absolute value (rule "sample"), is kept as a variant: the
  verifier showed that it can take a -6% value at lag 0 as the first lobe.
"""

from __future__ import annotations

import hashlib
import json
import urllib.request

import numpy as np

DANDISET = "001205"
VERSION = "0.250602.0251"
API = "https://api.dandiarchive.org/api"

FILL_FRACTIONS = np.array([1, 2, 4, 8, 15, 30]) / 30   # STAR Methods stimulus table
CONTRASTS = np.array([0.1, 0.2, 0.4, 0.8, 1.0])        # Figure 2A-E, S3G-I
FRAME_RATE = 30.0                                      # full-field stimulus update rate (STAR Methods)
N_LAGS = 60                                            # M3
N_FRAMES = 3600                                        # STAR Methods, "usually 3600"
N_LONG = 36000                                         # second reading, 20 min per epoch
STEPS = 12                                             # simulation steps per frame
DT = 1 / (FRAME_RATE * STEPS)
BURN = 60                                              # burn-in frames, discarded
PRE, POST = 9, 60                                      # impulse window, -0.3 to 2 s (M5)
SCALES = ("continuous_s", "continuous_ms", "discrete_30hz")


# ---------------------------------------------------------------- dataset

def _get(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.load(r)


def dandiset_metadata():
    return _get(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/")


def list_assets():
    """Every asset of the pinned version: path, size and asset id."""
    out, url = [], f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    while url:
        page = _get(url)
        out += [dict(path=a["path"], size=a["size"], asset_id=a["asset_id"]) for a in page["results"]]
        url = page["next"]
    return out


def s3_url(asset_id):
    """The asset's S3 address, from its metadata in the archive."""
    urls = _get(f"{API}/assets/{asset_id}/")["contentUrl"]
    return next(u for u in urls if "s3.amazonaws.com" in u)


def open_nwb(asset_id):
    import h5py
    import remfile
    return h5py.File(remfile.File(s3_url(asset_id)), "r")


GROUPS = ["acquisition", "analysis", "processing", "stimulus/presentation", "stimulus/templates",
          "intervals", "general/optogenetics"]


def survey_file(asset):
    """Metadata, shape, the objects in each data group, and the values of one central chunk."""
    f = open_nwb(asset["asset_id"])
    ds = f["acquisition/TwoPhotonSeries/data"]
    plane = f["general/optophysiology/imaging_plane"]
    x = ds[: ds.chunks[0], 120:128, 48:64]
    s = lambda k: f[k][()].decode() if isinstance(f[k][()], bytes) else f[k][()]
    row = dict(
        path=asset["path"], subject_id=s("general/subject/subject_id"),
        genotype=s("general/subject/description"), location=s(plane.name + "/location"),
        indicator=s(plane.name + "/indicator"), imaging_rate=float(plane["imaging_rate"][()]),
        series_rate=float(f["acquisition/TwoPhotonSeries/starting_time"].attrs["rate"]),
        series_start=float(f["acquisition/TwoPhotonSeries/starting_time"][()]),
        has_timestamps="timestamps" in f["acquisition/TwoPhotonSeries"],
        n_frames=ds.shape[0], height=ds.shape[1], width=ds.shape[2], dtype=str(ds.dtype),
        unit=ds.attrs["unit"], conversion=float(ds.attrs["conversion"]),
        session_start=s("session_start_time"), age=s("general/subject/age"), sex=s("general/subject/sex"),
        species=s("general/subject/species"), excitation=float(plane["excitation_lambda"][()]),
        chunk_md5=hashlib.md5(x.tobytes()).hexdigest(), chunk_min=float(x.min()),
        chunk_max=float(x.max()), chunk_mean=float(x.mean()),
        chunk_integer=bool(np.all(x == np.round(x))),
    )
    for g in GROUPS:
        row["n_" + g.replace("/", "_")] = len(f[g].keys()) if g in f else 0
    f.close()
    return row


def survey_file_retry(asset, tries=3):
    for i in range(tries):
        try:
            return survey_file(asset)
        except Exception as e:  # a failed read is reported, never filled in
            err = repr(e)
    return dict(path=asset["path"], error=err)


def mean_trace(asset_id, rows=(96, 160), cols=(32, 96)):
    """Mean of a 64 x 64 pixel block in every frame, read one chunk row of frames at a time."""
    f = open_nwb(asset_id)
    ds = f["acquisition/TwoPhotonSeries/data"]
    ct = ds.chunks[0]
    out = [ds[s:s + ct, rows[0]:rows[1], cols[0]:cols[1]].mean(axis=(1, 2)) for s in range(0, ds.shape[0], ct)]
    f.close()
    return np.concatenate(out)


def autocorr(x, max_lag):
    x = np.asarray(x, float) - np.mean(x)
    c = np.correlate(x, x, "full")[len(x) - 1:len(x) + max_lag]
    return c / c[0]


# ---------------------------------------------------------------- models

def ternary_frames(rng, n, fill, contrast=1.0):
    """Full-field ternary noise: each frame non-gray with probability `fill`, light or dark equally."""
    on = rng.random(n) < fill
    sign = np.where(rng.random(n) < 0.5, 1.0, -1.0)
    return contrast * on * sign


def f_high(t, tau):
    return 2 * tau ** -1.5 * (tau - t) * np.exp(-t / tau)


def f_low(t, tau):
    return 2 * tau ** -1.5 * t * np.exp(-t / tau)


def _conv(x, k):
    from scipy.signal import fftconvolve
    return fftconvolve(x, k)[: len(x)]


def linear_stage(frames, tau=0.080, scale="continuous_s"):
    """s * f1, sampled on the simulation grid (or on frames for the discrete reading)."""
    if scale == "discrete_30hz":
        t = np.arange(N_LAGS) / FRAME_RATE
        k = f_high(t, tau)
        k = k / np.linalg.norm(k)
        return _conv(frames, k)
    s = np.repeat(frames, STEPS)
    t = np.arange(int(2.0 / DT)) * DT
    u = _conv(s, f_high(t, tau)) * DT            # integral, time in seconds
    if scale == "continuous_ms":
        u = u * np.sqrt(1000.0)                  # the same integral with time in ms
    return u


def frame_mean(x, scale):
    return x if scale == "discrete_30hz" else x.reshape(-1, STEPS).mean(axis=1)


def ln_model(frames, scale="continuous_s"):
    """LN: r = [f * s]+, f high-pass with tau 80 ms (STAR Methods, LN model)."""
    return frame_mean(np.maximum(linear_stage(frames, 0.080, scale), 0), scale)


def lnl_model(frames, scale="continuous_s", gamma=1 / 12, tau2=0.150):
    """LNL: r = ( x / (1 + x) ) * f2, x = [s * f1]+ / gamma (STAR Methods, LNL model)."""
    x = np.maximum(linear_stage(frames, 0.080, scale), 0) / gamma
    y = x / (1 + x)
    if scale == "discrete_30hz":
        t = np.arange(N_LAGS) / FRAME_RATE
        k = f_low(t, tau2)
        return _conv(y, k / np.linalg.norm(k))
    t = np.arange(int(2.0 / DT)) * DT
    return frame_mean(_conv(y, f_low(t, tau2)) * DT, scale)


def run_epoch(model, rng, fill, n=N_FRAMES, contrast=1.0, scale="continuous_s"):
    """One epoch with a burn-in; returns the frames and the per-frame response after the burn-in."""
    frames = ternary_frames(rng, n + BURN, fill, contrast)
    r = model(frames, scale=scale)
    return frames[BURN:], r[BURN:], frames, r


def ols_filter(frames_all, r_all, start=BURN, n_lags=N_LAGS):
    """M3: OLS of r(t) on s(t), s(t-1), ..., s(t-59), with an intercept; rows from `start`."""
    idx = np.arange(start, len(r_all))
    S = np.stack([frames_all[idx - i] for i in range(n_lags)], axis=1)
    S = np.column_stack([S, np.ones(len(idx))])
    k, *_ = np.linalg.lstsq(S, r_all[idx], rcond=None)
    return k[:n_lags]


def impulse_responses(frames_all, r_all, start=BURN):
    """M5: mean response from -0.3 to 2 s around each light and each dark frame.

    Returns the raw light and dark responses, their standard error over
    flashes (`_sem`; successive windows overlap, so it is a rough guide), and
    the two baseline readings of the claims file: (a) minus the mean over -0.3 to 0 s, (b) minus the epoch's
    mean response.
    """
    n = len(r_all)
    out = {}
    for name, sel in (("light", frames_all > 0), ("dark", frames_all < 0)):
        on = np.flatnonzero(sel)
        on = on[(on >= start + PRE) & (on + POST <= n)]
        W = np.stack([r_all[i - PRE:i + POST] for i in on])
        m = W.mean(axis=0)
        out[name] = m
        out[name + "_sem"] = W.std(axis=0, ddof=1) / np.sqrt(len(on))
        out[name + "_a"] = m - m[:PRE].mean()
        out[name + "_b"] = m - r_all[start:].mean()
        out["n_" + name] = len(on)
    out["t"] = np.arange(-PRE, POST) / FRAME_RATE
    return out


def _runs(sign):
    """Start and end indices of runs of equal non-zero sign."""
    runs, i = [], 0
    while i < len(sign):
        if sign[i] == 0:
            i += 1
            continue
        j = i
        while j + 1 < len(sign) and sign[j + 1] == sign[i]:
            j += 1
        runs.append((i, j + 1, sign[i]))
        i = j + 1
    return runs


def first_lobe(k, rule="lobe", floor=None):
    """Start index and sign of the filter's first lobe, under rule "lobe" (20%) or "sample" (5%)."""
    k = np.asarray(k, float)
    top = np.abs(k).max()
    if rule == "sample":
        first = int(np.argmax(np.abs(k) > (0.05 if floor is None else floor) * top))
        return first, np.sign(k[first])
    floor = 0.2 if floor is None else floor
    for a, b, sg in _runs(np.sign(k)):
        if np.abs(k[a:b]).max() >= floor * top:
            return a, sg


def shape_index(k, reading="a", rule="lobe", floor=None):
    """M6, (A - B) / (A + B).

    (a) A and B the unsigned areas of the first lobe and the next lobe of
        opposite sign, lobes bounded by zero crossings; B = 0 without one.
    (b) A the total area with the sign of the first lobe, B the total area of
        the opposite sign.
    The first lobe is found by `first_lobe` (module docstring).
    """
    k = np.asarray(k, float)
    first, sgn = first_lobe(k, rule, floor)
    if reading == "b":
        A = np.abs(k[np.sign(k) == sgn].sum())
        B = np.abs(k[np.sign(k) == -sgn].sum())
        return (A - B) / (A + B)
    runs = [r for r in _runs(np.sign(k)) if r[1] > first]
    A = np.abs(k[first:runs[0][1]].sum())
    nxt = [r for r in runs[1:] if r[2] == -sgn]
    B = np.abs(k[nxt[0][0]:nxt[0][1]].sum()) if nxt else 0.0
    return (A - B) / (A + B)
