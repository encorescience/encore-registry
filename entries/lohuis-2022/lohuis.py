"""Loading and measures for EBRAINS dataset 10.25493/Q8R8-24V (v1.0), "Audio-visual change
detection task in mice", as used to test Oude Lohuis, Marchesi, Pennartz & Olcese (2022), J
Neurosci 42(26):5229-5245.

Every file is streamed from the EBRAINS data proxy into memory with fsspec; nothing is written to
disk. All times in the files are microseconds (dataset documentation, "CHDET - Data
Organization.pdf"); this module converts to seconds where it says so.

Where each parameter comes from:
- Last 20 trials of each session discarded: paper, Methods, "Audiovisual change detection task",
  paragraph 5 ("these last 20 trials were always discarded from all analyses").
- Session exclusion (false alarm rate above 50% to either spout; hit rate of 30% or less on
  maximal visual or auditory changes): paper, Methods, same section, paragraph 6.
- Unit quality (isolation distance above 10; under 0.1% of spikes within 1.5 ms; spikes in more
  than 90 of 100 bins of the session): paper, Methods, "Neural data processing". The dataset's
  QM_ISI_FA is documented as a percentage, so the threshold is QM_ISI_FA < 0.1. The 100 bins span
  the session's trials, from the first trial start to the last trial end (a standard choice; the
  paper says "the entire session").
- Response windows for responsiveness (-0.5 to 0 s against 0 to 0.5 s) and the Bayesian paired
  one-sided t-test with BF > 3: Figure 1E legend, as the claim's criterion gives it.
- Bayes factors: JZS (Cauchy prior on effect size) as in Rouder et al. 2009, which the paper cites
  (Methods, Statistics). The prior scale is open; the claims file names r = 0.707 and r = 1.
  One-sided factors integrate the noncentral t likelihood over the half-Cauchy prior (Morey &
  Wagenmakers 2014), the method of the BayesFactor package and JASP.
- Signal detection model: the two-alternative detection model of Sridharan et al. 2014 (paper,
  Methods, "Behavior: analysis of performance"), in the form of the authors' deposited code
  (matlab_code/Utils/Psychometrics/MLE_4ADC.m and MOL_Fit_2ADC_Full_Session.m, in the dataset):
  respond at the location whose evidence minus criterion is largest and positive, unit normal
  noise, empty cells of the contingency table set to 1, fit per difficulty with four free
  parameters (d'vis, d'aud, cvis, caud). The deposited PsychometricCurves_V1PPC_Inhibition.m
  first sets response rates of 0 and 1 to 1/50 and 49/50 (fit_adc2, clamp="rates").
"""
import io
import json
import urllib.parse
import urllib.request

import fsspec
import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import integrate, optimize, special, stats

KG_ID = "ba41de6c-1b30-4f48-89c4-a6eb47b2c549"
DOI = "10.25493/Q8R8-24V"
VERSION = "v1.0"
PROXY = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
ROOT = "ChangeDetectionDataset/CHDET/"

# Cohorts as the dataset's documentation lists them ("CHDET - Data Organization.pdf")
MST_MICE = ["2003", "2004", "2007", "2009", "2010", "2011", "2012", "2013", "2019", "2020",
            "2021", "2022", "2023", "2026", "2027", "2030", "2031"]
NE_MICE = ["1008", "1009", "1011", "1012", "1013", "2032", "2033"]
PPC_OPTO_MICE = ["2009", "2010", "2011", "2012", "2013"]

TRIAL_FIELDS = ["trialType", "visualOriChange", "audioFreqChange", "audioOctChange", "hasphotostim",
                "stimChange", "responseSide", "correctResponse", "noResponse", "vecResponse",
                "visualOriChangeNorm", "audioFreqChangeNorm", "audioOctChangeNorm",
                "visualOriPostChangeNorm", "audioFreqPostChangeNorm", "audioOctPostChangeNorm",
                "visualOriPreChangeNorm", "audioFreqPreChangeNorm", "audioOctPreChangeNorm",
                "trialNum", "responseLatency", "session_ID", "leftCorrect", "rightCorrect",
                "optoStart", "optoEnd", "trialStart", "trialEnd", "PostChangeOptoStart"]


def list_files():
    """Every object of the dataset version, with its size and hash, from the data proxy."""
    objs, marker = [], None
    while True:
        url = PROXY + "?limit=1000" + (f"&marker={urllib.parse.quote(marker)}" if marker else "")
        with urllib.request.urlopen(url) as r:
            page = json.load(r)["objects"]
        objs += page
        if len(page) < 1000:
            return pd.DataFrame(objs)
        marker = page[-1]["name"]


def read_bytes(name):
    with fsspec.open(f"{PROXY}/{urllib.parse.quote(name)}", "rb") as f:
        return f.read()


def load_mat(name):
    return sio.loadmat(io.BytesIO(read_bytes(name)), squeeze_me=True, struct_as_record=False)


def _arr(v):
    return v if isinstance(v, np.ndarray) else np.array([v])


def load_session_table(files):
    """One row per sessionData.mat, with the fields used here and the files present beside it."""
    names = set(files.name)
    rows = []
    paths = sorted(n for n in names if n.startswith(ROOT) and n.endswith("/sessionData.mat"))
    from concurrent.futures import ThreadPoolExecutor

    def one(p):
        s = load_mat(p)["sessionData"]
        d = p.rsplit("/", 1)[0]
        r = {k: getattr(s, k, None) for k in
             ["mousename", "Experiment", "session_ID", "Probe1_Area", "Probe2_Area", "Probe3_Area",
              "UseOpto", "PhotostimArea", "Photostimpower", "MuscimolArea", "auChangeUnit", "UseConflictTrials",
              "VisualLeftCorrectSide", "EyeFilmed", "t_start", "t_stop", "t_unit"]}
        r["folder_experiment"] = p.split("/")[2]
        r["folder_mouse"] = p.split("/")[3]
        r["dir"] = d
        r["has_spikes"] = d + "/spikeData.mat" in names
        r["has_video"] = d + "/videoData.mat" in names
        r["areas"] = ",".join(str(a) for a in (r["Probe1_Area"], r["Probe2_Area"], r["Probe3_Area"])
                              if isinstance(a, str))
        return r

    with ThreadPoolExecutor(16) as ex:
        rows = list(ex.map(one, paths))
    return pd.DataFrame(rows)


def load_trials(dirs):
    """All trials of the given session folders, one row per trial. Times stay in microseconds."""
    from concurrent.futures import ThreadPoolExecutor

    def one(d):
        t = load_mat(d + "/trialData.mat")["trialData"]
        out = {}
        for k in TRIAL_FIELDS:
            v = getattr(t, k, None)
            if v is not None:
                out[k] = list(v) if v.dtype == object else v
        out["lickTime"] = [np.atleast_1d(x).astype(float) for x in t.lickTime]
        out["lickSide"] = [x if isinstance(x, str) else "" for x in t.lickSide]
        out["rewardTime"] = [float(np.atleast_1d(x)[0]) if np.size(x) else np.nan for x in t.rewardTime]
        return pd.DataFrame(out)

    with ThreadPoolExecutor(16) as ex:
        return pd.concat(list(ex.map(one, list(dirs))), ignore_index=True)


def drop_last_trials(trials, n=20):
    """Discard the last n trials of each session (paper, Methods, paragraph 5 of the task)."""
    last = trials.groupby("session_ID").trialNum.transform("max")
    return trials[trials.trialNum <= last - n].copy()


def annotate(trials, sessions):
    """Add the response as a modality ('A', 'V', 'N'), the level of change (1 = none, 2 =
    threshold, 3 = maximal in the two-level sessions) and reaction time in ms."""
    t = trials.merge(sessions[["session_ID", "mousename", "folder_experiment", "VisualLeftCorrectSide",
                               "PhotostimArea", "auChangeUnit"]], on="session_ID", how="left")
    t["resp"] = t.vecResponse.map({1: "A", 2: "V", 3: "N"})
    t["vis_level"] = t.visualOriChangeNorm
    t["aud_level"] = t.audioFreqChangeNorm
    t["rt_ms"] = t.responseLatency / 1e3
    t["opto_onset_ms"] = (t.optoStart - t.stimChange) / 1e3
    return t


def session_performance(t):
    """Per session, hit rates at the maximal change and false alarm rates to each spout, on
    trials without photostimulation."""
    def one(g):
        c = g[g.hasphotostim == 0]
        v = c[c.trialType == "X"]
        a = c[c.trialType == "Y"]
        vm = v[v.vis_level == v.vis_level.max()] if len(v) else v
        am = a[a.aud_level == a.aud_level.max()] if len(a) else a
        p = c[c.trialType == "P"]
        return pd.Series(dict(hit_vis_max=(vm.resp == "V").mean(), hit_aud_max=(am.resp == "A").mean(),
                              fa_vis=(p.resp == "V").mean(), fa_aud=(p.resp == "A").mean(),
                              n_trials=len(g), n_opto=int(g.hasphotostim.sum())))
    perf = t.groupby("session_ID").apply(one)
    perf["excluded"] = ((perf.fa_vis > 0.5) | (perf.fa_aud > 0.5) |
                        (perf.hit_vis_max <= 0.3) | (perf.hit_aud_max <= 0.3))
    return perf


def load_units(d, t_first, t_last, t_start=None, t_stop=None):
    """Units of one session folder: area, quality metrics, depth, layer, waveform trough-to-peak
    delay, and spike times in seconds. Presence counts the bins, of 100 between t_first and
    t_last (microseconds), with at least one spike; when t_start and t_stop are given, the same
    count over the session's t_start to t_stop is added as present_bins_session."""
    s = load_mat(d + "/spikeData.mat")["spikeData"]
    area = _arr(s.area)
    n = len(area)
    ts_all = s.ts if (isinstance(s.ts, np.ndarray) and s.ts.dtype == object) else [s.ts]
    wf_all = s.meanwf if (isinstance(s.meanwf, np.ndarray) and s.meanwf.dtype == object) else [s.meanwf]
    edges = np.linspace(t_first, t_last, 101)
    rows = []
    for i in range(n):
        ts = np.sort(np.atleast_1d(ts_all[i]).astype(float))
        h = np.histogram(ts, edges)[0]
        extra = {}
        if t_start is not None:
            extra["present_bins_session"] = int((np.histogram(ts, np.linspace(t_start, t_stop, 101))[0] > 0).sum())
        rows.append(dict(**extra, cell_ID=_arr(s.cell_ID)[i], session_ID=_arr(s.session_ID)[i], area=area[i],
                         iso=float(_arr(s.QM_IsolationDistance)[i]), isi_fa=float(_arr(s.QM_ISI_FA)[i]),
                         coverage=float(_arr(s.coverage)[i]), present_bins=int((h > 0).sum()),
                         depth=float(_arr(s.ChannelY)[i]), layer=_arr(s.Layer)[i],
                         ptt_ms=trough_to_peak_ms(np.atleast_1d(wf_all[i]).astype(float)),
                         wf_samples=int(np.size(wf_all[i])),
                         ts=ts / 1e6))
    return pd.DataFrame(rows)


def quality(units):
    """Single-unit criteria of the paper (Methods, Neural data processing)."""
    return (units.iso > 10) & (units.isi_fa < 0.1) & (units.present_bins > 90)


def trough_to_peak_ms(wf, fs=32000.0):
    """Delay from the trough of the mean waveform to the following peak, in ms; the recordings
    are sampled at 32 kHz (paper, Methods). The waveform's sampling rate is not given in the
    files; 32 kHz is assumed and the number of samples is printed in the notebook."""
    if wf.size < 5 or not np.all(np.isfinite(wf)):
        return np.nan
    i = int(np.argmin(wf))
    if i >= wf.size - 1:
        return np.nan
    j = i + int(np.argmax(wf[i:]))
    return (j - i) / fs * 1e3


def window_counts(ts, events, start, stop):
    """Spike counts of one unit in [event + start, event + stop) for each event (seconds)."""
    lo = np.searchsorted(ts, events + start)
    hi = np.searchsorted(ts, events + stop)
    return hi - lo


# Bayes factors ---------------------------------------------------------------------------------

def _bf_two_sided(t, df, neff, r):
    """Rouder et al. 2009, equation 1 (the g-prior form of the JZS Bayes factor)."""
    def f(g):
        a = 1 + neff * g * r ** 2
        return a ** -0.5 * (1 + t ** 2 / (a * df)) ** (-(df + 1) / 2) * (2 * np.pi) ** -0.5 * g ** -1.5 * np.exp(-1 / (2 * g))
    num = integrate.quad(f, 0, np.inf, limit=200)[0]
    return num / (1 + t ** 2 / df) ** (-(df + 1) / 2)


def bf_ttest_t(t, n, r=0.707, alternative="two-sided", n2=None):
    """JZS Bayes factor BF10 for a t statistic. One-sample or paired when n2 is None (n pairs),
    else independent samples. alternative 'greater' or 'less' restricts the Cauchy prior on the
    effect size to one side (Morey & Wagenmakers 2014), integrating the noncentral t likelihood.
    For |t| > 8 the noncentral t density overflows; there the posterior mass on the other side is
    negligible, and the one-sided factor is taken as twice the two-sided one in the direction of t
    and 0 in the other."""
    if not np.isfinite(t):
        return np.nan
    if n2 is None:
        df, neff = n - 1, n
    else:
        df, neff = n + n2 - 2, n * n2 / (n + n2)
    if alternative == "two-sided":
        return _bf_two_sided(t, df, neff, r)
    if alternative == "less":   # by symmetry; integrating over the negative half underflows
        return bf_ttest_t(-t, n, r, "greater", n2)
    if t < -8:
        return 0.0
    if t > 8:
        return 2 * _bf_two_sided(t, df, neff, r)
    a, b = 0, np.inf

    def f(delta):
        nc = delta * np.sqrt(neff)
        try:
            p = stats.nct.pdf(t, df, nc)
        except OverflowError:
            p = np.nan
        if not np.isfinite(p):  # the noncentral t is close to N(nc, 1 + nc^2 / 2df) where scipy fails
            p = stats.norm.pdf(t, nc, np.sqrt(1 + nc ** 2 / (2 * df)))
        return p * 2 * stats.cauchy.pdf(delta, 0, r)
    mode = t / np.sqrt(neff)
    brk = [x for x in (mode - 5 / np.sqrt(neff), mode, mode + 5 / np.sqrt(neff)) if a < x < b]
    edges = [a] + brk + [b]
    num = sum(integrate.quad(f, lo, hi, limit=200)[0] for lo, hi in zip(edges[:-1], edges[1:]))
    out = num / stats.t.pdf(t, df)
    if not np.isfinite(out):
        return 2 * _bf_two_sided(t, df, neff, r) if t > 0 else 0.0
    return out


_TCRIT = {}


def t_crit_one_sided(n, r=0.707, bf=3.0):
    """The t above which the one-sided paired BF (effect in the direction of t) exceeds bf, for n
    pairs. The one-sided factor increases with t, so a neuron is responsive exactly when its t
    exceeds this value; this saves computing a factor for every neuron."""
    key = (int(n), float(r), float(bf))
    if key not in _TCRIT:
        _TCRIT[key] = optimize.brentq(lambda t: np.log(bf_ttest_t(t, n, r, "greater")) - np.log(bf), 0.01, 7.5)
    return _TCRIT[key]


def bf_paired(x, y, r=0.707, alternative="two-sided"):
    d = np.asarray(x, float) - np.asarray(y, float)
    d = d[np.isfinite(d)]
    n = d.size
    if n < 2 or np.std(d, ddof=1) == 0:
        return np.nan, np.nan, n
    t = d.mean() / (d.std(ddof=1) / np.sqrt(n))
    return bf_ttest_t(t, n, r, alternative), d.mean() / d.std(ddof=1), n


def bf_indep(x, y, r=0.707):
    x, y = np.asarray(x, float), np.asarray(y, float)
    t, _ = stats.ttest_ind(x, y)
    sp = np.sqrt(((x.size - 1) * x.var(ddof=1) + (y.size - 1) * y.var(ddof=1)) / (x.size + y.size - 2))
    return bf_ttest_t(t, x.size, r, n2=y.size), (x.mean() - y.mean()) / sp


# Signal detection model ------------------------------------------------------------------------

_U = np.linspace(0, 12, 1201)


def _p_first(lo, shift):
    """Integral over e > lo of Phi(e + shift) phi(e), on a grid of 1201 points over 12 SD."""
    e = lo + _U
    return np.trapezoid(special.ndtr(e + shift) * np.exp(-0.5 * e ** 2) / np.sqrt(2 * np.pi), e)


def adc2_probs(dv, da, cv, ca):
    """Response probabilities of the two-alternative detection model (Sridharan et al. 2014, as in
    the deposited MLE_4ADC.m and MOL_Gen2ADC.m): rows stimulus (visual, auditory, catch), columns
    response (visual, auditory, none). Evidence at each location is unit normal noise plus d' when
    the signal is there; the response goes to the location with the largest evidence minus
    criterion when it exceeds its criterion. The integrals over the noise are taken on a fixed
    grid (a standard numerical choice)."""
    P = np.zeros((3, 3))
    for i, (xv, xa) in enumerate([(1, 0), (0, 1), (0, 0)]):
        mv, ma = dv * xv, da * xa
        P[i, 0] = _p_first(cv - mv, mv - cv + ca - ma)
        P[i, 1] = _p_first(ca - ma, ma - ca + cv - mv)
        P[i, 2] = special.ndtr(cv - mv) * special.ndtr(ca - ma)
    return P


def fit_adc2(counts, method="ml", clamp="cells", full=False):
    """Fit d'vis, d'aud, cvis, caud to a 3 x 3 table of counts (rows visual, auditory, catch
    trials; columns visual, auditory, no response). method 'ml': maximum likelihood on counts;
    'ls': least squares on response rates (the two readings of the claims file). clamp 'cells':
    zero cells are set to 1, as in the deposited MOL_Fit_2ADC_Full_Session.m; 'rates': response
    rates of 0 and 1 in a row are first set to 1/50 and 49/50 and the counts recomputed, as the
    deposited PsychometricCurves_V1PPC_Inhibition.m does before calling it. With full=True the
    scipy result is returned, with its convergence status."""
    C = np.asarray(counts, float).copy()
    if clamp == "rates":
        n = C.sum(1, keepdims=True)
        R = C / n
        R[R == 0] = 1 / 50
        R[R == 1] = 1 - 1 / 50
        C = R * n
    C[C == 0] = 1
    rates = C / C.sum(1, keepdims=True)

    def loss(th):
        P = np.clip(adc2_probs(*th), 1e-9, 1)
        if method == "ml":
            return -(C * np.log(P)).sum()
        return ((P - rates) ** 2).sum()

    best = None
    for x0 in ([1.0, 1.0, 1.0, 1.0], [2.0, 2.0, 1.5, 1.5]):
        res = optimize.minimize(loss, x0, method="Nelder-Mead",
                                options=dict(xatol=1e-4, fatol=1e-6, maxiter=4000))
        if best is None or res.fun < best.fun:
            best = res
    return best if full else best.x

