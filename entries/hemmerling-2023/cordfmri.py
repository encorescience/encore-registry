"""Loading, preprocessing, subject models and template mapping for OPENNEURO:ds004616 (snapshot 1.1.1).

Every step follows the Methods of Hemmerling et al. (2023), doi:10.1002/hbm.26458, as the claims file's shared
methods M1 to M6 give them. Where a number comes from elsewhere, the function that uses it says so:
"paper" names the section, "assumption" a choice the paper leaves open, "standard" a choice that cannot matter much.
Neptune, AFNI, FSL and MATLAB cannot be installed in a locked Python environment, so their steps are written here.
"""
import functools
import gzip
import io
import json
import time
from math import gamma

import nibabel as nib
import numba as nb
import numpy as np
import pandas as pd
import requests
from scipy import ndimage, signal

DATASET, TAG = "ds004616", "1.1.1"          # openneuro:ds004616/1.1.1
TR, N_VOL, FS = 2.0, 300, 100               # s, volumes, Hz (bold.json, image headers, physio.json)
AGENT = {"User-Agent": "python-requests"}
SUPPLEMENT = "https://pmc-oa-opendata.s3.amazonaws.com/PMC10619382.1/HBM-44-5567-s001.pdf"


# --- the archive ---------------------------------------------------------------------------------------------

@functools.cache
def files(tag=TAG):
    """{path: {url, size, id}} of one snapshot, from OpenNeuro's GraphQL API; each url is pinned to the snapshot."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": query}, headers=AGENT, timeout=120)
    r.raise_for_status()
    return {f["filename"]: {"url": f["urls"][0], "size": f["size"], "id": f["id"]}
            for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def read(path, tag=TAG):
    """The bytes of one file, held in memory; four tries, as the archive sometimes drops a connection."""
    for attempt in range(4):
        try:
            r = requests.get(files(tag)[path]["url"], headers=AGENT, timeout=180)
            r.raise_for_status()
            return gzip.decompress(r.content) if path.endswith(".gz") else r.content
        except (requests.RequestException, EOFError, OSError):
            if attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))


def image(path, tag=TAG):
    return nib.Nifti1Image.from_bytes(read(path, tag))


def sessions():
    return sorted({p[:13] for p in files() if p.endswith("_bold.nii.gz")})


def func(session, suffix):
    return f"{session}/func/{session.replace('/', '_')}_task-handgrasp_{suffix}"


def derived(kind, session, suffix):
    return f"derivatives/{kind}/{func(session, suffix)}"


def behaviour(session):
    """Events, physiological recordings, and the two deposited regressors of one scan."""
    table = lambda p: pd.read_csv(io.BytesIO(read(p)), sep="\t")
    physio = np.loadtxt(io.BytesIO(read(func(session, "physio.tsv.gz"))))
    names = json.loads(read(func(session, "physio.json")))["Columns"]
    return {"events": table(func(session, "events.tsv")), "physio": {n: physio[:, i] for i, n in enumerate(names)},
            "slice_timing": np.array(json.loads(read(func(session, "bold.json")))["SliceTiming"]),
            "ideal_file": np.loadtxt(io.BytesIO(read(derived("taskregressor", session, "desc-idealconv_regressor.txt")))),
            "pmvc_file": np.loadtxt(io.BytesIO(read(derived("taskregressor", session, "desc-pmvcconv_regressor.txt"))))}


def mvc_table():
    """Table S2 of the paper's supplement (MVC in lbs, two hands and two scans for the 26 participants in order), read
    from the copy in PubMed Central's open-access bucket. The dataset holds no MVC; see the link claim in the notebook."""
    import re

    import pypdf
    pdf = pypdf.PdfReader(io.BytesIO(requests.get(SUPPLEMENT, headers=AGENT, timeout=180).content))
    page = next(t for t in (p.extract_text() for p in pdf.pages) if "Table S2" in t)
    rows = [[float(x) for x in l.split()] for l in page.split("\n") if re.fullmatch(r"\s*\d+( [\d.]+){4}\s*", l)]
    people = sorted({s[:6] for s in sessions()})
    assert len(rows) == len(people) == 26
    return pd.DataFrame([{"session": f"{u}/ses-0{k + 1}", "right": r[2 + 2 * k], "left": r[1 + 2 * k]}
                         for u, r in zip(people, rows) for k in (0, 1)]).set_index("session")


# --- task regressors (M3) ------------------------------------------------------------------------------------

def _gamma_pdf(t, shape, rate=1.0):
    return np.where(t > 0, np.maximum(t, 1e-12) ** (shape - 1) * rate ** shape * np.exp(-rate * t) / gamma(shape), 0)


def hrf(kind="spm", dt=1 / FS):
    """Canonical double gamma of unit area (claims file, O1). spm: gammas of shape 6 and 16 s, ratio 1/6. fsl: the
    default of FSL's double-gamma (gammas of mean 6 and 16 s, sd 2.449 and 4 s, ratio 6). The two are the same curve to
    numerical precision, with its maximum at 5 s (6 s is the mean of the first gamma), so they are one test, not two."""
    t = np.arange(0, 32 + dt / 2, dt)
    if kind == "spm":
        h = _gamma_pdf(t, 6) - _gamma_pdf(t, 16) / 6
    else:
        g = lambda m, s: _gamma_pdf(t, (m / s) ** 2, m / s ** 2)
        h = g(6, 2.449) - g(16, 4) / 6
    return h / h.sum()


def convolve(x, kind="spm"):
    return signal.fftconvolve(x, hrf(kind))[:len(x)]


IDEAL_SECONDS = 14.0


def block(events, hand, seconds=None):
    """The binary block trace at 100 Hz: 1 from each visual cue (events.tsv onsets), for the event's 15 s or for the
    given number of seconds."""
    x = np.zeros(int(N_VOL * TR * FS))
    for onset, duration in events.loc[events.trial_type == hand, ["onset", "duration"]].to_numpy():
        x[int(round(onset * FS)):int(round((onset + (seconds or duration)) * FS))] = 1
    return x


def ideal_trace(events, hand, kind="spm", seconds=IDEAL_SECONDS):
    """The Ideal regressor at 100 Hz as the authors' deposited files have it: blocks of 14 s, convolved, and scaled to
    a range of 1. The paper describes grasps of 15 s; the files (right hand only) match 14 s with r > 0.9999 and 15 s
    with r = 0.993. The left hand, which has no file, is built by the same rule."""
    x = convolve(block(events, hand, seconds), kind)
    return x / np.ptp(x[::int(TR * FS)])


def grasp_level(force, events, hand):
    """Mean of the middle 10 s (2.5 to 12.5 s) of every grasp of one hand (Discussion, paragraph on %MVC)."""
    on = events.onset[events.trial_type == hand].to_numpy()
    return np.array([force[int(round((o + 2.5) * FS)):int(round((o + 12.5) * FS))].mean() for o in on])


# --- motion correction (M1) ----------------------------------------------------------------------------------

@nb.njit(cache=True, fastmath=True)
def _shift(img, dx, dy, out):
    """Shift one slice by (dx, dy) voxels with cubic (Catmull-Rom) interpolation, edges repeated."""
    nx, ny = img.shape
    ix, iy = int(np.floor(dx)), int(np.floor(dy))
    fx, fy = dx - ix, dy - iy
    wx = np.array([((-0.5 * fx + 1) * fx - 0.5) * fx, (1.5 * fx - 2.5) * fx * fx + 1, ((-1.5 * fx + 2) * fx + 0.5) * fx,
                   (0.5 * fx - 0.5) * fx * fx])
    wy = np.array([((-0.5 * fy + 1) * fy - 0.5) * fy, (1.5 * fy - 2.5) * fy * fy + 1, ((-1.5 * fy + 2) * fy + 0.5) * fy,
                   (0.5 * fy - 0.5) * fy * fy])
    for x in range(nx):
        for y in range(ny):
            s = 0.0
            for a in range(4):
                xx = min(max(x + ix + a - 1, 0), nx - 1)
                for b in range(4):
                    yy = min(max(y + iy + b - 1, 0), ny - 1)
                    s += wx[a] * wy[b] * img[xx, yy]
            out[x, y] = s


@nb.njit(cache=True, fastmath=True)
def _moco_slice(data, target, weight, n_iter):
    """Weighted least-squares in-plane translation of every volume of one slice to the target, by Gauss-Newton, with
    a free intensity scale; returns the shifts and the corrected slice."""
    nx, ny, nt = data.shape
    gx, gy = np.zeros((nx, ny)), np.zeros((nx, ny))
    for x in range(1, nx - 1):
        for y in range(1, ny - 1):
            gx[x, y] = (target[x + 1, y] - target[x - 1, y]) / 2
            gy[x, y] = (target[x, y + 1] - target[x, y - 1]) / 2
    a = b = c = tt = 0.0
    for x in range(nx):
        for y in range(ny):
            w = weight[x, y]
            a += w * gx[x, y] ** 2
            b += w * gx[x, y] * gy[x, y]
            c += w * gy[x, y] ** 2
            tt += w * target[x, y] ** 2
    det = a * c - b * b
    shifts, out = np.zeros((nt, 2)), np.empty_like(data)
    img, moved = np.empty((nx, ny)), np.empty((nx, ny))
    for t in range(nt):
        img[:] = data[:, :, t]
        dx = dy = 0.0
        for _ in range(n_iter):
            _shift(img, dx, dy, moved)
            it = 0.0
            for x in range(nx):
                for y in range(ny):
                    it += weight[x, y] * moved[x, y] * target[x, y]
            scale = it / tt
            ex = ey = 0.0
            for x in range(nx):
                for y in range(ny):
                    e = weight[x, y] * (moved[x, y] / scale - target[x, y])
                    ex += e * gx[x, y]
                    ey += e * gy[x, y]
            sx, sy = (c * ex - b * ey) / det, (a * ey - b * ex) / det
            dx, dy = min(max(dx - sx, -4.0), 4.0), min(max(dy - sy, -4.0), 4.0)
            if sx * sx + sy * sy < 1e-6:
                break
        shifts[t] = dx, dy
        _shift(img, dx, dy, moved)
        out[:, :, t] = moved
    return shifts, out


def motion_correct(data, notcord, n_iter=15):
    """Slicewise 2D translation to the temporal median, weighted by a Gaussian mask derived from the "not cord" mask
    (Motion correction). The width of Neptune's Gaussian is not in the paper. Assumption: centered on the mask, with a
    full width at half maximum equal to the mask's extent in each direction."""
    nx, ny, nz, nt = data.shape
    xx, yy = np.mgrid[:nx, :ny]
    shifts, out = np.zeros((nz, nt, 2)), np.empty_like(data)
    for z in range(nz):
        px, py = np.nonzero(notcord[:, :, z])
        if len(px) == 0:                       # a slice without mask takes the nearest slice's weight
            zz = np.flatnonzero(notcord.any((0, 1)))
            px, py = np.nonzero(notcord[:, :, zz[np.argmin(abs(zz - z))]])
        sx, sy = (np.ptp(px) + 1) / 2.3548, (np.ptp(py) + 1) / 2.3548
        w = np.exp(-(xx - px.mean()) ** 2 / (2 * sx ** 2) - (yy - py.mean()) ** 2 / (2 * sy ** 2))
        target = np.median(data[:, :, z], axis=-1).astype(np.float64)
        shifts[z], out[:, :, z] = _moco_slice(data[:, :, z].astype(np.float64), target, w, n_iter)
    return shifts, out


# --- nuisance regressors (M2) --------------------------------------------------------------------------------

def _bandpass(x, lo, hi, order=2):
    return signal.sosfiltfilt(signal.butter(order, (lo, hi), "bandpass", fs=FS, output="sos"), x)


def cardiac_peaks(x):
    """Pulse peaks by an automatic peak finder (the paper's were checked by hand, which cannot be repeated), and the
    pulse rate in Hz. The pulse wave has a second, smaller bump after each beat, so the rate is the one whose first
    three harmonics hold the most power (0.7 to 1.9 Hz), and a peak counts when its prominence is at least 0.35 of the
    upper quartile of all peaks' (standard choices; the notebook shows the intervals of every scan)."""
    f, p = signal.welch(_bandpass(x, 0.6, 8.0), FS, nperseg=4096, nfft=16384)
    rates, power = np.arange(0.7, 1.9, 0.005), np.log(p + 1e-12 * p.max())
    rate = rates[sum(np.interp(k * rates, f, power) for k in (1, 2, 3)).argmax()]
    peaks, prop = signal.find_peaks(_bandpass(x, 0.6, 3 * rate), distance=int(0.6 * FS / rate), prominence=0)
    peaks = peaks[prop["prominences"] > 0.35 * np.percentile(prop["prominences"], 75)]
    return peaks, FS / np.median(np.diff(peaks))


def cardiac_phase(peaks, times):
    """2 pi (t - t1)/(t2 - t1) between successive peaks (Glover et al., 2000), extended at the ends by the median
    interval. An interval of over 1.6 medians is a stretch where beats were missed (the sensor moved), and is
    filled with evenly spaced beats."""
    p = peaks / FS
    step = np.median(np.diff(p))
    p = np.concatenate([np.linspace(a, b, max(1, round((b - a) / step)) if b - a > 1.6 * step else 1, endpoint=False)
                        for a, b in zip(p[:-1], p[1:])] + [p[-1:]])
    head = np.arange(p[0] - step, -2 * step, -step)[::-1]
    tail = np.arange(p[-1] + step, times.max() + 2 * step, step)
    p = np.concatenate([head, p, tail])
    k = np.clip(np.searchsorted(p, times, side="right") - 1, 0, len(p) - 2)
    return 2 * np.pi * (times - p[k]) / (p[k + 1] - p[k])


def respiratory_phase(x, times):
    """Histogram-equalized phase of Glover et al. (2000): pi times the cumulative amplitude histogram (100 bins),
    signed by the slope of the belt trace."""
    y = signal.sosfiltfilt(signal.butter(2, 1.0, "lowpass", fs=FS, output="sos"), x)
    y = y - ndimage.uniform_filter1d(y, int(60 * FS), mode="nearest")     # slow drift of the belt, standard
    lo, hi = np.percentile(y, [0.5, 99.5])
    r = np.clip((y - lo) / (hi - lo), 0, 1)
    h, _ = np.histogram(r, bins=100, range=(0, 1))
    cum = np.cumsum(h) / h.sum()
    phase = np.pi * cum[np.minimum((r * 100).astype(int), 99)] * np.where(np.gradient(y) >= 0, 1, -1)
    return phase[np.clip(np.round(times * FS).astype(int), 0, len(y) - 1)]


def retroicor(phase, order=4):
    """Sine and cosine to order 4: eight regressors (the paper's count, eight respiratory and eight cardiac)."""
    return np.column_stack([f(k * phase) for k in range(1, order + 1) for f in (np.cos, np.sin)])


def end_tidal_co2(x):
    """End-tidal CO2: the peak of each breath, joined linearly and convolved with the canonical HRF."""
    y = ndimage.gaussian_filter1d(x, 0.1 * FS)
    peaks, _ = signal.find_peaks(y, distance=int(1.5 * FS), prominence=0.3 * (np.percentile(y, 95) - np.percentile(y, 5)))
    et = np.interp(np.arange(len(y)), peaks, y[peaks])
    et = np.concatenate([np.full(32 * FS, et[0]), et])        # a constant run-in so the start is not an edge
    return convolve(et)[32 * FS:][:: int(TR * FS)][:N_VOL], peaks


def disk(r):
    y, x = np.mgrid[-r:r + 1, -r:r + 1]
    return x ** 2 + y ** 2 <= r ** 2


def has_belt(x):
    """A belt trace that moves: the 1st to 99th percentile range after removing slow drift is over 0.005 units."""
    y = x - ndimage.uniform_filter1d(x, 60 * FS, mode="nearest")
    return np.ptp(np.percentile(y, [1, 99])) > 0.005


def nuisance(moco, shifts, notcord, cord, beh):
    """The 25 slicewise nuisance regressors of M2 (17 without belt data), as {slice: array (300, n)}."""
    ph = beh["physio"]
    co2, _ = end_tidal_co2(ph["CO2"])
    peaks, _ = cardiac_peaks(ph["cardiac"])
    belt = has_belt(ph["respiratory"])
    out = {}
    for z in np.flatnonzero(cord.any((0, 1))):
        times = np.arange(N_VOL) * TR + beh["slice_timing"][z]
        cols = [shifts[z], retroicor(cardiac_phase(peaks, times)), co2[:, None]]
        if belt:
            cols.append(retroicor(respiratory_phase(ph["respiratory"], times)))
        csf = moco[notcord[:, :, z] & ~cord[:, :, z], z]
        var = csf.var(1)
        cols.append(csf[var >= np.quantile(var, 0.8)].mean(0)[:, None])        # top 20% variance voxels
        ring = ndimage.binary_dilation(notcord[:, :, z], disk(18)) & ~notcord[:, :, z]   # 18 voxels
        y = moco[ring, z].astype(np.float64)
        y = y - y.mean(1, keepdims=True)
        _, vec = np.linalg.eigh(y.T @ y)                                       # PCA by eigenvalue decomposition
        cols.append(vec[:, ::-1][:, :5])
        x = np.column_stack(cols)
        out[z] = (x - x.mean(0)) / x.std(0)
    return out


# --- subject model (M4) --------------------------------------------------------------------------------------

@functools.cache
def highpass_matrix(cutoff=100.0, n=N_VOL):
    """FSL's high-pass: subtract a local straight-line fit with Gaussian weights, sigma = cutoff / (2 TR) volumes."""
    sigma = cutoff / (2 * TR)
    t = np.arange(n)
    h = np.zeros((n, n))
    for i in range(n):
        w = np.exp(-0.5 * ((t - i) / sigma) ** 2) * (abs(t - i) <= 3 * sigma)
        d = t - i
        s0, s1, s2 = w.sum(), (w * d).sum(), (w * d * d).sum()
        h[i] = w * (s2 - s1 * d) / (s0 * s2 - s1 ** 2)
    return np.eye(n) - h


NFFT = 1024


def fit_slice(y, tasks, nuis, mask2d, want_residual=False):
    """FEAT-like fit of one slice: high-pass of data and design, then FILM prewhitening (autocorrelation of the OLS
    residuals, Tukey taper at sqrt(300) = 17 lags, smoothed over the slice's cord with a 5 mm Gaussian, as FEAT's
    5 mm SUSAN step) and generalized least squares in the frequency domain.
    y: (voxels, 300). tasks: {model: (300, 2)}, right then left. Returns {model: betas (voxels, 2)} and, for the first
    model, the residual standard deviations (OLS without the filter, and filtered and whitened)."""
    H = highpass_matrix()
    yh = (y - y.mean(1, keepdims=True)) @ H.T
    betas, sd = {}, None
    where = np.argwhere(mask2d).astype(float)
    dist2 = ((where[:, None] - where[None]) ** 2).sum(-1)
    S = np.exp(-dist2 / (2 * (5 / 2.3548) ** 2))
    S /= S.sum(1, keepdims=True)
    M = int(round(np.sqrt(N_VOL)))
    taper = 0.5 * (1 + np.cos(np.pi * np.arange(M) / M))
    fy = np.fft.rfft(yh, NFFT)
    fold = np.r_[1, np.full(NFFT // 2 - 1, 2), 1]
    for name, task in tasks.items():
        x0 = np.column_stack([task - task.mean(0), nuis])
        x = H @ x0
        x = x - x.mean(0)
        q, _ = np.linalg.qr(x)
        r = yh - (yh @ q) @ q.T
        fr = np.fft.rfft(r, NFFT)
        ac = np.fft.irfft(abs(fr) ** 2, NFFT)[:, :M]
        ac = S @ (ac / ac[:, :1]) * taper
        full = np.zeros((len(ac), NFFT))
        full[:, :M] = ac
        full[:, -M + 1:] = ac[:, :0:-1]
        spectrum = np.maximum(np.fft.rfft(full).real, 0.02)
        w = fold / spectrum
        fx = np.fft.rfft(x, NFFT, axis=0)
        gram = (fx.conj()[:, :, None] * fx[:, None, :]).real
        xx = (w @ gram.reshape(len(fx), -1)).reshape(-1, x.shape[1], x.shape[1])
        xy = ((w * fy) @ fx.conj()).real
        b = np.linalg.solve(xx, xy[..., None])[..., 0]
        betas[name] = b[:, :2].astype(np.float32)
        if want_residual and sd is None:
            q0, _ = np.linalg.qr(np.column_stack([np.ones(N_VOL), x0]))
            ols = y - (y @ q0) @ q0.T
            e = yh - b @ x.T
            white = np.fft.irfft(np.fft.rfft(e, NFFT) / np.sqrt(spectrum), NFFT)[:, :N_VOL]
            sd = np.column_stack([ols.std(1), white.std(1)])
    return betas, sd


def blur_in_mask(data, mask, fwhm=2.0):
    """In-plane Gaussian smoothing (2 x 2 mm FWHM) inside the cord mask only (Spatial smoothing), by normalized
    convolution in place of 3dBlurInMask."""
    out = data.copy()
    for z in np.flatnonzero(mask.any((0, 1))):
        p = np.argwhere(mask[:, :, z]).astype(float)
        k = np.exp(-((p[:, None] - p[None]) ** 2).sum(-1) / (2 * (fwhm / 2.3548) ** 2))
        out[mask[:, :, z], z] = (k / k.sum(1, keepdims=True)) @ data[mask[:, :, z], z]
    return out


MODELS = ("ideal", "mvc", "unit_a", "unit_b", "unit_c", "ideal_15s", "ideal_fsl", "mvc_fsl")


def task_models(beh, mvc):
    """{model: (300, 2)} regressors, right then left, sampled at the TR. mvc: (right, left) in the units of the grip
    channels. unit_a, unit_b, unit_c are the three readings of "scaled to unit amplitude" (claim unit-mvc-dice);
    ideal_15s has the 15 s blocks of the paper's text; _fsl uses FSL's double gamma (O1, reading b)."""
    step = int(TR * FS)
    out = {k: np.zeros((N_VOL, 2)) for k in MODELS}
    for j, hand in enumerate(("right", "left")):
        force = np.abs(beh["physio"][f"{hand}_grip"]) / mvc[j]
        out["ideal"][:, j] = ideal_trace(beh["events"], hand)[::step]
        out["ideal_15s"][:, j] = ideal_trace(beh["events"], hand, seconds=15.0)[::step]
        out["ideal_fsl"][:, j] = ideal_trace(beh["events"], hand, "fsl")[::step]
        reg = convolve(force)[::step]
        out["mvc"][:, j] = reg
        out["mvc_fsl"][:, j] = convolve(force, "fsl")[::step]
        out["unit_a"][:, j] = reg / force.max()
        out["unit_b"][:, j] = reg / grasp_level(force, beh["events"], hand).mean()
        out["unit_c"][:, j] = reg / reg.max()
    return out


def scan(session, mvc):
    """One scan from raw data to subject-level maps in its own space (M1 to M4), unsmoothed and smoothed."""
    beh = behaviour(session)
    bold = image(func(session, "bold.nii.gz"))
    data = np.asarray(bold.dataobj, dtype=np.float32)
    notcord = np.asarray(image(derived("label", session, "desc-mocospine_mask.nii.gz")).dataobj) > 0.5
    cord = np.asarray(image(derived("label", session, "desc-spinalcord_mask.nii.gz")).dataobj) > 0.5
    shifts, moco = motion_correct(data, notcord)
    nuis = nuisance(moco, shifts, notcord, cord, beh)
    tasks = task_models(beh, mvc)
    smooth = blur_in_mask(moco, cord)
    raw_sd = data[cord].std(1)
    res = {"session": session, "affine": bold.affine, "cord": cord, "notcord_n": int(notcord.sum()),
           "shifts": shifts.astype(np.float32), "mean": moco.mean(-1).astype(np.float32),
           "cord_inside_notcord": float((cord & notcord).sum() / cord.sum()),
           "sd_raw": float(np.median(raw_sd)), "sd_moco": float(np.median(moco[cord].std(1))),
           "n_nuisance": next(iter(nuis.values())).shape[1], "maps": {}}
    n = cord.sum()
    index = np.zeros(cord.shape, int) - 1
    index[cord] = np.arange(n)
    maps = {(m, s): np.zeros((n, 2), np.float32) for m in tasks for s in (0, 1)}
    tsnr = np.zeros((n, 2), np.float32)
    for z, x in nuis.items():
        sel = cord[:, :, z]
        if sel.sum() < 2:
            continue
        i = index[sel, z]
        for s, d in ((0, moco), (1, smooth)):
            y = d[sel, z].astype(np.float64)
            b, sd = fit_slice(y, tasks, x, sel, want_residual=s == 0)
            for m in tasks:
                maps[m, s][i] = b[m]
            if s == 0:
                tsnr[i] = y.mean(1)[:, None] / sd
    res["maps"], res["tsnr"] = maps, tsnr
    res["task"] = {m: t.astype(np.float32) for m, t in tasks.items()}
    return res
