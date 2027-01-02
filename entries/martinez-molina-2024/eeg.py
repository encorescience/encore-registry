"""EEG analysis of the TMS sessions: the two windows, the two levels and the cluster test of the paper (Methods, TMS
electrophysiological analysis, Cluster-based permutation test; the claims file's EEG-POST, EEG-GO and CLUSTER).

From the paper: pulses cut from -10 to 30 ms and filled by inverse-distance interpolation (1/D^3) plus noise with the SD
of the 55 to 15 ms before the first pulse of the train; 0.1 to 45 Hz; ICA (Infomax, as EEGLAB's runica) to remove
blink, eye and TMS components; rejection at 150 uV, 3 SD and 2 SD of the spectrum over more than 10% of 0.5 to 40 Hz; mastoids
removed; Morlet wavelets of 5 cycles; power in dB; a linear model per bin and session; beta over its standard error to the second
level; Wilcoxon tests; clusters against 5000 permutations of null models that permute the tested regressor.

Own rules where the paper worked by hand or is silent (E4, E6, E7), and standard choices:
- data are kept at 250 Hz after the 45 Hz low-pass (the paper: 1000 Hz); wavelets run on the continuous record, sampled at 125 Hz;
- bad channels: log variance (1 to 45 Hz) more than 3.5 robust SD from the median of the channels, or a correlation with the other
  channels' median neighbour below 0.3; interpolated by spherical splines;
- eye components: correlation above 0.6 with the mean of Fp1 and Fp2 or above 0.6 with F7 minus F8; TMS components: variance in
  30 to 150 ms after the pulses more than 5 times that in the task windows; at most 8 removed;
- a trial is rejected when a scalp electrode passes 150 uV, its RMS is over 3 SD above the mean of the session's trials, or its
  spectrum is 2 SD above the mean over more than 10% of 0.5 to 40 Hz;
- the dB reference (the rest recording) adds one constant per session, electrode and frequency to every trial, so it changes only
  the intercept of the linear models and no regressor tested here; it is left out (E6);
- 100 null models per session and regressor (E4);
- the reference (E7): the average of the scalp electrodes, and the mean of the mastoids; both are run.
"""
import numpy as np
from numba import njit, prange
from scipy import signal, stats

import data

FS = 250
MASTOID = ["TP9", "TP10"]
FRONTAL = ["F1", "F2", "F3", "F4", "Fz", "FC1", "FC2", "FC3", "FC4", "FCz"]           # Figure 4 and 5 legends
RIGHT_FRONTAL = ["F2", "F4", "FC2", "FC4"]
RIGHT_CENTRAL = ["C2", "C4", "C6", "FC2", "FCz"]
FREQ = np.r_[2:13, 14:41:2].astype(float)
T_POST = np.arange(0.2, 0.801, 0.024)                # Figure 4, seconds after the last pulse
T_GO = np.arange(-0.504, 1.001, 0.024)                # Figure 5, seconds around the Go
REFS = ("average", "mastoid")
N_NULL = 100


def channel_names(sub, site):
    import re
    h = data.read(f"{sub}/eeg/{sub}_task-{data.NAMES[site]}_eeg.vhdr").decode("utf8", "replace")
    return re.findall(r"^Ch\d+=([^,]*),", h, re.M)


def load_clean_pulses(sub, site, pulses, rng, chunk_s=100):
    """The record at 1000 Hz in microvolts, pulses cut and filled at 5000 Hz. pulses: samples of each pulse and the first of its
    train."""
    name = f"{sub}/eeg/{sub}_task-{data.NAMES[site]}_eeg.eeg"
    n = data.files()[name]["size"] // 128
    n -= n % 5
    out = np.empty((n // 5, 64), np.float32)
    step, pad = chunk_s * data.SFREQ, 2 * data.SFREQ + 1000
    pad += -pad % 5
    lo, hi, ref = int(-0.010 * data.SFREQ), int(0.030 * data.SFREQ), (int(-0.055 * data.SFREQ), int(-0.015 * data.SFREQ))
    side = 50                                                       # samples on each side used in the interpolation (10 ms)
    g = np.arange(lo, hi)
    D = np.abs(g[:, None] - np.r_[np.arange(lo - side, lo), np.arange(hi, hi + side)][None]).astype(float)
    W = D ** -3
    W /= W.sum(1, keepdims=True)
    for a in range(0, n, step):
        b = min(a + step, n)
        a0, b0 = max(a - pad, 0), min(b + pad, n)
        x = np.frombuffer(data.read_range(name, a0 * 128, b0 * 128, threads=6), "<i2").reshape(-1, 64).astype(np.float32) * 0.5
        x = x - x[:1]
        for s, first in pulses:
            if a0 + 400 < s < b0 - 400:
                i = s - a0
                f = max(first - a0, 300)
                sd = x[f + ref[0]:f + ref[1]].std(0)
                nb = np.r_[x[i + lo - side:i + lo], x[i + hi:i + hi + side]]
                x[i + lo:i + hi] = W @ nb + rng.normal(0, 1, (hi - lo, 64)) * sd
        y = x[a - a0:a - a0 + (b - a)].reshape(-1, 5, 64).mean(1)
        if a:                                                        # the amplifier offset taken out of each chunk is put back
            y = y + carry - (x[a - a0 - 5:a - a0].mean(0))
        carry = y[-1].copy()
        out[a // 5:b // 5] = y
    return out


def clean(sub, site, d, rng):
    """Continuous record at 250 Hz, channels (60 scalp, TP9, TP10) against the recording reference FCz, artefacts removed."""
    import mne
    mne.set_log_level("ERROR")
    ev = d.drop_duplicates("run")
    e = data.table(f"{sub}/eeg/{sub}_task-{data.NAMES[site]}_events.tsv")
    p = e[e.value.isin([81, 82])].onset.to_numpy()
    first = np.array([ev.first_pulse[ev.first_pulse <= x + 1e-6].max() for x in p])
    pul = np.round(np.c_[p, first] * data.SFREQ).astype(int)
    x = load_clean_pulses(sub, site, pul, rng)
    names = channel_names(sub, site)
    keep = [i for i, c in enumerate(names) if not c.strip().isdigit() and c not in MASTOID] + [names.index(c) for c in MASTOID]
    ch = [names[i] for i in keep]
    lp = signal.firwin(401, 45, fs=1000)
    x = np.stack([signal.upfirdn(lp, np.r_[np.full(200, x[0, i]), x[:, i], np.full(200, x[-1, i])], 1, 4)[100:100 + len(x) // 4] for i in keep], 1)
    sos = signal.butter(2, 0.1, "high", fs=FS, output="sos")
    x = np.stack([signal.sosfiltfilt(sos, c) for c in x.T], 1).astype(np.float32)
    task = np.zeros(len(x), bool)
    for o in d.onset[d.recorded]:
        task[int((o - .5) * FS):int((o + 1) * FS)] = True
    for o in ev.last_pulse[ev.recorded]:
        task[int((o - .5) * FS):int((o + 1.5) * FS)] = True
    h = np.stack([signal.sosfiltfilt(signal.butter(2, 1, "high", fs=FS, output="sos"), c) for c in x.T], 1).astype(np.float32)
    # bad channels
    q = h[task][::3]
    q = q - q[:, :-2].mean(1, keepdims=True)                         # against the average: electrodes near FCz are not flat
    lv = np.log(np.median(np.abs(q), 0) + 1e-6)
    dev = (lv - np.median(lv)) / (1.4826 * np.median(np.abs(lv - np.median(lv))) + 1e-9)
    C = np.abs(np.corrcoef((q - q.mean(1, keepdims=True)).T))
    np.fill_diagonal(C, 0)
    best = np.sort(C, 1)[:, -4:].mean(1)
    bad = [c for c, a, b in zip(ch, dev, best) if (abs(a) > 3.5 or b < 0.3) and c not in MASTOID]
    info = mne.create_info(ch + ["FCz"], FS, "eeg")
    info.set_montage("standard_1005", match_case=False)

    if bad:                                                         # interpolation is linear: its matrix from unit signals
        r = mne.io.RawArray(np.eye(len(ch) + 1), info.copy())
        r.info["bads"] = bad
        r.interpolate_bads(reset_bads=True)
        ib = [ch.index(c) for c in bad]
        M = r.get_data()[ib][:, :-1].T.astype(np.float32)
        x[:, ib], h[:, ib] = x @ M, h @ M
    # ICA on the task windows
    q = h[task]
    amp = np.abs(q).max(1)
    q = q[amp < max(300, np.percentile(amp, 90))]
    q = q[:: max(1, len(q) // 60000)]
    mu = q.mean(0)
    U, S, V = np.linalg.svd(q - mu, full_matrices=False)
    k = min(30, int((S > S[0] * 1e-4).sum()))
    wh = V[:k] / (S[:k, None] / np.sqrt(len(q)))
    un = mne.preprocessing.infomax((q - mu) @ wh.T, extended=False, random_state=int(rng.integers(2 ** 31)), max_iter=150) @ wh
    act = (q - mu) @ un.T
    A = np.linalg.lstsq(act, q - mu, rcond=None)[0].T
    fp, hor = q[:, [ch.index("Fp1"), ch.index("Fp2")]].mean(1), q[:, ch.index("F7")] - q[:, ch.index("F8")]
    r = np.array([[abs(np.corrcoef(a, fp)[0, 1]), abs(np.corrcoef(a, hor)[0, 1])] for a in act.T])
    post = np.concatenate([h[int((o + .03) * FS):int((o + .15) * FS)] for o in p if (o + .2) * FS < len(h)])
    tm = ((post - mu) @ un.T).var(0) / act.var(0)
    score = np.maximum(r.max(1) / 0.6, tm / 5)
    rem = [i for i in np.argsort(-score) if score[i] > 1][:8]
    x = (x - ((x - mu) @ un[rem].T) @ A[:, rem].T).astype(np.float32)
    return x, ch, dict(bad=bad, eye=int(sum(r[i].max() > .6 for i in rem)), tms=int(sum(tm[i] > 5 for i in rem)))


def reference(z, ch, ref):
    """Scalp electrodes and FCz against a new reference; z (..., channel) against FCz. Works on signals and on wavelet coefficients."""
    s = z[..., :-2]
    m = s.sum(-1, keepdims=True) / (s.shape[-1] + 1) if ref == "average" else z[..., -2:].mean(-1, keepdims=True)
    return np.concatenate([s - m, -m], -1)


def good_trials(x, ch, t0, a, b):
    """Trials (sample t0) that pass the three automatic rules in the window a to b (s), average reference."""
    i = np.arange(int(a * FS), int(b * FS))
    E = reference(x[t0[:, None] + i[None]], ch, "average")
    E = E - E.mean(1, keepdims=True)
    amp = np.abs(E).max((1, 2))
    rms = np.sqrt((E ** 2).mean((1, 2)))
    f = np.fft.rfftfreq(len(i), 1 / FS)
    P = np.log((np.abs(np.fft.rfft(E * np.hanning(len(i))[None, :, None], axis=1)) ** 2)[:, (f >= .5) & (f <= 40)].mean(2))
    ok = amp < 150
    k = ok if ok.sum() > 10 else np.ones(len(ok), bool)
    ok &= rms < rms[k].mean() + 3 * rms[k].std()
    ok &= ((P > P[k].mean(0) + 2 * P[k].std(0)).mean(1) <= .10)
    return ok


def analytic(X, gain):
    """Analytic signal at 125 Hz of a record filtered by gain(frequency), from its spectrum X (channel, 0 to 62.5 Hz)."""
    import scipy.fft as sf
    w = np.arange(X.shape[1]) * (FS / 4) / X.shape[1]
    Y = np.zeros((X.shape[0], 2 * X.shape[1]), np.complex64)
    Y[:, :X.shape[1]] = X * gain(w).astype(np.float32)
    return sf.ifft(Y, axis=1, overwrite_x=True)


def morlet(f):
    return lambda w: np.exp(-0.5 * ((w - f) / (f / 5)) ** 2) * (w > 0)


def bandpass(f, width):
    """Zero-phase Butterworth band-pass of order 2, run forward and backward."""
    b, a = signal.butter(2, [max(f - width, .5), f + width], "band", fs=FS)
    return lambda w: np.abs(signal.freqz(b, a, w, fs=FS)[1]) ** 2


class Design:
    """Linear model with one tested regressor (or a pair whose difference is tested); gives beta / SE for the data and the nulls."""

    def __init__(self, Z, x, rng, x2=None, n=N_NULL):
        self.n, self.pair = len(x), x2 is not None
        self.Q = np.linalg.svd(Z, full_matrices=False)[0][:, :np.linalg.matrix_rank(Z)]   # a regressor that is all zero drops out
        self.df = self.n - self.Q.shape[1] - (2 if self.pair else 1)
        perm = [np.arange(self.n)] + [rng.permutation(self.n) for _ in range(n)]
        res = lambda v: v - self.Q @ (self.Q.T @ v)
        self.x = np.stack([res(np.asarray(x, float)[p]) for p in perm])
        self.x2 = np.stack([res(np.asarray(x2, float)[p]) for p in perm]) if self.pair else None

    def t(self, Y):
        """Y (trial, bins) to beta / SE (1 + nulls, bins). For a pair, the difference of the two normalised betas."""
        Y = Y - self.Q @ (self.Q.T @ Y)
        yy = (Y * Y).sum(0)
        if not self.pair:
            xx = (self.x ** 2).sum(1)[:, None]
            b = (self.x @ Y) / xx
            return b * np.sqrt(xx * self.df / np.maximum(yy - b * b * xx, 1e-9))
        a, c, b = (self.x ** 2).sum(1)[:, None], (self.x2 ** 2).sum(1)[:, None], (self.x * self.x2).sum(1)[:, None]
        u, v = self.x @ Y, self.x2 @ Y
        det = a * c - b * b
        b1, b2 = (c * u - b * v) / det, (a * v - b * u) / det
        s2 = np.maximum(yy - b1 * u - b2 * v, 1e-9) / self.df
        return b1 / np.sqrt(s2 * c / det) - b2 / np.sqrt(s2 * a / det)


def session(job):
    """Everything the second level needs from one session: beta / SE of each tested regressor, with null models, on the charts (mean
    power of an electrode group) and on every electrode. job: participant, site, its stimuli (with Ex), seed."""
    sub, site, d, seed = job
    rng = np.random.default_rng(seed)
    d = d[d.recorded].reset_index(drop=True)
    x, ch, info = clean(sub, site, d, rng)
    names = ch[:-2] + ["FCz"]
    n = len(x)
    groups = {"frontal": [names.index(c) for c in FRONTAL], "right": [names.index(c) for c in RIGHT_FRONTAL],
              "central": [names.index(c) for c in RIGHT_CENTRAL]}
    # trials
    ev = d.drop_duplicates("run").reset_index(drop=True)
    tp = np.round(ev.last_pulse.to_numpy() * FS).astype(int)
    k = tp + 2 * FS < n
    ev, tp = ev[k], tp[k]
    okp = good_trials(x, ch, tp, 0.03, 1.0)
    go = d[d.go & (np.round(d.onset * FS) + 2 * FS < n)].reset_index(drop=True)
    tg = np.round(go.onset.to_numpy() * FS).astype(int)
    okg = good_trials(x, ch, tg, -.5, 1.0)
    info.update(post=f"{okp.sum()}/{len(okp)}", go=f"{okg.sum()}/{len(okg)}", sub=sub, site=site, minutes=round(n / FS / 60, 1))
    ev, tp, go, tg = ev[okp], tp[okp], go[okg], tg[okg]
    designs = {"post": {}, "go": {}}
    for lab in ("cond", "cond_pulse"):
        s = "" if lab == "cond" else " (pulses)"
        o, th, nt = np.ones(len(ev)), (ev[lab] == 51) * 1., (ev[lab] == 52) * 1.
        designs["post"]["theta" + s] = Design(np.c_[o, nt], th, rng)
        designs["post"]["theta-notheta" + s] = Design(o[:, None], th, rng, nt)
        T, H, E = (go[lab] != 50) * 1., (go[lab] == 51) * 1., go.ex.to_numpy()
        full = dict(o=np.ones(len(go)), ng=go.pCE * 1., pg=go.pOE * 1., ex=E, exT=E * T, exH=E * H, T=T, H=H)
        Z = lambda skip: np.stack([np.asarray(v, float) for k2, v in full.items() if k2 != skip], 1)
        designs["go"]["Ex" + s] = Design(Z("ex"), E, rng)
        designs["go"]["Ex*theta" + s] = Design(Z("exH"), full["exH"], rng)
        if not s:
            designs["go"]["Ex*TMS"] = Design(Z("exT"), full["exT"], rng)
    import scipy.fft as sf
    L = 4 * sf.next_fast_len((n + 5 * FS) // 4 + 1)
    X = np.stack([sf.rfft(c, L)[:L // 4] for c in x.T]).astype(np.complex64)
    when = {"post": (tp, T_POST), "go": (tg, T_GO)}
    ix = {w: np.round(t0 / 2).astype(int)[:, None] + np.round(t * FS / 2).astype(int)[None] for w, (t0, t) in when.items()}
    chart, full3 = {}, {}
    for fi, f in enumerate(FREQ):
        W = analytic(X, morlet(f))
        for w in ix:
            c = np.moveaxis(W[:, ix[w]], 0, -1)                       # trial, time, channel
            for ref in REFS:
                P = 10 * np.log10(np.abs(reference(c, ch, ref)) ** 2 + 1e-12)
                nt_, nT, nC = P.shape
                G = np.stack([P[..., g].mean(-1) for g in groups.values()], -1)
                for r, D in designs[w].items():
                    chart.setdefault((w, r, ref), []).append(D.t(G.reshape(nt_, -1)).reshape(-1, nT, len(groups)).astype(np.float32))
                    if "pulses" not in r and r != "Ex*TMS":
                        full3.setdefault((w, r, ref), []).append(D.t(P[:, ::2].reshape(nt_, -1)).reshape(1 + N_NULL, -1, nC).astype(np.float16))
    del x
    pac = phase_amplitude(X, tg, ch, designs["go"], groups)
    return dict(info=info, chart={k: np.stack(v, 1) for k, v in chart.items()}, full={k: np.stack(v, 1) for k, v in full3.items()},
                pac=pac, names=names)


PH = np.array([2.5, 3, 4, 5, 6, 7, 8])                              # axes of Figure 5B
AM = np.array([8, 10, 12, 15, 18, 21, 24, 28, 32.])


def phase_amplitude(X, tg, ch, designs, groups):
    """Envelope-to-signal correlation per trial over the second after the Go: Pearson correlation of the low-frequency signal with
    the amplitude envelope of the high-frequency one, for each pair of frequencies with the amplitude above the phase frequency."""
    i = np.round(tg / 2).astype(int)[:, None] + np.arange(0, FS // 2)[None]
    out = {}
    for filt in ("wavelet", "hilbert"):
        def coef(f, width):
            return np.moveaxis(analytic(X, morlet(f) if filt == "wavelet" else bandpass(f, width))[:, i], 0, -1)
        norm = lambda a: (a - a.mean(1, keepdims=True)) / (a.std(1, keepdims=True) + 1e-9)
        lo, RR = {r: [] for r in REFS}, {r: [] for r in REFS}
        for f in PH:
            c = coef(f, 1.0)
            for ref in REFS:
                lo[ref].append(norm(np.real(reference(c, ch, ref))[:, ::2]).astype(np.float16))
        for a in AM:
            c = coef(a, max(2.0, a * .15))
            for ref in REFS:
                e = norm(np.abs(reference(c, ch, ref))[:, ::2]).astype(np.float32)
                RR[ref].append(np.stack([(l * e).mean(1) for l in lo[ref]], 1))      # trial, phase, channel
        for ref in REFS:
            R = np.arctanh(np.clip(np.stack(RR[ref], 2), -.999, .999))           # trial, phase, amplitude, channel
            G = np.concatenate([R[..., groups["central"]].mean(-1, keepdims=True), R], -1)
            for r in ("Ex", "Ex*theta", "Ex*TMS"):
                out[(filt, r, ref)] = designs[r].t(G.reshape(len(G), -1)).reshape(-1, *G.shape[1:]).astype(np.float16)
    return out


def run(jobs, workers=4):
    """First level of every session, one process each (about 3.5 GB per process)."""
    from multiprocessing import get_context
    with get_context("spawn").Pool(workers, maxtasksperchild=3) as p:          # new interpreters, and memory given back
        return p.map(session, jobs, chunksize=1)


# --- second level ---------------------------------------------------------------

@njit(parallel=True)
def signed_rank_z(X):
    """Normal approximation of the Wilcoxon signed-rank statistic over the first axis of X (n, bins)."""
    n, m = X.shape
    z = np.empty(m)
    sd = np.sqrt(n * (n + 1) * (2 * n + 1) / 24)
    for j in prange(m):
        a = np.abs(X[:, j])
        o = np.argsort(a)
        w = 0.0
        for r in range(n):
            if X[o[r], j] > 0:
                w += r + 1
        z[j] = (w - n * (n + 1) / 4) / sd
    return z


@njit
def find_clusters(z, w, thr, adj):
    """Clusters of bins (A, B, channel) with |z| > thr and one sign; neighbours along A and B and over adj between channels.
    Returns labels and the sum of w per cluster."""
    A, B, C = z.shape
    lab = np.zeros(z.shape, np.int32)
    sums = []
    st = np.empty((A * B * C, 3), np.int32)
    for a in range(A):
        for b in range(B):
            for c in range(C):
                if lab[a, b, c] or abs(z[a, b, c]) <= thr:
                    continue
                k = len(sums) + 1
                sg = 1 if z[a, b, c] > 0 else -1
                lab[a, b, c] = k
                st[0, 0], st[0, 1], st[0, 2] = a, b, c
                top, s = 1, 0.0
                while top:
                    top -= 1
                    i, j, l = st[top]
                    s += w[i, j, l]
                    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        p, q = i + di, j + dj
                        if 0 <= p < A and 0 <= q < B and not lab[p, q, l] and z[p, q, l] * sg > thr:
                            lab[p, q, l] = k
                            st[top, 0], st[top, 1], st[top, 2] = p, q, l
                            top += 1
                    for m in range(C):
                        if adj[l, m] and not lab[i, j, m] and z[i, j, m] * sg > thr:
                            lab[i, j, m] = k
                            st[top, 0], st[top, 1], st[top, 2] = i, j, m
                            top += 1
                sums.append(s)
    return lab, np.array(sums + [0.0])[:len(sums)]


def cluster_test(N, rng, adj=None, weight="z", perms=5000):
    """N (participant, 1 + nulls, A, B[, channel]). Observed z chart, labels, and per cluster its sign, size and corrected p."""
    if N.ndim == 4:
        N = N[..., None]
    adj = np.zeros((N.shape[-1],) * 2, bool) if adj is None else adj
    n, K, *sh = N.shape
    thr = stats.norm.isf(.025)
    F = N.reshape(n, K, -1).astype(np.float32)
    wt = (lambda z: np.abs(z)) if weight == "z" else (lambda z: -np.log(2 * stats.norm.sf(np.abs(z))))
    z = signed_rank_z(F[:, 0]).reshape(sh)
    lab, s = find_clusters(z, wt(z), thr, adj)
    null = np.zeros(perms)
    for i in range(perms):
        zz = signed_rank_z(F[np.arange(n), rng.integers(1, K, n)]).reshape(sh)
        q = find_clusters(zz, wt(zz), thr, adj)[1]
        null[i] = q.max() if len(q) else 0
    cl = [dict(label=k + 1, sign=int(np.sign(z[lab == k + 1][0])), bins=int((lab == k + 1).sum()), p=float((null >= v).mean())) for k, v in enumerate(s)]
    return dict(z=z, lab=lab, clusters=cl)


def adjacency(names):
    import mne
    info = mne.create_info(names, FS, "eeg")
    info.set_montage("standard_1005", match_case=False)
    a, nm = mne.channels.find_ch_adjacency(info, "eeg")
    return a.toarray().astype(bool) & ~np.eye(len(nm), dtype=bool)


def overlap(res, a, b, arange, brange, sign=1, chans=None):
    """The cluster of the given sign with the lowest corrected p that has a bin in the window (a values in arange, b in brange)."""
    m = np.zeros(res["lab"].shape, bool)
    m[np.ix_((a >= arange[0] - 1e-6) & (a <= arange[1] + 1e-6), (b >= brange[0] - 1e-6) & (b <= brange[1] + 1e-6),
             np.ones(m.shape[2], bool) if chans is None else chans)] = True
    c = [k for k in res["clusters"] if k["sign"] == sign and (m & (res["lab"] == k["label"])).any()]
    return min(c, key=lambda k: k["p"]) if c else None


class Second:
    """Second level on the sessions' first-level results: `stack` gathers one observation per session or participant, `tests`
    runs cluster tests in parallel."""

    def __init__(self, R):
        self.by = {(r["info"]["sub"], r["info"]["site"]): r for r in R}
        self.names = R[0]["names"]
        self.sfg, self.ifj = [[k for k in self.by if k[1] == s] for s in ("SFG", "IFJ")]
        self.both = sorted({k[0] for k in self.sfg} & {k[0] for k in self.ifj})
        self.adj = adjacency(self.names)

    def stack(self, kind, key, how, last=None):
        """how: 'SFG', 'IFJ' or 'sessions' (each session one observation), 'mean' or 'diff' (SFG minus IFJ) of a participant's two
        sessions. last: one index of the last axis (electrode group)."""
        g = lambda k: np.asarray(self.by[k][kind][key] if last is None else self.by[k][kind][key][..., last], np.float32)
        ks = {"SFG": self.sfg, "IFJ": self.ifj, "sessions": self.sfg + self.ifj}.get(how)
        if ks:
            return np.stack([g(k) for k in ks])
        return np.stack([g((s, "SFG")) - g((s, "IFJ")) if how == "diff" else (g((s, "SFG")) + g((s, "IFJ"))) / 2 for s in self.both])

    def tests(self, jobs, workers=4):
        """jobs: name -> (kind, key, how, last, seed, weight, perms, use electrodes as a dimension)."""
        from multiprocessing import get_context
        global _SECOND
        _SECOND = self
        with get_context("fork").Pool(workers) as p:
            return dict(p.imap_unordered(_test, list(jobs.items()), chunksize=1))


def _test(job):
    name, (kind, key, how, last, seed, weight, perms, space) = job
    N = _SECOND.stack(kind, key, how, last)
    if kind == "pac" and last is None:
        N = N[..., 1:]                                          # the first entry is the mean of the right central electrodes
    r = cluster_test(N, np.random.default_rng(seed), adj=_SECOND.adj if space else None, weight=weight, perms=perms)
    r["n"] = len(N)
    return name, r
