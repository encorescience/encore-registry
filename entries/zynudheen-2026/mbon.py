"""Loading and response measures for dandiset 002133 (Aliyam Veetil Zynudheen et al. 2026).

The dandiset holds one NWB file per bee: sorted spike times (`units`), the trial table
(`intervals/trials`, 80 trials of 8 stimuli in the pre-conditioning stage) and the authors'
trial-aligned firing rates (`processing/ecephys/trial_firing_rates`). Files are streamed from
the archive with remfile and h5py, at the pinned version `VERSION`.

Where each parameter comes from:

- `STIMULI`, the six stimuli of the paper (Methods 2.4, "2 different lights, 2 different odours,
  and 2 odour-light compounds"). The files also hold green light (L3) and geraniol (O3), which
  the paper does not mention; they are left out of the main analysis (a variant includes them).
- `PAPER_BEES_EXCLUDED`, bees bee038 and bee039, which are in the dandiset but not in the paper's
  Supplementary Table S2 (43 bees). An assumption, from the Table S2 bee list; it is checked by
  the unit count (140, Methods 2.6).
- The rate: each trial convolved with an asymmetric alpha kernel (Methods 2.9.1, citing Nawrot
  et al. 1999), the 10 trials averaged and the mean of the pre-stimulus second subtracted
  (Methods 2.9.1, "each trial included 1 second of pre-stimulus time"). The kernel width is open
  (claims file, reading K). `KERNEL_SIGMAS` holds the readings: the standard deviation 20*sqrt(2)
  ms that the files' own description of the authors' script gives (`trial_firing_rates`
  description, kernel_make_L('ALP', 20*sqrt(2) ms)), and the fixed widths 20, 50 and 100 ms of the
  claims file, read as the kernel's standard deviation (the width convention of Nawrot et al.
  1999). The kernel is shifted earlier by its median, as the files describe the authors' rate;
  this shift is applied to every width (an assumption for the fixed widths). The widths are
  nominal: the kernel is cut at 7 tau (141 samples for the authors' width, as the description
  says of kernel_make_L), so its actual standard deviation is about 7% smaller (26.3 ms for the
  authors' nominal 28.3 ms); `kernel_sd` gives it. The cut is the authors' own, as described.
- The response test (Methods 2.9.2): sigma is the standard deviation over -0.4 to 0 s of the
  trial-averaged, baseline-corrected rate (sample standard deviation, as MATLAB's std; a
  standard choice). Reading R 'a': the mean over 0 to 0.4 s exceeds 5 sigma; reading R 'b': the
  rate exceeds 5 sigma at any sample in 0 to 0.4 s (claims file, reading R). The claims file's
  variant, sigma from single trials, is the readings 'a_st' and 'b_st': sigma is the standard
  deviation of all samples of the 10 single-trial rates in -0.4 to 0 s, pooled (a choice: the
  claims file does not say how single trials enter); the latency and the AUC from the crossing
  then use that threshold too (columns with the suffix '_st').
- Latency: the first sample in 0 to 0.4 s above 5 sigma (Methods 2.9.3, Figure 2E).
- AUC: the integral of the positive part of the rate, over 0 to 0.4 s (reading A 'a', Methods
  2.9.4) or over 0.4 s from the threshold crossing (reading A 'b', Figure 2 legend; adopted, since
  Results 3.5 says the model's AUC was taken from 0 to 0.4 s because the model has no latency,
  which implies that the recordings' AUC started at the response). Where the rate never crosses,
  reading 'b' has no window and the 0 to 0.4 s AUC is used (a choice, see `aucs`).
- `MAIN_KERNEL`: the kernel the files describe for the authors' script, adopted as an assumption
  where the kernel readings give different outcomes. Response reading R 'b' is adopted likewise
  (Methods 2.9.2, "Units that never crossed the response threshold", and the latency of 2.9.3).
- Model (Methods 2.10, Supplementary Table S1): `simulate` integrates Equations 1 to 10 by Euler
  steps of 0.001 s; step amplitude 1 and 1 s before and after the 3 s step are the claims file's
  choices; the random weights are drawn in the notebook from each claim's seed.
"""
import json
import urllib.request

import h5py
import numpy as np
import remfile

DANDISET = "002133"
VERSION = "0.261207.1523"
API = "https://api.dandiarchive.org/api"

STIMULI = ["blue", "uv", "peppermint", "farnesol", "blue+peppermint", "uv+farnesol"]
EXTRA_STIMULI = ["green", "geraniol"]
LIGHTS = ["blue", "uv"]
ODOURS = ["peppermint", "farnesol"]
COMPOUNDS = ["blue+peppermint", "uv+farnesol"]
# the two stimulus sets of Methods 2.9.4: (light, odour, compound)
SETS = [("blue", "peppermint", "blue+peppermint"), ("uv", "farnesol", "uv+farnesol")]
PAPER_BEES_EXCLUDED = ["bee038", "bee039"]

DT = 0.001
T0, T1 = -1.0, 4.0  # analysis window, Methods 2.9.1
TIME = np.round(np.arange(T0, T1, DT), 6)
KERNEL_SIGMAS = {"authors 28.3 ms": 0.020 * np.sqrt(2), "20 ms": 0.020, "50 ms": 0.050,
                 "100 ms": 0.100}
MAIN_KERNEL = "authors 28.3 ms"


def list_assets(version=VERSION):
    url = f"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=200"
    with urllib.request.urlopen(url) as r:
        res = json.load(r)["results"]
    return sorted(res, key=lambda a: a["path"])


def version_metadata(version=VERSION):
    with urllib.request.urlopen(f"{API}/dandisets/{DANDISET}/versions/{version}/") as r:
        return json.load(r)


def _s(x):
    return x.decode() if isinstance(x, bytes) else x


def open_asset(asset):
    url = f"{API}/assets/{asset['asset_id']}/download/"
    return h5py.File(remfile.File(url), "r")


def load_bee(asset, stored_rates=False):
    """Read one bee's file: subject, depth, trials and spike times (and the stored rates)."""
    h = open_asset(asset)
    d = {"path": asset["path"], "subject": _s(h["general/subject/subject_id"][()])}
    d["depth_um"] = h["general/extracellular_ephys/electrodes/recording_depth_um"][:]
    d["session_start"] = _s(h["session_start_time"][()])
    t = h["intervals/trials"]
    d["trials"] = {k: (np.array([_s(v) for v in t[k][:]]) if t[k].dtype == object else t[k][:])
                   for k in t.keys() if k != "id"}
    u = h["units"]
    st, idx = u["spike_times"][:], u["spike_times_index"][:]
    d["spikes"] = np.split(st, idx[:-1])
    d["unit_id"] = u["id"][:]
    d["included"] = u["included_in_analysis"][:].astype(bool)
    d["exclusion_reason"] = [_s(v) for v in u["exclusion_reason"][:]]
    if stored_rates:
        g = h["processing/ecephys/trial_firing_rates"]
        d["fr_unit"], d["fr_trial"] = g["unit"][:], g["trial"][:]
        d["fr_basal"] = g["basal_rate"][:]
        d["fr"] = g["baseline_corrected_rate"][:]
        d["fr_time"] = h["processing/ecephys/firing_rate_time_axis/relative_time"][:]
    h.close()
    return d


def alpha_kernel(sigma, dt=DT):
    """Asymmetric alpha kernel with standard deviation sigma, unit sum, and its median shift.

    The alpha function t/tau^2 exp(-t/tau) has standard deviation sqrt(2) tau. Its length is
    7 tau (141 samples for sigma = 28.3 ms, as the files describe the authors' kernel)."""
    tau = sigma / np.sqrt(2)
    t = np.arange(0, 7 * tau + dt / 2, dt)
    k = t / tau ** 2 * np.exp(-t / tau)
    k /= k.sum()
    shift = int(np.searchsorted(np.cumsum(k), 0.5))  # median, in samples
    return k, shift


def kernel_sd(sigma, dt=DT):
    """Actual standard deviation (s) of the truncated kernel of nominal width sigma."""
    k, _ = alpha_kernel(sigma, dt)
    t = np.arange(len(k)) * dt
    m = (k * t).sum()
    return float(np.sqrt((k * (t - m) ** 2).sum()))


def trial_rates(spikes, onsets, sigma):
    """Single-trial rates (Hz) on TIME for each onset, from the spike times."""
    k, shift = alpha_kernel(sigma)
    pad = len(k) + 10
    n = len(TIME)
    out = np.zeros((len(onsets), n))
    for i, on in enumerate(onsets):
        rel = spikes[(spikes >= on + T0 - pad * DT) & (spikes < on + T1 + pad * DT)] - on
        bins = np.floor((rel - (T0 - pad * DT)) / DT + 1e-9).astype(int)
        train = np.bincount(bins, minlength=n + 2 * pad)[: n + 2 * pad].astype(float) / DT
        conv = np.convolve(train, k)[: n + 2 * pad]
        # conv[j] holds spikes up to bin j; shifting earlier by the median
        out[i] = conv[pad + shift: pad + shift + n]
    return out


def mean_rate(spikes, onsets, sigma, single=False):
    """Trial-averaged rate, baseline corrected by the mean of -1 to 0 s (Methods 2.9.1).

    With single=True also the single-trial rates, corrected by the same baseline."""
    tr = trial_rates(spikes, onsets, sigma)
    r = tr.mean(axis=0)
    b = r[TIME < 0].mean()
    return (r - b, tr - b) if single else r - b


def single_trial_sigma(trials):
    """Pooled standard deviation of the single-trial rates over -0.4 to 0 s (variant of sigma)."""
    return trials[:, (TIME >= -0.4) & (TIME < 0)].ravel().std(ddof=1)


def with_single_trial_sigma(rate, trials):
    """The measures under trial-averaged sigma, and under single-trial sigma with suffix '_st'."""
    m = response_measures(rate)
    st = response_measures(rate, sd=single_trial_sigma(trials))
    m.update({f"{k}_st": st[k] for k in ("sigma", "thr", "resp_a", "resp_b", "latency", "auc_b")})
    return m


def response_measures(rate, sd=None):
    """sigma, threshold, both response readings, latency and both AUC readings.

    sd: the sigma to use; by default the standard deviation of the rate over -0.4 to 0 s."""
    base = rate[(TIME >= -0.4) & (TIME < 0)]
    if sd is None:
        sd = base.std(ddof=1)
    thr = 5 * sd
    w = (TIME >= 0) & (TIME < 0.4)
    rw = rate[w]
    above = np.nonzero(rw > thr)[0]
    lat = TIME[w][above[0]] if len(above) else np.nan
    pos = np.clip(rate, 0, None)
    auc_a = pos[w].sum() * DT
    if len(above):
        wb = (TIME >= lat - 1e-9) & (TIME < lat + 0.4 - 1e-9)
        auc_b = pos[wb].sum() * DT
    else:
        auc_b = np.nan
    return {"sigma": sd, "thr": thr, "resp_a": bool(rw.mean() > thr), "resp_b": bool(len(above) > 0),
            "latency": lat, "auc_a": auc_a, "auc_b": auc_b,
            "peak": rw.max(), "late_mean": rate[(TIME >= 1) & (TIME < 3)].mean()}


def unit_table(bees, sigma, stimuli=STIMULI + EXTRA_STIMULI, onset_shift=0.0):
    """One row per unit and stimulus with the response measures, for one kernel width."""
    import pandas as pd
    rows = []
    for d in bees:
        tr = d["trials"]
        for k, sp in enumerate(d["spikes"]):
            for s in stimuli:
                on = tr["stimulus_onset"][tr["stimulus_name"] == s] + onset_shift
                m = with_single_trial_sigma(*mean_rate(sp, on, sigma, single=True))
                m.update(subject=d["subject"], unit=k, unit_id=int(d["unit_id"][k]),
                         included=bool(d["included"][k]), stimulus=s, n_trials=len(on))
                rows.append(m)
    return pd.DataFrame(rows)


def categorise(resp):
    """Category of one unit from a dict stimulus -> response (Methods 2.9.2, Figure 3C)."""
    light = any(resp[s] for s in LIGHTS)
    odour = any(resp[s] for s in ODOURS)
    comp = any(resp[s] for s in COMPOUNDS)
    if light and odour:
        return "bimodal"
    if light:
        return "unimodal light"
    if odour:
        return "unimodal odour"
    if comp:
        return "compound only"
    return "non-responsive"


def friedman(X):
    """Friedman test for an n x k array (rows = blocks), with MATLAB's tie correction.

    Returns chi2, p, mean ranks and the standard deviation of ranks used by multcompare."""
    from scipy import stats
    X = np.asarray(X, float)
    n, k = X.shape
    R = np.apply_along_axis(stats.rankdata, 1, X)
    mr = R.mean(axis=0)
    ss = n * ((mr - (k + 1) / 2) ** 2).sum()
    # tie-corrected variance of ranks (as MATLAB friedman: sigma^2 = sum of squared rank deviations / (n(k-1)))
    var = ((R - (k + 1) / 2) ** 2).sum() / (n * (k - 1))
    chi2 = ss / var if var > 0 else 0.0
    p = stats.chi2.sf(chi2, k - 1)
    return chi2, p, mr, np.sqrt(var)


def tukey_kramer_ranks(mr, sigma, n):
    """Tukey-Kramer comparisons of Friedman mean ranks, as MATLAB multcompare(friedman stats).

    The standard error of a difference is sigma * sqrt(2 / n); p from the studentized range
    with k groups and infinite degrees of freedom."""
    from scipy import stats
    k = len(mr)
    se = sigma * np.sqrt(2.0 / n)
    out = {}
    for i in range(k):
        for j in range(i + 1, k):
            q = abs(mr[i] - mr[j]) / se * np.sqrt(2)
            out[(i, j)] = (mr[i] - mr[j], float(stats.studentized_range.sf(q, k, np.inf)))
    return out


# ---------------------------------------------------------------- per-unit selections and measures

def response_matrix(table, R):
    """Unit x stimulus booleans for response reading R ('a' or 'b')."""
    return table.pivot_table(index=["subject", "unit"], columns="stimulus",
                             values=f"resp_{R}", aggfunc="first").astype(bool)


def measure_matrix(table, col):
    return table.pivot_table(index=["subject", "unit"], columns="stimulus", values=col,
                             aggfunc="first")


def categories(resp):
    import pandas as pd
    return pd.Series({i: categorise(row.to_dict()) for i, row in resp.iterrows()})


def compound_responders(resp, cats, own=True):
    """Units of each category that respond to a compound.

    own=True: a compound of a set whose light or odour the unit responds to (Results 3.1, "a
    compound stimulus that included that stimulus element"); own=False: either compound."""
    import pandas as pd
    out = {}
    for i, row in resp.iterrows():
        if own:
            out[i] = any(row[C] and (row[L] or row[O]) for L, O, C in SETS)
        else:
            out[i] = bool(row[list(COMPOUNDS)].any())
    return pd.Series(out)


def _sfx(R):
    return "_st" if R.endswith("_st") else ""


def latencies(table, R):
    """Unit x stimulus latency, NaN where the unit does not respond under reading R."""
    lat = measure_matrix(table, "latency" + _sfx(R))
    resp = response_matrix(table, R)
    return lat.where(resp)


def aucs(table, A, R="b"):
    """Unit x stimulus AUC. Reading 'b' falls back to the 0 to 0.4 s window where the rate never
    crosses the threshold (no crossing, no window; a choice stated in the notebook). Under a
    response reading with single-trial sigma, the crossing is that of its threshold."""
    a = measure_matrix(table, "auc_a")
    if A == "a":
        return a
    b = measure_matrix(table, "auc_b" + _sfx(R))
    return b.fillna(a)


def contrast(c, x):
    s = c + x
    return np.where(s > 0, (c - x) / np.where(s > 0, s, 1), np.nan)


def band_counts(v, lo=-0.05, hi=0.05):
    v = np.asarray(v, float)
    v = v[~np.isnan(v)]
    return {"n": len(v), "band": int(((v >= lo) & (v <= hi)).sum()), "below": int((v < lo).sum()),
            "above": int((v > hi).sum()), "min": float(v.min()) if len(v) else np.nan,
            "max": float(v.max()) if len(v) else np.nan}


# ---------------------------------------------------------------- rate propagation model (Methods 2.10)

# Table S1, A3d-MBON parallel feedforward inhibition column (fixed weights)
TABLE_S1_A3D = dict(wropn=50, wrvpn=50, wiopn=3000, wivpn=3000, k=1, wo=0.1, wl=1, wv=0.1,
                    wbr=10, wabr=10, wa3=100, w1=10, w2=10, w3=10, w4=10, w5=10, w6=10, w7=10,
                    w8=10, w9=10, w10=10)
# Table S1, A3v-KC feedback columns (bimodal and unimodal MBON)
TABLE_S1_A3V = dict(TABLE_S1_A3D, waopn=0.1, wavpn=0.2, w5=100)
TABLE_S1_A3V_UNI = dict(TABLE_S1_A3V, w4=100)


def simulate(w, light, odour, inhibition="A3d", t_pre=1.0, t_stim=3.0, t_post=1.0, amp=1.0,
             dt=0.001, kc_col_decay="wc"):
    """Euler integration of Equations 1 to 10 (Methods 2.10), dt = 0.001 s.

    inhibition 'A3d': Equations 1-5 without the A3v term, 7 and 8-10 with A3d.
    inhibition 'A3v': Equations 1-6 and 8-10 without the A3d term.
    kc_col_decay: 'wc' as Equation 4 is printed, or 'wl' (claims file, readings of Equation 4).
    Step amplitude `amp` and the padding t_pre, t_post are not given by the paper (the claims
    file's choices: 1, and 1 s each). Returns the time axis (s from onset) and a dict of rates."""
    n = int(round((t_pre + t_stim + t_post) / dt))
    t = np.arange(n) * dt - t_pre
    I = ((t >= 0) & (t < t_stim)).astype(float) * amp
    Io, Iv = I * odour, I * light
    names = ["PNo", "ao", "PNv", "av", "KClip", "KCcol", "KCbr", "A3v", "A3d", "MBONbi", "MBONl",
             "MBONo"]
    out = {k: np.zeros(n) for k in names}
    x = {k: 0.0 for k in names}
    wcol = w["wc"] if kc_col_decay == "wc" else w["wl"]
    for i in range(n):
        dPNo = -w["wropn"] * x["PNo"] + w["wiopn"] * (Io[i] - x["ao"])
        dao = -w["k"] * x["ao"] + w["waopn"] * x["PNo"]
        dPNv = -w["wrvpn"] * x["PNv"] + w["wivpn"] * (Iv[i] - x["av"])
        dav = -w["k"] * x["av"] + w["wavpn"] * x["PNv"]
        a3v = x["A3v"] if inhibition == "A3v" else 0.0
        a3d = x["A3d"] if inhibition == "A3d" else 0.0
        dKClip = -w["wl"] * x["KClip"] + w["wo"] * dPNo - w["wn"] * a3v
        dKCcol = -wcol * x["KCcol"] + w["wv"] * dPNv - w["wn"] * a3v
        dKCbr = -w["wbr"] * x["KCbr"] + w["wc"] * dPNv * dPNo
        dA3v = -w["wa3"] * x["A3v"] + w["wabr"] * x["KCbr"] if inhibition == "A3v" else 0.0
        dA3d = -w["wa3"] * x["A3d"] + w["wabr"] * x["KCbr"] if inhibition == "A3d" else 0.0
        dbi = -w["w1"] * x["MBONbi"] + w["w2"] * x["KClip"] + w["w3"] * x["KCcol"] \
            + w["w4"] * x["KCbr"] - w["wn"] * a3d
        dl = -w["w5"] * x["MBONl"] + w["w6"] * x["KCcol"] + w["w7"] * x["KCbr"] - w["wn"] * a3d
        do = -w["w8"] * x["MBONo"] + w["w9"] * x["KClip"] + w["w10"] * x["KCbr"] - w["wn"] * a3d
        for k, dv in zip(names, [dPNo, dao, dPNv, dav, dKClip, dKCcol, dKCbr, dA3v, dA3d, dbi, dl,
                                 do]):
            x[k] += dt * dv
            out[k][i] = x[k]
    return t, out


def model_auc(t, r, dt=0.001):
    """Positive area of a simulated rate from 0 to 0.4 s (Results 3.5)."""
    w = (t >= 0) & (t < 0.4)
    return np.clip(r[w], 0, None).sum() * dt


def stored_unit_table(asset, stimuli=STIMULI + EXTRA_STIMULI):
    """The same measures from the authors' stored rates (`trial_firing_rates`), as a reading of K.

    The stored rate of each trial is baseline corrected by the authors' basal rate (mean before
    onset, from spikes from -2.5 s, as its description says); the 10 trials are averaged on the
    stored 1 kHz axis, restricted to TIME, and the measures applied unchanged."""
    import pandas as pd
    h = open_asset(asset)
    subject = _s(h["general/subject/subject_id"][()])
    names = np.array([_s(v) for v in h["intervals/trials/stimulus_name"][:]])
    included = h["units/included_in_analysis"][:].astype(bool)
    uid = h["units/id"][:]
    g = h["processing/ecephys/trial_firing_rates"]
    fu, ft = g["unit"][:], g["trial"][:]
    ftime = np.round(h["processing/ecephys/firing_rate_time_axis/relative_time"][:], 6)
    sel = np.nonzero(np.isin(ftime, TIME))[0]
    fr = g["baseline_corrected_rate"][:, sel[0]: sel[-1] + 1]
    h.close()
    rows = []
    for k in range(len(uid)):
        for s in stimuli:
            idx = (fu == k) & np.isin(ft, np.nonzero(names == s)[0])
            m = with_single_trial_sigma(fr[idx].mean(axis=0), fr[idx])
            m.update(subject=subject, unit=k, unit_id=int(uid[k]), included=bool(included[k]),
                     stimulus=s, n_trials=int(idx.sum()))
            rows.append(m)
    return pd.DataFrame(rows)
