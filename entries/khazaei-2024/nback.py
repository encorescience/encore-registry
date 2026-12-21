"""Loading and measures for PhysioNet multimodal-nback-music 1.0.0 (Khazaei et al. 2024).

Every file is streamed from https://physionet.org/files/multimodal-nback-music/1.0.0/ and its
SHA-256 checked against the version's SHA256SUMS.txt. Where each parameter comes from:

- Trial structure (5 s instruction, 22 trials of 2 s, 8 blocks per task and session): Methods 2.1.
- Arousal decoder (random walk state, Bernoulli impulses with sigmoid link and constant beta set
  from the mean impulse rate, impulse amplitude linear in the state): Methods 2.3.1 and
  supplement S1 to S13.
- Performance decoder (random walk state, binary correct/incorrect with sigmoid link and constant
  mu from the mean rate of correct answers, log reaction time linear in the state): Methods
  2.3.2 and supplement S14 to S22, following Prerau et al. (2009).
- HAI and HPI as prob(state > median of the state values): Methods 2.3.4. The state is Gaussian
  with the smoother's mean and variance, so prob = 1 - Phi((median - mean) / sd).
- Two-sided sign test, ties dropped, normal approximation with continuity correction for n >= 100
  and exact binomial below (MATLAB signtest): Methods 2.3.4 and the claims file's header.
- HbT smoothing with a 10 s sample-by-sample running average on PFC channels 23 to 44:
  Methods 2.3.3.
- Region-to-channel map: from the dataset's fNIRS_data/channel_conf.pdf, which prints the
  labels LF1 to RB4 inside the optode mesh; each region is the face of the mesh holding its
  label, bounded by four channels (Methods 2.3.3, "each of the studied areas is surrounded by
  four channels").

Assumptions (stated in the attempt record):
- Participants 1 to 5 of the paper are subjects 3, 4, 6, 8 and 11, in ascending order; the
  dataset gives no mapping.
- Skin conductance is binned to 4 Hz (0.25 s, the time step j), as in the claims file header.
- Impulse extraction, reading (a): deconvolution of the 4 Hz skin conductance with a Bateman
  impulse response (tau rise 0.75 s, tau decay 2 s, the defaults of continuous decomposition
  analysis, Benedek and Kaernbach 2010), impulses at peaks of the driver at least 0.01 above the
  preceding trough. Reading (b): skin conductance response peaks of the phasic component
  (signal minus a 0.05 Hz low-pass tonic level), amplitude peak minus preceding trough, at least
  0.01 uS. 0.01 uS is the usual minimum SCR amplitude (Boucsein 2012); a standard choice.
- Samples of skin conductance below 0.05 or that jump by more than 1 unit in one 0.25 s bin are
  artefacts, and are interpolated linearly before decoding (a standard choice; counts printed).
- Trials without a response are incorrect and take a reaction time of 2 s (the trial window),
  as the claims file header says; exclusion of their reaction time is a variant.
"""

import hashlib
import io

import fsspec
import numpy as np
import pandas as pd
from numba import njit
from scipy import signal, stats

BASE = "https://physionet.org/files/multimodal-nback-music/1.0.0/"
SUBJECTS = ["3F", "4F", "6M", "8M", "11F"]  # participants 1 to 5 (assumption, see docstring)
FS_EDA = 2000.0
FS_NIRS = 7.6294  # the dataset's readme; the paper says 7.81 Hz
DT = 0.25  # arousal time step, s

_SUMS = None


def checksums():
    """SHA-256 of every file of the version, from its SHA256SUMS.txt."""
    global _SUMS
    if _SUMS is None:
        raw = fetch_raw("SHA256SUMS.txt")
        _SUMS = {}
        for line in raw.decode().splitlines():
            if line.strip():
                h, p = line.split(maxsplit=1)
                _SUMS[p.strip()] = h
        _SUMS["__self__"] = hashlib.sha256(raw).hexdigest()
    return _SUMS


def fetch_raw(path):
    """Read a file whole, in 4 MB range requests (one long request times out)."""
    buf = io.BytesIO()
    for attempt in range(4):
        try:
            buf = io.BytesIO()
            with fsspec.open(BASE + path, "rb", block_size=2**20) as f:
                while True:
                    c = f.read(2**22)
                    if not c:
                        break
                    buf.write(c)
            return buf.getvalue()
        except Exception:
            if attempt == 3:
                raise


READ = {}  # path -> sha256 of every file read, for the notebook header


def fetch(path):
    """Read a file whole and check its SHA-256 against SHA256SUMS.txt."""
    data = fetch_raw(path)
    h = hashlib.sha256(data).hexdigest()
    if h != checksums()[path]:
        raise ValueError(f"SHA-256 mismatch for {path}")
    READ[path] = h
    return data


def timing_name(subj):
    """Trigger files name subjects 6 and 8 with F, where their data files say M."""
    return "Subject" + subj[:-1] + "F"


def load_behavior(subj):
    """Both sessions' trials in time order, with block, position, task, correct and RT."""
    num = subj[:-1]
    out = []
    for ses, name in [("calming", "Calming"), ("exciting", "Vexing")]:
        df = pd.read_csv(io.BytesIO(fetch(f"Behavioral_data/{name}Subject{num}.csv")))
        df["task"] = df["n_back"].str.extract(r"^(One|Three)")[0].map({"One": 1, "Three": 3})
        df = df[df["task"].notna()].copy()
        df["session"] = ses
        df["block"] = pd.factorize(df["TrialNumber"])[0]  # 0..15 in session order
        df["pos"] = df.groupby("TrialNumber").cumcount()  # 0..21
        df["responded"] = df["Response"].notna()
        df["correct"] = (df["Response"] == df["Correct_Response"]).astype(int)
        out.append(df)
    b = pd.concat(out, ignore_index=True)
    b["task"] = b["task"].astype(int)
    return b


def load_trial_times(subj):
    """Trial onsets (Biopac clock, s) aligned to the behaviour rows of load_behavior."""
    tt = pd.read_csv(io.BytesIO(fetch(f"Biopac_data/Timing/{timing_name(subj)}_Triggers_trial.csv")))
    rows = []
    for ses, key in [("calming", "calming"), ("exciting", "vexing")]:
        for task in (1, 3):
            on = tt[f"{key}_{task}_back_start"].to_numpy().reshape(8, 22)
            off = tt[f"{key}_{task}_back_end"].to_numpy().reshape(8, 22)
            for i in range(8):
                for p in range(22):
                    rows.append((ses, task, i, p, on[i, p], off[i, p]))
    t = pd.DataFrame(rows, columns=["session", "task", "taskblock", "pos", "onset", "offset"])
    return t


def merge_trials(beh, times):
    """Attach onsets: the k-th block of a task in a session, in time order, to the k-th block of
    that task in the behaviour file. Raises if the block order does not interleave the same way."""
    beh = beh.copy()
    beh["taskblock"] = beh.groupby(["session", "task"])["block"].rank(method="dense").astype(int) - 1
    m = beh.merge(times, on=["session", "task", "taskblock", "pos"], how="left", validate="1:1")
    assert m["onset"].notna().all()
    m = m.sort_values("onset").reset_index(drop=True)
    # block order by onset must equal the behaviour file's block order
    for ses in ("calming", "exciting"):
        s = m[m.session == ses]
        assert (s.groupby("block")["onset"].min().sort_values().index == np.arange(16)).all()
    return m


def load_eda(subj):
    """BioPac skin conductance, 2 kHz, as a float32 array (about 5 million samples)."""
    raw = fetch(f"Biopac_data/EDA/Subject{subj}_EDA.csv")
    x = np.loadtxt(io.BytesIO(raw), dtype=np.float32)
    return x


def bin_eda(x, dt=DT, fs=FS_EDA):
    """Mean of each 0.25 s bin; returns values and bin start times (s)."""
    n = int(len(x) // (dt * fs))
    y = x[: int(n * dt * fs)].reshape(n, int(dt * fs)).astype(float)
    return y.mean(axis=1), np.arange(n) * dt


def clean_eda(y, low=0.05, jump=1.0):
    """Interpolate artefact bins: values below `low`, or bins adjacent to a jump > `jump`."""
    bad = y < low
    d = np.abs(np.diff(y))
    j = np.where(d > jump)[0]
    bad[j] = True
    bad[np.minimum(j + 1, len(y) - 1)] = True
    # widen by 2 s each side
    k = int(2 / DT)
    badw = np.convolve(bad.astype(float), np.ones(2 * k + 1), mode="same") > 0
    out = y.copy()
    good = ~badw
    out[badw] = np.interp(np.where(badw)[0], np.where(good)[0], y[good])
    return out, int(badw.sum())


def bateman_driver(y, dt=DT, tau1=0.75, tau2=2.0):
    """Deconvolve skin conductance by a Bateman impulse response (difference of exponentials):
    inverse of the two-pole filter, scaled so that a unit impulse gives a response of unit peak."""
    a1, a2 = np.exp(-dt / tau2), np.exp(-dt / tau1)
    # impulse response of the forward model h[n] = (a1^n - a2^n); its z-transform is
    # (a1 - a2) z^-1 / ((1 - a1 z^-1)(1 - a2 z^-1)); invert it
    n = np.arange(int(60 / dt))
    h = a1**n - a2**n
    peak = h.max()
    num = np.convolve([1, -a1], [1, -a2])
    d = signal.lfilter(num, [1.0], y) / (a1 - a2)
    d = np.r_[d[1:], d[-1]] * peak  # undo the one-sample delay; scale to response peak
    d[:4] = d[4]
    return d


def impulses_from_driver(d, dt=DT, min_amp=0.01):
    """Reading (a): peaks of the driver smoothed with a 1 s running mean, amplitude = peak minus
    the preceding trough, at least min_amp (a standard choice, see the module docstring)."""
    ds = pd.Series(d).rolling(int(1 / dt), center=True, min_periods=1).mean().to_numpy()
    return _peaks(ds, dt, min_amp)


def impulses_from_phasic(y, dt=DT, min_amp=0.01):
    """Reading (b): SCR peaks of the phasic component (signal minus 0.05 Hz low-pass)."""
    b, a = signal.butter(2, 0.05, fs=1 / dt)
    tonic = signal.filtfilt(b, a, y)
    ph = y - tonic
    b2, a2 = signal.butter(2, 1.0, fs=1 / dt)
    ph = signal.filtfilt(b2, a2, ph)
    return _peaks(ph, dt, min_amp)


def _peaks(s, dt, min_amp):
    pk, _ = signal.find_peaks(s)
    tr, _ = signal.find_peaks(-s)
    n = np.zeros(len(s), dtype=int)
    r = np.zeros(len(s))
    for p in pk:
        prev = tr[tr < p]
        t0 = prev[-1] if len(prev) else 0
        amp = s[p] - s[t0]
        if amp >= min_amp:
            n[p] = 1
            r[p] = amp
    return n, r


# ---------------------------------------------------------------- state-space decoders

@njit(cache=False)
def _filter_smooth(n, r, has_r, beta, se2, g0, g1, sv2, x0):
    J = len(n)
    xf = np.empty(J); vf = np.empty(J); xp_ = np.empty(J); vp_ = np.empty(J)
    xprev, vprev = x0, se2
    for j in range(J):
        xp = xprev
        vp = vprev + se2
        if has_r[j]:
            C = vp / (g1 * g1 * vp + sv2)
            rterm = C * g1 * (r[j] - g0 - g1 * xp)
            cg, sc = C, sv2
        else:
            rterm = 0.0
            cg, sc = vp, 1.0
        # Newton solve of the implicit update (S3, S6, S15)
        x = xp
        for _ in range(50):
            a = 1.0 / (1.0 + np.exp(-(beta + x)))
            g = x - xp - cg * sc * (n[j] - a) - rterm
            gp = 1.0 + cg * sc * a * (1.0 - a)
            step = g / gp
            x -= step
            if abs(step) < 1e-12:
                break
        a = 1.0 / (1.0 + np.exp(-(beta + x)))
        if has_r[j]:
            v = 1.0 / (1.0 / vp + a * (1 - a) + g1 * g1 / sv2)
        else:
            v = 1.0 / (1.0 / vp + a * (1 - a))
        xf[j] = x; vf[j] = v; xp_[j] = xp; vp_[j] = vp
        xprev, vprev = x, v
    xs = xf.copy(); vs = vf.copy(); A = np.zeros(J)
    for j in range(J - 2, -1, -1):
        A[j] = vf[j] / vp_[j + 1]
        xs[j] = xf[j] + A[j] * (xs[j + 1] - xp_[j + 1])
        vs[j] = vf[j] + A[j] ** 2 * (vs[j + 1] - vp_[j + 1])
    return xs, vs, A, xp_, vp_


def decode(n, r, has_r, beta, max_iter=1000, tol=1e-6, sign=1.0):
    """EM decoder of a random-walk state with a Bernoulli observation n (sigmoid(beta + x)) and,
    where has_r, a Gaussian observation r = g0 + g1 x + noise.
    Arousal: supplement S1 to S13; performance: S14 to S22 (same form). The initial state x0 is
    estimated by smoothing back one step. EM stops when the largest relative change of
    sigma_eps2, gamma1 and sigma_v2 is below tol, or after max_iter iterations (the paper says
    only "until convergence"; the cap is a choice, and the notebook shows its effect).
    `sign` is the sign of the initial gamma1: +1 for impulse amplitudes, which grow with arousal,
    and -1 for log reaction time, which falls as performance rises (Prerau et al. 2009); with a
    positive start the performance fit can settle where the state tracks slow responses.
    Returns smoothed mean, variance and the parameters."""
    n = np.asarray(n, dtype=float); r = np.asarray(r, dtype=float); has_r = np.asarray(has_r, dtype=bool)
    J = len(n)
    se2, g0, g1, sv2 = 0.005, float(np.mean(r[has_r])), sign * (0.5 * float(np.std(r[has_r])) + 1e-3), \
        float(np.var(r[has_r])) + 1e-6
    x0 = 0.0
    for it in range(max_iter):
        xs, vs, A, xp_, vp_ = _filter_smooth(n, r, has_r, beta, se2, g0, g1, sv2, x0)
        A0 = se2 / vp_[0]
        x0n = x0 + A0 * (xs[0] - xp_[0])
        Ex2 = xs**2 + vs
        Exx = xs[1:] * xs[:-1] + A[:-1] * vs[1:]
        se2n = (np.sum(Ex2[1:] - 2 * Exx + Ex2[:-1]) + (Ex2[0] - 2 * xs[0] * x0n + x0n**2)) / J
        k = has_r
        M = np.array([[k.sum(), xs[k].sum()], [xs[k].sum(), Ex2[k].sum()]])
        g0n, g1n = np.linalg.solve(M, [r[k].sum(), (r[k] * xs[k]).sum()])
        sv2n = np.mean(r[k] ** 2 + g0n**2 + g1n**2 * Ex2[k] - 2 * r[k] * g0n
                       - 2 * r[k] * g1n * xs[k] + 2 * g0n * g1n * xs[k])
        change = max(abs(se2n - se2) / se2, abs(g1n - g1) / (abs(g1) + 1e-12),
                     abs(sv2n - sv2) / sv2)
        se2, g0, g1, sv2, x0 = se2n, g0n, g1n, max(sv2n, 1e-10), x0n
        if change < tol:
            break
    return xs, vs, dict(sigma_eps2=float(se2), gamma0=float(g0), gamma1=float(g1),
                        sigma_v2=float(sv2), x0=float(x0), iterations=it + 1,
                        converged=bool(change < tol), beta=float(beta))


def high_index(xs, vs, threshold):
    """prob(state > threshold) with the state Gaussian (smoother mean and variance)."""
    return 1 - stats.norm.cdf((threshold - xs) / np.sqrt(vs))


# ---------------------------------------------------------------- tests

def sign_test(a, b):
    """Two-sided sign test of paired a, b; ties dropped (MATLAB signtest).
    Returns p, n+ (a > b), n- (a < b)."""
    d = np.asarray(a) - np.asarray(b)
    npos, nneg = int((d > 0).sum()), int((d < 0).sum())
    n = npos + nneg
    if n == 0:
        return 1.0, 0, 0
    if n < 100:
        p = min(1.0, 2 * stats.binom.cdf(min(npos, nneg), n, 0.5))
    else:
        diff = npos - nneg
        z = (diff - np.sign(diff)) / np.sqrt(n)
        p = 2 * stats.norm.cdf(-abs(z))
    return float(p), npos, nneg


def signrank(a, b):
    d = np.asarray(a) - np.asarray(b)
    if np.all(d == 0):
        return 1.0
    return float(stats.wilcoxon(a, b).pvalue)


# ---------------------------------------------------------------- fNIRS

# Channels bounding each region, read from the mesh of channel_conf.pdf (see docstring).
REGIONS = {
    "LF1": [25, 26, 27, 29], "LF2": [23, 24, 27, 28], "LF3": [29, 30, 34, 35], "LF4": [28, 30, 31, 32],
    "RF1": [39, 40, 43, 44], "RF2": [38, 40, 41, 42], "RF3": [35, 36, 37, 39], "RF4": [32, 33, 37, 38],
    "LB1": [1, 2, 5, 6], "LB2": [3, 4, 5, 7], "LB3": [6, 8, 9, 10], "LB4": [7, 8, 12, 13],
    "RB1": [16, 18, 19, 20], "RB2": [17, 18, 21, 22], "RB3": [10, 11, 15, 16], "RB4": [13, 14, 15, 17],
}


def load_nirs(subj, kind):
    """44 channels x samples (rows are channels 1 to 44), kind 'ohb' or 'tothb'."""
    raw = fetch(f"fNIRS_data/{kind}/Subject{subj}_{kind}.csv")
    return pd.read_csv(io.BytesIO(raw), header=None).to_numpy(dtype=float)


def load_nirs_triggers(subj):
    return pd.read_csv(io.BytesIO(fetch(f"fNIRS_data/{timing_name(subj)}_Triggers.csv")))


def running_mean(x, n):
    """Sample-by-sample running average of n samples along the last axis (centred)."""
    return pd.DataFrame(x.T).rolling(n, center=True, min_periods=1).mean().to_numpy().T


# ---------------------------------------------------------------- analysis steps

def session_of_time(m, t):
    """'calming' or 'exciting' for times t (Biopac clock), split halfway between the sessions."""
    cut = (m[m.session == "calming"].onset.max() + m[m.session == "exciting"].onset.min()) / 2
    return np.where(np.asarray(t) < cut, "calming", "exciting")


def high_index_span(xs, vs, groups, span):
    """HAI or HPI with the median over the whole experiment (span 'a') or within each session
    ('b'); `groups` gives each sample's session."""
    if span == "a":
        return high_index(xs, vs, np.median(xs))
    h = np.empty_like(xs)
    for g in np.unique(groups):
        k = groups == g
        h[k] = high_index(xs[k], vs[k], np.median(xs[k]))
    return h


def trial_mean(h, ts, onsets, width=2.0, dt=DT):
    """Mean of a 0.25 s series over [onset, onset + 2 s) for each trial (Figure 5 legend)."""
    k = int(round(width / dt))
    idx = np.floor((np.asarray(onsets) - ts[0]) / dt + 1e-9).astype(int)[:, None] + np.arange(k)[None, :]
    return h[idx].mean(axis=1)


def decode_performance(m, span, missing, max_iter=50000, tol=1e-6):
    """Performance state per trial. span 'a': one decoder over all 704 trials of both sessions;
    'b': one per session. missing '2s': a trial without response is incorrect with a reaction
    time of 2 s (claims file header); 'excl': its reaction time is left out (variant).
    Reaction times are in ms in the files; 1 ms is the floor before the log."""
    z = np.empty(len(m)); v = np.empty(len(m)); pars = []
    groups = [np.arange(len(m))] if span == "a" else \
        [np.where(m.session.values == s)[0] for s in ("calming", "exciting")]
    for g in groups:
        mm = m.iloc[g]
        mk = mm.correct.to_numpy(float)
        rt = mm.Response_Time.to_numpy(float)
        has = mm.responded.to_numpy(bool)
        I = np.log(np.where(has, np.maximum(rt, 1.0), 2000.0))
        hasr = has if missing == "excl" else np.ones(len(mm), bool)
        p0 = mk.mean()
        xs, vs, p = decode(mk, I, hasr, np.log(p0 / (1 - p0)), max_iter=max_iter, tol=tol, sign=-1.0)
        z[g] = xs; v[g] = vs; pars.append(p)
    return z, v, pars


COMPARISONS = {
    "calming, 1-back vs 3-back": (("calming", 1), ("calming", 3)),
    "exciting, 1-back vs 3-back": (("exciting", 1), ("exciting", 3)),
    "1-back, calming vs exciting": (("calming", 1), ("exciting", 1)),
    "3-back, calming vs exciting": (("calming", 3), ("exciting", 3)),
}


def paired_tests(m, values):
    """The four comparisons of Tables 1 and 2: trials paired in order of occurrence (reading a
    of the claims file; reading b, block order and position, is the same pairing here since the
    blocks of a task are numbered in time order). Returns a table with the sign-test p, n+, n-,
    the medians, and the signed-rank p (variant)."""
    m = m.assign(v=values)
    rows = []
    for name, (A, B) in COMPARISONS.items():
        a = m[(m.session == A[0]) & (m.task == A[1])].sort_values("onset").v.to_numpy()
        b = m[(m.session == B[0]) & (m.task == B[1])].sort_values("onset").v.to_numpy()
        p, npos, nneg = sign_test(a, b)
        rows.append(dict(comparison=name, n=len(a), p_sign=p, n_first_higher=npos,
                         n_second_higher=nneg, median_first=np.median(a), median_second=np.median(b),
                         q1_first=np.percentile(a, 25), q3_first=np.percentile(a, 75),
                         q1_second=np.percentile(b, 25), q3_second=np.percentile(b, 75),
                         p_signrank=signrank(a, b)))
    return pd.DataFrame(rows)


def nirs_offset(subj):
    """Biopac minus fNIRS clock (s): median over the 64 block triggers both files hold."""
    bt = pd.read_csv(io.BytesIO(fetch(f"Biopac_data/Timing/{timing_name(subj)}_Triggers_block.csv")))
    ft = load_nirs_triggers(subj)
    d = (bt - ft[bt.columns]).to_numpy()
    return float(np.median(d)), float(d.min()), float(d.max())


def epochs(m, z, regions_hbo, offset, fs=FS_NIRS):
    """Per session and task: the performance epoch (state per trial position 1 to 22, mean over
    the 8 blocks) and the HbO epochs of the 16 regions, starting at the first letter of each
    block (Methods 2.3.3). Alignment (a): HbO mean within each 2 s trial window, 22 points.
    Alignment (b): HbO samples over 44 s, performance held over each 2 s window.
    Returns dict (session, task) -> (perf22, hbo_a [16 x 22], hbo_b [16 x n], perf_b [n])."""
    out = {}
    nsamp = int(round(44 * fs))
    w = int(round(2 * fs))
    tsamp = np.arange(nsamp) / fs
    for ses in ("calming", "exciting"):
        for task in (1, 3):
            mm = m[(m.session == ses) & (m.task == task)]
            zz = z[mm.index.to_numpy()]
            pos = mm.pos.to_numpy()
            perf = np.array([zz[pos == p].mean() for p in range(22)])
            ha = np.zeros((regions_hbo.shape[0], 22)); hb = np.zeros((regions_hbo.shape[0], nsamp))
            for tb in range(8):
                ons = mm[mm.taskblock == tb].sort_values("pos").onset.to_numpy() - offset
                for p, t0 in enumerate(ons):
                    i0 = int(round(t0 * fs))
                    ha[:, p] += regions_hbo[:, i0:i0 + w].mean(axis=1) / 8
                i0 = int(round(ons[0] * fs))
                hb += regions_hbo[:, i0:i0 + nsamp] / 8
            perf_b = perf[np.minimum((tsamp // 2).astype(int), 21)]
            out[(ses, task)] = (perf, ha, hb, perf_b)
    return out
