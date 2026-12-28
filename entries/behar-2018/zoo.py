"""Loading and HRV band analysis for PhysioNet physiozoo 1.0.0 (Behar et al. 2018).

Data. physiozoo version 1.0.0 (DOI 10.13026/p63q-hq95), and, for the human data
the paper's method is trained on, nsrdb version 1.0.0 (MIT-BIH Normal Sinus
Rhythm Database, DOI 10.13026/C2NK5R). Files are streamed from
https://physionet.org/files/<slug>/<version>/, read through its public S3
mirror physionet-open (https://physionet-open.s3.amazonaws.com/<slug>/<version>/),
because physionet.org did not accept connections from the runner. The paths
and versions are the same. Every file read whole is checked against the
version's SHA256SUMS.txt.

Where each parameter comes from:

- Moving average filter of 21 RR samples, 20% (human, rabbit, mouse) or 30%
  (dog): claims file, opening comment; paper, Materials and Methods,
  Processing the RR Intervals. The window is centred on the interval and
  includes it, truncated at the ends of a record: a standard choice that the
  claims file says can hardly change the outcome.
- f_max = 1 / (lower bound of the 95% RR interval of Table 1), resampling at
  2.2 f_max, Welch PSD on [0, f_max]: claims file, opening comment; paper,
  Power Spectral Density Analysis, paragraph 1.
- Non-overlapping windows of 300 s (human, dog, rabbit) or 180 s (mouse) from
  the start of the record, a record shorter than one window used whole, a
  trailing partial window dropped: claims file, supp-window-counts criterion;
  paper, Power Spectral Density Analysis, paragraph 2.
- PSD normalised by the total power, that is divided by its integral over
  [0, f_max] (the HRV definition of total power, in ms^2; the normalised PSD
  is then in 1/Hz): paper, Power Spectral Density Analysis, paragraph 3,
  "we normalized the PSD by the total power". Read here as the integral, an
  assumption stated in the attempt. Dividing by the sum of the bins is run
  as a second reading (`evaluate(norm="bin")`): it divides each window's PSD
  by nearly its integral over the frequency step df, so a threshold set on
  the human windows carries to mammal m as thr * df_human / df_m.
- Prominent peaks are local maxima of the normalised PSD above a minimal
  height threshold (paper, ibid.). Local maxima are found with
  scipy.signal.find_peaks, which does not count the end points; a standard
  choice.
- Welch settings: claims file readings (a) "matlab": 8 segments, 50% overlap,
  Hamming taper, nfft = max(256, next power of two) as MATLAB pwelch does by
  default; (b) "scipy": 256-sample segments, 50% overlap, Hann taper.
- Interpolation: claims file readings (a) cubic spline, (b) linear. No
  detrending is the reading; mean removal of each window is a variant.
- GMM: claims file readings (a) "em": EM on the pooled peak frequencies in Hz
  (sklearn GaussianMixture, 3 components, full EM with n_init=5 restarts,
  best likelihood kept, a standard choice). The peak frequencies lie on the
  PSD's frequency grid, so each is known only to within one step df; the
  covariance floor (reg_covar) is df^2 / 12, the variance of a value spread
  evenly over one bin (Sheppard's correction for grouped data), an
  assumption. With a floor near zero, EM put a zero-width component on the
  first non-zero bin, where the peaks pile up when the window mean is
  removed. (b) "hist": least-squares fit of
  three weighted Gaussians to the histogram counts, bins one PSD frequency
  step wide (the peaks lie on that grid, so it is the natural bin), started
  from the EM solution.
- Intersection of consecutive Gaussians between their means: claims file
  readings (a) weighted densities, (b) unweighted. f_HFup = mu_HF + 3 sd_HF
  (paper, Power Spectral Density Analysis, paragraph 3).
- Windows with fewer than 10 NN intervals give no PSD and are left out (a
  standard choice; it applies only to human windows inside long noise
  segments, and the count is reported).
- Noise segments: the paper excludes "large noise segments" (Materials and
  Methods, Mammal Databases). As a second reading for the animals, windows
  that overlap a segment of quality class "C" are left out
  (`mammal_psds(skip=...)`); the class is not defined in the dataset.
- Band power: the integral of the PSD, linearly interpolated, from the lower
  to the upper cutoff, edges included, so that a band narrower than one
  frequency step still has its power (a standard choice).
- Threshold grid: 61 values from 1e-4 to 100 per Hz, 10 per decade, wide
  enough that neither threshold rule picks a value at its edge (checked in
  the notebook). Around the best grid point of each rule, 21 more thresholds
  between its neighbours are tried, as the readings ask for the threshold
  that comes closest (claims file, opening comment); the human cutoffs jump
  between neighbouring grid points.
"""

import hashlib
import io
import warnings
import zlib

import fsspec
import numpy as np
import pandas as pd
import wfdb
from scipy import interpolate, optimize, signal
from sklearn.mixture import GaussianMixture

warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=DeprecationWarning)

PAPER = "behar-2018"
ZOO = "physiozoo/1.0.0"          # PHYSIONET:physiozoo, version 1.0.0, DOI 10.13026/p63q-hq95
NSR = "nsrdb/1.0.0"              # PHYSIONET:nsrdb, version 1.0.0, DOI 10.13026/C2NK5R
MIRROR = "https://physionet-open.s3.amazonaws.com/"
# SHA-256 of physiozoo 1.0.0 SHA256SUMS.txt, as the registry's target list records it.
ZOO_SUMS_SHA256 = "12640b72eedb9070eb6c1f47a4b59dbaa9e4e5339d3f0e6eeaf77262a956a4ec"

wfdb.set_db_index_url(MIRROR)

# Table 1 of the paper: lower bound of the 95% RR interval (ms), which sets f_max.
RR_LOW_MS = {"human": 359, "dog": 360, "rabbit": 210, "mouse": 87}
FILTER_THR = {"human": 0.2, "dog": 0.3, "rabbit": 0.2, "mouse": 0.2}
WINDOW_S = {"human": 300, "dog": 300, "rabbit": 300, "mouse": 180}
VLF_LOW = {"human": 1 / 300, "dog": 1 / 300, "rabbit": 1 / 300, "mouse": 1 / 180}
MAMMALS = ["human", "dog", "rabbit", "mouse"]


def seed(claim, k=0):
    """Seed of a claim's k-th generator (docs/protocol.md, step 3)."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + k


def fmax(mammal):
    return 1000.0 / RR_LOW_MS[mammal]


# ---------------------------------------------------------------- reading

def read_bytes(slug_version, path):
    with fsspec.open(MIRROR + slug_version + "/" + path, "rb", block_size=2**20) as f:
        return f.read()


def sums(slug_version):
    """The version's SHA256SUMS.txt as {path: sha256}, and the file's own SHA-256."""
    raw = read_bytes(slug_version, "SHA256SUMS.txt")
    table = {}
    for line in raw.decode().splitlines():
        if line.strip():
            h, p = line.split(None, 1)
            table[p.strip()] = h
    return table, hashlib.sha256(raw).hexdigest()


def checked(slug_version, path, table, log):
    """Read a file whole, check its SHA-256 against the list, and log it."""
    raw = read_bytes(slug_version, path)
    h = hashlib.sha256(raw).hexdigest()
    if table.get(path) != h:
        raise ValueError(f"SHA-256 mismatch for {slug_version}/{path}")
    log.append((slug_version, path, h))
    return raw


def zoo_records(table, log):
    """The physiozoo WFDB records, from RECORDS, as a DataFrame."""
    names = checked(ZOO, "RECORDS", table, log).decode().split()
    rows = []
    for r in names:
        d, name = r.rsplit("/", 1)
        rows.append(dict(path=r, dir=d, record=name, mammal=d.split("/")[1],
                         animal=name.split("_part")[0]))
    return pd.DataFrame(rows)


def read_quality(raw):
    """Parse a Data_Quality_Annotations file into a list of (begin_s, end_s, class)."""
    txt = raw.decode()
    out = []
    for line in txt.split("Class", 1)[1].strip().splitlines():
        p = line.split()
        if len(p) == 3:
            out.append((float(p[0]), float(p[1]), p[2]))
    return out


def load_zoo_record(row, table, log):
    """Header, beat times (s) and quality segments of one physiozoo record."""
    d, name = row["dir"], row["record"]
    checked(ZOO, f"{d}/{name}.hea", table, log)
    checked(ZOO, f"{d}/{name}.qrs", table, log)
    h = wfdb.rdheader(name, pn_dir=f"{ZOO}/{d}")
    a = wfdb.rdann(name, "qrs", pn_dir=f"{ZOO}/{d}")
    qpath = f"{d}/Data_Quality_Annotations_{name}.txt"
    q = read_quality(checked(ZOO, qpath, table, log)) if qpath in table else []
    return dict(fs=h.fs, n=h.sig_len, duration=h.sig_len / h.fs, comments=h.comments,
                units=h.units, sig_name=h.sig_name, beats=a.sample / h.fs,
                symbols=np.array(a.symbol), quality=q)


BEAT_SYMBOLS = set("NLRBAaJSVrFejnE/fQ?")


def load_nsr_record(name, table, log):
    """Header and beat annotations (all beat types, WFDB convention) of one nsrdb record."""
    checked(NSR, f"{name}.hea", table, log)
    checked(NSR, f"{name}.atr", table, log)
    h = wfdb.rdheader(name, pn_dir=NSR)
    a = wfdb.rdann(name, "atr", pn_dir=NSR)
    sym = np.array(a.symbol)
    keep = np.isin(sym, list(BEAT_SYMBOLS))
    return dict(fs=h.fs, n=h.sig_len, duration=h.sig_len / h.fs, beats=a.sample[keep] / h.fs,
                symbols=sym[keep], all_symbols=sym)


# ---------------------------------------------------------------- RR and NN

def nn_filter(rr, thr, win=21):
    """Keep RR intervals within thr of the centred moving average of `win` intervals."""
    rr = np.asarray(rr, float)
    k = win // 2
    c = np.concatenate([[0.0], np.cumsum(rr)])
    i = np.arange(len(rr))
    lo = np.maximum(i - k, 0)
    hi = np.minimum(i + k + 1, len(rr))
    avg = (c[hi] - c[lo]) / (hi - lo)
    return np.abs(rr - avg) <= thr * avg


def rr_nn(beats, thr, exclude=None):
    """RR intervals (s), their end times, and the NN mask. `exclude` is a list of
    (begin, end) segments; an interval overlapping one is dropped (a variant)."""
    rr = np.diff(beats)
    t = beats[1:]
    ok = np.ones(len(rr), bool)
    if exclude:
        for b, e in exclude:
            ok &= ~((beats[1:] > b) & (beats[:-1] < e))
    rr, t = rr[ok], t[ok]
    return rr, t, nn_filter(rr, thr)


def windows(duration, wlen):
    """Non-overlapping windows from 0; a record shorter than one window is used whole."""
    n = int(duration // wlen)
    if n == 0:
        return [(0.0, duration)]
    return [(k * wlen, (k + 1) * wlen) for k in range(n)]


# ---------------------------------------------------------------- PSD

def welch_psd(x, fs, welch="matlab", wlen=300.0):
    x = np.asarray(x, float)
    if welch == "matlab":
        nseg = int(np.floor(len(x) / 4.5))
        nfft = max(256, int(2 ** np.ceil(np.log2(nseg))))
        f, p = signal.welch(x, fs=fs, window="hamming", nperseg=nseg, noverlap=nseg // 2,
                            nfft=nfft, detrend=False, scaling="density")
    elif welch == "fine":
        nseg = int(np.floor(len(x) / 4.5))
        nfft = max(nseg, int(round(fs * wlen)))
        f, p = signal.welch(x, fs=fs, window="hamming", nperseg=nseg, noverlap=nseg // 2,
                            nfft=nfft, detrend=False, scaling="density")
    else:
        nseg = min(256, len(x))
        f, p = signal.welch(x, fs=fs, window="hann", nperseg=nseg, noverlap=nseg // 2,
                            detrend=False, scaling="density")
    return f, p


def window_psd(t, nn, w0, w1, f_max, welch="matlab", interp="cubic", detrend=False):
    """Normalised PSD (1/Hz) of the NN series in [w0, w1), resampled at 2.2 f_max."""
    m = (t >= w0) & (t < w1)
    if m.sum() < 10:
        return None
    tt, yy = t[m], nn[m] * 1000.0      # ms
    fs = 2.2 * f_max
    grid = np.arange(tt[0], tt[-1], 1.0 / fs)
    if len(grid) < 16:
        return None
    if interp == "cubic":
        y = interpolate.CubicSpline(tt, yy)(grid)
    else:
        y = np.interp(grid, tt, yy)
    if detrend:
        y = y - y.mean()
    f, p = welch_psd(y, fs, welch, w1 - w0)
    keep = f <= f_max + 1e-12
    f, p = f[keep], p[keep]
    total = np.trapezoid(p, f)
    return f, p / total, np.mean(60.0 / (nn[m]))


def mammal_psds(recs, mammal, welch="matlab", interp="cubic", detrend=False, skip=None):
    """PSDs of every window of every record of a mammal. `recs` maps record name to
    (rr, t, nn_mask, duration). `skip` maps record name to (begin, end) segments; a
    window that overlaps one is left out and counted as dropped."""
    out = []
    fm = fmax(mammal)
    dropped = 0
    for name, (rr, t, ok, dur) in recs.items():
        for w0, w1 in windows(dur, WINDOW_S[mammal]):
            if skip and any(b < w1 and e > w0 for b, e in skip.get(name, [])):
                dropped += 1
                continue
            r = window_psd(t[ok], rr[ok], w0, w1, fm, welch, interp, detrend)
            if r is None:
                dropped += 1
                continue
            out.append(dict(record=name, w0=w0, w1=w1, f=r[0], p=r[1], hr=r[2]))
    return out, dropped


_LM = {}


def local_maxima(psds):
    """Every local maximum of every window (scipy.signal.find_peaks without a height):
    frequencies, normalised heights and window indices. Cached per list of PSDs."""
    key = id(psds)
    if key not in _LM or _LM[key][0] is not psds:
        fr, hh, wi = [], [], []
        for k, w in enumerate(psds):
            idx, _ = signal.find_peaks(w["p"])
            fr.append(w["f"][idx])
            hh.append(w["p"][idx])
            wi.append(np.full(len(idx), k))
        if fr:
            _LM[key] = (psds, np.concatenate(fr), np.concatenate(hh), np.concatenate(wi))
        else:
            _LM[key] = (psds, np.array([]), np.array([]), np.array([], int))
    return _LM[key][1:]


def peaks(psds, thr):
    """Frequencies of the prominent peaks (local maxima with normalised height >= thr,
    as find_peaks(height=thr)) of all windows, with the window index."""
    fr, hh, wi = local_maxima(psds)
    keep = hh >= thr
    return fr[keep], wi[keep]


# ---------------------------------------------------------------- GMM

def gauss(x, m, s):
    return np.exp(-0.5 * ((x - m) / s) ** 2) / (s * np.sqrt(2 * np.pi))


def fit_gmm(x, method="em", seed_=0, df=None, reg=None):
    """Three-component fit; returns weights, means, sds ordered by mean. The covariance
    floor is df^2 / 12 (see the module docstring) unless `reg` is given."""
    x = np.asarray(x, float)
    reg = df ** 2 / 12 if reg is None else reg
    g = GaussianMixture(3, n_init=5, random_state=seed_, reg_covar=reg).fit(x[:, None])
    w, m, s = g.weights_, g.means_.ravel(), np.sqrt(g.covariances_.ravel())
    o = np.argsort(m)
    w, m, s = w[o], m[o], s[o]
    if method == "hist":
        edges = np.arange(0, x.max() + 2 * df, df) - df / 2
        cnt, edges = np.histogram(x, edges)
        cen = 0.5 * (edges[1:] + edges[:-1])
        n = len(x) * df

        def model(z, w1, m1, s1, w2, m2, s2, w3, m3, s3):
            return n * (w1 * gauss(z, m1, s1) + w2 * gauss(z, m2, s2) + w3 * gauss(z, m3, s3))
        p0 = np.ravel(np.column_stack([w, m, np.maximum(s, df / 2)]))
        lo = np.ravel([[0, 0, df / 4]] * 3)
        hi = np.ravel([[np.inf, np.inf, np.inf]] * 3)
        try:
            p, _ = optimize.curve_fit(model, cen, cnt, p0=p0, bounds=(lo, hi), maxfev=20000)
            p = p.reshape(3, 3)
            o = np.argsort(p[:, 1])
            p = p[o]
            w, m, s = p[:, 0] / p[:, 0].sum(), p[:, 1], p[:, 2]
        except (RuntimeError, ValueError):
            return None
    return w, m, s


def crossing(w1, m1, s1, w2, m2, s2, weighted=True):
    """Where the two (weighted) Gaussian densities cross between their means."""
    if not weighted:
        w1 = w2 = 1.0
    f = lambda z: w1 * gauss(z, m1, s1) - w2 * gauss(z, m2, s2)
    a, b = m1, m2
    if f(a) * f(b) > 0:
        # no crossing between the means: take the point where the difference is smallest
        z = np.linspace(a, b, 2001)
        return z[np.argmin(np.abs(f(z)))]
    return optimize.brentq(f, a, b)


def bands(fit, weighted=True):
    w, m, s = fit
    c1 = crossing(w[0], m[0], s[0], w[1], m[1], s[1], weighted)
    c2 = crossing(w[1], m[1], s[1], w[2], m[2], s[2], weighted)
    return c1, c2, m[2] + 3 * s[2]


def stacked(psds):
    """The PSDs grouped by frequency grid: a list of (f, P, window indices), P one row
    per window. Cached on the list."""
    key = ("stack", id(psds))
    if key not in _LM or _LM[key][0] is not psds:
        groups = {}
        for k, w in enumerate(psds):
            groups.setdefault(len(w["f"]), []).append(k)
        out = [(psds[ix[0]]["f"], np.array([psds[i]["p"] for i in ix]), np.array(ix))
               for ix in groups.values()]
        _LM[key] = (psds, out)
    return _LM[key][1]


def stacked_maxima(psds):
    """As stacked, with a boolean matrix marking the local maxima of each row
    (those of local_maxima)."""
    key = ("lm", id(psds))
    if key not in _LM or _LM[key][0] is not psds:
        fr, hh, wi = local_maxima(psds)
        out = []
        for f, P, ix in stacked(psds):
            M = np.zeros(P.shape, bool)
            row = np.full(len(psds), -1)
            row[ix] = np.arange(len(ix))
            sel = row[wi] >= 0
            M[row[wi[sel]], np.searchsorted(f, fr[sel])] = True
            out.append((f, P, ix, M))
        _LM[key] = (psds, out)
    return _LM[key][1]


def _band(f, P, a, b):
    """Integral of the linearly interpolated PSD over [a, b], per row of P."""
    P = np.atleast_2d(P)
    a, b = max(a, f[0]), min(b, f[-1])
    if b <= a:
        return np.zeros(len(P))
    inner = (f > a) & (f < b)

    def at(x):
        i = int(np.clip(np.searchsorted(f, x) - 1, 0, len(f) - 2))
        u = (x - f[i]) / (f[i + 1] - f[i])
        return P[:, i] * (1 - u) + P[:, i + 1] * u
    xs = np.concatenate([[a], f[inner], [b]])
    Y = np.column_stack([at(a), P[:, inner], at(b)])
    return np.trapezoid(Y, xs, axis=1)


def band_power_ratio(psds, lo_hi, total="all"):
    """Per window, each band's power over the total power: over [0, f_max] ("all")
    or over [VLF lower bound, f_HFup] ("bands")."""
    out = np.full((len(psds), len(lo_hi)), np.nan)
    for f, P, ix in stacked(psds):
        tot = np.trapezoid(P, f, axis=1) if total == "all" else _band(f, P, lo_hi[0][0], lo_hi[-1][1])
        with np.errstate(invalid="ignore", divide="ignore"):
            out[ix] = np.column_stack([_band(f, P, a, b) / tot for a, b in lo_hi])
        out[ix[tot <= 0]] = np.nan
    return out


def loglog_fit(x, y):
    """Least-squares line of ln(y) on ln(x): (exponent, coefficient, r)."""
    lx, ly = np.log(x), np.log(y)
    b, a = np.polyfit(lx, ly, 1)
    return b, np.exp(a), np.corrcoef(lx, ly)[0, 1]


# ---------------------------------------------------------------- the grid of readings

WELCH = ["matlab", "scipy", "fine"]
INTERP = ["cubic", "linear"]
DETREND = [False, True]
GMM = ["em", "hist"]
WEIGHTED = [True, False]
THRESHOLDS = np.geomspace(1e-4, 100, 61)
HUMAN_PAPER = (0.046, 0.158, 0.588)     # human-bands, expected values
TASK_FORCE = (0.04, 0.15)               # human-bands, Task Force cutoffs (threshold reading b)


def fit_bands(psds, thr, gmm, weighted, seed_, reg=None):
    """Peaks above thr, three-component fit, cutoffs. None when fewer than 10 peaks (a
    standard minimum for a three-component fit) or no fit."""
    x, _ = peaks(psds, thr)
    if len(x) < 10:
        return None
    df = np.median([w["f"][1] - w["f"][0] for w in psds])
    fit = fit_gmm(x, gmm, seed_, df, reg)
    if fit is None:
        return None
    return dict(n_peaks=len(x), fit=fit, cut=bands(fit, weighted))


def human_sweep(psds, gmm, weighted, seed_, reg=None, refine=21):
    """Cutoffs over the threshold grid, and the thresholds chosen by readings (a) and (b).
    Each reading's best grid point is refined: `refine` thresholds, evenly spaced on a log
    scale between its two neighbours on the grid, are added, and the best of all is chosen
    (reading (a) and (b) ask for the closest threshold, not the closest grid point)."""
    rows, done = [], set()

    def run(thr, refined):
        if thr in done:
            return
        done.add(thr)
        r = fit_bands(psds, thr, gmm, weighted, seed_, reg)
        if r is None:
            return
        c = r["cut"]
        ea = sum(((c[i] - HUMAN_PAPER[i]) / HUMAN_PAPER[i]) ** 2 for i in range(3))
        eb = sum(((c[i] - TASK_FORCE[i]) / TASK_FORCE[i]) ** 2 for i in range(2))
        rows.append(dict(thr=thr, refined=refined, n_peaks=r["n_peaks"], f1=c[0], f2=c[1], f3=c[2], err_a=ea, err_b=eb,
                         within=all(abs(c[i] - HUMAN_PAPER[i]) <= 0.1 * HUMAN_PAPER[i] for i in range(3))))
    for thr in THRESHOLDS:
        run(float(thr), False)
    if not rows:
        return pd.DataFrame(rows), None, None
    if refine:
        coarse = pd.DataFrame(rows)
        for err in ["err_a", "err_b"]:
            k = int(np.searchsorted(THRESHOLDS, coarse.loc[coarse[err].idxmin(), "thr"]))
            lo, hi = THRESHOLDS[max(k - 1, 0)], THRESHOLDS[min(k + 1, len(THRESHOLDS) - 1)]
            for thr in np.geomspace(lo, hi, refine + 2)[1:-1]:
                run(float(thr), True)
    df = pd.DataFrame(rows).sort_values("thr").reset_index(drop=True)
    return df, df.loc[df.err_a.idxmin(), "thr"], df.loc[df.err_b.idxmin(), "thr"]


def df_of(psds):
    return np.median([w["f"][1] - w["f"][0] for w in psds])


def evaluate(PS, combo, rule, seed_k=0, human_sweeps=None, norm="integral", animals=None, reg=None):
    """Every band quantity for one combination of readings and one threshold rule.

    PS maps (mammal, welch, interp, detrend) to the window PSDs. combo is
    (welch, interp, detrend, gmm, weighted); rule is "a" or "b" (the claims
    file's two threshold readings). norm is "integral" (PSD over its integral,
    threshold per Hz) or "bin" (PSD over the sum of its bins: the human-set
    threshold carries to mammal m as thr * df_human / df_m). `animals`, when
    given, replaces PS for dogs, rabbits and mice (the noise reading). Each
    mammal's fit uses the seed of its band claim plus seed_k. Returns None when
    the human sweep gave no threshold. `reg` overrides the GMM covariance floor."""
    welch, interp, det, gmm, wt = combo
    key = combo
    if human_sweeps is not None and key in human_sweeps:
        sw, ta, tb = human_sweeps[key]
    else:
        sw, ta, tb = human_sweep(PS[("human", welch, interp, det)], gmm, wt, seed("human-bands") + seed_k, reg)
    thr = ta if rule == "a" else tb
    if thr is None:
        return None
    out = dict(thr=thr, thr_m={})
    df_h = df_of(PS[("human", welch, interp, det)])
    for m in MAMMALS:
        src = PS if (animals is None or m == "human") else animals
        ps = src[(m, welch, interp, det)]
        t = thr * df_h / df_of(ps) if norm == "bin" else thr
        out["thr_m"][m] = t
        out[m] = fit_bands(ps, t, gmm, wt, seed(f"{m}-bands") + seed_k, reg)
    return out


_SHARED = {}


def _sweep_job(job):
    (welch, interp, det, gmm, wt), seed_, reg = job
    return human_sweep(_SHARED["PS"][("human", welch, interp, det)], gmm, wt, seed_, reg)


def sweep_all(PS, combos, seed_, processes=4, reg=None):
    """human_sweep for every combination, in `processes` forked workers (the results
    do not depend on the number of workers)."""
    return dict(zip(combos, sweep_jobs(PS, [(c, seed_, reg) for c in combos], processes)))


def sweep_jobs(PS, jobs, processes=4):
    """human_sweep for each (combination, seed, covariance floor) in `jobs`, in parallel."""
    import multiprocessing as mp
    _SHARED.update(PS=PS)
    with mp.get_context("fork").Pool(processes) as pool:
        return pool.map(_sweep_job, jobs, chunksize=1)
