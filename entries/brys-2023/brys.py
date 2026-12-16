"""Loading and measures for EBRAINS dataset MV16-7TC (Brys et al. 2023, Commun Biol 6, 737).

Files are streamed from the EBRAINS data proxy into memory with fsspec; nothing is written
to disk. Where a parameter comes from is said beside it:

- "criterion": the claim's criterion in claims/brys-2023.yaml (which cites the paper);
- "paper": a passage of the paper taken by the author (protocol, Author, step 1.6);
- "assumption": a choice the paper leaves open, stated as such;
- "standard": a standard choice for a detail that cannot change a result.
"""

import io
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction

import fsspec
import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import fft as sp_fft
from scipy import optimize, signal, stats

DATASET = "ebrains:mv16-7tc"  # doi:10.25493/MV16-7TC
VERSION = "v1"  # the only published version, and the one the paper cites
KG_ID = "84180d1d-b639-4074-9bd2-768b69550656"  # Knowledge Graph id of version v1
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}/"

# Analysis windows in seconds from injection (paper, Methods, Pharmacological treatments:
# "averaged over -35 to -5 min for baseline ... and 30 to 60 minutes for on-drug").
BASE_WIN = (-35 * 60, -5 * 60)
DRUG_WIN = (30 * 60, 60 * 60)
BIN_S = 10.0  # paper, Spike train analysis: "spike times were binned in 10-second bins"

CLASS = {"LSD": "5-HT2A", "DOI": "5-HT2A", "ketamine": "NMDA", "PCP": "NMDA",
         "amphetamine": "amphetamine"}
SHORT = {"Olfactory cortex": "OC", "Orbitofrontal cortex": "OFC", "Prefrontal cortex": "mPFC",
         "Temporal association area": "TAA", "Sensorimotor cortex": "SMC",
         "Ventral striatum": "vStr", "Dorsal striatum": "dStr", "Integrative thalamus": "iTh",
         "Associative thalamus": "aTh", "Sensory thalamus": "sTh"}
# Olfactory bulb layers within the olfactory cortex group (paper, Table S1).
OB_LABELS = {"EPl", "Gl", "GrO", "Mi"}

# Paper, Table S5 (List of experiments): animal, day, treatment, dose in mg/kg. Used only to
# mark the dataset's sessions that the paper lists and to compare them with the dataset.
TABLE_S5 = """EA 0 ket 50|EA 2 ket 25|EA 6 ket 50|EA 9 ket 50|EA 13 LSD 0.3|EA 15 LSD 0.3|EA 27 amphet 4|
EA 31 amphet 4|EA 49 ket 50|EA 76 LSD 0.3|EA 87 ket 50|EA 99 ket 50|EA 106 ket 50|EA 112 LSD 0.3|
EJ 0 ket 50|EJ 7 LSD 0.3|EJ 10 LSD 0.3|EJ 14 ket 50|EJ 17 PCP 5|EJ 23 PCP 5|EJ 28 ket 50|
EJ 30 LSD 0.3|EJ 36 PCP 5|EJ 73 amphet 4|EJ 77 DOI 2|EJ 79 DOI 2|EM 0 amphet 4|ES 0 LSD 0.3|
ES 5 ket 50|ES 6 PCP 5|ES 7 DOI 2|ES 11 amphet 4|ES 12 LSD 0.3|ES 18 DOI 2|ER 0 DOI 2|
ER 3 ket 50|ER 5 PCP 5|ER 6 LSD 0.3|ER 7 amphet 4|ER 11 DOI 2|ER 13 DOI 2|ER 14 PCP 5|
FA 0 ket 50|FA 3 LSD 0.3|FA 7 amphet 4|FA 53 ket 25|FA 63 ket 25|FA 74 ket 25|FA 133 ket 25|
FA 143 ket 25|FB 0 LSD 0.3|FB 3 ket 25|FB 5 LSD 0.3|FB 7 ket 25|FB 9 amphet 4|FB 13 ket 25|
FB 15 ket 25|FB 19 LSD 0.3|FB 23 DOI 2|FB 30 PCP 5|FC 0 LSD 0.3|FC 3 ket 25|FC 5 LSD 0.3|
FC 7 ket 25|FC 9 amphet 4|FC 13 ket 25|FD 0 DOI 2|FD 7 LSD 0.3|FD 12 ket 25|FD 14 LSD 0.3|
FD 17 amphet 4"""


def table_s5():
    rows = [r.split() for r in TABLE_S5.replace("\n", "").split("|")]
    t = pd.DataFrame(rows, columns=["name", "day", "treatment", "dose"])
    t["day"] = t["day"].astype(int)
    t["treatment"] = t["treatment"].replace({"ket": "ketamine", "amphet": "amphetamine"})
    t["dose"] = t["dose"].astype(float)
    return t


def read_bytes(path, attempts=5):
    """Read one file into memory. The data proxy sometimes answers a valid file with an
    error (HTTP 500 on LFPs/lfp-02184.mat once, served on the next request), so a failed
    read is retried up to `attempts` times, waiting 2, 4, 8 ... s; the last error is raised."""
    import time
    for k in range(attempts):
        try:
            with fsspec.open(BASE + path, "rb") as f:
                return f.read()
        except (FileNotFoundError, OSError) as e:
            if k == attempts - 1:
                raise
            time.sleep(2 ** (k + 1))


def read_table(name):
    return pd.read_csv(io.BytesIO(read_bytes(f"Tables/{name}.csv")))


def tables():
    """All seven tables, and the sessions joined with animals and Table S5."""
    t = {k: read_table(k) for k in
         ["animals", "sessions", "taxis", "neurons", "lfps", "channels", "wires"]}
    s = t["sessions"].merge(t["animals"][["animal_id", "name"]], on="animal_id")
    s5 = table_s5()
    s = s.merge(s5[["name", "day", "dose", "treatment"]].rename(columns={"treatment": "t5"}),
                on=["name", "day"], how="left")
    s["in_paper"] = s["t5"].notna()
    s["drug_class"] = s["treatment"].map(CLASS)
    t["sessions_x"] = s
    return t


def lfp_index(t):
    """One row per LFP file, with its wire, structure, session and time axis."""
    L = (t["lfps"].merge(t["channels"], on="channel_id")
         .merge(t["wires"], on="wire_id").merge(t["sessions_x"], on="session_id"))
    L["struct"] = L["location"].map(SHORT)
    L["ob"] = L["location_paxinos"].isin(OB_LABELS)
    L["period"] = np.where(L["state"] == "baseline", "baseline", "drug")
    return L


def load_neurons(t):
    """Units with their spikes, waveform, session, structure and cell type."""
    m = sio.loadmat(io.BytesIO(read_bytes("neurons.mat")))
    n = t["neurons"].merge(t["channels"], on="channel_id").merge(t["wires"], on="wire_id")
    n = n.merge(t["sessions_x"], on=["session_id", "animal_id"])
    ids = m["neuron_id"].ravel().astype(int)
    order = {v: i for i, v in enumerate(ids)}
    idx = n["neuron_id"].map(order).values
    n["pre"] = [m["spiketimes"][i, 0].ravel() for i in idx]
    n["post"] = [m["spiketimes"][i, 1].ravel() for i in idx]
    n["wave"] = [m["waveforms"][i, 0].ravel() for i in idx]
    n["wave_t"] = [m["waveforms_taxis"][i, 0].ravel() for i in idx]
    n["struct"] = n["location"].map(SHORT)
    return n


# ---------------------------------------------------------------- firing rates

def bin_counts(spikes, win, width=BIN_S):
    edges = np.arange(win[0], win[1] + width / 2, width)
    return np.histogram(spikes, edges)[0]


def rate_measures(n):
    """Per unit: rank-sum modulation (paper, Statistics: ranksum on 10-s counts, alpha 0.01)
    and mean standardized drug-window rate (paper, Spike train analysis: subtract the mean
    baseline rate, divide by its SD)."""
    out = []
    for pre, post in zip(n["pre"], n["post"]):
        b = bin_counts(pre, BASE_WIN) / BIN_S
        d = bin_counts(post, DRUG_WIN) / BIN_S
        p = stats.ranksums(d, b).pvalue if (b.any() or d.any()) else 1.0
        sd = b.std(ddof=1)
        z = (d.mean() - b.mean()) / sd if sd > 0 else np.nan
        mod = 0 if p >= 0.01 else (1 if np.median(d) > np.median(b) else -1)
        if p < 0.01 and np.median(d) == np.median(b):
            mod = 1 if d.mean() > b.mean() else -1
        out.append((b.mean(), d.mean(), p, mod, z))
    return pd.DataFrame(out, columns=["base_rate", "drug_rate", "p", "mod", "z"], index=n.index)


def mixed_fit(df, formula, term, groups="animal_id", vc=("session_id",)):
    """Linear mixed model with random intercepts for animal and for session within animal (the
    claims file's reading of the nested ANOVA, open detail 2). Returns (coefficient, p) of
    `term`, or (nan, message) when the fit fails, which is reported."""
    import warnings
    import statsmodels.formula.api as smf
    vcf = {v: f"0 + C({v})" for v in vc}
    df = df.reset_index(drop=True)
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            r = smf.mixedlm(formula, df, groups=df[groups], vc_formula=vcf).fit(reml=True)
        return float(r.params[term]), float(r.pvalues[term])
    except Exception as e:
        return np.nan, f"fit failed: {type(e).__name__}"


def mixed_test(df, value, fixed=None, groups="animal_id", vc=("session_id",)):
    """Nested ANOVA read as a linear mixed model (claims file, open detail 2): random
    intercepts for animal and for session within animal. With fixed=None it tests whether
    the mean of `value` differs from zero; otherwise the coefficient of the 0/1 column."""
    import statsmodels.formula.api as smf
    d = df.dropna(subset=[value]).reset_index(drop=True)
    formula = f"{value} ~ 1" if fixed is None else f"{value} ~ {fixed}"
    vcf = {v: f"0 + C({v})" for v in vc}
    try:
        r = smf.mixedlm(formula, d, groups=d[groups], vc_formula=vcf).fit(reml=True)
        name = "Intercept" if fixed is None else fixed
        return float(r.params[name]), float(r.pvalues[name])
    except Exception as e:  # reported, never a silent default
        return np.nan, f"fit failed: {type(e).__name__}"


def bhattacharyya(a, b):
    """Closed-form Bhattacharyya distance of two bivariate normals with the sample means and
    covariances of the point sets a and b (criterion of fig2i-bhattacharyya-distances)."""
    m1, m2 = a.mean(0), b.mean(0)
    s1, s2 = np.cov(a.T), np.cov(b.T)
    s = (s1 + s2) / 2
    dm = m1 - m2
    return float(dm @ np.linalg.solve(s, dm) / 8
                 + 0.5 * np.log(np.linalg.det(s) / np.sqrt(np.linalg.det(s1) * np.linalg.det(s2))))


# ---------------------------------------------------------------- waveform features

def _fwhm(t, w, i):
    """Full width at half the height of the extremum w[i] (w already signed so w[i] > 0)."""
    h = w[i] / 2
    lo = i
    while lo > 0 and w[lo] > h:
        lo -= 1
    hi = i
    while hi < len(w) - 1 and w[hi] > h:
        hi += 1
    def cross(a, b):
        if w[a] == w[b]:
            return t[a]
        return t[a] + (h - w[a]) * (t[b] - t[a]) / (w[b] - w[a])
    return cross(hi - 1, hi) - cross(lo, lo + 1) if hi > lo + 1 else np.nan


def waveform_features(wave, wave_t):
    """Valley width, peak width (both FWHM) and peak-to-valley time in microseconds (paper,
    Spike sorting). The time axis is in microseconds for Neuralynx units and in seconds for
    OpenEphys units (see the finding cell); values below 1 are taken as seconds. The valley is
    the minimum and the peak the maximum after it."""
    t = np.asarray(wave_t, float)
    if np.nanmax(np.abs(t)) < 1:
        t = t * 1e6
    w = np.asarray(wave, float)
    iv = int(np.argmin(w))
    if iv >= len(w) - 1:
        return np.nan, np.nan, np.nan
    ip = iv + int(np.argmax(w[iv:]))
    # Half heights are measured from zero (standard choice; the paper gives no baseline).
    vw = _fwhm(t, -w, iv)
    pw = _fwhm(t, w, ip) if w[ip] > 0 else np.nan
    return vw, pw, t[ip] - t[iv]


def fuzzy_cmeans(x, k=2, m=2.0, seed=0, iters=300):
    """Fuzzy k-means (Bezdek), fuzzifier m = 2 (standard). Returns memberships (n, k)."""
    rng = np.random.default_rng(seed)
    u = rng.dirichlet(np.ones(k), size=len(x))
    for _ in range(iters):
        um = u ** m
        c = um.T @ x / um.sum(0)[:, None]
        d = np.linalg.norm(x[:, None, :] - c[None], axis=2) + 1e-12
        new = 1 / ((d[:, :, None] / d[:, None, :]) ** (2 / (m - 1))).sum(2)
        if np.abs(new - u).max() < 1e-8:
            u = new
            break
        u = new
    return u, c


# ---------------------------------------------------------------- LFP reading

def read_lfp(lfp_id):
    m = sio.loadmat(io.BytesIO(read_bytes(f"LFPs/lfp-{lfp_id:05d}.mat")))
    return m["lfp"].ravel().astype(np.float32)


def read_taxis(taxis_id):
    m = sio.loadmat(io.BytesIO(read_bytes(f"Timeaxes/taxis-{taxis_id:03d}.mat")))
    return m["lfp_taxis"].ravel(), float(m["fs"].ravel()[0])


def read_many(ids, fn=read_lfp, threads=16):
    with ThreadPoolExecutor(threads) as ex:
        return list(ex.map(fn, ids))


# ---------------------------------------------------------------- IRASA and the peak model

# IRASA resampling factors: 1.1 to 1.9 in steps of 0.05 (claims file, open detail 3,
# "standard set of the IRASA paper"; Wen and Liu 2016).
H_SET = np.round(np.arange(1.1, 1.9001, 0.05), 2)
WIN_S = 8.0  # paper, LFP power spectral densities: "50%-overlapping 8-s windows"
FIT_BAND = (60.0, 250.0)  # claims file, open detail 5 (standard choice)


def _resample(x, h):
    fr = Fraction(float(h)).limit_denominator(20)
    return signal.resample_poly(x, fr.numerator, fr.denominator, axis=-1)


def peak_model(f, a1, a2, a3, a4, a5):
    """Gaussian peak a1*exp(-((f-a2)/a3)^2) (paper, Figure S7 legend) plus a linear background
    a4*f + a5 (claims file, open detail 3). f in Hz; a4 per 100 Hz so its bound of -1 to 1
    applies on a scale comparable with a5 (assumption, see the record)."""
    return a1 * np.exp(-((f - a2) / a3) ** 2) + a4 * (f - FIT_BAND[0]) / 100.0 + a5


# Detection limits, paper, Methods, LFP power spectral densities ("typical conditions").
LIMITS = dict(r2=0.2, a1=(2, 100), a2=(90, 170), a3=(1, 20), a4=(-1, 1), a5=(-10, 10))


def fit_peak(f, s_db):
    """Least-squares fit of the peak model to one dB-fractal spectrum over FIT_BAND. The
    start puts the peak at the largest value within 90 to 170 Hz. Returns a1..a5, R2."""
    sel = (f >= FIT_BAND[0]) & (f <= FIT_BAND[1])
    ff, yy = f[sel], s_db[sel]
    if not np.all(np.isfinite(yy)):
        return (np.nan,) * 6
    hb = (ff >= 90) & (ff <= 170)
    i0 = np.argmax(np.where(hb, yy, -np.inf))
    p0 = [max(yy[i0] - np.median(yy), 0.5), ff[i0], 8.0, 0.0, float(np.median(yy))]
    lo = [0, FIT_BAND[0], 0.5, -50, -50]
    hi = [200, FIT_BAND[1], 60, 50, 50]
    p0 = np.clip(p0, np.array(lo) + 1e-6, np.array(hi) - 1e-6)
    try:
        p, _ = optimize.curve_fit(peak_model, ff, yy, p0=p0, bounds=(lo, hi), maxfev=4000)
    except (RuntimeError, ValueError):
        return (np.nan,) * 6
    res = yy - peak_model(ff, *p)
    r2 = 1 - (res ** 2).sum() / ((yy - yy.mean()) ** 2).sum()
    return (*p, r2)


def detected(row):
    L = LIMITS
    return bool(row["r2"] > L["r2"] and L["a1"][0] < row["a1"] < L["a1"][1]
                and L["a2"][0] < row["a2"] < L["a2"][1] and L["a3"][0] < row["a3"] < L["a3"][1]
                and L["a4"][0] < row["a4"] < L["a4"][1] and L["a5"][0] < row["a5"] < L["a5"][1])


# ---------------------------------------------------------------- band-limited phase

def fir_band(fs, lo, hi, order=64):
    """64-order FIR (fir1-like, Hamming window), used forwards and backwards (paper,
    Instantaneous phase and amplitude)."""
    return signal.firwin(order + 1, [lo, hi], pass_zero=False, fs=fs)


def analytic(x, fs, lo, hi):
    b = fir_band(fs, lo, hi)
    y = signal.filtfilt(b, [1.0], x)
    return signal.hilbert(y, N=sp_fft.next_fast_len(len(y)))[:len(y)]


def circ_vmpar(phases):
    """Von Mises mean and kappa as CircStat circ_vmpar (circ_kappa of the resultant length)."""
    z = np.exp(1j * np.asarray(phases)).mean()
    r, mu = np.abs(z), np.angle(z)
    return mu, circ_kappa(r, len(phases))


def circ_kappa(r, n):
    if r < 0.53:
        k = 2 * r + r ** 3 + 5 * r ** 5 / 6
    elif r < 0.85:
        k = -0.4 + 1.39 * r + 0.43 / (1 - r)
    else:
        k = 1 / (r ** 3 - 4 * r ** 2 + 3 * r)
    if n < 15 and n > 1:
        k = max(k - 2 / (n * k), 0) if k < 2 else (n - 1) ** 3 * k / (n ** 3 + n)
    return k


def rayleigh_p(phases):
    """Rayleigh test p-value as CircStat circ_rtest."""
    n = len(phases)
    if n == 0:
        return np.nan
    r = np.abs(np.exp(1j * np.asarray(phases)).sum()) / n
    R = n * r
    z = R ** 2 / n
    return float(np.exp(np.sqrt(1 + 4 * n + 4 * (n ** 2 - R ** 2)) - (1 + 2 * n)))


# ---------------------------------------------------------------- per-structure HFO detection

MAX_WIRES = 4  # wires per structure and hemisphere (assumption, for run time; see the record)
H_FAST = np.round(np.arange(1.1, 1.9001, 0.1), 2)  # 9 factors (deviation, for run time)
DS_FS = 1000.0  # OpenEphys LFPs (2000 Hz) are decimated by 2 (standard)


def _prep(x, fs):
    if fs > 1500:
        return signal.decimate(x, 2, ftype="fir", zero_phase=True).astype(np.float32), fs / 2
    return x, fs


def _window_ffts(y, starts, n, win, sel):
    idx = starts[:, None] + np.arange(n)[None]
    seg = y[idx].astype(np.float32)
    seg = seg - seg.mean(1, keepdims=True)
    return sp_fft.rfft(seg * win, axis=1)[:, sel]


N_SUB = 5  # sub-windows per window; the original IRASA code uses 10 (SUB_NOTE; deviation, for run time)
WIN_STRIDE_S = 24.0  # an 8-s window every 24 s (deviation, for run time)
SUB_NOTE = ("FieldTrip specest/ft_specest_irasa.m at commit ca6a597: 'the original "
            "implementation uses a windowed (pwelch like) estimation technique, where - per "
            "epoch - the data are chunked into 10 sub-windows, with a length of nextpow2 times "
            "of (0.9*nsmp) samples' (windownsample = 2^floor(log2(nsmp*0.9))).")


def group_spectra(xs, fs, band=(20.0, 260.0), h_set=H_FAST, stride_s=WIN_STRIDE_S):
    """dB-fractal spectra of every bipolar pair of the monopolar signals xs, per 8-s window
    (paper, LFP power spectral densities, IRASA of its ref. 66). Within each 8-s window the
    power is averaged over N_SUB sub-windows of 2^floor(log2(0.9 n)) samples, as the original
    IRASA code (SUB_NOTE; assumption). Resampling is linear, so each pair's resampled
    sub-window is the difference of its electrodes' resampled sub-windows; the geometric mean
    of up- and down-sampled power and the median over h are taken per pair, as for a bipolar
    series. Returns frequencies and dB = 10 log10(S / S_fractal), (pairs, windows, freqs)."""
    n = int(round(WIN_S * fs))
    nsub = int(2 ** np.floor(np.log2(0.9 * n)))
    sub_off = np.arange(N_SUB) * ((n - nsub) // (N_SUB - 1))
    starts = np.arange(0, min(len(x) for x in xs) - n + 1, int(round(stride_s * fs)))
    S = (starts[:, None] + sub_off[None]).ravel()
    W = len(starts)
    f = np.fft.rfftfreq(nsub, 1 / fs)
    sel = (f >= band[0]) & (f <= band[1])
    win = signal.windows.hann(nsub).astype(np.float32)
    k = len(xs)
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]

    def ffts(y, st):
        return _window_ffts(y, st, nsub, win, sel)

    def pairpow(F, i, j):
        return (np.abs(F[i] - F[j]) ** 2).reshape(W, N_SUB, -1)

    mixF = [ffts(x, S) for x in xs]
    mix = np.stack([pairpow(mixF, i, j).mean(1) for i, j in pairs])
    frac = np.empty((len(pairs), len(h_set), W, sel.sum()), np.float32)
    for hi, h in enumerate(h_set):
        U, D = [], []
        for x in xs:
            up = _resample(x, h)
            dn = _resample(x, 1 / h)
            U.append(ffts(up, np.minimum(np.round(S * h).astype(int), len(up) - nsub)))
            D.append(ffts(dn, np.minimum(np.round(S / h).astype(int), len(dn) - nsub)))
        for pi, (i, j) in enumerate(pairs):
            frac[pi, hi] = np.sqrt(pairpow(U, i, j) * pairpow(D, i, j)).mean(1)
    fr = np.median(frac, axis=1)
    return f[sel], (10 * np.log10(mix / fr)).astype(np.float32), starts / fs


def fit_windows(f, db_mean):
    rows = [fit_peak(f, d) for d in db_mean]
    df = pd.DataFrame(rows, columns=["a1", "a2", "a3", "a4", "a5", "r2"])
    df["det"] = [detected(r) for _, r in df.iterrows()]
    return df


def process_group(rows, taxis_id):
    """One session, structure and hemisphere, one period: read up to MAX_WIRES wires (lowest
    wire ids, a standard choice), return the window fits, the mean spectrum over windows and
    the pair-averaged spectra per window (for pooling hemispheres)."""
    rows = rows.sort_values("wire_id").iloc[:MAX_WIRES]
    xs = read_many(rows["lfp_id"].tolist(), threads=8)
    tx, fs = read_taxis(int(taxis_id))
    len_ok = all(len(x) == len(tx) for x in xs)
    out = [_prep(x, fs) for x in xs]
    xs, fs2 = [o[0] for o in out], out[0][1]
    f, db, wstart = group_spectra(xs, fs2)
    m = db.mean(0)
    return dict(f=f, fits=fit_windows(f, m), mean_spec=m.mean(0), win_spec=m.astype(np.float32),
                t0=float(tx[0]), wstart=wstart + float(tx[0]), fs=fs, n_wires=len(xs), n_pairs=db.shape[0], len_ok=len_ok)


def hfo_task(args):
    """One session, structure and period: fits per hemisphere and with both hemispheres
    pooled (claims file, open detail 4, readings a and b). Pooling averages the pair-averaged
    spectra of the two hemispheres (within-hemisphere pairs only, an assumption)."""
    key, rows = args
    out = {}
    specs = {}
    for hemi, g in rows.groupby("hemisphere"):
        if len(g) < 2:
            continue
        r = process_group(g, g["taxis_id"].iloc[0])
        specs[hemi] = r
        fits = r["fits"].assign(t=r["wstart"][:len(r["fits"])])
        out[hemi] = dict(fits=fits, mean_spec=r["mean_spec"], n_wires=r["n_wires"],
                         n_pairs=r["n_pairs"], fs=r["fs"], f=r["f"], len_ok=r["len_ok"])
    if len(specs) == 2:
        a, b = specs.values()
        w = min(len(a["win_spec"]), len(b["win_spec"]))
        m = (a["win_spec"][:w] + b["win_spec"][:w]) / 2
        fits = fit_windows(a["f"], m).assign(t=a["wstart"][:w])
        out["both"] = dict(fits=fits, mean_spec=m.mean(0), f=a["f"])
    elif len(specs) == 1:
        out["both"] = dict(list(out.values())[0])
    return key, out


def hfo_pass(L, sessions=None, workers=8):
    """Run hfo_task over every session, structure and period (or the given sessions)."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    tasks = []
    for (sid, st, per), g in L.groupby(["session_id", "struct", "period"]):
        if sessions is not None and sid not in sessions:
            continue
        if g.groupby("hemisphere").size().max() >= 2:
            tasks.append(((sid, st, per), g))
    res = {}
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        for key, out in ex.map(hfo_task, tasks):
            res[key] = out
    return res


def hfo_table(res, sx):
    """One row per session, structure, hemisphere (or 'both') and period: detection rate,
    mean a1 over detected windows and over all windows, median and mean a2 of detections."""
    rows = []
    for (sid, st, per), out in res.items():
        for hemi, r in out.items():
            d = r["fits"]
            det = d[d["det"]]
            rows.append(dict(session_id=sid, struct=st, period=per, hemisphere=hemi,
                             n_win=len(d), rate=d["det"].mean(),
                             a1_det=det["a1"].mean() if len(det) else np.nan,
                             a1_all=d["a1"].mean(), a2_med=det["a2"].median() if len(det) else np.nan,
                             a2_mean=det["a2"].mean() if len(det) else np.nan, n_det=len(det)))
    t = pd.DataFrame(rows).merge(sx[["session_id", "animal_id", "name", "treatment", "drug_class",
                                     "in_paper", "system"]], on="session_id")
    return t


# ---------------------------------------------------------------- coupling (Figures 4 and 5)

HFO_STRUCTS = ["OC", "OFC", "mPFC", "vStr", "dStr"]  # prevalent HFO structures (Figure 5i legend)
GC_ORDER = 5  # paper, Granger causality: "model order of 5"
GC_WIN_S = 0.5  # paper, Granger causality: "500 ms window length"
AMP_FS = 100.0  # amplitude series for cross-correlations, decimated to 100 Hz (standard)
XC_MAX_LAG_S = 0.05  # cross-correlogram peak searched within +/- 50 ms (standard)
SHIFT_S = 0.5033  # spikes shifted for the clock check; not a multiple of the 20-ms mains period (75.5 cycles at 150 Hz) (standard)


def select_channels(rows, cap=MAX_WIRES):
    """Up to `cap` wires per structure, hemisphere and olfactory-bulb flag (lowest wire ids, a
    standard choice), so that bulb wires are kept for Figure 5g."""
    return (rows.sort_values("wire_id").groupby(["struct", "hemisphere", "ob"], group_keys=False)
            .head(cap))


def gc_spectra(x, y, fs, order=GC_ORDER, win_s=GC_WIN_S, freqs=None):
    """Bivariate Geweke spectral Granger causality, x->y and y->x. The series are cut into
    non-overlapping 500-ms trials, each demeaned, and one AR model of the given order is fitted
    by least squares over all trials (BSMART one_bi_ga fits Morf's lattice, armorf, over the
    trials; least squares is used here, a deviation)."""
    nl = int(round(win_s * fs))
    nt = min(len(x), len(y)) // nl
    X = np.stack([x[:nt * nl].reshape(nt, nl), y[:nt * nl].reshape(nt, nl)], 1).astype(np.float64)
    X = X - X.mean(2, keepdims=True)
    X = X / X.std(axis=(0, 2))[None, :, None]
    p = order
    Y = X[:, :, p:].transpose(0, 2, 1).reshape(-1, 2)
    R = np.concatenate([X[:, :, p - k:nl - k].transpose(0, 2, 1).reshape(-1, 2) for k in range(1, p + 1)], 1)
    B, *_ = np.linalg.lstsq(R, Y, rcond=None)
    E = Y - R @ B
    Z = E.T @ E / len(E)
    A = B.T.reshape(2, p, 2).transpose(1, 0, 2)  # A[k] maps lag k+1 to the present
    if freqs is None:
        freqs = np.arange(1, fs / 2, 1.0)
    out = np.empty((2, len(freqs)))
    for fi, f in enumerate(freqs):
        Af = np.eye(2, dtype=complex) - sum(A[k] * np.exp(-2j * np.pi * f * (k + 1) / fs) for k in range(p))
        H = np.linalg.inv(Af)
        S = H @ Z @ H.conj().T
        # causality 1->0 (y->x) and 0->1 (x->y), Geweke (1982)
        s00, s11 = S[0, 0].real, S[1, 1].real
        out[1, fi] = np.log(s00 / (s00 - (Z[1, 1] - Z[0, 1] ** 2 / Z[0, 0]) * abs(H[0, 1]) ** 2))
        out[0, fi] = np.log(s11 / (s11 - (Z[0, 0] - Z[0, 1] ** 2 / Z[1, 1]) * abs(H[1, 0]) ** 2))
    return freqs, out  # out[0]: x->y, out[1]: y->x


def highest_peak(f, g):
    """Highest local maximum (Matlab findpeaks default: a sample larger than both neighbours)."""
    i = np.where((g[1:-1] > g[:-2]) & (g[1:-1] > g[2:]))[0] + 1
    if len(i) == 0:
        return np.nan, np.nan
    k = i[np.argmax(g[i])]
    return f[k], g[k]


def _acf_fwhm(r, fs, win_s=60.0, max_lag_s=0.3):
    """Mean autocorrelation (coefficient, mean removed) over 60-s windows; full width at half
    maximum of the peak at lag 0, in ms."""
    n = int(win_s * fs)
    m = int(max_lag_s * fs)
    acs = []
    for s in range(0, len(r) - n + 1, n):
        x = r[s:s + n] - r[s:s + n].mean()
        F = np.fft.rfft(x, 2 * n)
        ac = np.fft.irfft(np.abs(F) ** 2)[:m + 1]
        acs.append(ac / ac[0])
    ac = np.mean(acs, 0)
    below = np.where(ac < 0.5)[0]
    if len(below) == 0:
        return np.nan
    k = below[0]
    lag = (k - 1 + (ac[k - 1] - 0.5) / (ac[k - 1] - ac[k])) / fs
    return 2 * lag * 1000


def _xcorr_peaks(A, fs, win_s=60.0, max_lag_s=XC_MAX_LAG_S):
    """Peak over lags within +/- max_lag of the amplitude cross-correlation of every channel
    pair. Each 60-s window is z-scored per channel and the correlations are averaged over
    windows (paper, Instantaneous phase and amplitude)."""
    n = int(win_s * fs)
    m = int(round(max_lag_s * fs))
    nw = A.shape[1] // n
    acc = np.zeros((2 * m + 1, A.shape[0], A.shape[0]))
    for w in range(nw):
        Z = A[:, w * n:(w + 1) * n]
        Z = (Z - Z.mean(1, keepdims=True)) / (Z.std(1, keepdims=True) + 1e-12)
        for li, lag in enumerate(range(-m, m + 1)):
            if lag >= 0:
                acc[li] += Z[:, :n - lag] @ Z[:, lag:].T / (n - lag)
            else:
                acc[li] += Z[:, -lag:] @ Z[:, :n + lag].T / (n + lag)
    return (acc / max(nw, 1)).max(0)


def spike_stats(ph):
    """Rayleigh p, von Mises mean and kappa of spike phases."""
    if len(ph) < 2:
        return dict(n=len(ph), p=np.nan, mu=np.nan, kappa=np.nan)
    mu, k = circ_vmpar(ph)
    return dict(n=len(ph), p=rayleigh_p(ph), mu=mu, kappa=k)


def coupling_session(args):
    """All coupling measures of one session (a 5-HT2A or NMDA session of the paper).

    1. The session's HFO frequency f0: the median fitted a2 of detected windows in the drug
       period, over the prevalent HFO structures (paper, Instantaneous phase and amplitude: "the
       median HFO frequency of each recording (as determined by the a2 parameter)"; computed
       here from those structures only, a deviation). The same f0 is used for the baseline.
    2. Monopolar analytic signals in f0 +/- 5 Hz (64-order FIR, filtfilt, Hilbert) and in 110
       to 190 Hz (Figure 4d, 4f legends), per channel and period.
    3. Phase difference per channel pair (circular mean, resultant length, kappa); amplitude
       autocorrelation FWHM and cross-correlation peaks (drug period); spike phases per unit;
       Granger spectra between the first bipolar series of each structure and hemisphere.
    """
    sid, rows, units = args
    sel = select_channels(rows)
    res = dict(session_id=sid)

    def load(per):
        g = sel[sel.period == per].sort_values(["struct", "hemisphere", "wire_id"]).reset_index(drop=True)
        tx, fs = read_taxis(int(g["taxis_id"].iloc[0]))
        X = None
        for i, x in enumerate(read_many(g["lfp_id"].tolist(), threads=8)):
            x, fs2 = _prep(x, fs)
            if X is None:
                X = np.zeros((len(g), len(x)), np.float32)
            m = min(len(x), X.shape[1])
            X[i, :m] = x[:m]
        return g, X, fs2, float(tx[0])

    # 1. HFO frequency
    g, X, fs2, t0 = load("drug")
    a2s = []
    for (st, hm), gg in g.groupby(["struct", "hemisphere"]):
        if st not in HFO_STRUCTS or len(gg) < 2:
            continue
        f, db, _ = group_spectra([X[i] for i in gg.index[:MAX_WIRES]], fs2)
        fits = fit_windows(f, db.mean(0))
        a2s += list(fits.loc[fits.det, "a2"])
    f0 = float(np.median(a2s)) if a2s else np.nan
    res["f0"], res["n_det_f0"] = f0, len(a2s)
    res["channels"] = g[["lfp_id", "wire_id", "struct", "hemisphere", "ob", "location_paxinos"]]
    for per in ["drug", "baseline"]:
        if per == "baseline":
            del X
            g, X, fs2, t0 = load("baseline")
            res["channels_baseline"] = g[["wire_id"]]
        r = {}
        bands = {"wide": (110.0, 190.0)}
        if np.isfinite(f0):
            bands["f0"] = (f0 - 5, f0 + 5)
        for bname, (lo, hi) in bands.items():
            if bname == "wide":  # only the structures of the units are needed in this band
                keep = g["struct"].isin(set(units["struct"])).values
            else:
                keep = np.ones(len(g), bool)
            Zc = np.zeros((len(g), X.shape[1]), np.complex64)
            for i in np.where(keep)[0]:
                Zc[i] = analytic(X[i], fs2, lo, hi)
            amp = np.abs(Zc)
            r[bname] = dict(med_amp=np.median(amp, 1))
            if bname == "f0":
                U = Zc[:, ::2] / (amp[:, ::2] + 1e-12)
                r[bname]["G"] = U @ U.conj().T / U.shape[1]
                del U
            # spike phases, per unit, readings (i) circular mean over electrodes, (ii) phase of
            # the mean analytic signal, (iii) all electrode phases pooled; own wire excluded
            us = []
            for _, u in units.iterrows():
                others = np.where((g["struct"].values == u["struct"]) & (g["wire_id"].values != u["wire_id"]))[0]
                spk = u["post"] if per == "drug" else u["pre"]
                for shift in [0.0, SHIFT_S]:
                    idx = np.round((spk + shift - t0) * fs2).astype(int)
                    idx = idx[(idx >= 0) & (idx < Zc.shape[1])]
                    row = dict(neuron_id=u["neuron_id"], shift=shift, n_other=len(others))
                    if len(others) and len(idx) > 1:
                        z = Zc[others][:, idx]
                        ph = np.angle(z)
                        row["i"] = spike_stats(np.angle(np.exp(1j * ph).mean(0)))
                        row["ii"] = spike_stats(np.angle(z.mean(0)))
                        row["iii"] = spike_stats(ph.ravel())
                    us.append(row)
            r[bname]["units"] = us
            if bname == "f0" and per == "drug":
                # amplitude autocorrelation FWHM per channel and cross-correlation peaks
                q = int(round(fs2 / AMP_FS))
                A = signal.decimate(amp, q, axis=1, ftype="fir", zero_phase=True) if q > 1 else amp
                r[bname]["acf_fwhm"] = np.array([_acf_fwhm(a, fs2) for a in amp])
                r[bname]["xc_peak"] = _xcorr_peaks(A, fs2 / q)
            del Zc, amp
        # Granger: first two wires of each structure and hemisphere give one bipolar series
        bip, labels = [], []
        for (st, hm), gg in g.groupby(["struct", "hemisphere"]):
            if len(gg) >= 2 and st in HFO_STRUCTS:  # structures of Figure 5i (deviation, run time)
                bip.append(X[gg.index[0]] - X[gg.index[1]])
                labels.append((st, hm))
        gc = []
        for i in range(len(bip)):
            for j in range(i + 1, len(bip)):
                if labels[i][0] == labels[j][0]:
                    continue
                fq, out = gc_spectra(bip[i], bip[j], fs2)
                gc.append(dict(src=labels[i], dst=labels[j], spec=out[0].astype(np.float32)))
                gc.append(dict(src=labels[j], dst=labels[i], spec=out[1].astype(np.float32)))
        r["gc"], r["gc_f"] = gc, (fq if gc else None)
        res[per] = r
    return res


def coupling_pass(L, units, sessions, workers=4):
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    tasks = [(s, L[L.session_id == s], units[units.session_id == s][["neuron_id", "wire_id", "struct", "pre", "post"]])
             for s in sessions]
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        return list(ex.map(coupling_session, tasks))
