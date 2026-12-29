"""Loading and measures for dandiset 001790 (Bressan, Long, Jiang et al. 2026).

The dandiset holds one NWB file per session (one "dataset" of the paper: one
stimulation of one mouse). Each file holds the region-of-interest blood flow
index (BFI) time series of each recording period under
``processing/Timeseries<period>/BFI`` (Baseline, Stim, 0 Min, 30 Min and, in
some files, 24h), and registered maps of BFI and of the "Vascular Oscillation
Amplitude" (VOA) under ``processing/Maps``. The treatment is named only in
``session_description`` ("after 40Hz visual stimulation" for GENUS, "after 0Hz
visual stimulation" for Control).

Where each parameter comes from:

- Sampling rate, 10 Hz: Methods, "Laser speckle contrast imaging (LSCI)"; the
  timestamps step by 0.1 s in every file (checked in the notebook).
- 200 s segments of Baseline, 0 Min, 30 Min and 24h: the files hold 200 s
  (2000 to 2002 samples) per period, the length the Methods (Data processing)
  give for the segment "with minimal motion". They are used as deposited.
- Stim: the files hold the whole hour. Which 200 s the paper used is not said;
  the claims file names the readings (header, "Segment"): ``hour`` uses the
  whole series as deposited, ``thirds`` averages three 200 s segments taken
  from the first, middle and last 20 min (Results paragraph 4, Supplementary
  Figure S6). Within each 20 min third the paper's choice ("minimal motion")
  cannot be repeated without whisker video; the centre 200 s is a standard
  choice, and the first 200 s and the whole third are run as variants for
  figs6.
- Dark frames: short runs within the first 2 to 10 s of most Stim series, and
  at 36 s and 92 s in two, fall to near zero (camera frames without signal). The paper does not mention them.
  They are replaced by linear interpolation (``clean_dropouts``; samples below
  half the median), a standard choice; without it, a single run of zeros
  dominates the wavelet magnitude of the hour.
- CWT: Methods, Data processing, "MATLAB cwt; 10 voices per octave, analytical
  Morlet wavelet, L1 normalization", applied "after normalizing it by its mean".
  The analytic Morlet of MATLAB ('amor') has Fourier transform
  2 exp(-(s w - 6)^2 / 2) for w > 0; with L1 normalization a sinusoid of
  amplitude A gives magnitude A. The frequency grid follows MATLAB's defaults
  as far as they are documented (highest frequency where the wavelet at
  Nyquist falls to half its peak, lowest where two time standard deviations
  of the wavelet span the signal, 10 voices per octave), computed for a 200 s
  segment and used for every period so that spectra share one grid. MATLAB
  extends the signal symmetrically before the transform; here it is reflected
  by half its length at each end, a standard choice. Every sample is kept (no
  cone of influence), as the claims file's header says.
- VOP: Methods, Data processing: mean magnitude over 0.2 to 0.4 Hz gives the
  LFO time series; its mean is the scalar VOP. Normalization reading (a), the
  Methods: each series divided by its own mean; reading (b), the Results
  paragraph 4: divided by the Baseline mean of the session (claims file
  header, "VOP").
- Linear mixed-effects models: Methods, "Linear mixed-effects modeling", and
  the claims file's header: a random intercept per mouse, REML, t-tests on
  estimated marginal means (EMMs) with Satterthwaite degrees of freedom and
  Tukey adjustment for pairwise contrasts. ``RandomInterceptLMM`` implements
  REML for this model and the Satterthwaite approximation as lmerTest does it
  (gradient of the contrast's variance, and the inverse Hessian of the REML
  deviance in the variance parameters). EMMs average the Sex levels with
  equal weights and hold continuous covariates at their mean (emmeans
  defaults, the claims file's "standard choice").
- Model 2's covariate, days after craniotomy (Methods), is not in the
  dandiset. An assumption stands in for it: the age in days from the whole
  weeks and the session dates (``age_in_days``), which within a mouse moves
  day for day with days after craniotomy; the notebook also fits the other
  readings.
- Stim series interpolated from 2 Hz (Methods, LSCI) are found by
  ``linear_interp_fraction`` and used as deposited. ``to_2hz_and_back``
  applies the same processing to a 10 Hz series, for the sensitivity check.
"""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import remfile
from scipy import optimize, stats

DANDISET_ID = "001790"
VERSION = "0.260921.2038"
API = "https://api.dandiarchive.org/api"
FS = 10.0  # Hz, Methods (LSCI)
BAND = (0.2, 0.4)  # Hz, Methods (Data processing)
PERIODS = ["Baseline", "Stim", "0 Min", "30 Min", "24h"]
SEG_S = 200.0  # s, Methods (Data processing)


# ---------------------------------------------------------------- loading
def list_assets():
    """All assets of the pinned version, from the DANDI REST API."""
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{VERSION}/assets/?page_size=200"
    out = []
    while url:
        with urllib.request.urlopen(url) as r:
            page = json.load(r)
        out += page["results"]
        url = page.get("next")
    return sorted(out, key=lambda a: a["path"])


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def s3_url(asset_id):
    """The S3 address the archive's download endpoint redirects to."""
    opener = urllib.request.build_opener(_NoRedirect)
    try:
        with opener.open(f"{API}/assets/{asset_id}/download/") as r:
            return r.url
    except urllib.error.HTTPError as e:
        if e.code in (301, 302, 303, 307, 308):
            return e.headers["Location"]
        raise


def open_nwb(asset):
    """Stream one NWB file with remfile and h5py (no download to disk)."""
    return h5py.File(remfile.File(s3_url(asset["asset_id"])), "r")


def _str(x):
    x = x[()]
    if isinstance(x, np.ndarray):
        x = x.ravel()[0]
    return x.decode() if isinstance(x, bytes) else str(x)


def load_session(asset, maps=False):
    """Metadata and BFI time series of one session file."""
    with open_nwb(asset) as f:
        desc = _str(f["session_description"])
        d = {
            "path": asset["path"],
            "subject": _str(f["general/subject/subject_id"]),
            "subject_label": _str(f["general/subject/description"]),
            "sex": _str(f["general/subject/sex"]),
            "age": _str(f["general/subject/age"]),
            "start": _str(f["session_start_time"]),
            "session_description": desc,
            "treatment": "GENUS" if "40Hz" in desc else ("Control" if "0Hz" in desc else "?"),
            "series": {},
            "steps": {},
        }
        for k in f["processing"]:
            if k.startswith("Timeseries"):
                g = f[f"processing/{k}/BFI"]
                ts = g["timestamps"][()]
                d["series"][k[len("Timeseries"):].strip()] = g["data"][()].astype(float)
                d["steps"][k[len("Timeseries"):].strip()] = (float(ts[0]), float(np.median(np.diff(ts))), float(ts[-1]))
        d["map_times"] = f["processing/Maps/BFI/timestamps"][()]
        d["map_time_unit"] = f["processing/Maps/BFI/timestamps"].attrs.get("unit")
        if maps:
            d["map_BFI"] = f["processing/Maps/BFI/data"][()]
            d["map_VOA"] = f["processing/Maps/VOA/data"][()]
    d["age_weeks"] = int(d["age"].strip("PW"))
    d["date"] = d["start"][:10]
    return d


def load_all(maps=False, workers=4):
    assets = list_assets()
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda a: load_session(a, maps=maps), assets))


# ---------------------------------------------------------------- cleaning
def clean_dropouts(x, frac=0.5):
    """Replace near-zero frames (below ``frac`` x median) by linear interpolation.

    Standard choice for dark frames the paper does not mention (see module
    docstring). Returns the cleaned copy and the number of samples replaced.
    """
    x = np.asarray(x, float).copy()
    bad = x < frac * np.median(x)
    if bad.any():
        idx = np.arange(len(x))
        x[bad] = np.interp(idx[bad], idx[~bad], x[~bad])
    return x, int(bad.sum())


def linear_interp_fraction(x, factor=5):
    """Fraction of second differences that are exactly zero (to float precision).

    A series linearly interpolated by ``factor`` from a lower rate is straight
    between the low-rate samples (knots), so its second differences are zero
    except next to a knot. When the knots fall on the high-rate grid, one in
    ``factor`` is non-zero (fraction 0.8 for 2 to 10 Hz); when they fall
    between grid points, each knot bends two second differences, so two in
    ``factor`` are non-zero (fraction 0.6). The deposited Stim series show the
    second pattern (non-zero second differences in adjacent pairs, printed in
    the notebook). A series recorded at 10 Hz gives 0.0, so any threshold
    between, 0.5 here, separates the two.
    """
    d2 = np.abs(np.diff(np.asarray(x, float), 2))
    return float(np.mean(d2 < 1e-9 * np.mean(np.abs(x))))


def to_2hz_and_back(x, factor=5):
    """Keep every ``factor``-th sample and interpolate linearly back to the full rate.

    Mimics the deposit's 2 Hz Stim series (sampled at 2 Hz, interpolated to
    10 Hz, Methods, LSCI) on a series recorded at 10 Hz, to measure what the
    interpolation alone does to VOP. Samples past the last knot are held at
    its value.
    """
    x = np.asarray(x, float)
    idx = np.arange(len(x))
    knots = idx[::factor]
    return np.interp(idx, knots, x[knots])


def age_in_days(sessions):
    """Each session's age in days, from the age in whole weeks and the session dates.

    The files give the age as whole weeks (``P<n>W``) and the session date.
    Within a mouse the dates fix the differences exactly; the age at the
    first session is the middle of the interval that every session's whole
    weeks allow (age at session i in [7 w_i, 7 w_i + 6] days, read as weeks
    completed). Returns {path: days} and the width of the interval per mouse.
    Days after craniotomy, which Model 2 uses, are this less a constant per
    mouse (the craniotomy age), which the dandiset lacks.
    """
    import datetime as dt
    by = {}
    for s in sessions:
        by.setdefault(s["subject"], []).append(s)
    out, width = {}, {}
    for subj, ss in by.items():
        d0 = min(dt.date.fromisoformat(s["date"]) for s in ss)
        el = {s["path"]: (dt.date.fromisoformat(s["date"]) - d0).days for s in ss}
        lo = max(7 * s["age_weeks"] - el[s["path"]] for s in ss)
        hi = min(7 * s["age_weeks"] + 6 - el[s["path"]] for s in ss)
        if lo > hi:  # inconsistent weeks: fall back on the first session's
            first = min(ss, key=lambda s: s["date"])
            lo = hi = 7 * first["age_weeks"] + 3
        width[subj] = hi - lo
        for s in ss:
            out[s["path"]] = (lo + hi) / 2 + el[s["path"]]
    return out, width


def stim_segments(x, how="centre", fs=FS, seg_s=SEG_S):
    """Three 200 s segments from the first, middle and last 20 min of Stim.

    The thirds are 0 to 20, 20 to 40 and 40 to 60 min, cut at the series' end
    when it is shorter. ``how``: 'centre' (centre 200 s, standard choice),
    'first' (first 200 s of the third) or 'whole' (the whole third).
    """
    n = len(x)
    third = int(20 * 60 * fs)
    seg = int(seg_s * fs)
    out = []
    for i in range(3):
        a, b = i * third, min((i + 1) * third, n)
        if b - a < seg:
            out.append(None)
            continue
        if how == "whole":
            out.append(x[a:b])
        elif how == "first":
            out.append(x[a:a + seg])
        else:
            c = (a + b) // 2
            out.append(x[c - seg // 2:c + seg // 2])
    return out


# ---------------------------------------------------------------- wavelet
W0 = 6.0  # centre frequency of MATLAB's analytic Morlet ('amor')
SIGMA_T = 1 / np.sqrt(2)  # time standard deviation of 'amor' (in scale units)


def freq_grid(n=int(SEG_S * FS), fs=FS, voices=10):
    """MATLAB-like default frequency grid for 'amor' (see module docstring)."""
    s_min = (W0 + np.sqrt(2 * np.log(2))) / np.pi  # wavelet at Nyquist = half peak
    s_max = n / (2 * SIGMA_T * 2)  # two time SDs each side span the signal
    n_oct = np.log2(s_max / s_min)
    scales = s_min * 2 ** (np.arange(int(np.floor(n_oct * voices)) + 1) / voices)
    return W0 / (2 * np.pi * scales) * fs  # Hz, descending


FREQS = freq_grid()


def cwt_mag(x, freqs=FREQS, fs=FS):
    """|CWT| (analytic Morlet, L1 normalized) of ``x``; rows follow ``freqs``."""
    x = np.asarray(x, float)
    n = len(x)
    p = n // 2
    xe = np.concatenate([x[p - 1::-1], x, x[:-p - 1:-1]])  # symmetric extension
    m = len(xe)
    X = np.fft.fft(xe)
    w = 2 * np.pi * np.fft.fftfreq(m)  # rad / sample
    out = np.empty((len(freqs), n))
    for i, f in enumerate(freqs):
        s = W0 / (2 * np.pi * f / fs)
        psi = np.where(w > 0, 2 * np.exp(-0.5 * (s * w - W0) ** 2), 0.0)
        out[i] = np.abs(np.fft.ifft(X * psi))[p:p + n]
    return out


BAND_IDX = np.where((FREQS >= BAND[0]) & (FREQS <= BAND[1]))[0]


def lfo_series(x, norm_by=None):
    """LFO time series: mean |CWT| over 0.2 to 0.4 Hz of x / norm (Methods).

    ``norm_by`` None divides by the series' own mean (reading a); a number
    divides by it (reading b, the Baseline mean).
    """
    x = np.asarray(x, float)
    m = x.mean() if norm_by is None else norm_by
    return cwt_mag(x / m, FREQS[BAND_IDX]).mean(axis=0)


def vop(x, norm_by=None):
    """Scalar VOP: the mean of the LFO time series (Methods)."""
    return float(lfo_series(x, norm_by).mean())


def spectrum(x, norm_by=None):
    """CWT magnitude averaged over time (Figure 2D legend), on ``FREQS``."""
    x = np.asarray(x, float)
    m = x.mean() if norm_by is None else norm_by
    return cwt_mag(x / m).mean(axis=1)


# ---------------------------------------------------------------- mixed model
class RandomInterceptLMM:
    """y = X b + u_group + e, fitted by REML, with Satterthwaite t-tests.

    Variance parameters theta = (var_u, var_e). The Satterthwaite degrees of
    freedom of a contrast L b follow lmerTest: df = 2 (L C L')^2 / (g' A g),
    with C = (X' V^-1 X)^-1, g the gradient of L C L' in theta, and A = 2 H^-1
    where H is the Hessian of the REML deviance in theta.
    """

    def __init__(self, y, X, groups, names):
        self.y = np.asarray(y, float)
        self.X = np.asarray(X, float)
        self.names = list(names)
        g = np.asarray(groups)
        self.levels = sorted(set(g))
        self.idx = [np.where(g == lv)[0] for lv in self.levels]
        self.n, self.p = self.X.shape
        self._fit()

    def _parts(self, theta):
        vu, ve = theta
        XtVX = np.zeros((self.p, self.p))
        XtVy = np.zeros(self.p)
        logdet = 0.0
        for ix in self.idx:
            k = len(ix)
            Xi, yi = self.X[ix], self.y[ix]
            # V_i^-1 = (I - c J)/ve with c = vu/(ve + k vu)
            c = vu / (ve + k * vu)
            sx, sy = Xi.sum(0), yi.sum()
            XtVX += (Xi.T @ Xi - c * np.outer(sx, sx)) / ve
            XtVy += (Xi.T @ yi - c * sx * sy) / ve
            logdet += (k - 1) * np.log(ve) + np.log(ve + k * vu)
        return XtVX, XtVy, logdet

    def deviance(self, theta):
        vu, ve = theta
        if vu < 0 or ve <= 0:
            return np.inf
        XtVX, XtVy, logdet = self._parts(theta)
        b = np.linalg.solve(XtVX, XtVy)
        q = 0.0
        for ix in self.idx:
            k = len(ix)
            r = self.y[ix] - self.X[ix] @ b
            c = vu / (ve + k * vu)
            q += (r @ r - c * r.sum() ** 2) / ve
        return logdet + np.linalg.slogdet(XtVX)[1] + q

    def _fit(self):
        v0 = np.var(self.y)
        best = None
        for start in ([0.3 * v0, 0.7 * v0], [1e-3 * v0, v0], [0.7 * v0, 0.3 * v0]):
            r = optimize.minimize(lambda z: self.deviance([z[0] ** 2, np.exp(z[1])]),
                                  [np.sqrt(start[0]), np.log(start[1])], method="Nelder-Mead",
                                  options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 20000})
            if best is None or r.fun < best.fun:
                best = r
        self.theta = np.array([best.x[0] ** 2, np.exp(best.x[1])])
        self.singular = self.theta[0] < 1e-8 * self.theta[1]
        XtVX, XtVy, _ = self._parts(self.theta)
        self.cov = np.linalg.inv(XtVX)
        self.beta = self.cov @ XtVy
        # A = 2 H^-1, H the Hessian of the deviance in theta (numerical)
        h = 1e-4 * np.maximum(self.theta, 1e-6 * self.theta[1])
        H = np.zeros((2, 2))
        for i in range(2):
            for j in range(2):
                ei, ej = np.eye(2)[i] * h[i], np.eye(2)[j] * h[j]
                if self.singular and (i == 0 or j == 0):
                    continue
                H[i, j] = (self.deviance(self.theta + ei + ej) - self.deviance(self.theta + ei - ej)
                           - self.deviance(self.theta - ei + ej) + self.deviance(self.theta - ei - ej)) / (4 * h[i] * h[j])
        if self.singular:
            self.A = np.zeros((2, 2))
            self.A[1, 1] = 2 / H[1, 1]
        else:
            self.A = 2 * np.linalg.inv(H)
        self._h = h

    def _var_L(self, L, theta):
        XtVX, _, _ = self._parts(theta)
        C = np.linalg.inv(XtVX)
        return float(L @ C @ L)

    def test(self, L):
        """Estimate, SE, Satterthwaite df, t and two-sided p of L b."""
        L = np.asarray(L, float)
        est = float(L @ self.beta)
        v = float(L @ self.cov @ L)
        g = np.zeros(2)
        for i in range(2):
            if self.singular and i == 0:
                continue
            e = np.eye(2)[i] * self._h[i]
            g[i] = (self._var_L(L, self.theta + e) - self._var_L(L, self.theta - e)) / (2 * self._h[i])
        df = 2 * v ** 2 / float(g @ self.A @ g)
        se = np.sqrt(v)
        t = est / se
        p = 2 * stats.t.sf(abs(t), df)
        tcrit = stats.t.ppf(0.975, df)
        return {"estimate": est, "se": se, "df": df, "t": t, "p": p,
                "ci_low": est - tcrit * se, "ci_high": est + tcrit * se}

    def coef(self, name):
        L = np.zeros(self.p)
        L[self.names.index(name)] = 1
        return self.test(L)


def tukey_p(t, k, df):
    """Tukey-adjusted p of a pairwise t in a family of k means (as emmeans)."""
    if k <= 2:
        return float(2 * stats.t.sf(abs(t), df))
    return float(stats.studentized_range.sf(abs(t) * np.sqrt(2), k, df))


def design(rows, response, timepoints, covariate=None, treat_levels=("Control", "GENUS"),
           ref_time="0min", at=None):
    """Design matrix of y ~ Treatment * Timepoint [+ covariates] + Sex + (1|ID).

    Treatment coding with reference levels Control, ``ref_time`` and Female
    (Figure 3B legend). ``covariate`` is None, a column name, or a list of
    them. EMMs hold each covariate at its mean (emmeans default) unless
    ``at`` gives a value. Returns y, X, groups, names, and an EMM function.
    """
    covs = [] if not covariate else ([covariate] if isinstance(covariate, str) else list(covariate))
    at = at or {}
    times = [ref_time] + [t for t in timepoints if t != ref_time]
    names = ["Intercept", "GENUS"] + [f"T_{t}" for t in times[1:]] + [f"GENUS:T_{t}" for t in times[1:]]
    names += covs
    names.append("Male")
    cov_at = {c: at.get(c, np.mean([r[c] for r in rows])) for c in covs}
    y, X, g = [], [], []
    for r in rows:
        x = np.zeros(len(names))
        x[0] = 1
        gen = r["treatment"] == "GENUS"
        x[1] = gen
        if r["timepoint"] != ref_time:
            x[names.index(f"T_{r['timepoint']}")] = 1
            if gen:
                x[names.index(f"GENUS:T_{r['timepoint']}")] = 1
        for cv in covs:
            x[names.index(cv)] = r[cv]
        x[names.index("Male")] = r["sex"] == "M"
        y.append(r[response])
        X.append(x)
        g.append(r["subject"])

    def emm_L(treatment, timepoint):
        L = np.zeros(len(names))
        L[0] = 1
        gen = treatment == "GENUS"
        L[1] = gen
        if timepoint != ref_time:
            L[names.index(f"T_{timepoint}")] = 1
            if gen:
                L[names.index(f"GENUS:T_{timepoint}")] = 1
        for cv in covs:
            L[names.index(cv)] = cov_at[cv]
        L[names.index("Male")] = 0.5
        return L

    return np.array(y), np.array(X), np.array(g), names, emm_L


def fit_model(rows, response, timepoints, covariate=None, ref_time="0min", at=None):
    """Fit the model; return the fit, the EMM table and the pairwise contrasts.

    Pairwise contrasts carry three p-values: unadjusted, Tukey over all
    treatment-by-timepoint cells (reading a of the claims file), and Tukey
    within a treatment (over its timepoints) or within a timepoint (over the
    two treatments, where Tukey equals unadjusted), reading b. Tests of an EMM
    against zero carry the unadjusted p (reading i) and Bonferroni over the
    EMMs of the model (reading ii).
    """
    y, X, g, names, emm_L = design(rows, response, timepoints, covariate, ref_time=ref_time, at=at)
    m = RandomInterceptLMM(y, X, g, names)
    cells = [(tr, t) for tr in ("Control", "GENUS") for t in timepoints]
    emms = {}
    for c in cells:
        r = m.test(emm_L(*c))
        r["p_bonf"] = min(1.0, r["p"] * len(cells))
        emms[c] = r
    contrasts = {}
    for i, a in enumerate(cells):
        for b in cells[i + 1:]:
            r = m.test(emm_L(*b) - emm_L(*a))
            r["p_tukey_all"] = tukey_p(r["t"], len(cells), r["df"])
            if a[0] == b[0]:
                r["p_tukey_within"] = tukey_p(r["t"], len(timepoints), r["df"])
            elif a[1] == b[1]:
                r["p_tukey_within"] = tukey_p(r["t"], 2, r["df"])
            else:
                r["p_tukey_within"] = np.nan
            contrasts[(b, a)] = r  # b minus a
    return m, emms, contrasts
