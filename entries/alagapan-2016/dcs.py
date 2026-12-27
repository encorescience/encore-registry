"""Loading and measures for ZENODO:45811 (Alagapan et al. 2016, direct cortical stimulation).

The record holds one MATLAB file, read into memory from its published version and checked against the
MD5 the archive lists. Where each parameter comes from is said beside it. M1 to M6 and O1 to O4 are the
labels of the claims file (claims/alagapan-2016.yaml), which cites the paper for each.

Participants are indexed 0, 1, 2 for P001, P005, P008. "EC" is eyes-closed. "EO" is eyes-open, except for
P001, where it is the task-engaged state (the record's README). Epochs are 0 before, 1 during, 2 after.
"""
import hashlib
import io
import zlib

import fsspec
import numpy as np
import scipy.io
from scipy import stats

RECORD = "45811"          # zenodo:45811/45811, doi:10.5281/zenodo.45811
URL = "https://zenodo.org/api/records/45811/files/{}/content"
MD5 = {"CompleteDataset.mat": "a263310fe18a6b27208d067f5c7ee4ab",
       "README.docx": "0342d61a6048c19dea0ed0d63bb6eea1"}
PEOPLE = ("P001", "P005", "P008")
STATES = ("EC", "EO")
STATE_NAMES = {(0, "EC"): "eyes-closed", (0, "EO"): "task-engaged", (1, "EC"): "eyes-closed",
               (1, "EO"): "eyes-open", (2, "EC"): "eyes-closed", (2, "EO"): "eyes-open"}

# Bands. Methods, Data Analysis: "A symmetric 3 Hz band was chosen around the peak of the spectra for the
# endogenous frequency, and a symmetric 2 Hz band was chosen around 10 Hz". Half widths of O3 (a), (b), (c).
HALF = {"a": {"end": 1.5, "stim": 1.0}, "b": {"end": 3.0, "stim": 2.0}, "c": {"end": 0.6, "stim": 0.6}}
SHADE = (7.8, 6.3, 5.0)   # O2(c): centres of the shading of Figure 4A, as the claims file reads them
PRINTED_P001 = 7.1        # O2(d): Results, participant P001


def fetch(key):
    """A file of the record, whole, in memory, checked against the archive's MD5."""
    with fsspec.open(URL.format(key), block_size=2**20) as handle:
        data = handle.read()
    digest = hashlib.md5(data).hexdigest()
    if digest != MD5[key]:
        raise ValueError(f"{key}: MD5 {digest} is not the record's {MD5[key]}")
    return data


def load():
    """The MATLAB file as plain Python containers. All-zero spectra (stimulating electrodes) become NaN."""
    m = scipy.io.loadmat(io.BytesIO(fetch("CompleteDataset.mat")))
    raw = {s: [x.astype(float) for x in m["Spectra_Electrode_" + s].ravel()] for s in STATES}
    spectra = {s: [np.where((x == 0).all(axis=1)[:, None], np.nan, x) for x in raw[s]] for s in STATES}
    names = [str(x[0]) for x in m["MI_Summary_Names"].ravel()]
    # Deposited MIs are electrode x trial; turned here to trial x electrode, like the spectra and distances.
    deposited = {}
    for name, cell in zip(names, m["MI_Summary"].ravel()):
        band = "end" if "Endogenous" in name else "stim"
        epoch = 2 if "After" in name else 1        # "MI_Stim_Stim_*" is the stimulation band during stimulation
        for p, x in enumerate(cell.ravel()):
            deposited[p, name[-2:], band, epoch] = x.astype(float).T
    net, summ = m["NetworkModel"][0, 0], m["SummationModel"][0, 0]
    ns = net["Spectra"][0, 0]
    ts, par = summ["Timeseries"][0, 0], summ["Parametrization"][0, 0]
    return {
        "f": m["f"].ravel(), "raw": raw, "spectra": spectra, "deposited": deposited, "names": names,
        "distance_rows": [x.astype(float) for x in m["ElectrodeDistance"].ravel()],
        "net_series": net["TimeSeries"], "net_f": ns["f"].ravel(),
        "net_spectra": [ns[k] for k in ("BeforeStimulation", "DuringStimulation", "AfterStimulation")],
        "series": {k: {s: ts[k][0, 0][s].ravel() for s in ("EyesClosed", "EyesOpen", "Task")}
                   for k in ("BeforeStimulation", "DuringStimulation")},
        "series_t": ts["t"].ravel(),
        "sweep": {k: par[k] for k in ("BeforeStimulation", "DuringStimulation", "StimulationFrequency")}}


# --- peaks and modulation indices ----------------------------------------------------------------

def local_max(f, y, lo, hi):
    """Frequency of the largest local maximum of y in [lo, hi] (O2: "the largest local maximum")."""
    i = np.arange(1, len(f) - 1)
    ok = (y[i] > y[i - 1]) & (y[i] >= y[i + 1]) & (f[i] >= lo - 1e-9) & (f[i] <= hi + 1e-9)
    i = i[ok]
    return float(f[i[np.argmax(y[i])]]) if len(i) else np.nan


def endogenous(d, p, reading, state=None):
    """Centre of the endogenous band under the readings of O2, limits 4 to 10 Hz as O2 gives them.

    "a" one peak per participant, both states; "b" per state; "c" shading of Figure 4A; "d" the printed
    7.1 Hz (P001). "e" is not in the claims file: one peak per electrode, from its eyes-closed spectrum
    before stimulation, which is what the deposited MIs turn out to use. Shown, never deciding an outcome.
    """
    f = d["f"]
    before = {s: d["spectra"][s][p][..., 0] for s in STATES}
    if reading == "a":
        return local_max(f, np.nanmean(np.concatenate([before["EC"], before["EO"]]), axis=(0, 2)), 4, 10)
    if reading == "b":
        return local_max(f, np.nanmean(before[state], axis=(0, 2)), 4, 10)
    if reading == "c":
        return SHADE[p]
    if reading == "d":
        return PRINTED_P001
    if reading == "e":
        return np.array([local_max(f, y, 4, 10) for y in np.nanmean(before["EC"], axis=0).T])
    raise ValueError(reading)


def mi(d, p, state, epoch, centre, half, edges="open"):
    """Modulation index per trial and electrode, M3: (S2 - S1) / (S2 + S1), S the mean power in the band.

    edges "open" keeps |f - centre| < half (9.1 to 10.9 Hz for the 2 Hz band), "closed" also the bins at the
    edge. The paper does not say; "open" is what reproduces the deposited MIs, and both are run.
    """
    x = d["spectra"][state][p]
    f, centre = d["f"], np.broadcast_to(centre, (x.shape[2],))
    out = np.full((x.shape[0], x.shape[2]), np.nan)
    for e, c in enumerate(centre):
        gap = np.abs(f - c)
        k = gap < half - 1e-6 if edges == "open" else gap <= half + 1e-6
        s1, s2 = x[:, k, e, 0].mean(axis=1), x[:, k, e, epoch].mean(axis=1)
        out[:, e] = (s2 - s1) / (s2 + s1)
    return out


def ranksum(a, b):
    """Two-sided p of the Wilcoxon rank-sum test as Matlab's ranksum gives it (Methods, Statistics: "Matlab
    Statistics Toolbox"): the normal approximation with tie and continuity corrections, exact for small samples
    without ties (fewer than 10 in one group and 20 in all)."""
    pooled = np.concatenate([a, b])
    exact = min(len(a), len(b)) < 10 and len(pooled) < 20 and len(np.unique(pooled)) == len(pooled)
    return stats.mannwhitneyu(a, b, alternative="two-sided", method="exact" if exact else "asymptotic").pvalue


def units(m, reading):
    """O1: "a" every trial and electrode pair, "b" electrodes (mean over trials), "c" trials."""
    return m[~np.isnan(m)] if reading == "a" else np.nanmean(m, axis=0 if reading == "b" else 1)


def compare(ec, eo):
    """The tests of M5 on two sets of MIs. The paired test (O4) needs units that pair."""
    return {"ec": ec.mean(), "ec_sem": stats.sem(ec), "p_ec": stats.ttest_1samp(ec, 0).pvalue,
            "eo": eo.mean(), "eo_sem": stats.sem(eo), "p_eo": stats.ttest_1samp(eo, 0).pvalue,
            "p_diff": stats.ttest_ind(ec, eo).pvalue,
            "p_paired": stats.ttest_rel(ec, eo).pvalue if len(ec) == len(eo) else np.nan,
            "n_ec": len(ec), "n_eo": len(eo)}


def pair_blocks(d, p):
    """The distinct distance rows of a participant (one per stimulated pair) and how many rows each has."""
    r = d["distance_rows"][p]
    r = r[~np.isnan(r).all(axis=1)]
    cuts = np.flatnonzero(np.abs(np.diff(r, axis=0)).max(axis=1) > 0) + 1
    blocks = np.split(r, cuts)
    return np.array([b[0] for b in blocks]), [len(b) for b in blocks]


def beside(d, p, state, hz, gap=2.0):
    """Power at hz over the mean of the bins `gap` Hz below and above it: trial x electrode x epoch."""
    x, near = d["spectra"][state][p], [int(np.argmin(np.abs(d["f"] - v))) for v in (hz - gap, hz, hz + gap)]
    return x[:, near[1]] / (0.5 * (x[:, near[0]] + x[:, near[2]]))


def distances(d):
    """Distance rows matched to trials: {state: [trial x electrode per participant]}.

    The record does not say which row is which trial. P001 has its 14 eyes-closed trials, then its 14 task
    trials. P005 and P008 have rows grouped by stimulated pair (identical rows), so within each group the
    eyes-closed trials are taken first; rows of one group are equal, so only the group matters. P005 has 9
    eyes-closed trials and groups of 5, 4, 4, 4, so the group of 5 is given 3 of them (assumption). The
    all-NaN rows of P008 are dropped. `check` in the notebook tests the match on the stimulating electrodes.
    """
    rows = [r[~np.isnan(r).all(axis=1)] for r in d["distance_rows"]]
    out = {"EC": [rows[0][:14]], "EO": [rows[0][14:]]}
    for r in rows[1:]:
        cuts = np.flatnonzero(np.abs(np.diff(r, axis=0)).max(axis=1) > 0) + 1
        groups = np.split(np.arange(len(r)), cuts)
        first = [g[:(len(g) + 1) // 2] for g in groups]
        second = [g[(len(g) + 1) // 2:] for g in groups]
        out["EC"].append(r[np.concatenate(first)])
        out["EO"].append(r[np.concatenate(second)])
    return out


# --- static summation model ----------------------------------------------------------------------

def bin_power(x, hz, seconds=5.0):
    return np.abs(np.fft.rfft(x)[int(round(hz * seconds))]) ** 2


def summation(amplitude, strength, k=0.2, lead=0.015, length=0.030, fs=20000, seconds=5.0):
    """The model of the Results (first paragraph): 7 Hz sine plus the response to a pulse every 100 ms, the
    sum used where it exceeds 0 and the sine elsewhere. The response is t.exp(-k t), t in ms, scaled to a
    peak of `strength`. The sine's sign, the 30 ms length of the response and its onset 15 ms before each
    100 ms mark are those of the deposited series."""
    n, m = int(fs * seconds), int(length * fs)
    t, ms = np.arange(n) / fs, np.arange(m) / fs * 1e3
    r = ms * np.exp(-k * ms)
    pulses = np.zeros(n + m)
    pulses[np.arange(0, n + 1, fs // 10)] = 1
    shift = int(round(lead * fs))
    response = strength * np.convolve(pulses, r / r.max())[shift:shift + n]
    sine = -amplitude * np.sin(2 * np.pi * 7 * t)
    total = sine + response
    return sine, np.where(total > 0, total, sine)


# --- network model -------------------------------------------------------------------------------

def simulate(seed, conditions, n=100, reps=8, dt=1.0, width=None, burn=2000, second=True, by_tau=True):
    """Network model of the Methods (Computational Model) with the values of Table 2.

    conditions: list of (g1, g2, input). Returns the "synthetic ECoG", mean of Ve + Vi, at 1 ms, as time x
    condition x repetition, 5.12 s each before, during and after stimulation (the deposited epochs).
    tau dV/dt = a V + recurrent + F1 + F2 + bias + input + sqrt(2D) noise + S(t), Euler-Maruyama.
    Weights are 1/(rho N) with connection probability rho. Pulse, S then -S: `width` steps each; one step at
    dt = 1 ms (reading (a) of the claims file), 0.2 ms at dt = 0.1 ms (reading (b)).
    second=False leaves out the -S phase: S(t) sampled at whole milliseconds has its 200 us phase of +S at the
    first sample of a cycle and is 0 at the next, so -S is never seen (not in the claims file, shown).
    by_tau=False adds S(t) to dV/dt without dividing it by tau, which departs from the printed equation (shown).
    """
    rng = np.random.default_rng(seed)
    te, ti, a, rho, bias, amp, noise = 10.0, 6.6, -1.5, 0.8, -0.23, 0.20, np.sqrt(2 * 0.01)
    h0, h1, h2, d1, d2 = -0.50, -0.30, 0.15, int(round(65 / dt)), int(round(290 / dt))
    width = width or (1 if dt == 1.0 else int(round(0.2 / dt)))
    cond = np.repeat(np.array(conditions, float), reps, axis=0)
    g1, g2, drive = cond[:, [0]], cond[:, [1]], cond[:, [2]]
    b = len(cond)
    w = [((rng.random((n, n)) < rho) / (rho * n)).T for _ in range(6)]

    def f(v, h):
        return 1 / (1 + np.exp(np.clip(-35 * (v - h), -500, 500)))

    every, length = int(round(1 / dt)), d2 + 1
    ve, vi = rng.normal(-0.2, 0.05, (b, n)), rng.normal(-0.2, 0.05, (b, n))
    past = np.broadcast_to(ve, (length, b, n)).copy()
    out = np.zeros((15360, b))
    start, on, off = int(burn / dt), int((burn + 5120) / dt), int((burn + 10240) / dt)
    period, sq = int(round(100 / dt)), np.sqrt(dt) * noise
    for k in range(int((burn + 15360) / dt)):
        s = 0.0
        if on <= k < off:
            r = (k - on) % period
            s = amp if r < width else -amp if second and r < 2 * width else 0.0
        fe, fi = f(ve, h0), f(vi, h0)
        de = (a * ve + fe @ w[0] - fi @ w[1] + g1 * (f(past[(k - d1) % length], h1) @ w[2])
              + g2 * (f(past[(k - d2) % length], h2) @ w[3]) + bias + drive + (s if by_tau else s * te))
        di = a * vi + fe @ w[4] - fi @ w[5] + (s if by_tau else s * ti)
        ve = ve + dt / te * de + sq / te * rng.standard_normal((b, n))
        vi = vi + dt / ti * di + sq / ti * rng.standard_normal((b, n))
        past[(k + 1) % length] = ve
        j = k - start
        if j >= 0 and j % every == 0:
            out[j // every] = (ve + vi).mean(axis=1)
    return out.reshape(15360, len(conditions), reps)


def epoch_spectra(x):
    """Periodogram of each 5.12 s epoch: frequencies, list of three arrays frequency x condition x repetition."""
    out = []
    for i in range(3):
        y = x[5120 * i:5120 * (i + 1)]
        out.append(np.abs(np.fft.rfft(y - y.mean(axis=0), axis=0)) ** 2 / 5120)
    return np.fft.rfftfreq(5120, 1e-3), out


def claim_seed(claim, extra=0):
    return zlib.crc32(f"alagapan-2016/{claim}".encode()) + extra


def run_job(job):
    """One simulation, reduced to per repetition powers; a top-level function so that processes can take it."""
    name, seed, conditions, options = job
    x = simulate(seed, conditions, **options)
    f, spectra = epoch_spectra(x)
    band, ten = np.flatnonzero((f > 4) & (f < 15)), int(np.argmin(np.abs(f - 10)))
    near = np.arange(ten - 1, ten + 2)
    peak = band[np.argmax(spectra[0].mean(axis=2)[band], axis=0)]
    rows = []
    for c, (g1, g2, drive) in enumerate(conditions):
        k = np.flatnonzero(np.abs(f - f[peak[c]]) < 1.5)
        rows.append({"job": name, "seed": seed, "g1": g1, "g2": g2, "input": drive, "peak_hz": f[peak[c]],
                     "peak_before": spectra[0].mean(axis=2)[peak[c], c],
                     "end": [s[k, c].max(axis=0) for s in spectra],       # height of the endogenous peak
                     "ten": [s[near, c].max(axis=0) for s in spectra],    # 10 Hz, nearest three bins
                     "sd": x[:5120, c].std(axis=0).mean(), "mean": x[:5120, c].mean()})
    return rows
