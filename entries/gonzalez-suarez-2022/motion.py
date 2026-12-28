"""Loading dandiset 000296 and the toy Barlow-Levick models of Gonzalez-Suarez et al. (2022).

The dandiset holds one NWB file per imaging session, each with a single dF/F movie
(acquisition/TwoPhotonSeries) and no stimulus, ROI, trial or timestamp table. The survey
functions read each file's metadata and the shape of its movie, and one chunk of the movie to
find duplicate deposits; they never read a whole movie.

The toy model functions follow the paper's Methods, "Toy Barlow-Levick (BL) models (Figures 1
and S1)", whose parameters are cited where they are used. Where a parameter comes from
elsewhere it says so.
"""
import concurrent.futures
import hashlib

import h5py
import numpy as np
import remfile
import requests

DANDISET = "000296"
VERSION = "0.220805.1724"
API = "https://api.dandiarchive.org/api"


# ---------------------------------------------------------------- the dandiset

def list_assets():
    """Every asset of the pinned version, as returned by the DANDI API."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000&metadata=true"
    assets = []
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        page = r.json()
        assets += page["results"]
        url = page["next"]
    return assets


def s3_url(asset_id):
    """The S3 address the API redirects to (a HEAD on the signed address itself is refused)."""
    r = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=False, timeout=60)
    if r.status_code not in (301, 302, 307):
        raise RuntimeError(f"no redirect for asset {asset_id}: HTTP {r.status_code}")
    return r.headers["Location"]


def _str(v):
    if isinstance(v, bytes):
        return v.decode()
    if isinstance(v, np.ndarray):
        return ";".join(_str(x) for x in v.ravel())
    return v


def _scalar(f, key):
    return _str(f[key][()]) if key in f else None


def s3_of(asset):
    """The unsigned S3 address in the asset's metadata (contentUrl)."""
    urls = [u for u in asset["metadata"]["contentUrl"] if "s3.amazonaws.com" in u]
    if not urls:
        raise RuntimeError(f"no S3 address for {asset['path']}")
    return urls[0]


def survey_file(asset):
    """Metadata of one file, the shape of its movie, and a hash of the movie's first chunk.

    Raises on any failure to read: a file that cannot be read is an error, not a default.
    """
    with h5py.File(remfile.File(s3_of(asset)), "r") as f:
        groups = {}
        for g in ("acquisition", "processing", "stimulus/presentation", "stimulus/templates",
                  "intervals", "analysis", "scratch"):
            groups[g] = sorted(f[g].keys()) if g in f else None
        ts = f["acquisition/TwoPhotonSeries"]
        data = ts["data"]
        chunk = data.chunks
        # one chunk from the centre of the field of view (the image edges can be all zero)
        r0 = (data.shape[1] // 2 // chunk[1]) * chunk[1]
        c0 = (data.shape[2] // 2 // chunk[2]) * chunk[2]
        first = data[: chunk[0], r0:r0 + chunk[1], c0:c0 + chunk[2]]
        rec = dict(
            path=asset["path"],
            asset_id=asset["asset_id"],
            size=asset["size"],
            identifier=_scalar(f, "identifier"),
            description=_scalar(f, "general/subject/description"),
            subject_id=_scalar(f, "general/subject/subject_id"),
            sex=_scalar(f, "general/subject/sex"),
            species=_scalar(f, "general/subject/species"),
            age=_scalar(f, "general/subject/age"),
            genotype=_scalar(f, "general/subject/genotype"),
            location=_scalar(f, "general/optophysiology/imaging_plane/location"),
            indicator=_scalar(f, "general/optophysiology/imaging_plane/indicator"),
            imaging_rate=_scalar(f, "general/optophysiology/imaging_plane/imaging_rate"),
            session_description=_scalar(f, "session_description"),
            session_start_time=_scalar(f, "session_start_time"),
            n_frames=data.shape[0],
            frame_shape=tuple(data.shape[1:]),
            dtype=str(data.dtype),
            unit=_str(data.attrs.get("unit")),
            series_rate=float(ts["starting_time"].attrs["rate"]) if "starting_time" in ts else None,
            has_timestamps="timestamps" in ts,
            series_keys=";".join(sorted(ts.keys())),
            centre_chunk_hash=hashlib.sha1(np.ascontiguousarray(first).tobytes()).hexdigest(),
            centre_chunk_finite=float(np.isfinite(first).mean()),
            centre_chunk_mean=float(np.nanmean(first)),
            centre_chunk_sd=float(np.nanstd(first)),
        )
        for g, keys in groups.items():
            rec["group_" + g.replace("/", "_")] = None if keys is None else ";".join(keys)
        return rec


def survey(assets, workers=24):
    """survey_file over every asset, in parallel processes (h5py serialises threads; the work
    is network bound, and each process holds well under 300 MB)."""
    with concurrent.futures.ProcessPoolExecutor(workers) as ex:
        return list(ex.map(survey_file, assets, chunksize=4))


def mean_trace(asset, n_frames=None):
    """Spatial mean of the dF/F movie per frame, read chunk-row by chunk-row.

    Only used on single files, for the data check; it reads the whole movie once.
    """
    with h5py.File(remfile.File(s3_of(asset)), "r") as f:
        data = f["acquisition/TwoPhotonSeries/data"]
        n = data.shape[0] if n_frames is None else min(n_frames, data.shape[0])
        step = data.chunks[0]
        out = np.empty(n)
        for t0 in range(0, n, step):
            block = data[t0:min(n, t0 + step)]
            out[t0:t0 + block.shape[0]] = np.nanmean(block.reshape(block.shape[0], -1), axis=1)
        return out


# ---------------------------------------------------------------- toy BL models
# Methods, "Toy Barlow-Levick (BL) models": periodic delta stimulus with spatial period
# lambda = 30 degrees, two inputs 5 degrees apart, spatial filters delta or Gaussian with FWHM 5
# degrees and unit area; pure delay filters delta(t) and delta(t - tau); lowpass filters
# exp(-t/tau)/tau; response R(S_exc - A S_inh), R(x) = max(x, 0); A = 6 for Figure 1 and S1,
# 2 for Figure S7. The excitatory input is reached first by PD motion (Figure 1A), so for a
# velocity v (deg/s, positive PD) the inhibitory input sees each passing dt_arm = DPHI / v later
# (earlier for ND). The computation follows the paper's code (BLM/*.m at commit 100bb2f): the
# linear response over one temporal period P = LAMBDA/|v| is the periodic sum of the
# kernels, sum_k f_exc(t + kP) - A f_inh(t + kP - dt_arm), and the response is the time mean of
# its positive part over the period.
#
# Weight of a passing. The Methods give c(t, x) = C0 sum_n delta(x - n lambda - v t) with "C0 set
# to be 1 second"; a constant in seconds makes the stimulus dimensionless only if each passing
# is a unit-area impulse in time, which is what the code computes. That is the main reading
# (weight="unit"). Taken literally as a spatial delta, a passing filtered by a unit-area
# spatial filter has area 1/|v| in time; that reading (weight="spatial") multiplies every
# response at velocity v by 1/|v|, and is shown as a variant.

from scipy.special import erfc, erfcx

LAMBDA = 30.0      # deg, Methods
DPHI = 5.0         # deg, Methods
FWHM = 5.0         # deg, Methods (the code's sigmaSpace is this FWHM in units of 5 deg)
SIGMA = FWHM / (2 * np.sqrt(2 * np.log(2)))
DT = 5e-5          # s; numerical step (standard choice; the code uses 1e-5 s)
T_SPAN = 2.0       # s; the periodic sum covers at least this much kernel (the code sums 10
                   # periods on each side; 2 s is over 15 times the slowest time constant)


def lowpass(tau, sigma_t=0.0):
    """First-order lowpass exp(-t/tau)/tau, convolved with a unit-area Gaussian of sd sigma_t
    (the passing of a point through a Gaussian spatial filter), as in the code's gaussTail form."""
    if sigma_t == 0.0:
        return lambda t: np.where(t >= 0, np.exp(-np.clip(t, 0, None) / tau) / tau, 0.0)

    def f(t):
        # exponentially modified Gaussian, unit area; erfc(z) e^a = erfcx(z) e^(-t^2 / 2 sd^2)
        # for z > 0, which avoids overflow when the passing is slow
        t = np.asarray(t, float)
        z = (sigma_t / tau - t / sigma_t) / np.sqrt(2)
        out = np.empty_like(t)
        pos = z > 0
        out[pos] = 0.5 * erfcx(z[pos]) * np.exp(-t[pos] ** 2 / (2 * sigma_t ** 2)) / tau
        a = sigma_t ** 2 / (2 * tau ** 2) - t[~pos] / tau
        out[~pos] = 0.5 * erfc(z[~pos]) * np.exp(a) / tau
        return out
    return f


def delay(tau, sigma_t):
    """Pure delay delta(t - tau), seen through a Gaussian spatial filter (sd sigma_t in time)."""
    return lambda t: np.exp(-(t - tau) ** 2 / (2 * sigma_t ** 2)) / (sigma_t * np.sqrt(2 * np.pi))


def rise(p, tau1, tau2):
    """p (t/tau1^2) e^(-t/tau1) + (1 - p)(t/tau2^2) e^(-t/tau2) (Methods, Figure S7)."""
    def f(t):
        tt = np.clip(t, 0, None)
        return p * tt / tau1 ** 2 * np.exp(-tt / tau1) + (1 - p) * tt / tau2 ** 2 * np.exp(-tt / tau2)
    return f


def bl_mean_response(v, make_exc, make_inh, A, periodic=True, gaussian=False, weight="unit",
                     sigma_deg=SIGMA, n_periods=None):
    """Mean rectified response at velocity v (deg/s; v > 0 is PD).

    make_exc, make_inh: functions of sigma_t (the temporal sd of a passing through the spatial
    filter, 0 without one) returning the kernel as a function of t in seconds.
    periodic=False is the isolated point of Figure S1C-D: one passing, and the response is
    integrated over time (the time mean over any fixed window that holds the response, up to a
    constant common to all velocities).
    sigma_deg: sd of the Gaussian spatial filter. The code's spatial-filter script computes
    sV = sigmaSpace / |v| in seconds and uses it with times in ms, so its filter is 1000 times
    narrower than it states; sigma_deg = SIGMA / 1000 reproduces that.
    n_periods: periods summed on each side (the code's M = 10); None covers T_SPAN of kernel.
    """
    sigma_t = sigma_deg / abs(v) if gaussian else 0.0
    f_exc, f_inh = make_exc(sigma_t), make_inh(sigma_t)
    dt_arm = DPHI / v
    if periodic:
        P = LAMBDA / abs(v)
        t = np.arange(0, P, DT)
        M = int(np.ceil(T_SPAN / P)) + 1 if n_periods is None else n_periods
        lin = np.zeros_like(t)
        for k in range(-M, M + 1):
            lin += f_exc(t + k * P) - A * f_inh(t + k * P - dt_arm)
        r = np.maximum(lin, 0).mean()
    else:
        t = np.arange(-1.0, T_SPAN + 1.0, DT)
        lin = f_exc(t) - A * f_inh(t - dt_arm)
        r = np.maximum(lin, 0).sum() * DT
    return r / abs(v) if weight == "spatial" else r


def tuning(velocities, make_exc, make_inh, A, **kw):
    return np.array([bl_mean_response(v, make_exc, make_inh, A, **kw) for v in velocities])


def log_center_of_mass(v, r):
    """exp(sum R log v / sum R), negative R set to 0 (claims file, method T)."""
    r = np.clip(np.asarray(r, float), 0, None)
    return float(np.exp(np.sum(r * np.log(v)) / np.sum(r)))


def trough_velocity(v, r, rtol=1e-9):
    """Velocity of the smallest response. When several sampled velocities tie at the minimum
    (a run of exact zeros after rectification), the tie is broken by the centre of the first
    run of tied values (the run at the lowest velocities), and the run's bounds are returned
    too. This tie-break is a choice made here: the claim's criterion does not settle it."""
    r = np.asarray(r)
    tied = r <= r.min() + rtol * max(r.max(), 1e-300)
    idx = np.flatnonzero(tied)
    first_run = [idx[0]]
    for i in idx[1:]:
        if i == first_run[-1] + 1:
            first_run.append(i)
        else:
            break
    centre = v[first_run[len(first_run) // 2]] if len(first_run) % 2 else \
        0.5 * (v[first_run[len(first_run) // 2 - 1]] + v[first_run[len(first_run) // 2]])
    return float(centre), float(v[first_run[0]]), float(v[first_run[-1]]), int(len(idx))


# ---------------------------------------------------------------- circuit model (variant only)
# The circuit-model claims take, in their main reading, kernels extracted from the dataset, which
# cannot be extracted (no stimulus). As the claims file's variant, the model is run here on the
# averaged, already deconvolved kernels the paper's code ships (CircuitModel/filterData_*ms_
# deconv_20220206.mat at commit 100bb2f), following CircuitModel/*.m: Laguerre smoothing (5
# functions, alpha 0.2), pchip interpolation to 1/240 s over 1 s, unit l2 norm; Gaussian spatial
# filters FWHM 5.7 deg on a 0.5 deg grid; inputs 5 deg apart (Mi9 on the ND side, Mi4 and CT1 on
# the PD side); reversal potentials -30 (Mi9, Mi4, CT1) and +60 (Mi1, Tm3), g_leak 1; calcium the
# half-square of V_m; ON bars 5 deg wide, period 30 deg, contrast 1 on 0, for 5 s from rest; the
# response is the mean over time and space (SetModelParameters.m, MakeModelFilters.m,
# LoadAndUpsampleMeasuredTemporalFilters.m, ComputeSynapticModelResponseWithMeasuredFilters.m,
# MovingBars.m, GenerateMeasuredFilterMovingBarTimingFigures.m). These are outside inputs.

import io

from scipy.interpolate import PchipInterpolator

CODE_COMMIT = "100bb2f52cb9628477c3883e4b17774b0b244e67"
CODE_RAW = f"https://raw.githubusercontent.com/ClarkLabCode/TimingModels/{CODE_COMMIT}/CircuitModel/"
SIM_DT = 1 / 240      # s, Methods (Numerical methods)
SIM_DX = 0.5          # deg, Methods
BAR_WIDTH, BAR_PERIOD = 5.0, 30.0
SHIFT = int(np.floor(5 / SIM_DX))   # input spacing in samples, as the code computes it
V_CODE = 2.0 ** np.arange(3, 9.0001, 0.1)   # the code's velocities, deg/s


def load_code_kernels(tau_ms=250):
    """The averaged kernels of the paper's code, by name (Mi1, Tm3, Mi4, CT1, Mi9, Mi1_Slo, ...)."""
    r = requests.get(CODE_RAW + f"filterData_{tau_ms}ms_deconv_20220206.mat", timeout=60)
    r.raise_for_status()
    with h5py.File(io.BytesIO(r.content), "r") as f:
        names = ["".join(chr(c) for c in f[ref][()].ravel()) for ref in f["filterList"][()].ravel()]
        mat = f["filterMat"][()]
        t_sec = f["tSec"][()].ravel()
    return {n: mat[i] for i, n in enumerate(names)}, t_sec


def laguerre_basis(n, order=5, a=0.2):
    """Port of getLaguerrePolys.m (discrete Laguerre functions)."""
    L = np.zeros((n, order))
    x = np.zeros(n)
    x[0] = 1
    L[0, 0] = np.sqrt(1 - a) * x[0]
    for j in range(1, order):
        L[0, j] = np.sqrt(a) * L[0, j - 1]
    for t in range(1, n):
        L[t, 0] = np.sqrt(a) * L[t - 1, 0] + np.sqrt(1 - a) * x[t]
        for j in range(1, order):
            L[t, j] = np.sqrt(a) * L[t - 1, j] + np.sqrt(a) * L[t, j - 1] - L[t - 1, j - 1]
    return L


def prepare_kernel(raw, t_sec):
    """Laguerre projection, pchip interpolation to 1/240 s over [0, 1) s, unit l2 norm."""
    L = laguerre_basis(len(raw))
    smooth = L @ (L.T @ raw)
    t = np.arange(0, 1 - SIM_DT / 2, SIM_DT)
    k = PchipInterpolator(t_sec, smooth)(t)
    return k / np.linalg.norm(k)


def synthetic_kernel(tau, highpass=False, duration=5.0):
    """Second-order low- or highpass filter of the Methods (Synthetic filters), unit l2 norm.
    The code (MakeModelFilters.m) makes it as long as the simulation, 5 s."""
    t = np.arange(0, duration - SIM_DT / 2, SIM_DT)
    k = (tau - t) * np.exp(-t / tau) if highpass else t * np.exp(-t / tau)
    return k / np.linalg.norm(k)


def _blur_kernel(n):
    sigma = 5.7 / (2 * np.sqrt(2 * np.log(2)))
    x = (np.arange(n) - n // 2) * SIM_DX
    g = np.exp(-x ** 2 / (2 * sigma ** 2)) / np.sqrt(2 * np.pi * sigma ** 2) * SIM_DX
    return np.roll(g, -(n // 2))   # centred at index 0, for circular convolution


def circuit_response(v, kernels, gains, t_on=5.0):
    """Mean calcium response to ON bars moving at v deg/s (v > 0 is PD) over one spatial period.

    kernels: dict with Mi9, Mi1, Tm3, Mi4, CT1 arrays; gains: dict with the same keys.
    One spatial period (30 deg) on a circular grid gives the same mean as the code's 360 deg.
    """
    t = np.arange(0, t_on - SIM_DT / 2, SIM_DT)
    x = np.arange(0, BAR_PERIOD, SIM_DX)
    stim = (np.mod(abs(v) * t[:, None] - np.sign(v) * x[None, :], BAR_PERIOD) < BAR_WIDTH).astype(float)
    blur = np.real(np.fft.ifft(np.fft.fft(stim, axis=1) * np.fft.fft(_blur_kernel(len(x)))[None, :], axis=1))
    nt = len(t)
    m = 1 << int(np.ceil(np.log2(nt + max(len(k) for k in kernels.values()))))
    B = np.fft.rfft(blur, m, axis=0)

    def filt(k):
        return np.fft.irfft(B * np.fft.rfft(k, m)[:, None], m, axis=0)[:nt]

    r9 = np.roll(filt(kernels["Mi9"]), +SHIFT, axis=1)
    r1 = filt(kernels["Mi1"])
    r3 = filt(kernels["Tm3"])
    r4 = np.roll(filt(kernels["Mi4"]), -SHIFT, axis=1)
    rc = np.roll(filt(kernels["CT1"]), -SHIFT, axis=1)
    relu = lambda z: np.maximum(z, 0)
    g9, g1, g3 = gains["Mi9"] * relu(-r9), gains["Mi1"] * relu(r1), gains["Tm3"] * relu(r3)
    g4, gc = gains["Mi4"] * relu(r4), gains["CT1"] * relu(rc)
    num = -30 * g9 + 60 * (g1 + g3) - 30 * (g4 + gc)
    den = 1 + g9 + g1 + g3 + g4 + gc
    return float(np.mean(relu(num / den) ** 2))


def circuit_tuning(kernels, gains, velocities=V_CODE):
    pd_ = np.array([circuit_response(v, kernels, gains) for v in velocities])
    nd = np.array([circuit_response(-v, kernels, gains) for v in velocities])
    return pd_, nd


THREE_INPUT = dict(Mi9=0.3, Mi1=0.05, Tm3=0.05, Mi4=0.3, CT1=0.0)
CT1_DELAYED = dict(Mi9=0.3, Mi1=0.05, Tm3=0.05, Mi4=0.0, CT1=0.3)
PARALLEL = dict(Mi9=0.3, Mi1=0.05, Tm3=0.05, Mi4=0.15, CT1=0.15)
