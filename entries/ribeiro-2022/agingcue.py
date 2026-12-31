"""Loading and measures for OpenNeuro ds003690 (EEG and pupil, young and older adults, cued reaction time tasks).

Everything is read into memory from the pinned snapshot; nothing is written to disk. `parse_trials` gives the trials of a task
run and `process_participant` streams the five recordings of one participant and returns per-trial measures.

Where each parameter comes from ("claims header" is the opening comment of claims/ribeiro-2022.yaml, which cites the
paper or its Matlab code; "code" is github.com/CIBIT-ICNAS/2021_Ribeiro_BrainVariability_Aging at commit e26e2e2):

- Reference M1/M2, 0.1-35 Hz filter of order 16500, 1-100 Hz filter of order 1650 for the ICA, runs merged for the ICA:
  Methods, EEG data acquisition and pre-processing; code preprocessing_eeg/eeglab_analysis_1.m and _2a.m.
- Bad channels: the dataset's own *_eeg.json (SubjectArtefactDescription), interpolated with spherical splines (code interpol).
- Epochs, baseline, 1 to 1.5 s window, trial classes: claims header [EEG trials], [Pupil trials]; code Figure2C, Figure4.
- Spectra and FOOOF settings: claims header [EEG spectra], [Pupil spectra], open detail D.
- Slow phase: claims header [Slow phase]; filter orders are the defaults of EEGLAB's pop_eegfiltnew (code).
- Skipped correlation: Robust Correlation toolbox (Methods), bivariate_outliers.m and idealf.m of github.com/CPernet/Robust-Correlations.
- ASSUMPTIONS, for the steps the authors did by eye (claims header, open detail A):
  * ocular components (reading A1): |r| of 0.5 or more with the VEO or HEO channel, or class "eye blink" of ICLabel;
  * nonbrain components (reading A2): A1 and every component whose most likely ICLabel class is muscle, eye, heart,
    line noise or channel noise;
  * EEG periods with artefacts: 1 s windows (step 0.5 s) with a peak-to-peak above 200 uV in any of the 59 channels after
    cleaning (at 100 to 150 uV strong alpha rhythm, which is not an artefact, is flagged in some participants); 100 uV is run as a
    variant. An epoch that touches such a window is left out. The epoch is -0.2 to 6 s around the cue for the evoked responses, as
    preprocessing_eeg/eeglab_analysis_3.m cuts it after the periods are removed, and -3.5 to 0 s for the spectra (pre_stimulus_power_spectrum.m);
  * pupil epochs, inspected by eye from -0.2 to 6 s (Methods, Pupil data acquisition): left out when over half of the baseline or of the 1 to
    2.5 s after the cue is interpolated, or when one interpolated gap longer than 1 s touches -0.2 to 6 s.
- Pupil blinks: `stublinks` is a port of stublinks.m by G. Siegle, the script the Methods name, from the address they give
  (http://www.pitt.edu/~gsiegle/stublinks.m, sha256 6afad23b...3667238), called as preprocessing_pupil/pupil_analysis_2_removeblinks.m
  calls it (lrtask = 0). `step_rule` is a second, simpler rule of our own, run as a variant only: samples under half or over 1.5 times the
  median, or next to a step above 0.2 mm in 1/240 s, with 50 ms on each side, interpolated linearly.
- Pupil runs are cut to the first and last event. In the task runs these are the start and end marks of the recording (codes 9 and 10),
  to which preprocessing_pupil/pupil_analysis_1.m cuts them too, so the mean of the run is taken over the same span as in the code.
- ICA by Picard (the extended infomax likelihood) started from the identity, fitted on every 20th sample (over 50,000 per participant),
  in place of EEGLAB's runica; ICLabel reads the first 10 minutes. This choice CAN change a result. The fit stops at a tolerance, and
  rounding in the last digits or other samples lead it to another decomposition, in which other components are removed; outcomes near a
  limit then change. Two measures deal with this. FIXED_CPU sets the instructions and threads of the libraries before numpy is
  loaded, so import this module first; the same data then give the same fit (`digest`) on x86-64 machines with AVX2. "A2 refit" repeats
  A2 with a second fit, on the samples halfway between those of the first, to show how much the results depend on the decomposition.
"""
import os

# Set before numpy is loaded: one thread, and the same instructions (AVX2) on every x86-64 machine with AVX2 or newer.
# OpenBLAS 0.3.34 (in numpy 2.5.2 and later) can crash with the Haswell kernels on AMD Zen 4 and 5 processors, unless
# it is given an L2 size other than 1024 KB (OpenMathLib/OpenBLAS#6021). No effect on other processors.
FIXED_CPU = {"OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "OPENBLAS_CORETYPE": "Haswell", "OPENBLAS_L2_SIZE": "2048",
             "NPY_DISABLE_CPU_FEATURES": "X86_V4 AVX512_ICL AVX512_SPR", "NUMBA_CPU_NAME": "haswell"}
os.environ.update(FIXED_CPU)
import hashlib
import io
import json
import re
import time
import types
import warnings

import numpy as np
import pandas as pd
import requests
from scipy import signal, stats

DATASET = "ds003690"
VERSION = "1.0.0"     # openneuro:ds003690/1.0.0, doi:10.18112/openneuro.ds003690.v1.0.0
FS, PFS = 500, 240
TASKS = [("simpleRT", 1), ("simpleRT", 2), ("gonogo", 1), ("gonogo", 2)]
GNG, SRT = (2, 3), (0, 1)
P2P = {"rej": 200.0, "strict": 100.0, "all": np.inf}   # limit of the peak-to-peak in uV (assumption); "all" leaves no epoch out
NONSCALP = {"M1", "M2", "VEO", "HEO", "EKG"}
F_EEG = np.arange(36) * FS / 512
F_PUPIL = np.arange(60) * PFS / 2048
_session = None


# ---------------------------------------------------------------- reading
def fetch(url):
    global _session
    if _session is None:
        _session = requests.Session()
    for attempt in range(6):
        try:
            r = _session.get(url, timeout=180)
            if r.ok:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(1 + 2 * attempt)
    raise RuntimeError(f"could not read {url}")


def list_files():
    """{filename: {size, id, urls}} of the pinned snapshot."""
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }' % (DATASET, VERSION)
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def name(sub, task, run, kind):
    return f"{sub}/eeg/{sub}_task-{task}_run-{run}_{kind}"


def parse_trials(text):
    """One row per cue of a task run. Sample is 0-based. Codes: 1 cue, 2 go, 4 no-go, 5 response, 3 slow or miss warning,
    6 response to no-go, 7 and 11 error warnings (claims header)."""
    e = pd.read_csv(io.StringIO(text), sep="\t")
    v, s = e["value"].to_numpy(), e["sample"].to_numpy()
    cues = np.flatnonzero(v == 1)
    rows = []
    for i, a in enumerate(cues):
        b = cues[i + 1] if i + 1 < len(cues) else len(v)
        k = [x for x in v[a + 1:b] if x != 10]
        at = [y for x, y in zip(v[a + 1:b], s[a + 1:b]) if x != 10]
        target = next((x for x in k if x in (2, 4)), 0)
        j = k.index(target) if target else len(k)
        after = k[j + 1:]
        answered = target == 2 and len(after) > 0 and after[0] == 5
        early = 5 in k[:j]
        rows.append({"trial": i + 1, "cue": s[a], "codes": tuple(k), "target": target,
                     "to_cue": bool(target) and early, "to_blank": not target and early,
                     "no_answer": target == 2 and not answered, "to_nogo": target == 4 and 6 in k,
                     "rt": (at[j + 1] - at[j]) * 1000 / FS if answered else np.nan, "onset": (at[j] - s[a]) / FS if target else np.nan,
                     "slow": k[:3] == [2, 5, 3], "multiple": k[:3] == [2, 5, 5], "correct": k == [2, 5]})
    t = pd.DataFrame(rows)
    # [EEG trials], [Pupil trials]: correct go trials that do not follow an error (code: misses, multiple, to cue, slow, to no-go)
    error = t.no_answer | t.multiple | t.to_cue | t.to_blank | t.slow | t.to_nogo
    t["use"] = t.correct & ~error.shift(1, fill_value=False)
    # behaviour (code Figure1/a1): go trials with a response, slow ones kept, not after an error
    wrong = t.no_answer | t.to_cue | t.to_blank | t.to_nogo
    t["rt_use"] = (t.target == 2) & ~wrong & ~(wrong | t.slow).shift(1, fill_value=False)
    # correct go and cue-only trials (reading B2 for the pupil)
    t["use_cueonly"] = t.use | ((t.codes.map(len) == 0) & ~error.shift(1, fill_value=False))
    return t


# ---------------------------------------------------------------- filters (EEGLAB pop_eegfiltnew: zero-phase Hamming FIR)
def _lowpass(order, cut, fs):
    b = signal.firwin(order + 1, cut, fs=fs, window="hamming")
    return b / b.sum()


def fir(x, order, lo=None, hi=None, fs=FS):
    """Cutoffs are the -6 dB points. The edges are padded with the first and last sample, as firfilt does. A band pass is the
    difference of two low passes of unit gain at 0 Hz, as EEGLAB's firws.m, so its gain at 0 Hz is exactly zero. This matters:
    the recordings have electrode offsets of up to tens of mV, and scipy's own band pass lets 0.5% of them through."""
    b = _lowpass(order, hi, fs)
    if lo:
        b = b - _lowpass(order, lo, fs)
        x = x - x[..., :1]
    n = order // 2
    y = np.pad(x, [(0, 0)] * (x.ndim - 1) + [(n, n)], mode="edge")
    return signal.oaconvolve(y, b.astype(x.dtype).reshape((1,) * (x.ndim - 1) + (-1,)), mode="valid", axes=-1)


def analytic(x):
    n = x.shape[-1]
    from scipy.fft import next_fast_len
    return signal.hilbert(x, N=next_fast_len(n), axis=-1)[..., :n]


# ---------------------------------------------------------------- spherical spline interpolation (Perrin et al. 1989, m = 4)
def _spline_g(cosang, m=4, terms=50):
    n = np.arange(1, terms + 1)
    c = np.r_[0, (2 * n + 1) / (n ** m * (n + 1.0) ** m) / (4 * np.pi)]
    return np.polynomial.legendre.legval(cosang, c)


def interpolation(pos, good):
    """Matrix from the good channels to all channels (identity on the good ones)."""
    u = pos / np.linalg.norm(pos, axis=1, keepdims=True)
    g = np.flatnonzero(good)
    G = _spline_g(np.clip(u[g] @ u[g].T, -1, 1)) + 1e-5 * np.eye(len(g))
    A = np.block([[G, np.ones((len(g), 1))], [np.ones((1, len(g))), np.zeros((1, 1))]])
    inv = np.linalg.pinv(A)[:, :len(g)]
    B = np.c_[_spline_g(np.clip(u @ u[g].T, -1, 1)), np.ones(len(u))]
    M = B @ inv
    M[g] = np.eye(len(g))
    return M


# ---------------------------------------------------------------- ICA and component classes
def fit_ica(x):
    """x: channels by samples. Returns unmixing W (components by channels) and mixing A. The result depends on the last digits of
    the sums (see the docstring of this module), so the libraries must run with FIXED_CPU."""
    from picard import picard
    x = x - x.mean(1, keepdims=True)
    d, E = np.linalg.eigh(np.cov(x))
    keep = d > d.max() * 1e-7
    K = (E[:, keep] / np.sqrt(d[keep])).T
    k = keep.sum()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        _, w, _ = picard(K @ x, ortho=False, extended=True, whiten=False, centering=False, w_init=np.eye(k),
                         max_iter=300, tol=1e-3)
    W = w @ K
    return W, np.linalg.pinv(W)


def label_components(sources, mixing, chans, pos, fs):
    """ICLabel classes (brain, muscle, eye, heart, line, channel, other). The network expects an average reference, so the
    scalp maps are re-referenced; the sources do not change."""
    import mne
    from mne_icalabel.iclabel import features as fe
    from mne_icalabel.iclabel.network import run_iclabel
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        info = mne.create_info(list(chans), fs, "eeg")
        m = {c: np.array([-p[1], p[0], p[2]]) / 100 for c, p in zip(chans, pos)}   # cm, x to the nose
        info.set_montage(mne.channels.make_dig_montage(m, coord_frame="head"), verbose="error")
        raw = mne.io.RawArray(np.zeros((len(chans), sources.shape[1]), "f4"), info, verbose="error")
        ica = types.SimpleNamespace(n_components_=sources.shape[0])
        topo = fe._eeg_topoplot(raw, mixing - mixing.mean(0), list(chans))
        psd = fe._eeg_rpsd(raw, ica, sources)
        ac = fe._eeg_autocorr_welch(raw, ica, sources)
        return run_iclabel(topo * 0.99, psd * 0.99, ac * 0.99, backend="onnx")


# ---------------------------------------------------------------- spectra (Matlab pwelch defaults: 8 segments, 50% overlap, no detrend)
def pwelch(x, fs, nfft, keep):
    n = x.shape[-1]
    L = int(n / 4.5)
    step = L - L // 2
    w = np.hamming(L).astype(x.dtype)
    starts = range(0, n - L + 1, step)
    p = 0
    for s in starts:
        p = p + np.abs(np.fft.rfft(x[..., s:s + L] * w, nfft, axis=-1)[..., :keep]) ** 2
    p = p / len(starts) / (fs * (w ** 2).sum())
    p[..., 1:] *= 2
    return p


def fooof_fit(freqs, psd, rng, width, npk, height, thresh):
    """Returns offset, exponent, R2 and the peaks (frequency, power, width). NaN when the fit fails."""
    from fooof import FOOOF
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        m = FOOOF(peak_width_limits=width, max_n_peaks=npk, min_peak_height=height, peak_threshold=thresh,
                  aperiodic_mode="fixed", verbose=False)
        try:
            m.fit(freqs, np.asarray(psd, float), rng)
        except Exception:
            return np.nan, np.nan, np.nan, np.zeros((0, 3))
        if not m.has_model:
            return np.nan, np.nan, np.nan, np.zeros((0, 3))
        return m.aperiodic_params_[0], m.aperiodic_params_[1], m.r_squared_, np.atleast_2d(m.peak_params_).reshape(-1, 3)


def band_peak(peaks, lo, hi, closed_low=False):
    f = peaks[:, 0]
    k = ((f >= lo) if closed_low else (f > lo)) & (f < hi)
    return peaks[k, 1].max() if k.any() else 0.0


def eeg_fooof(psd):
    """[EEG spectra]. psd: channels by frequency. Columns offset, exponent, R2, alpha power, beta power."""
    out = np.full(psd.shape[:-1] + (5,), np.nan)
    for i in np.ndindex(psd.shape[:-1]):
        o, e, r, pk = fooof_fit(F_EEG, psd[i], [1, 35], [1, 8], 4, 0.1, 1.0)
        out[i] = o, e, r, band_peak(pk, 7, 14), band_peak(pk, 14, 30, True)
    return out


# ---------------------------------------------------------------- pupil
def _smooth3(x):
    """3-point average applied twice, as stublinks.m: the first 10 and last 11 samples are the raw ones."""
    y = np.convolve(np.convolve(x, np.ones(3) / 3, "same"), np.ones(3) / 3, "same")
    y[:10], y[-11:] = x[:10], x[-11:]
    return y


def _ahead(x, k):
    """Mean of each sample and the k - 1 after it (the alignment of stublinks.m), zeros after the end."""
    cs = np.r_[0, np.cumsum(np.r_[x, np.zeros(k)])]
    return (cs[k:k + len(x)] - cs[:len(x)]) / k


def stublinks(x):
    """Port of stublinks.m (lrtask = 0). Returns the smoothed trace with blinks interpolated and the mask of the replaced samples."""
    x = np.asarray(x, float)
    n = len(x)
    avg = _smooth3(x)
    blink = np.abs(np.r_[x[1:], x[-1]] - x) > 0.5                                  # over 0.5 mm in one sample

    def far(k, edge, mm):                                                          # far from the smoothed data, where no blink is averaged in
        d, b = _ahead(x, k), _ahead(blink.astype(float), k)
        for y, raw in ((d, x), (b, blink)):
            y[:edge], y[-edge - 1:] = raw[:edge], raw[-edge - 1:]
        return (np.abs(d - x) > mm) & (b < 1e-9)
    blink = blink | far(30, 100, 1.0)
    blink |= x < 0.1
    if blink.any():
        blink |= x < x.min() + 0.1
    blink |= np.abs(x - np.median(x)) > 4
    q1, q3 = np.percentile(x, [25, 75], method="hazen")                            # Matlab's prctile
    blink |= (x < q1 - 1.5 * (q3 - q1)) | (x > q3 + 2 * (q3 - q1))
    k = min(500, n - 1)
    blink = blink | far(k, k, 1.5)
    new = blink.copy()
    for i in np.flatnonzero(~blink[:n - 5] & ~blink[4:n - 1] & (np.abs(x[4:n - 1] - x[:n - 5]) > 0.4)):
        new[i:i + 5] = True
    blink = new
    for i in range(n - 10):                                                        # gaps between close blinks
        if blink[i]:
            if blink[i + 10]:
                blink[i:i + 11] = True
            if blink[i + 4]:
                blink[i:i + 5] = True
    d = np.diff(blink.astype(int))
    ends, starts = np.flatnonzero(d == -1), np.flatnonzero(d == 1)                 # last sample of a blink, last sample before one
    if blink[0]:
        starts = np.r_[0, starts]
    if len(ends) < len(starts):
        ends = np.r_[ends, n - 1]
    for _ in range(3):
        for i in range(len(starts) - 1):
            if starts[i + 1] - ends[i] < 30 and x[ends[i]] - x[starts[i]] > 0.4 and x[ends[i + 1]] - x[starts[i + 1]] < 0.2:
                ends[i] = starts[i]
                starts[i + 1] = ends[i]
                blink[starts[i]:ends[i + 1] + 1] = True
    y, bad = avg.copy(), np.zeros(n, bool)
    for a, b in zip(starts, ends):
        a, b = max(0, a - 4), min(n - 1, b + 9)
        y[a:b + 1] = np.linspace(avg[a], avg[b], b - a + 1)
        bad[a:b + 1] = True
    if blink[:10].any() and not blink.all():
        i = np.flatnonzero(~blink)[0]
        y[:i] = y[i]
    if blink[-11:].any():
        blink[-11:] = True
        if not blink.all():
            i = np.flatnonzero(~blink)[-1]
            y[i + 1:] = y[i]
    return y, bad | blink


def step_rule(x):
    """The second blink rule (variant)."""
    med = np.median(x[x > 1])
    bad = (x < 0.5 * med) | (x > 1.5 * med)
    step = np.abs(np.diff(x)) > 0.2
    bad[1:] |= step
    bad[:-1] |= step
    pad = int(0.05 * PFS)
    bad = np.convolve(bad, np.ones(2 * pad + 1), "same") > 0.5
    ok = np.flatnonzero(~bad)
    y = np.interp(np.arange(len(x)), ok, x[ok])
    for _ in range(2):
        y = np.convolve(np.pad(y, 1, mode="edge"), np.ones(3) / 3, "valid")
    return y, bad


BLINK = {"stublinks": stublinks, "step": step_rule}


def clean_pupil(raw, start, stop, rule="stublinks"):
    """Horizontal diameter between two samples, at 240 Hz, blinks interpolated, 3-point average twice.
    Returns the trace and the mask of interpolated samples."""
    t = np.arange(0, (stop - start) / FS, 1 / PFS)
    return BLINK[rule](np.interp(t * FS + start, np.arange(len(raw)), raw))


def pupil_run(raw, start, stop, cues, rule="stublinks"):
    y, bad = clean_pupil(raw, start, stop, rule)
    y = y / y.mean() - 1
    slow = analytic(fir(y, 7920, 0.05, 0.95, fs=PFS))      # pass band 0.1 to 0.9 Hz, transition 0.1 Hz (pop_eegfiltnew default)
    c = np.round((np.asarray(cues) - start) * PFS / FS).astype(int)
    rel = np.arange(-48, 6 * PFS)
    idx = np.clip(c[:, None] + rel, 0, len(y) - 1)
    ep, eb = y[idx], bad[idx]
    ep = ep - ep[:, :49].mean(1, keepdims=True)
    win = [(rel >= a * PFS) & (rel <= b * PFS) for a, b in ((1, 1.5), (1.5, 2), (2, 2.5))]
    amp = np.stack([ep[:, w].mean(1) for w in win], 1)
    gap = np.zeros(len(y), int)                            # length of the interpolated gap each sample is in
    edges = np.flatnonzero(np.diff(np.r_[0, bad.astype(int), 0]))
    for a, b in zip(edges[::2], edges[1::2]):
        gap[a:b] = b - a
    near = rel <= 2.5 * PFS
    ok = ~((eb[:, :49].mean(1) > 0.5) | (eb[:, (rel >= PFS) & near].mean(1) > 0.5) | (gap[idx].max(1) > PFS))
    inside = c + 2.5 * PFS < len(y)
    return {"amp": amp, "slow": slow[c], "ok": ok & inside, "inside": inside, "trace": ep[:, ::4].astype("f4"),
            "interpolated": bad.mean()}


def pupil_passive(raw, start, stop, rule="stublinks"):
    """[Pupil spectra]: the passive run from first to last trigger, 20 s epochs."""
    y, bad = clean_pupil(raw, start, stop, rule)
    y = y / y.mean() - 1
    n = 20 * PFS
    k = len(y) // n
    p = pwelch(y[:k * n].reshape(k, n), PFS, 2048, len(F_PUPIL)).mean(0)
    o, e, r, pk = fooof_fit(F_PUPIL, p, [0.05, 6], [-np.inf, 0.25], 4, 0.2, 3.5)
    return {"psd": p, "offset": o, "exponent": e, "r2": r, "peaks": pk, "interpolated": bad.mean(), "epochs": k}


# ---------------------------------------------------------------- one participant
def read_set(url):
    import scipy.io as sio
    m = sio.loadmat(io.BytesIO(fetch(url)), squeeze_me=True, struct_as_record=False,
                    variable_names=["data", "chanlocs", "event", "srate"])
    ev = [(int(float(e.type)), float(e.latency)) for e in m["event"]]
    return m["data"], [c.labels for c in m["chanlocs"]], ev, float(m["srate"])


def process_participant(sub, urls, electrodes, bad, has_eeg=True, has_pupil=True):
    """Streams the passive run and the four task runs. Per-trial arrays are run by trial (60) by channel (59)."""
    t0 = time.time()
    out = {"sub": sub, "check": []}
    hp, ica_x, eog, cues, chans = [], [], [], [], None
    for task, run in [("passive", 1)] + TASKS:
        x, labels, ev, fs = read_set(urls[(task, run)])
        lat = np.array([l for _, l in ev]) - 1
        code = np.array([c for c, _ in ev])
        first, last = int(lat[0]), int(lat[-1])
        cue = lat[code == 1].astype(int)
        out["check"].append({"task": task, "run": run, "fs": fs, "samples": x.shape[1], "channels": x.shape[0], "events": len(ev),
                             "first": first, "last": last, "marks": (int(code[0]), int(code[-1])), "cues": len(cue), "cue_samples": cue, "nan": int(np.isnan(x).sum())})
        if has_pupil:
            raw = x[[i for i, l in enumerate(labels) if l.startswith("R-Dia-X")][0]].astype(float)
            if task == "passive":
                out["passive"], out["passive_step"] = (pupil_passive(raw, first, last, r) for r in ("stublinks", "step"))
            else:
                for k, r in (("pupil", "stublinks"), ("pupil_step", "step")):
                    out.setdefault(k, []).append(pupil_run(raw, first, last, cue, r))
            q = raw[first:last]
            out["check"][-1].update(pupil_median=np.median(q[q > 1]), pupil_zero=np.mean(q == 0))
        if not has_eeg:
            continue
        chans = [l for l in labels if l not in NONSCALP and not l.startswith("R-Dia")]
        ix = [labels.index(l) for l in chans]
        ref = (x[labels.index("M1")] + x[labels.index("M2")]) / 2
        y = x[ix] - ref
        wide = fir(y, 1650, 0.5, 100.5)[:, max(first - FS, 0):last + 4 * FS]
        ica_x.append(wide[:, ::2])
        eog.append(fir(np.stack([x[labels.index("VEO")], x[labels.index("HEO")]]), 1650, 0.5, 100.5)[:, max(first - FS, 0):last + 4 * FS][:, ::2])
        if task != "passive":
            hp.append(fir(y, 16500, 0.05, 35.05))
            cues.append(cue)
        del x, y, wide
    out["seconds_read"] = time.time() - t0
    if not has_eeg:
        return out

    pos = np.array([electrodes[c] for c in chans])
    good = np.array([c not in bad for c in chans])
    out["chans"] = chans
    X = np.concatenate(ica_x, 1)[good]
    eog = np.concatenate(eog, 1)
    n = X.shape[1] // 250 * 250
    big = np.ptp(X[:, :n].reshape(good.sum(), -1, 250), axis=2).max(0) > 800      # extreme seconds are not used for the ICA fit
    use = np.repeat(~big, 250)
    I = interpolation(pos, good)
    M = {}
    for fit, start in (("A2", 0), ("A2 refit", 5)):         # the refit takes the samples halfway between those of the first fit
        W, A = fit_ica(X[:, :n][:, use][:, start::10].astype(float))
        S = (W @ X[:, :n]).astype("f4")
        r = np.abs(np.corrcoef(np.r_[S[:, use], eog[:, :n][:, use]])[:len(S), len(S):])
        prob = label_components(S[:, :600 * FS // 2], A, np.array(chans)[good], pos[good], FS / 2)
        top = prob.argmax(1)                                # 0 brain, 1 muscle, 2 eye, 3 heart, 4 line, 5 channel, 6 other
        ocular = (np.nanmax(r, 1) >= 0.5) | (top == 2)
        nonbrain = ocular | np.isin(top, [1, 2, 3, 4, 5])
        shape = np.abs(I @ A) / np.abs(I @ A).max(0)        # scalp maps, each scaled to a maximum of 1
        parts = {**{k: top == i for i, k in enumerate(("brain", "muscle", "eye", "heart", "line", "channel", "other"))}, "removed A1": ocular}
        out["ica" if start == 0 else "ica refit"] = {
            "maps": {k: shape[:, m].mean(1) for k, m in parts.items() if m.any()}, "components": len(S), "ocular": int(ocular.sum()), "nonbrain": int(nonbrain.sum()), "excluded_s": int(big.sum()),
            "classes": np.bincount(top, minlength=7), "eog_r": np.nanmax(r, 0), "digest": hashlib.sha256(W.tobytes()).hexdigest()[:12]}
        if start == 0:
            M["A1"] = I @ (np.eye(good.sum()) - A[:, ocular] @ W[ocular])
        M[fit] = I @ (np.eye(good.sum()) - A[:, nonbrain] @ W[nonbrain])
    del X, S, ica_x
    fcz, c5, poz = (chans.index(c) for c in ("FCz", "C5", "POz"))
    res = {v: {k: [] for k in ("amp", "slow", "p2p_erp", "p2p_short", "p2p_pre", "psd", "alpha", "fcz", "c5", "bad_s", "taken")} for v in M}
    for run_i, (y, cue) in enumerate(zip(hp, cues)):
        y = y[good]
        N = y.shape[1]
        slow = analytic(fir(y, 826, hi=3.0))[:, cue]                                # low pass 2 Hz, transition 2 Hz (default order 826)
        cs = np.c_[np.zeros(len(y)), np.cumsum(y, 1, dtype=float)]
        mean = lambda a, b: (cs[:, np.minimum(cue + b + 1, N)] - cs[:, cue + a]) / (b - a + 1)
        amp = mean(FS, int(1.5 * FS) - 1) - mean(-100, 0)
        pre = y[:, cue[:, None] + np.arange(-1750, 0)] if cue[0] >= 1750 else np.stack(
            [np.pad(y[:, max(c - 1750, 0):c], ((0, 0), (max(1750 - c, 0), 0)), mode="edge") for c in cue], 1)
        tr = np.arange(-100, 1000, 5)
        total = np.var(y, 1).sum()
        for v, m in M.items():
            R = res[v]
            z = (m @ y).astype("f4")
            half = z[:, :N // 250 * 250].reshape(59, -1, 250)
            hi, lo = half.max(2), half.min(2)
            wide = np.maximum(hi[:, 1:], hi[:, :-1]) - np.minimum(lo[:, 1:], lo[:, :-1])
            top = wide.max(0)                                                       # largest peak-to-peak over channels, per 1 s window
            top = np.maximum(np.r_[top, 0], np.r_[0, top])                          # and per half second, of the two windows that hold it
            hit = lambda a, b: np.array([np.inf if c + a < 0 or c + b > N else top[max((c + a) // 250, 0):(c + b) // 250 + 1].max() for c in cue])
            R["p2p_erp"].append(hit(-100, 6 * FS))
            R["p2p_short"].append(hit(-100, 750))
            R["p2p_pre"].append(hit(-1750, -1))
            R["bad_s"].append((top > P2P["rej"]).mean())
            R["taken"].append(np.var(z[good] - y, 1).sum() / total)                 # variance of what the components took out, share of the total
            R["amp"].append((m @ amp).T)
            R["slow"].append((m @ slow).T)
            p = pwelch(np.einsum("ij,jkl->ikl", m.astype("f4"), pre), FS, 512, len(F_EEG)).transpose(1, 0, 2)
            R["psd"].append(p)
            al = np.zeros((len(cue), 2))
            for i in range(len(cue) if run_i in GNG else 0):                          # only the go/no-go models use it
                pk = fooof_fit(F_EEG, p[i, poz], [1, 35], [1, np.inf], 2, 0.1, 1.0)[3]
                al[i, 0] = band_peak(pk, 8, 13, True)
                pk = fooof_fit(F_EEG, p[i, poz], [1, 35], [1, 8], 4, 0.1, 1.0)[3]
                al[i, 1] = band_peak(pk, 7, 14)
            R["alpha"].append(al)
            for k, ch in (("fcz", fcz), ("c5", c5)):
                e = z[ch][np.minimum(cue[:, None] + tr, N - 1)]
                R[k].append((e - z[ch][cue[:, None] + np.arange(-100, 1)].mean(1, keepdims=True)).astype("f4"))
    for v, R in res.items():
        R = {k: np.array(a) for k, a in R.items()}
        for rej, limit in P2P.items():
            if v == "A2 refit" and rej != "rej":                                    # run for the main analysis only
                continue
            ok = R["p2p_pre"] <= limit
            for task, runs in (("gng", GNG), ("srt", SRT)):
                k = np.concatenate([ok[r] for r in runs])
                P = np.concatenate([R["psd"][r] for r in runs])
                mp = P[k].mean(0) if k.sum() else np.full(P.shape[1:], np.nan)
                R[f"psd_{task}_{rej}"] = mp
                R[f"fooof_{task}_{rej}"] = eeg_fooof(mp) if k.sum() else np.full((59, 5), np.nan)
            mix = np.concatenate([R["psd"][r][ok[r]] for r in (1, 2)])[:, :, 1]     # the runs of the code's slow power (fig8-cnv-adjusted-other-channels)
            R[f"slow_code_{rej}"] = np.log10(mix.mean(0)) if len(mix) else np.full(59, np.nan)
        del R["psd"]
        out[v] = R
    out["seconds"] = time.time() - t0
    return out
