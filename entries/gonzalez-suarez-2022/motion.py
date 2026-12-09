"""Loading DANDI:000296 and the models of Gonzalez-Suarez et al. (2022), Current Biology 32.

The dandiset holds one NWB file per fly, each with a single TwoPhotonSeries of
dF/F movies and the genotype as a text label. Files are streamed from the
archive with remfile and h5py; nothing is written to disk.

Model parameters are taken from the claims file (claims/gonzalez-suarez-2022.yaml,
methods B and M), which cites the paper's Methods and the code at
https://github.com/ClarkLabCode/TimingModels, commit
100bb2f52cb9628477c3883e4b17774b0b244e67. Each function says where its
parameters come from.
"""
from concurrent.futures import ThreadPoolExecutor
import time

import h5py
import numpy as np
import remfile
import requests

DANDISET = "000296"
VERSION = "0.220805.1724"
API = "https://api.dandiarchive.org/api"


def list_assets():
    """All assets of the pinned version, as dicts with path, size and asset_id."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        js = r.json()
        out += js["results"]
        url = js["next"]
    return out


def s3_url(asset_id):
    r = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=False, timeout=60)
    r.raise_for_status()
    return r.headers["Location"]


def open_nwb(asset_id):
    """Open one NWB file as a stream with h5py."""
    return h5py.File(remfile.File(s3_url(asset_id)), "r")


def _text(f, path):
    if path not in f:
        return None
    v = f[path][()]
    return v.decode() if isinstance(v, bytes) else v


def file_summary(asset):
    """What a file holds: its labels, the groups under every top-level container,
    the shape, unit and rate of each acquisition series, and a fingerprint of the
    movie. Reads metadata and one small block of the movie."""
    for attempt in range(4):
        try:
            f = open_nwb(asset["asset_id"])
            d = {"path": asset["path"], "size": asset["size"]}
            for key, path in [("identifier", "identifier"),
                              ("subject_description", "general/subject/description"),
                              ("location", "general/optophysiology/imaging_plane/location"),
                              ("indicator", "general/optophysiology/imaging_plane/indicator"),
                              ("imaging_rate", "general/optophysiology/imaging_plane/imaging_rate"),
                              ("session_start", "session_start_time"),
                              ("sex", "general/subject/sex")]:
                d[key] = _text(f, path)
            for top in ["acquisition", "stimulus/presentation", "stimulus/templates",
                        "processing", "intervals", "analysis", "scratch"]:
                d["in_" + top.replace("/", "_")] = sorted(f[top].keys()) if top in f else None
            d["series"] = []
            for k in f["acquisition"]:
                g = f["acquisition"][k]
                if "data" not in g:
                    continue
                d["series"].append({
                    "name": k,
                    "shape": list(g["data"].shape),
                    "dtype": str(g["data"].dtype),
                    "unit": g["data"].attrs.get("unit"),
                    "rate": float(g["starting_time"].attrs["rate"]) if "starting_time" in g else None,
                    "has_timestamps": "timestamps" in g,
                })
            # a fingerprint of the movie: the first 40 frames of a 16 x 16 patch at the
            # centre (about one HDF5 chunk); two files of one recording give the same numbers
            d_ = f["acquisition/TwoPhotonSeries/data"]
            r0, c0 = d_.shape[1] // 2 - 8, d_.shape[2] // 2 - 8
            blk = d_[:40, r0:r0 + 16, c0:c0 + 16]
            d["fp_mean"], d["fp_std"] = float(blk.mean()), float(blk.std())
            d["fp_min"], d["fp_max"] = float(blk.min()), float(blk.max())
            d["fp_integer"] = bool(np.all(blk == np.round(blk)))
            f.close()
            return d
        except Exception as e:  # network errors: retry, then report the file as failed
            err = repr(e)
            time.sleep(3)
    return {"path": asset["path"], "size": asset["size"], "error": err}


def survey(assets, threads=16):
    """file_summary for every asset, in parallel threads (the reads are network bound)."""
    with ThreadPoolExecutor(threads) as ex:
        return list(ex.map(file_summary, assets))


def read_block(asset_id, rows=(96, 160), cols=(32, 96)):
    """All frames of a spatial patch of one movie, as float32 (frames, rows, cols)."""
    f = open_nwb(asset_id)
    d = f["acquisition/TwoPhotonSeries/data"]
    blk = d[:, rows[0]:rows[1], cols[0]:cols[1]].astype(np.float32)
    f.close()
    return blk


def autocorrelation(trace):
    """Autocorrelation of a mean-subtracted trace, normalized to 1 at lag 0, each
    lag divided by its number of overlapping samples."""
    x = np.asarray(trace, float) - np.mean(trace)
    n = len(x)
    spec = np.fft.rfft(x, 2 * n)
    ac = np.fft.irfft(spec * np.conj(spec))[:n] / np.arange(n, 0, -1)
    return ac / ac[0]


# ---------------------------------------------------------------------------
# Toy Barlow-Levick models (claims file, method B; paper, Methods, "Toy
# Barlow-Levick (BL) models"). Velocities in deg/s, times in ms. Input spacing
# 5 deg and spatial period 30 deg (Methods). Positive velocity is the preferred
# direction: the point reaches the excitatory input first and the inhibitory
# input 5/v s later (as in BLM/BarlowLevickModelLowpassPeriodicBarResponses.m).
# ---------------------------------------------------------------------------
SPACING = 5.0
PERIOD = 30.0
SIGMA_SPACE = 5.0 / (2 * np.sqrt(2 * np.log(2)))   # Gaussian with FWHM 5 deg (Methods)
BL_VELOCITIES = np.arange(5.0, 500.0 + 1e-9, 5.0)  # code: vRange 1..100 units of 5 deg


def _grid(P, max_dt=0.05, min_n=4000):
    """Time samples over one period P (ms): at least 4000, at most 0.05 ms apart.
    A standard numerical choice; the code uses 0.01 ms."""
    n = int(max(min_n, np.ceil(P / max_dt)))
    return np.arange(n) * (P / n)


def exp_kernel(tau):
    """First-order lowpass kernel exp(-t/tau)/tau, zero for t < 0 (Methods)."""
    def f(t):
        t = np.asarray(t, float)
        return np.where(t >= 0, np.exp(-np.clip(t, 0, None) / tau) / tau, 0.0)
    return f


def gamma_mix_kernel(p, tau1, tau2):
    """p t/tau1^2 exp(-t/tau1) + (1-p) t/tau2^2 exp(-t/tau2), zero for t < 0
    (Methods, Toy BL models, for Figure S7)."""
    def f(t):
        t = np.clip(np.asarray(t, float), 0, None)
        return p * t / tau1 ** 2 * np.exp(-t / tau1) + (1 - p) * t / tau2 ** 2 * np.exp(-t / tau2)
    return f


def exgauss_kernel(tau, sigma_t):
    """The exponential kernel convolved with a unit-area Gaussian of width sigma_t
    (ms): the response of a lowpass input with a Gaussian spatial filter to one
    passing point. Same expression as the code's gaussTail form."""
    from scipy.special import log_ndtr

    def f(t):
        t = np.asarray(t, float)
        return np.exp(log_ndtr(t / sigma_t - sigma_t / tau) + sigma_t ** 2 / (2 * tau ** 2) - t / tau) / tau
    return f


def bl_mean_response(v, f_exc, f_inh, A, tau_max, M=None):
    """Mean of R(S_exc - A S_inh) over one temporal period, for a periodic train of
    points (period 30 deg) moving at v deg/s. f_exc and f_inh are each input's
    response to one passing point (per ms). M=None sums the train until the
    kernels have decayed, the Methods' infinite sum; an integer M sums
    k = -M..M, as the code does with M = 10."""
    P = PERIOD / abs(v) * 1000.0
    dT = SPACING / v * 1000.0
    t = _grid(P)
    if M is None:
        n_past = int(np.ceil(40 * tau_max / P)) + int(abs(dT) / P) + 3
        ks = range(-3, n_past + 1)
    else:
        ks = range(-M, M + 1)
    lin = np.zeros_like(t)
    for k in ks:
        lin += f_exc(t + k * P) - A * f_inh(t + k * P - dT)
    return float(np.mean(np.maximum(lin, 0.0)))


def bl_isolated_response(v, f_exc, f_inh, A, tau_max, per_passage=False):
    """Response to a single point moving at v deg/s: the time integral of the
    rectified response, which is the mean over any fixed window holding the whole
    response, up to a constant. per_passage=True divides it by the time the point
    takes to cross one spatial period (30 deg / v), the scale of the periodic model."""
    dT = SPACING / v * 1000.0
    t = np.arange(min(0.0, dT) - 50.0, max(0.0, dT) + 40 * tau_max, 0.02)
    lin = f_exc(t) - A * f_inh(t - dT)
    integral = float(np.sum(np.maximum(lin, 0.0)) * 0.02)
    return integral / (PERIOD / abs(v) * 1000.0) if per_passage else integral


def _gauss_space(x, sigma):
    return np.exp(-0.5 * (x / sigma) ** 2) / (np.sqrt(2 * np.pi) * sigma)


def pure_delay_mean_response(v, delay, A, sigma_space=SIGMA_SPACE):
    """Pure-delay BL model with Gaussian spatial filters (Figure 1B-D; Methods):
    S_exc(t) = sum_n G(v t - 30 n), S_inh(t) = sum_n G(v (t - delay) - 30 n - 5),
    with G a unit-area Gaussian in space; mean of R(S_exc - A S_inh) over a period.
    Times in ms."""
    P = PERIOD / abs(v) * 1000.0
    t = _grid(P)
    vs = v / 1000.0

    def comb(x):
        x = np.mod(x + PERIOD / 2, PERIOD) - PERIOD / 2
        return sum(_gauss_space(x - n * PERIOD, sigma_space) for n in range(-2, 3))

    lin = comb(vs * t) - A * comb(vs * (t - delay) - SPACING)
    return float(np.mean(np.maximum(lin, 0.0)))


def pure_delay_isolated_response(v, delay, A, sigma_space=SIGMA_SPACE):
    """As pure_delay_mean_response, for one point: the time integral of the rectified response."""
    vs = v / 1000.0
    width = 8 * sigma_space / abs(vs)
    dT = SPACING / vs
    t = np.linspace(min(0, dT) - width, max(0, dT) + delay + width, 40000)
    lin = _gauss_space(vs * t, sigma_space) - A * _gauss_space(vs * (t - delay) - SPACING, sigma_space)
    return float(np.sum(np.maximum(lin, 0.0)) * (t[1] - t[0]))


def log_center_of_mass(v, r):
    """Velocity at the log-velocity center of mass, exp(sum r log v / sum r), with
    negative r set to 0 (claims file, method T; used for the models as well)."""
    r = np.clip(np.asarray(r, float), 0, None)
    return float(np.exp(np.sum(r * np.log(v)) / np.sum(r)))


# ---------------------------------------------------------------------------
# Circuit model for T4 (claims file, method M; paper, Methods, "Circuit models
# for T4 neurons", "Synthetic filters", "Smoothing measured temporal filters";
# code CircuitModel/ at the commit above). Parameters are the defaults of
# SetModelParameters.m unless stated.
# ---------------------------------------------------------------------------
TIMING_REPO = ("https://raw.githubusercontent.com/ClarkLabCode/TimingModels/"
               "100bb2f52cb9628477c3883e4b17774b0b244e67/CircuitModel/")
DT = 1 / 240          # s (claims file, method M; code p.dt)
DX = 0.5              # deg (code p.dx)
X_EXTENT = 360.0      # deg (code p.xExtent)
T_ON = 5.0            # s of motion, all of it averaged (code p.tOn, p.tAv = 0)
FWHM_BLUR = 5.7       # deg (Methods)
PR_SPACING = 5.0      # deg (Methods, Delta)
E_EXC, E_INH = 60.0, -30.0   # code p.V2 and p.V1 = p.V3; the Methods give no values
MODEL_VELOCITIES = 2.0 ** np.arange(3, 9.0001, 0.1)   # code logV = 3:0.1:9


def load_filter_file(name="filterData_250ms_deconv_20220206.mat"):
    """The paper's averaged, deconvolved kernels from its code repository at the
    pinned commit, read into memory. Returns (dict name -> kernel at 30 Hz, dt in s)."""
    import io
    r = requests.get(TIMING_REPO + name, timeout=120)
    r.raise_for_status()
    with h5py.File(io.BytesIO(r.content), "r") as m:
        names = ["".join(chr(c) for c in m[ref][()].ravel()) for ref in m["filterList"][()].ravel()]
        mat = m["filterMat"][()]          # (filters, lags): MATLAB's lags x filters, transposed by HDF5
        dt = float(m["dtFilter"][()].ravel()[0])
    return {n: mat[i].astype(float) for i, n in enumerate(names)}, dt


def laguerre_functions(n, order=5, a=0.2):
    """Discrete Laguerre functions, ported from utils/getLaguerrePolys.m (five
    functions, alpha 0.2: Methods, Smoothing measured temporal filters)."""
    L = np.zeros((n, order))
    L[0, 0] = np.sqrt(1 - a)
    for j in range(1, order):
        L[0, j] = np.sqrt(a) * L[0, j - 1]
    for t in range(1, n):
        L[t, 0] = np.sqrt(a) * L[t - 1, 0]
        for j in range(1, order):
            L[t, j] = np.sqrt(a) * L[t - 1, j] + np.sqrt(a) * L[t, j - 1] - L[t - 1, j - 1]
    return L


def model_kernel(raw, dt_raw):
    """Smooth a measured, already deconvolved kernel by projection on five Laguerre
    functions, interpolate it to 1/240 s over 1 s with pchip and give it unit l2
    norm (utils/LoadAndUpsampleMeasuredTemporalFilters.m with the options of
    GenerateMeasuredFilterMovingBarTimingFigures.m: no second deconvolution, pchip)."""
    from scipy.interpolate import PchipInterpolator
    L = laguerre_functions(len(raw))
    smooth = L @ (L.T @ raw)
    t_raw = np.arange(len(raw)) * dt_raw
    t = np.arange(0, 1 - 1e-12, DT)
    f = PchipInterpolator(t_raw, smooth)(t)
    return f / np.linalg.norm(f)


def synthetic_kernel(tau, highpass):
    """Second-order lowpass f(t) = 2 tau^-3/2 t exp(-t/tau), or its derivative
    g(t) = 2 tau^-3/2 (tau - t) exp(-t/tau), at 1/240 s over 1 s, with unit l2
    norm (Methods, Synthetic filters; tau in s)."""
    t = np.arange(0, 1 - 1e-12, DT)
    f = 2 * tau ** -1.5 * ((tau - t) if highpass else t) * np.exp(-t / tau)
    return f / np.linalg.norm(f)


def _spatial_kernel():
    s = FWHM_BLUR / (2 * np.sqrt(2 * np.log(2)))
    x = np.arange(0, X_EXTENT, DX)
    xc = np.where(x >= X_EXTENT / 2, x - X_EXTENT, x)    # centred on 0, circular
    return np.exp(-xc ** 2 / (2 * s ** 2)) / np.sqrt(2 * np.pi * s ** 2) * DX


def _bars(v, sign):
    """Light 5 deg bars, period 30 deg, contrast 1 on 0 (code stimuli/MovingBars.m),
    moving toward +x (sign +1, PD) or -x (sign -1, ND). Array (time, space)."""
    t = np.arange(0, T_ON - 1e-12, DT)[:, None]
    x = np.arange(0, X_EXTENT, DX)[None, :]
    return (np.mod(v * t - sign * x, 30.0) < 5.0).astype(float)


def circuit_response(v, inputs, periodic_domain=True):
    """Mean calcium response of the T4 circuit model to light bars at v deg/s, in
    the PD and the ND. `inputs` is a list of (kernel, gain, offset, polarity, kind):
    offset -1 for the ND-side input (Mi9, read at x - 5 deg), 0 centred, +1 for
    PD-side inputs (Mi4, CT1, read at x + 5 deg); polarity +1 for ON inputs and -1
    for Mi9 (OFF); kind 'exc' or 'inh'. Each input is gain * R(polarity * kernel *
    blurred stimulus); V = sum(g E) / (1 + sum g); calcium = R(V)^2, averaged
    over the 5 s and over space
    (models/ComputeSynapticModelResponseWithMeasuredFilters.m)."""
    from scipy.signal import fftconvolve
    sk = np.fft.rfft(_spatial_kernel())
    shift = int(np.floor(PR_SPACING / DX))
    out = []
    for sign in (+1, -1):
        stim = _bars(v, sign)
        blur = np.fft.irfft(np.fft.rfft(stim, axis=1) * sk[None, :], n=stim.shape[1], axis=1)
        if periodic_domain:
            # The bars repeat every 30 deg and every operation is shift-invariant, so the
            # response repeats too: its spatial mean over 360 deg equals that over the
            # first 30 deg (60 samples). Exact, and twelve times faster.
            blur = blur[:, : int(30.0 / DX)]
        num = np.zeros_like(blur)
        den = np.ones_like(blur)
        for kernel, gain, offset, polarity, kind in inputs:
            if gain == 0:
                continue
            r = fftconvolve(blur, kernel[:, None], axes=0)[: blur.shape[0]]
            r = np.roll(r, -offset * shift, axis=1)
            g = gain * np.maximum(polarity * r, 0.0)
            num += g * (E_EXC if kind == "exc" else E_INH)
            den += g
        vm = num / den
        out.append(float(np.mean(np.maximum(vm, 0.0) ** 2)))
    return out


def circuit_tuning(inputs, velocities=MODEL_VELOCITIES, periodic_domain=True):
    """PD and ND tuning curves of the circuit model over the code's velocities."""
    r = np.array([circuit_response(v, inputs, periodic_domain) for v in velocities])
    return r[:, 0], r[:, 1]


def measured_inputs(k, mi1="Mi1", tm3="Tm3", mi4="Mi4", ct1="CT1", mi9="Mi9",
                    g_mi4=0.15, g_ct1=0.15, g_mi9=0.3, g_exc=0.1):
    """Inputs of the data-driven model from a dict of model kernels. The defaults are
    the parallel model (code gMi4 = gCT1 = 0.15, so g_inh = 0.3 (Mi9 + (Mi4 + CT1)/2));
    the three-input model is g_mi4=0.3, g_ct1=0 (Methods; claims file, method M).
    Mi1 and Tm3 each take g_exc / 2 (code gMi1 = gTm3 = 0.05)."""
    return [(k[mi9], g_mi9, -1, -1, "inh"),
            (k[mi1], g_exc / 2, 0, +1, "exc"),
            (k[tm3], g_exc / 2, 0, +1, "exc"),
            (k[mi4], g_mi4, +1, +1, "inh"),
            (k[ct1], g_ct1, +1, +1, "inh")]
