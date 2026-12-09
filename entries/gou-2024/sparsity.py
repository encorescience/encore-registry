"""Loading, data checks and model simulations for dandiset 001205 (Gou, Matulis and Clark 2024).

Gou T, Matulis CA, Clark DA (2024). Adaptation to visual sparsity enhances responses to isolated
stimuli. Current Biology 34, 5697-5713. doi:10.1016/j.cub.2024.10.053.

Each NWB file of the dandiset holds one fly and one acquisition, a TwoPhotonSeries movie
(frames x 256 x 127 or 128 pixels), with the subject's genotype, the indicator and the imaged
cell type (`imaging_plane.location`). Files are streamed from the archive at the pinned version;
nothing is written to disk.

Where the parameters come from:

- The dataset functions read what the files hold and parameters that cannot change a result
  (`TRACE_ROWS`, `TRACE_COLS`: the block of pixels averaged for a whole-recording trace, a
  standard choice to keep the read small; `HASH_BLOCK`: the chunk read to compare recordings).
- `EPOCH_S` = 32 s, a 30 s stimulus epoch and a 2 s gray interleave: STAR Methods, "Full field
  ternary noise sparsity sweeping stimulus" ("Each epoch lasted 30 s and epochs were interleaved
  by 2 s periods of uniform gray").
- The models follow the STAR Methods, "Numerical modeling". LN model: r = [f * s]+, f(t) =
  2 tau^(-3/2) (tau - t) exp(-t/tau), tau = 80 ms. LNL model: r = f2 * (x / (1 + x)), x =
  [s * f1]+ / gamma, f1 as f, f2(t) = 2 tau2^(-3/2) t exp(-t/tau2), tau1 = 80 ms, tau2 = 150 ms,
  gamma = 1/12, both filters of unit L2 norm. The extracted text garbles the formulas; the
  prefactor 2 tau^(-3/2) is the one that gives both forms a unit L2 norm in continuous time,
  which the Methods state, so convolutions are integrals (sums times the time step).
  The time unit of tau and t is not stated and sets how strongly gamma saturates the LNL model
  (`TIME_UNIT`): seconds and milliseconds are both run (an open detail, see the notebook).
- Stimuli: ternary full-field noise updated at 30 Hz, each frame light or dark with
  probability F (equal odds) and gray otherwise, fill fractions 1/30 to 30/30; the contrast
  sweep uses F = 1/30 and 30/30 with contrasts 0.1 to 1 (STAR Methods, stimulus list). Each fill
  fraction is presented as 4 epochs of 30 s, each after 2 s of gray, giving N = 3600 stimulus
  and response pairs ("N (usually 3600 for each sparsity condition)", STAR Methods, "Computing
  the temporal filter").
- `SIM_STEPS` = 10 simulation steps per 30 Hz frame, and the response of a frame is the mean of
  its steps: a standard choice of the simulation's resolution (the paper does not give one); a
  run at one step per frame is shown as a check.
- Filters: OLS regression of the response on the stimulus at lags 0 to 59 frames (2 s), with an
  intercept (STAR Methods, "Computing the temporal filter"; the intercept is a standard
  choice, claims file M3).
- Impulse responses: mean response from 0 to 2 s after each light or dark frame (STAR Methods),
  with the two baselines of claims file M5: (a) the mean over the 0.3 s before the frame, (b)
  the epoch mean.
- Shape index (A - B) / (A + B), with the two lobe readings of claims file M6.
"""

from __future__ import annotations

import hashlib
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import remfile

DANDISET_ID = "001205"
DANDISET_VERSION = "0.250602.0251"
API = "https://api.dandiarchive.org/api"

TRACE_ROWS = slice(96, 160)
TRACE_COLS = slice(32, 96)
HASH_BLOCK = (slice(None), slice(120, 128), slice(48, 64))  # time slice filled in per file
EPOCH_S = 32.0

FRAME_HZ = 30.0
N_LAGS = 60
SIM_STEPS = 10
EPOCHS_PER_CONDITION = 4
EPOCH_FRAMES = 900
GRAY_FRAMES = 60
FILL_FRACTIONS = (1 / 30, 2 / 30, 4 / 30, 8 / 30, 15 / 30, 30 / 30)
CONTRASTS = (0.1, 0.2, 0.4, 0.8, 1.0)
TAU_LN = 0.080
TAU1, TAU2, GAMMA = 0.080, 0.150, 1 / 12
LOBE_FLOOR = 0.1
TIME_UNIT = {"seconds": 1.0, "milliseconds": 1000.0}


# ---------------------------------------------------------------- dataset

def _get(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.load(r)


def version_metadata():
    return _get(f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/")


def list_assets():
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000"
    out = []
    while url:
        page = _get(url)
        out += page["results"]
        url = page["next"]
    return sorted(out, key=lambda a: a["path"])


def asset_url(asset):
    """The S3 address of an asset's blob, from its metadata (no download)."""
    meta = _get(f"{API}/assets/{asset['asset_id']}/")
    return next(u for u in meta["contentUrl"] if "s3" in u)


def open_file(asset):
    return h5py.File(remfile.File(asset_url(asset)), "r")


def _text(f, path):
    v = f[path][()]
    return v.decode() if isinstance(v, bytes) else v


def describe(asset):
    """Everything a file holds apart from the movie's pixels."""
    with open_file(asset) as f:
        tps = f["acquisition/TwoPhotonSeries"]
        data = tps["data"]
        groups = {}
        f.visititems(lambda name, obj: groups.setdefault(name, type(obj).__name__)
                     if not name.startswith("specifications") else None)
        return {
            "path": asset["path"],
            "size_mb": asset["size"] / 1e6,
            "subject_id": _text(f, "general/subject/subject_id"),
            "genotype": _text(f, "general/subject/description"),
            "sex": _text(f, "general/subject/sex"),
            "age": _text(f, "general/subject/age"),
            "cell_type": _text(f, "general/optophysiology/imaging_plane/location"),
            "indicator": _text(f, "general/optophysiology/imaging_plane/indicator"),
            "imaging_rate": float(f["general/optophysiology/imaging_plane/imaging_rate"][()]),
            "series_rate": float(tps["starting_time"].attrs["rate"]),
            "series_start": float(tps["starting_time"][()]),
            "unit": str(data.attrs["unit"]),
            "conversion": float(data.attrs["conversion"]),
            "n_frames": data.shape[0],
            "height": data.shape[1],
            "width": data.shape[2],
            "dtype": str(data.dtype),
            "chunk_frames": data.chunks[0],
            "session_start": _text(f, "session_start_time"),
            "session_description": _text(f, "session_description"),
            "identifier": _text(f, "identifier"),
            "acquisition": sorted(f["acquisition"].keys()),
            "stimulus_presentation": sorted(f["stimulus/presentation"].keys()),
            "stimulus_templates": sorted(f["stimulus/templates"].keys()),
            "processing": sorted(f["processing"].keys()),
            "intervals": sorted(f["intervals"].keys()),
            "analysis": sorted(f["analysis"].keys()),
            "optogenetics": sorted(f["general/optogenetics"].keys()),
            "n_objects": len(groups),
        }


def describe_all(assets, workers=16):
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(describe, assets))


def block_digest(asset):
    """SHA-1 of two chunks of the movie (start and middle), and their value summary."""
    with open_file(asset) as f:
        data = f["acquisition/TwoPhotonSeries/data"]
        ct, n = data.chunks[0], data.shape[0]
        mid = (n // 2 // ct) * ct
        a = data[0:ct, HASH_BLOCK[1], HASH_BLOCK[2]]
        b = data[mid:mid + ct, HASH_BLOCK[1], HASH_BLOCK[2]]
    x = np.concatenate([a.ravel(), b.ravel()])
    return {
        "path": asset["path"],
        "digest": hashlib.sha1(np.ascontiguousarray(x).tobytes()).hexdigest(),
        "min": float(x.min()), "max": float(x.max()), "mean": float(x.mean()),
        "integer": bool(np.all(x == np.round(x))),
    }


def block_digests(assets, workers=16):
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(block_digest, assets))


def mean_trace(asset):
    """Mean of a central block of pixels (`TRACE_ROWS`, `TRACE_COLS`) in every frame."""
    with open_file(asset) as f:
        data = f["acquisition/TwoPhotonSeries/data"]
        ct, n = data.chunks[0], data.shape[0]
        return np.concatenate([data[s:s + ct, TRACE_ROWS, TRACE_COLS].mean(axis=(1, 2))
                               for s in range(0, n, ct)])


def period_power(trace, periods):
    """Power of the trace, with a 61 s running mean removed, at each period (in frames)."""
    x = np.asarray(trace, float)
    w = 801
    x = x - np.convolve(np.pad(x, w // 2, mode="edge"), np.ones(w) / w, mode="valid")
    t = np.arange(len(x))
    return np.array([np.abs(np.sum(x * np.exp(-2j * np.pi * t / p))) ** 2 / len(x)
                     for p in periods])


# ---------------------------------------------------------------- models

def _filter_hp(t, tau):
    return 2 * tau ** -1.5 * (tau - t) * np.exp(-t / tau)


def _filter_lp(t, tau):
    return 2 * tau ** -1.5 * t * np.exp(-t / tau)


def _conv(x, k, dt):
    n = len(x)
    m = int(2 ** np.ceil(np.log2(n + len(k))))
    return np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(k, m), m)[:n] * dt


def ternary_epochs(rng, fill, contrast=1.0, uniform=False, n_epochs=EPOCHS_PER_CONDITION):
    """Stimulus frames of the epochs of one condition, each preceded by gray frames."""
    out = []
    for _ in range(n_epochs):
        on = rng.random(EPOCH_FRAMES) < fill
        if uniform:
            val = rng.uniform(-1, 1, EPOCH_FRAMES)
        else:
            val = np.where(rng.random(EPOCH_FRAMES) < 0.5, 1.0, -1.0)
        s = np.zeros(GRAY_FRAMES + EPOCH_FRAMES)
        s[GRAY_FRAMES:] = np.where(on, val * contrast, 0.0)
        out.append(s)
    return out


def simulate(model, frames, unit="seconds", steps=SIM_STEPS):
    """Model response per stimulus frame (mean over the frame's simulation steps)."""
    scale = TIME_UNIT[unit]
    dt = scale / (FRAME_HZ * steps)
    t = np.arange(0, 3.0 * scale, dt)
    s = np.repeat(frames, steps)
    if model == "LN":
        y = np.maximum(_conv(s, _filter_hp(t, TAU_LN * scale), dt), 0)
    elif model == "LNL":
        x = np.maximum(_conv(s, _filter_hp(t, TAU1 * scale), dt), 0) / GAMMA
        y = _conv(x / (1 + x), _filter_lp(t, TAU2 * scale), dt)
    else:
        raise ValueError(model)
    return y.reshape(-1, steps).mean(axis=1)


def ols_filter(stims, resps, n_lags=N_LAGS):
    """OLS filter over the stimulus epochs of one condition (gray frames give lags only)."""
    from numpy.lib.stride_tricks import sliding_window_view
    X = np.concatenate([sliding_window_view(s, n_lags)[GRAY_FRAMES - n_lags + 1:, ::-1]
                        for s in stims])
    y = np.concatenate([r[GRAY_FRAMES:] for r in resps])
    X = np.column_stack([X, np.ones(len(X))])
    k, *_ = np.linalg.lstsq(X, y, rcond=None)
    return k[:-1]


def impulse_responses(stims, resps, n_after=N_LAGS, n_before=9):
    """Light and dark impulse responses, raw and under baselines (a) pre-frame and (b) epoch mean."""
    out = {}
    for name, sign in (("light", 1), ("dark", -1)):
        raw, pre, epoch_mean = [], [], []
        for s, r in zip(stims, resps):
            ep = r[GRAY_FRAMES:]
            for i in np.flatnonzero(np.sign(s) == sign):
                if i - n_before < GRAY_FRAMES or i + n_after > len(s):
                    continue
                raw.append(r[i:i + n_after])
                pre.append(r[i - n_before:i].mean())
                epoch_mean.append(ep.mean())
        raw = np.asarray(raw)
        out[name] = {"raw": raw.mean(axis=0),
                     "a": (raw - np.asarray(pre)[:, None]).mean(axis=0),
                     "b": (raw - np.asarray(epoch_mean)[:, None]).mean(axis=0),
                     "n": len(raw)}
    return out


def _lobes(k):
    """Signed areas of the runs of constant sign of k, in order."""
    sign = np.sign(k)
    areas, cur, cur_sign = [], 0.0, 0
    for v, sg in zip(k, sign):
        if sg == 0:
            continue
        if cur_sign and sg != cur_sign:
            areas.append(cur)
            cur = 0.0
        cur_sign = sg
        cur += v
    if cur_sign:
        areas.append(cur)
    return areas


def shape_index(k, reading="a", floor=LOBE_FLOOR):
    """(A - B) / (A + B). Reading (a): A and B the first and second lobes between zero
    crossings (B = 0 without a second lobe). Reading (b): A the total area with the first lobe's
    sign, B the total area of the opposite sign. Samples smaller in size than `floor` times the
    filter's largest sample are set to 0 first, so that a near-zero sample of the other sign
    neither starts nor splits a lobe."""
    k = np.asarray(k, float)
    k = np.where(np.abs(k) < floor * np.abs(k).max(), 0.0, k)
    lobes = _lobes(k)
    if not lobes:
        return np.nan
    if reading == "a":
        A = abs(lobes[0])
        B = abs(lobes[1]) if len(lobes) > 1 else 0.0
    else:
        first = np.sign(lobes[0])
        A = sum(abs(v) for v in lobes if np.sign(v) == first)
        B = sum(abs(v) for v in lobes if np.sign(v) != first)
    return (A - B) / (A + B)


def impulse_shape(trace, t):
    """The peak, the minimum before it and the minimum after it, with their times."""
    trace = np.asarray(trace, float)
    i = int(np.argmax(trace))
    out = {"peak": trace[i], "t_peak": t[i]}
    if i > 0:
        j = int(np.argmin(trace[:i]))
        out.update(min_before=trace[j], t_min_before=t[j])
    else:
        out.update(min_before=np.nan, t_min_before=np.nan)
    j = i + int(np.argmin(trace[i:]))
    out.update(min_after=trace[j], t_min_after=t[j])
    return out


def run_sweep(model, rng, unit="seconds", n_epochs=EPOCHS_PER_CONDITION, fills=FILL_FRACTIONS,
              contrast=1.0, steps=SIM_STEPS):
    """Filter, impulse responses and mean output of the model for each fill fraction."""
    out = {}
    for fill in fills:
        stims = ternary_epochs(rng, fill, contrast=contrast, n_epochs=n_epochs)
        resps = [simulate(model, s, unit, steps) for s in stims]
        out[fill] = {"k": ols_filter(stims, resps),
                     "ir": impulse_responses(stims, resps),
                     "mean": float(np.mean(np.concatenate([r[GRAY_FRAMES:] for r in resps])))}
    return out


def max_normalized_difference(filters):
    """Largest L2 norm and largest sample of the difference between two filters, each divided
    by its L2 norm, over all pairs."""
    kn = [k / np.linalg.norm(k) for k in filters]
    pairs = [(a, b) for i, a in enumerate(kn) for b in kn[i + 1:]]
    return (max(np.linalg.norm(a - b) for a, b in pairs),
            max(np.abs(a - b).max() for a, b in pairs))
