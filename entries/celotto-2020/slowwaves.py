"""Loading and measures for Celotto et al. (2020) on EBRAINS:QFZK-FXS (v2).

The dataset holds, per mouse, eight RAR archives of 1000 16-bit TIFF frames
(100 x 100 pixels, 25 Hz). Each archive is streamed from the EBRAINS data proxy
into memory and decompressed there with libarchive; nothing is written to disk.

Where each parameter comes from is said where it is defined:
"claim" (the claims file's criterion, which cites the paper), "paper" (a
passage of the paper, author step 1.6), "assumption" (a choice the paper leaves
open, said why), or "standard" (a detail that cannot change a result).
"""
import io
import re

import fsspec
import libarchive
import numpy as np
import tifffile
from scipy import signal
from skimage import measure

KG_ID = "28e65cf1-ce13-4c12-92dc-743b0cb66862"  # v2, doi:10.25493/QFZK-FXS
KG_ID_V1 = "71285966-8381-48f7-bd4d-f7a66afa9d79"  # v1, doi:10.25493/3E6Y-E8G
PROXY = "https://data-proxy.ebrains.eu/api/v1/public/datasets/"
ROOT = "m-SWA-WF-wide-regions/"
FOLDERS = {"Keta1": "GCaMP6f_Ketamine I", "Keta2": "GCMaP6f_Ketamine II"}
FS = 25.0  # Hz, paper Section 2.1 (40 ms per frame); checked against the TIFF capture times
DT = 1 / FS
PIXEL_MM = 0.05  # mm per raw pixel, paper Section 2.1 (50 um)


def list_files(kg_id=KG_ID):
    """The archive's file list (name, bytes, md5 hash) from the data proxy."""
    import json
    with fsspec.open(f"{PROXY}{kg_id}?limit=500", "rb") as f:
        return json.loads(f.read())["objects"]


def sets_of(mouse, files=None):
    """The set names (t1, t2, ...) of a mouse, in numeric order."""
    files = files if files is not None else list_files()
    pre = ROOT + FOLDERS[mouse] + "/"
    names = [o["name"][len(pre):-4] for o in files if o["name"].startswith(pre) and o["name"].endswith(".rar")]
    return sorted(names, key=lambda s: int(s[1:]))


def read_bytes(path, kg_id=KG_ID):
    with fsspec.open(PROXY + kg_id + "/" + path, "rb") as f:
        return f.read()


_TIME = re.compile(r"Time_From_Start = (\d+):(\d+):([\d.]+)")


def load_set(mouse, set_name, kg_id=KG_ID):
    """Stream one set and return (movie, times, info).

    movie: float64 array (frames, 100, 100) ordered by the frame number in the
    file name (provevideo1_<n>.tif); times: seconds from the set's start, from
    each TIFF's Time_From_Start; info: file names, the recording date line, the
    capture region and the exposure.
    """
    raw = read_bytes(ROOT + FOLDERS[mouse] + "/" + set_name + ".rar", kg_id)
    frames, times, names, info = {}, {}, {}, {}
    with libarchive.memory_reader(raw) as archive:
        for entry in archive:
            if not entry.isfile:
                continue
            m = re.search(r"_(\d+)\.tif$", entry.pathname)
            data = b"".join(entry.get_blocks())
            with tifffile.TiffFile(io.BytesIO(data)) as tf:
                page = tf.pages[0]
                desc = page.tags["ImageDescription"].value
                frames[int(m.group(1))] = page.asarray()
            h, mi, s = _TIME.search(desc).groups()
            times[int(m.group(1))] = int(h) * 3600 + int(mi) * 60 + float(s)
            names[int(m.group(1))] = entry.pathname
            if not info:
                info["created"] = desc.splitlines()[1].strip()
                info["region"] = re.search(r"Capture Region = \((.*)\)", desc).group(1)
                info["exposure"] = re.search(r"Exposure1 = (.*)", desc).group(1).strip()
    order = sorted(frames)
    info["frame_numbers"] = np.array(order)
    info["files"] = [names[k] for k in order]
    info["rar_bytes"] = len(raw)
    movie = np.stack([frames[k] for k in order]).astype(np.float64)
    return movie, np.array([times[k] for k in order]), info


# ---------------------------------------------------------------- pipeline


def hemisphere_mask(movie, level=None):
    """Mask of the visible cortex (pipeline step 1; claim fig5-mask-counts).

    The paper draws the contour with skimage.measure.find_contours (Section 2.2,
    Image initialization) at a level it does not give, by hand. Assumption: the
    contour is drawn on the set's mean image at Otsu's threshold, a standard
    automatic level for separating a bright object from a dark background, and
    the mask is the inside of the contour enclosing the largest area. The
    image is padded by one dark pixel so that contours reaching the crop's edge
    close along it (a standard choice).
    """
    from skimage.draw import polygon2mask
    from skimage.filters import threshold_otsu
    mean = movie.mean(axis=0)
    level = threshold_otsu(mean) if level is None else level
    padded = np.pad(mean, 1, constant_values=mean.min())
    contours = measure.find_contours(padded, level)

    def area(c):
        y, x = c[:, 0], c[:, 1]
        return 0.5 * abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1)))

    best = max(contours, key=area)
    mask = polygon2mask(padded.shape, best)[1:-1, 1:-1]
    return mask, level


def macro_pixels(movie, mask, rule="any"):
    """Background subtraction and 2 x 2 macro-pixels (pipeline step 2).

    Each raw pixel's mean over the set is subtracted (paper Section 2.2,
    Background subtraction). A macro-pixel is the mean of the valid pixels of
    its 2 x 2 block. rule "any" keeps blocks with at least one valid pixel (O4
    reading a), "all" only blocks with four (O4 reading b).
    Returns (signal (frames, ny, nx) with NaN outside, valid (ny, nx)).
    """
    t, ny, nx = movie.shape
    x = movie - movie.mean(axis=0)
    x = np.where(mask[None], x, np.nan)
    blocks = x[:, : ny // 2 * 2, : nx // 2 * 2].reshape(t, ny // 2, 2, nx // 2, 2)
    count = mask[: ny // 2 * 2, : nx // 2 * 2].reshape(ny // 2, 2, nx // 2, 2).sum(axis=(1, 3))
    valid = count >= (4 if rule == "all" else 1)
    with np.errstate(invalid="ignore"):
        out = np.nansum(blocks, axis=(2, 4)) / np.where(count > 0, count, 1)
    out[:, ~valid] = np.nan
    return out, valid


def spectrum(sig, valid, measure_="magnitude"):
    """Mean over macro-pixels of the real Fourier transform (pipeline step 3).

    measure_ "magnitude" is O3 reading a, "power" reading b. Returns (freqs, mean spectrum).
    """
    x = sig[:, valid]
    f = np.fft.rfftfreq(x.shape[0], DT)
    a = np.abs(np.fft.rfft(x, axis=0))
    if measure_ == "power":
        a = a ** 2
    return f, a.mean(axis=1)


def peak_frequency(f, s, fmin=0.5):
    """Frequency of the largest value of the spectrum above fmin (claim fig12a-keta1-peak)."""
    sel = f > fmin
    return f[sel][np.argmax(s[sel])]


def bandpass(sig, order=6, low=0.5, high=3.0, zero_phase=False):
    """Butterworth band-pass 0.5 to 3 Hz (paper Section 3.1), along time.

    order is the N passed to scipy.signal.butter (O1: 6 is reading a, 3 reading b).
    A single forward pass by default (claims file, pipeline step 4).
    """
    sos = signal.butter(order, [low, high], btype="band", fs=FS, output="sos")
    filt = signal.sosfiltfilt if zero_phase else signal.sosfilt
    out = np.full_like(sig, np.nan)
    ok = ~np.isnan(sig).any(axis=0)
    out[:, ok] = filt(sos, sig[:, ok], axis=0)
    return out


def normalize(sig, absolute=False):
    """Divide each macro-pixel by its maximum (pipeline step 5; paper Section 2.2, F/Fmax).

    Section 3.1 says "absolute maximum value". absolute False divides by the
    maximum of the signal, True by the maximum of its absolute value; the two
    differ where the negative excursion is the larger. Both are positive
    rescalings per pixel, so the minima and transition times are the same; the
    notebook reports excitability under both.
    """
    with np.errstate(invalid="ignore", divide="ignore"):
        top = np.nanmax(np.abs(sig) if absolute else sig, axis=0, keepdims=True)
        return sig / top


def minima(sig, valid):
    """Local minima and five-point parabolas (pipeline step 6; paper Section 2.2, Search of minima).

    A frame lower than the frame before and after it. A parabola
    a (t - t0)^2 + b (t - t0) + c is fitted by least squares to the five frames
    centred on it (minima within two frames of either end are dropped, a
    standard choice). Returns arrays (pixel index iy, ix, vertex time in s,
    a in F/Fmax per s^2).
    """
    t = np.arange(sig.shape[0]) * DT
    k = np.arange(-2, 3) * DT
    # least squares for the 5-point fit: rows of pinv give the coefficients
    V = np.vstack([k ** 2, k, np.ones(5)]).T
    P = np.linalg.pinv(V)
    iy, ix = np.nonzero(valid)
    x = sig[:, iy, ix]
    is_min = (x[1:-1] < x[:-2]) & (x[1:-1] < x[2:])
    fr, px = np.nonzero(is_min)
    fr = fr + 1
    keep = (fr >= 2) & (fr <= sig.shape[0] - 3)
    fr, px = fr[keep], px[keep]
    win = np.stack([x[fr + j, px] for j in range(-2, 3)], axis=1)
    coef = win @ P.T
    a, b = coef[:, 0], coef[:, 1]
    with np.errstate(divide="ignore", invalid="ignore"):
        shift = np.where(a > 0, -b / (2 * a), 0.0)
    shift = np.clip(shift, -2 * DT, 2 * DT)
    return iy[px], ix[px], t[fr] + shift, a


def wavehunt(times, pix, n_pix, lag0, shrink=0.75, glob=0.75, min_lag=0.0):
    """Split transition times into waves (pipeline step 7; paper Section 2.2, WaveHunt).

    Transitions are sorted in time and cut wherever the gap to the previous
    transition exceeds the time lag; the lag is reduced by 25% (paper) until no
    wave holds a pixel twice (unicity). The paper's MATLAB code is not public;
    this is the procedure as Section 2.2 describes it: an initial lag, reduced
    by 25% per iteration until unicity holds. The lag is global, as the text
    describes one value. With min_lag 0 (the default) the lag is reduced until
    unicity holds, as the paper says; this ends, since two transitions of one
    pixel are never at the same time. A positive min_lag stops the reduction
    there, a variant that leaves some waves holding a pixel twice. Waves
    recruiting at least 75% of the n_pix valid pixels are kept (globality). Returns (list of index arrays into times,
    final lag, number of waves before the globality cut, number of those that
    still hold a pixel twice when the lag fell below min_lag).
    """
    order = np.argsort(times)
    ts, ps = times[order], pix[order]
    lag = lag0
    while True:
        cuts = np.nonzero(np.diff(ts) > lag)[0] + 1
        groups = np.split(np.arange(len(ts)), cuts)
        if all(len(np.unique(ps[g])) == len(g) for g in groups) or lag < min_lag:
            break
        lag *= shrink
    n_bad = sum(len(np.unique(ps[g])) < len(g) for g in groups)
    waves = [order[g] for g in groups if len(np.unique(ps[g])) >= glob * n_pix]
    return waves, lag, len(groups), n_bad


def wavehunt_local(times, pix, n_pix, lag0, shrink=0.75, glob=0.75, min_lag=0.0):
    """WaveHunt with the lag reduced only inside the waves that break unicity (a reading of Section 2.2).

    Section 2.2 says the lag "is iteratively reduced by 25% until every
    identified wave respects the unicity principle"; it does not say whether
    one lag is shared by all waves (wavehunt) or each offending wave is split
    again on its own (this function). Both are run. Returns (waves, number of
    groups before the globality cut, number of those that still hold a pixel
    twice when their lag fell below min_lag).
    """
    order = np.argsort(times)
    ts, ps = times[order], pix[order]
    done = []
    todo = [(np.arange(len(ts)), lag0)]
    while todo:
        idx, lag = todo.pop()
        cuts = np.nonzero(np.diff(ts[idx]) > lag)[0] + 1
        for g in np.split(idx, cuts):
            if len(np.unique(ps[g])) == len(g) or lag < min_lag:
                done.append(g)
            else:
                todo.append((g, lag * shrink))
    done.sort(key=lambda g: ts[g[0]])
    n_bad = sum(len(np.unique(ps[g])) < len(g) for g in done)
    waves = [order[g] for g in done if len(np.unique(ps[g])) >= glob * n_pix]
    return waves, len(done), n_bad


def wave_speed(wave_t, wave_iy, wave_ix, shape, d_mm):
    """Mean speed of one wave, Equations 1 to 3 (paper Section 2.2, Wave velocity).

    T is the passage time per pixel; the gradient is a central difference over
    the four neighbours at spacing d; only pixels with four valid neighbours
    count. Returns (mean speed over finite values in mm/s, number of pixels
    used, number with zero gradient).
    """
    T = np.full(shape, np.nan)
    T[wave_iy, wave_ix] = wave_t
    gx = (T[1:-1, 2:] - T[1:-1, :-2]) / (2 * d_mm)
    gy = (T[2:, 1:-1] - T[:-2, 1:-1]) / (2 * d_mm)
    g = np.sqrt(gx ** 2 + gy ** 2)
    ok = ~np.isnan(g)
    gz = ok & (g == 0)
    v = 1 / g[ok & ~gz]
    return (v.mean() if v.size else np.nan), int(ok.sum()), int(gz.sum())


def origin_counts(waves, times, iy, ix, shape, n=30):
    """Per pixel count of appearances among the first n pixels of each wave, divided by the number of waves
    (paper Section 2.2, Origin Points, and the Figure 13 legend)."""
    c = np.zeros(shape)
    for w in waves:
        first = w[np.argsort(times[w])[:n]]
        np.add.at(c, (iy[first], ix[first]), 1)
    return c / max(len(waves), 1)


# ---------------------------------------------------------------- Toy Model


def lognormal_kernel(mu=2.2, sigma=0.91, length_s=2.0):
    """The Toy Model response, a lognormal density in t / t_step (paper Section 2.3 and Section 3.2, O9).

    Evaluated at t = 1, 2, ... steps of 40 ms (t = 0 is 0). The length of 2 s is
    a standard choice: the kernel is near zero after 1 s (paper Section 2.3).
    """
    t = np.arange(1, int(round(length_s / DT)) + 1, dtype=float)
    k = np.exp(-(np.log(t) - mu) ** 2 / (2 * sigma ** 2)) / (t * sigma * np.sqrt(2 * np.pi))
    return np.concatenate([[0.0], k])


def toy_model(trans_iy, trans_ix, trans_t, valid, t_end, rng, rate_down=1.0, ratio=5.0, tau_up=0.2,
              mu=2.2, sigma=0.91, discard=1.0):
    """Simulate the Toy Model driven by experimental transition times (paper Sections 2.3, 3.2, 3.4; Table 1).

    Each valid pixel holds N ~ Normal(10, 2) neurons (rounded, at least 1). A
    pixel is Up for tau_up = 200 ms after each of its transition times; its
    neurons then fire as Poisson emitters at ratio x rate_down, otherwise at
    rate_down (spikes per neuron per second; the Down rate is not in the paper,
    O9). The summed spike count per 40 ms step is convolved with the lognormal
    kernel, the first second is discarded, the mean subtracted and each pixel
    normalized to its maximum (Section 3.2). Returns (signal (frames, ny, nx)
    with NaN outside, the first frame kept in the experimental time base).
    """
    n_steps = int(round(t_end / DT))
    ny, nx = valid.shape
    up = np.zeros((n_steps, ny, nx), bool)
    start = np.floor(trans_t / DT).astype(int)
    n_up = int(round(tau_up / DT))
    for j in range(n_up):
        s = start + j
        ok = (s >= 0) & (s < n_steps)
        up[s[ok], trans_iy[ok], trans_ix[ok]] = True
    n_neur = np.maximum(1, np.round(rng.normal(10, 2, size=(ny, nx)))).astype(int)
    lam = np.where(up, ratio * rate_down, rate_down) * DT * n_neur[None]
    counts = rng.poisson(lam).astype(float)
    k = lognormal_kernel(mu, sigma)
    conv = signal.lfilter(k, [1.0], counts, axis=0)
    first = int(round(discard / DT))
    sim = conv[first:]
    sim = sim - sim.mean(axis=0)
    sim = sim / sim.max(axis=0, keepdims=True)
    sim[:, ~valid] = np.nan
    return sim, first


def skew_kurt(x):
    from scipy import stats
    return float(stats.skew(x)), float(stats.kurtosis(x))


def morans_i(values, valid, rng, n_perm=1000):
    """Moran's I with rook (four nearest neighbour) weights and a one-sided permutation p-value, the share of
    n_perm random permutations of the pixel values with I at least as large, (1 + count) / (1 + n_perm)
    (claim sim-excitability-map-random)."""
    ny, nx = valid.shape
    idx = -np.ones((ny, nx), int)
    idx[valid] = np.arange(valid.sum())
    pairs = []
    for dy, dx in ((0, 1), (1, 0)):
        a = idx[: ny - dy, : nx - dx]
        b = idx[dy:, dx:]
        ok = (a >= 0) & (b >= 0)
        pairs.append(np.stack([a[ok], b[ok]], 1))
    pairs = np.concatenate(pairs)
    v = values[valid]

    def stat(z):
        z = z - z.mean()
        return len(z) / (2 * len(pairs)) * 2 * np.sum(z[pairs[:, 0]] * z[pairs[:, 1]]) / np.sum(z ** 2)

    i0 = stat(v)
    perm = np.array([stat(rng.permutation(v)) for _ in range(n_perm)])
    p = (1 + np.sum(perm >= i0)) / (n_perm + 1)
    return i0, p


# ---------------------------------------------------------------- one set, end to end

CROP_ROWS = 20  # assumption: the top 20 rows (medial, beyond the midline) are cut; see the notebook


def prepare_set(mouse, set_name, kg_id=KG_ID):
    """Load a set, crop, mask, and make macro-pixels. Returns a dict (the raw movie is not kept)."""
    movie, times, info = load_set(mouse, set_name, kg_id)
    full_mean = movie.mean(axis=0)
    x = movie[:, CROP_ROWS:, :]
    mask, level = hemisphere_mask(x)
    sig, valid = macro_pixels(x, mask, "any")
    _, valid4 = macro_pixels(x, mask, "all")
    return dict(mouse=mouse, set=set_name, times=times, info=info, full_mean=full_mean, mask=mask,
                level=level, sig=sig, valid=valid, valid4=valid4, n_frames=movie.shape[0])


def transitions(sig, valid, order=6, norm_first=False, zero_phase=False, absolute=False):
    """Filtered, normalized signal and its minima (pipeline steps 4 to 6).

    norm_first False is O2 reading a (normalize after the filter, Section 2.2);
    True is reading b (normalize, then filter, Section 3.1). absolute as in normalize.
    """
    if norm_first:
        clean = bandpass(normalize(sig, absolute), order, zero_phase=zero_phase)
    else:
        clean = normalize(bandpass(sig, order, zero_phase=zero_phase), absolute)
    iy, ix, t, a = minima(clean, valid)
    return dict(clean=clean, iy=iy, ix=ix, t=t, a=a, pix=iy * 1000 + ix)


def hunt(tr, valid, lag0, mode="global", min_lag=0.0):
    """Global waves of one set under one initial lag and one reading of the lag reduction."""
    n = int(valid.sum())
    if mode == "global":
        waves, lag, ngroups, n_bad = wavehunt(tr["t"], tr["pix"], n, lag0, min_lag=min_lag)
    else:
        waves, ngroups, n_bad = wavehunt_local(tr["t"], tr["pix"], n, lag0, min_lag=min_lag)
        lag = np.nan
    return dict(waves=waves, final_lag=lag, n_groups=ngroups, n_not_unique=n_bad)


def speeds(tr, waves, shape, d_mm=0.1):
    """Per-wave mean speed (mm/s), pixels used and pixels with zero gradient (O6)."""
    out = [wave_speed(tr["t"][w], tr["iy"][w], tr["ix"][w], shape, d_mm) for w in waves]
    return np.array(out, dtype=float).reshape(-1, 3)
