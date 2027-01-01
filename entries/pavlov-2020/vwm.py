"""Loading and measures for the verbal working memory EEG of OpenNeuro ds003655, snapshot 1.0.2.

Pavlov & Kotchoubey (2020), Scientific Reports, doi:10.1038/s41598-020-72940-5.

Every file is read from its snapshot-pinned URL into memory; nothing is written to disk. Each
recording is reduced, as it loads, to one power value per trial, frequency, channel and window.

Where the parameters come from:

- From the paper (Methods, "Time-frequency analysis" and "Statistics", as the claims file gives them):
  1 Hz high-pass, 45 Hz low-pass and 50 Hz notch filters; time 0 at the probe; complex Morlet wavelets
  with sigma = n/(2 pi f), f = 1 to 45 Hz in 45 linear steps, n = 3 to 12 in 45 logarithmic steps;
  baseline -11500 to -10500 ms; delay window -6000 to 0 ms; percent change per frequency and channel;
  regions of interest THETA at Fz, ALPHA at T5 P3 O1 and T6 P4 O2, BETA at C3 Cz C4.
- Assumptions (the paper decided these by eye and reports no rule; claims file, O2):
  ocular components are those whose time course correlates with the vertical or horizontal EOG
  channel at |r| >= EOG_R within the trials; a trial is rejected when a cleaned scalp channel
  exceeds LIMIT between -11.5 and 0 s, except that the MIN_TRIALS trials of smallest amplitude of a
  condition are kept, since the paper had that many for each of these participants (Methods,
  Participants), unless they exceed CEILING. The ceiling was added after the first verification round:
  without it the rule kept trials of up to 1506 microvolts, which no inspection by eye would accept.
  Its value is FIT_LIMIT, set earlier for gross artefacts. The notebook shows other choices of each.
  The ICA is extended infomax (picard) started from the identity, so nothing is drawn at random; AMICA
  has no Python package.
- Standard choices that cannot change a result: Hamming-window FIR filters with the order rules of
  EEGLAB's pop_eegfiltnew; data reduced to 125 Hz after the low-pass; wavelets cut at 4 sigma;
  power read at every sample.
"""
from __future__ import annotations

import io
import time

import numpy as np
import pandas as pd
import requests
from scipy import fft as sfft
from scipy import integrate, optimize, signal, stats

DATASET, TAG = "ds003655", "1.0.2"
TASK = "task-VerbalWorkingMemory"
FS, DEC = 500, 4
FSD = FS // DEC
CHANNELS = ("Fp1 Fp2 F7 F3 Fz F4 F8 T3 C3 Cz C4 T4 T5 P3 Pz P4 T6 O1 O2 EOGv EOGh").split()
EEG = CHANNELS[:19]
PROBE = {50: ("R", 5), 51: ("M", 5), 60: ("R", 6), 61: ("M", 6), 70: ("R", 7), 71: ("M", 7)}
CONDITIONS = ["R5", "R6", "R7", "M5", "M6", "M7"]

FREQS_ALL = np.linspace(1, 45, 45)
CYCLES_ALL = np.geomspace(3, 12, 45)
BANDS = {"theta": (4, 8), "alpha": (9, 14), "beta": (16, 22)}
ROIS = {"theta": ["Fz"], "alpha_left": ["T5", "P3", "O1"], "alpha_right": ["T6", "P4", "O2"],
        "alpha": ["T5", "P3", "O1", "T6", "P4", "O2"], "beta": ["C3", "Cz", "C4"]}
_KEEP = np.concatenate([np.flatnonzero((FREQS_ALL >= a) & (FREQS_ALL <= b)) for a, b in BANDS.values()])
FREQS, CYCLES = FREQS_ALL[_KEEP], CYCLES_ALL[_KEEP]
BASELINE, DELAY = (-11.5, -10.5), (-6.0, 0.0)
EPOCH = (-12.5, 1.0)          # 1 s beyond both windows: more than 4 sigma of the longest wavelet
ERP_EPOCH = (-7.5, 0.5)
EOG_R = 0.3                   # assumption, main analysis
LIMIT = 100.0                 # microvolts, assumption, main analysis
MIN_TRIALS = 12               # Methods, Participants: at least 12 clean trials in every condition
CLEANINGS = {"ica": EOG_R, "ica_0.2": 0.2, "ica_0.5": 0.5, "regression": None, "none": None}
FIT_LIMIT = 500.0             # microvolts: trials beyond it are left out of the ICA fit
CEILING = FIT_LIMIT           # microvolts: no trial beyond it is kept to reach MIN_TRIALS (assumption, see above)


# ---------------------------------------------------------------- reading

def _get(url, headers=None, tries=6):
    for k in range(tries):
        try:
            r = requests.get(url, headers=headers, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def snapshot_files(tag=TAG):
    """{path: file record} of the snapshot, from OpenNeuro's GraphQL API."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def path(sub, suffix):
    return f"{sub}/eeg/{sub}_{TASK}_{suffix}"


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(_get(files[name]["urls"][0])), sep="\t")


def read_text(files, name):
    return _get(files[name]["urls"][0]).decode()


def trial_table(events):
    """One row per probe: condition, onset, and the button presses up to the next probe.

    `correct` is the last press of the trial (NaN without one), `first` the first press.
    """
    ev = events[events.trial_type != "STATUS"]
    v, on = ev.value.to_numpy(), ev.onset.to_numpy()
    at = [i for i, x in enumerate(v) if x in PROBE]
    rows = []
    for k, i in enumerate(at):
        end = at[k + 1] if k + 1 < len(at) else len(v)
        presses = [x % 10 for x in v[i + 1:end] if x >= 4500]
        task, load = PROBE[v[i]]
        before = v[max(0, i - 5):i].tolist()
        complete = before == [500, v[i] + 100, 4, v[i] + 200, v[i] + 300]
        rows.append(dict(cond=f"{task}{load}", task=task, load=load, onset=on[i],
                         n_presses=len(presses), first=presses[0] if presses else np.nan,
                         correct=presses[-1] if presses else np.nan, complete=complete,
                         t_delay=on[i] - on[i - 1] if complete else np.nan,
                         t_letters=on[i] - on[i - 2] if complete else np.nan,
                         t_cue=on[i] - on[i - 3] if complete else np.nan,
                         t_fixation=on[i] - on[i - 4] if complete else np.nan))
    t = pd.DataFrame(rows)
    t["item"] = t.groupby("cond").cumcount()
    return t


# ---------------------------------------------------------------- signal

def _filters():
    """Hamming FIR filters, orders by EEGLAB's pop_eegfiltnew rule (3.3 / transition width)."""
    low = signal.firwin(149, 45 + 11.25 / 2, fs=FS)
    high = signal.firwin(413, 0.5, fs=FSD, pass_zero=False)
    notch = signal.firwin(207, [48, 52], fs=FSD, pass_zero="bandstop")
    return low, high, notch


def _wavelets(n):
    """FFTs, on n points, of the wavelets of FREQS at FSD; unit energy scaling cancels in percent."""
    out = np.empty((len(FREQS), n), complex)
    for i, (f, c) in enumerate(zip(FREQS, CYCLES)):
        s = c / (2 * np.pi * f)
        half = int(np.ceil(4 * s * FSD))
        t = np.arange(-half, half + 1) / FSD
        w = np.exp(2j * np.pi * f * t) * np.exp(-t ** 2 / (2 * s ** 2))
        w /= np.sqrt((np.abs(w) ** 2).sum())
        buf = np.zeros(n, complex)
        buf[:len(t)] = w
        out[i] = np.fft.fft(np.roll(buf, -half))
    return out


def _cut(y, centres, window):
    a, b = (int(round(w * FSD)) for w in window)
    return np.stack([y[:, c + a:c + b] for c in centres])


def reduce_recording(args):
    """Stream one recording and reduce it. Returns a dict of small arrays (see the module docstring).

    args: url, size in bytes, probe onsets in s and, optionally, True to keep the trials' signal too
    (`raw` and `clean`, scalp and EOG channels, 125 Hz, EPOCH), for a few recordings to be looked at.
    """
    from picard import picard
    from threadpoolctl import threadpool_limits
    url, size, onsets, *look = args
    with threadpool_limits(1):
        t0 = time.time()
        n = size // (4 * len(CHANNELS))
        a = max(0, int(onsets[0] * FS) - 20 * FS)
        z = min(n, int(onsets[-1] * FS) + 6 * FS)
        raw = _get(url, {"Range": f"bytes={a * 84}-{z * 84 - 1}"})
        assert len(raw) == (z - a) * 84
        x = np.frombuffer(raw, "<f4").reshape(-1, len(CHANNELS)).T
        t_read = time.time() - t0
        low, high, notch = _filters()
        x = x - np.median(x, axis=1, keepdims=True)
        slow = signal.oaconvolve(x, low[None].astype("f4"), mode="same", axes=1)[:, ::DEC]
        del x, raw
        slow = signal.oaconvolve(slow, notch[None], mode="same", axes=1)       # no high-pass
        y = signal.oaconvolve(slow, high[None], mode="same", axes=1)           # with the 1 Hz high-pass
        centres = np.round((np.asarray(onsets) * FS - a) / DEC).astype(int)
        ep = _cut(y, centres, EPOCH)                                           # trial, channel, time
        k = len(ep)

        # ICA on the trials' data, scalp channels only
        fit = np.abs(ep[:, :19]).max((1, 2)) < FIT_LIMIT
        if fit.sum() < 40:
            fit = np.argsort(np.argsort(np.abs(ep[:, :19]).max((1, 2)))) < 40
        X = ep[fit].transpose(1, 0, 2).reshape(21, -1)
        X = X - X.mean(1, keepdims=True)
        K, W, _ = picard(X[:19], ortho=False, extended=True, max_iter=300, tol=1e-4,
                         w_init=np.eye(19), fastica_it=5)
        U = W @ K
        A = np.linalg.pinv(U)
        S = U @ X[:19]
        r = np.corrcoef(np.vstack([S, X[19:]]))[:19, 19:]
        score = np.abs(r).max(1)
        I = np.eye(19, 21)
        proj = {}
        for name, thr in CLEANINGS.items():
            if thr is not None:
                bad = score >= thr
                proj[name] = np.hstack([np.eye(19) - A[:, bad] @ U[bad], np.zeros((19, 2))])
            elif name == "regression":
                beta = np.linalg.lstsq(X[19:].T, X[:19].T, rcond=None)[0].T
                proj[name] = np.hstack([np.eye(19), -beta])
            else:
                proj[name] = I
        P = np.stack([proj[c] for c in CLEANINGS])

        # what the cleaning does to the ocular signal: |r| of each scalp channel with each EOG channel, before and after
        eog_r = np.stack([np.abs(np.corrcoef(np.vstack([M @ X, X[19:]]))[:19, 19:]) for M in (I, proj["ica"])])

        # amplitude of the cleaned signal between the baseline and the probe
        t = np.arange(ep.shape[2]) / FSD + EPOCH[0]
        core = (t >= BASELINE[0]) & (t < 0)
        clean = np.einsum("vcd,kdt->vkct", P, ep[:, :, core])
        amp = np.abs(clean).max(3).astype("f4")
        del clean

        # power in the two windows; cleaning is linear, so it is applied to the complex signal
        nf = sfft.next_fast_len(ep.shape[2] + 260)
        wf = _wavelets(nf).astype("c8")
        base, delay = (t >= BASELINE[0]) & (t < BASELINE[1]), (t >= DELAY[0]) & (t < DELAY[1])
        F = sfft.fft(ep.astype("f4"), nf, axis=2)
        Pf = P.astype("f4")
        out = {w: np.empty((len(P), k, len(FREQS), 19), "f4") for w in ("base", "delay")}
        for i in range(len(FREQS)):
            c = sfft.ifft(F * wf[i], axis=2)[:, :, :ep.shape[2]]
            for w, m in (("base", base), ("delay", delay)):
                # mean power of P c = diag(P C P'), with C the cross-spectrum in the window
                cw = c[:, :, m]
                C = (cw @ cw.conj().transpose(0, 2, 1)).real / m.sum()
                out[w][:, :, i] = np.einsum("vcd,kde,vce->vkc", Pf, C, Pf, optimize=True)
        cz = EEG.index("Cz")
        row = proj["ica"][cz]
        erp = {nm: np.einsum("d,kdt->kt", row, _cut(sig, centres, ERP_EPOCH)).astype("f4")
               for nm, sig in (("nohp", slow), ("hp", y))}
        signals = dict(raw=ep.astype("f4"), clean=np.einsum("cd,kdt->kct", proj["ica"], ep).astype("f4")) if any(look) else {}
        return dict(**signals, eog_r=eog_r, sd_channel=ep.std(axis=2).astype("f4"), base=out["base"], delay=out["delay"], amp=amp, score=score, r=r, maps=A.astype("f4"),
                    n_removed={c: int((score >= v).sum()) for c, v in CLEANINGS.items() if v is not None},
                    n_fit=int(fit.sum()), erp=erp, rms=ep[:, :19].std(axis=(0, 2)), t_read=t_read,
                    t_all=time.time() - t0)


# ---------------------------------------------------------------- selection and measures

def keep_trials(amp, cond, limit=LIMIT, floor=MIN_TRIALS, channels=None, ceiling=CEILING):
    """Boolean mask of the accepted trials from the cleaned amplitudes (trial, channel).

    Trials under `limit`; in a condition with fewer than `floor` of them, the `floor` trials of smallest
    amplitude, less any at or above `ceiling`.
    """
    a = amp if channels is None else amp[:, [EEG.index(c) for c in channels]]
    peak = a.max(1)
    keep = peak < limit
    if floor:
        for c in np.unique(cond):
            idx = np.flatnonzero(cond == c)
            if keep[idx].sum() < floor:
                low = idx[np.argsort(peak[idx])[:floor]]
                keep[low[peak[low] < ceiling]] = True
    return keep


def percent_change(base, delay, cond=None):
    """Percent change per trial, frequency and channel.

    cond=None: each trial by its own baseline (O1 a). Otherwise each trial by the baseline averaged
    over the trials given of the same condition (O1 b).
    """
    b = base.astype(float)
    if cond is not None:
        b = b.copy()
        for c in np.unique(cond):
            b[cond == c] = b[cond == c].mean(0, keepdims=True)
    return 100 * (delay / b - 1)


def band_mean(pc, band):
    """Mean over the frequencies of a band: (trial, channel)."""
    lo, hi = BANDS[band]
    return pc[:, (FREQS >= lo) & (FREQS <= hi)].mean(1)


def roi_values(pc):
    """{measure: value per trial} for the regions of interest."""
    out = {}
    for name, chans in ROIS.items():
        m = band_mean(pc, name.split("_")[0])
        out[name] = m[:, [EEG.index(c) for c in chans]].mean(1)
    return out


# ---------------------------------------------------------------- statistics

def rm_anova(table):
    """Two-way repeated-measures ANOVA with Greenhouse-Geisser correction.

    table: array (participant, task, load). Returns {effect: dict}.
    """
    n, a, b = table.shape
    full = table.reshape(n, a * b)
    ca, cb = (_helmert(k) for k in (a, b))
    ja, jb = np.ones((1, a)) / np.sqrt(a), np.ones((1, b)) / np.sqrt(b)
    out = {}
    for name, C in (("Task", np.kron(ca, jb)), ("Load", np.kron(ja, cb)), ("Task:Load", np.kron(ca, cb))):
        z = full @ C.T
        k = z.shape[1]
        ss = n * (z.mean(0) ** 2).sum()
        err = ((z - z.mean(0)) ** 2).sum()
        S = np.atleast_2d(np.cov(z.T))
        eps = np.trace(S) ** 2 / (k * (S ** 2).sum())
        F = (ss / k) / (err / (k * (n - 1)))
        d1, d2 = k * eps, k * (n - 1) * eps
        out[name] = dict(F=F, df1=d1, df2=d2, p=stats.f.sf(F, d1, d2), eta2p=ss / (ss + err), eps=eps)
    return out


def _helmert(k):
    from scipy.linalg import helmert
    return helmert(k)


class LMM:
    """REML linear mixed model with one grouping factor and an unstructured random covariance.

    The model of lme4's lmer for `y ~ X + (Z | group)`, with the Satterthwaite degrees of freedom of
    lmerTest. R cannot be installed in the entry's locked environment.
    """

    def __init__(self, y, X, Z, group, names):
        self.names, self.n, self.p, self.q = names, len(y), X.shape[1], Z.shape[1]
        g = pd.factorize(group)[0]
        ng = g.max() + 1
        self.zscale = np.sqrt((Z ** 2).mean(0))
        Z = Z / self.zscale                                   # conditioning only
        ztz = np.zeros((ng, self.q, self.q)); ztx = np.zeros((ng, self.q, self.p)); zty = np.zeros((ng, self.q))
        for i in range(ng):
            m = g == i
            ztz[i], ztx[i], zty[i] = Z[m].T @ Z[m], Z[m].T @ X[m], Z[m].T @ y[m]
        self.ztz, self.ztx, self.zty = ztz, ztx, zty
        self.xtx, self.xty, self.yty = X.T @ X, X.T @ y, y @ y
        self.tril = np.tril_indices(self.q)
        self._fit()

    def _parts(self, theta):
        L = np.zeros((self.q, self.q)); L[self.tril] = theta
        M = L.T @ self.ztz @ L + np.eye(self.q)
        c = np.linalg.cholesky(M)
        rzx = np.linalg.solve(c, L.T @ self.ztx)
        cu = np.linalg.solve(c, (self.zty @ L)[:, :, None])[:, :, 0]
        ld = 2 * np.log(np.diagonal(c, axis1=1, axis2=2)).sum()
        A = self.xtx - np.einsum("gij,gik->jk", rzx, rzx)
        b = self.xty - np.einsum("gij,gi->j", rzx, cu)
        beta = np.linalg.solve(A, b)
        rss = self.yty - (cu ** 2).sum() - b @ beta
        return ld + np.linalg.slogdet(A)[1], A, beta, rss

    def _dev(self, theta):
        ld, _, _, rss = self._parts(theta)
        m = self.n - self.p
        return ld + m * (1 + np.log(2 * np.pi * rss / m))

    def _dev_vp(self, vp):
        ld, _, _, rss = self._parts(vp[:-1])
        s2 = vp[-1] ** 2
        return ld + rss / s2 + (self.n - self.p) * np.log(2 * np.pi * s2)

    def _fit(self):
        diag = self.tril[0] == self.tril[1]
        bounds = [(0, None) if d else (None, None) for d in diag]
        best = None
        for start in (0.3, 1.0):
            th = np.where(diag, start, 0.0)
            for _ in range(4):                                # restart until it stops improving
                r = optimize.minimize(self._dev, th, method="L-BFGS-B", bounds=bounds,
                                      options=dict(maxiter=2000, maxfun=200000, ftol=1e-13, gtol=1e-6))
                done = np.abs(r.x - th).max() < 1e-5
                th = r.x
                if done:
                    break
            if best is None or r.fun < best.fun:
                best = r
        self.theta, self.deviance = best.x, best.fun
        self.singular = bool((best.x[diag] < 1e-4).any())
        _, A, self.beta, rss = self._parts(self.theta)
        self.sigma = np.sqrt(rss / (self.n - self.p))
        self.vcov = self.sigma ** 2 * np.linalg.inv(A)
        self.se = np.sqrt(np.diag(self.vcov))
        self.t = self.beta / self.se
        vp = np.append(self.theta, self.sigma)
        H = _hessian(self._dev_vp, vp)
        w, V = np.linalg.eigh(H)
        ok = w > 1e-6 * w.max()
        cov = 2 * (V[:, ok] / w[ok]) @ V[:, ok].T
        J = np.empty((len(vp), self.p))
        for i in range(len(vp)):
            h = 1e-4 * max(1.0, abs(vp[i]))
            d = []
            for s in (h, -h):
                v = vp.copy(); v[i] += s
                d.append(v[-1] ** 2 * np.diag(np.linalg.inv(self._parts(v[:-1])[1])))
            J[i] = (d[0] - d[1]) / (2 * h)
        self.df = 2 * np.diag(self.vcov) ** 2 / np.einsum("ij,ik,kj->j", J, cov, J)
        self.pvalue = 2 * stats.t.sf(np.abs(self.t), self.df)

    def contrast(self, weights):
        w = np.array([weights.get(k, 0.0) for k in self.names])
        return w @ self.beta, np.sqrt(w @ self.vcov @ w)

    def table(self):
        return pd.DataFrame(dict(beta=self.beta, se=self.se, df=self.df, t=self.t, p=self.pvalue),
                            index=self.names)


def _hessian(f, x):
    n = len(x)
    h = 1e-3 * np.maximum(np.abs(x), 0.1)
    H = np.empty((n, n))
    f0 = f(x)
    e = np.diag(h)
    for i in range(n):
        H[i, i] = (f(x + e[i]) - 2 * f0 + f(x - e[i])) / h[i] ** 2
        for j in range(i):
            H[i, j] = H[j, i] = (f(x + e[i] + e[j]) - f(x + e[i] - e[j]) - f(x - e[i] + e[j])
                                 + f(x - e[i] - e[j])) / (4 * h[i] * h[j])
    return H


def _products(cols, factors):
    """Columns of a full factorial of numeric predictors, in the order main effects first."""
    from itertools import combinations
    names, out = ["(Intercept)"], [np.ones(len(cols[factors[0]]))]
    for k in range(1, len(factors) + 1):
        for c in combinations(factors, k):
            names.append(":".join(c))
            out.append(np.prod([cols[f] for f in c], axis=0))
    return names, np.column_stack(out)


def lme_performance(df, value, hemisphere=False, code=1.0):
    """The paper's mixed model (Supplement, "Linear mixed-effect models") on single trials.

    df: columns sub, task (R/M), load, performance, `value`, and hemi (L/R) for alpha. Task is coded
    +code for Retention and -code for Manipulation, Hemisphere +code for right; Load is centred, and
    Performance centred and scaled to unit variance over participants.
    """
    per = df.groupby("sub").performance.first()
    cols = {"Task": np.where(df.task == "R", code, -code),
            "Load": (df.load - df.load.mean()).to_numpy(float),
            "Performance": ((df.performance - per.mean()) / per.std()).to_numpy(float)}
    one = np.ones(len(df))
    if hemisphere:
        h = cols["Hemisphere"] = np.where(df.hemi == "R", code, -code)
        names, X = _products(cols, ["Hemisphere", "Task", "Load", "Performance"])
        tl = cols["Task"] * cols["Load"]
        Z = np.column_stack([one, h, cols["Load"], cols["Task"], tl, tl * h])
    else:
        names, X = _products(cols, ["Task", "Load", "Performance"])
        Z = np.column_stack([one, cols["Load"], cols["Task"], cols["Task"] * cols["Load"]])
    return LMM(df[value].to_numpy(float), X, Z, df["sub"].to_numpy(), names)


def lme_without(df, value, sub, hemisphere=False):
    """Table of the mixed model with one participant left out (for parallel calls)."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        return lme_performance(df[df["sub"] != sub], value, hemisphere).table()


def split_half_alpha(items, check_keys=True):
    """The `alpha` that psych::splitHalf returns: from the correlation matrix of the items.

    items: (participant, item), NaN for missing; covariances are pairwise. With check_keys, the
    function's default, items that load negatively on the first component are reversed.
    Returns alpha, the number of reversed items and the number of items used.
    """
    d = pd.DataFrame(items)
    d = d.loc[:, d.std() > 0]
    R = d.cov().to_numpy()                                     # splitHalf: cov(pairwise), then cov2cor
    R = R / np.sqrt(np.outer(np.diag(R), np.diag(R)))
    n = len(R)
    flipped = 0
    if check_keys:
        w, V = np.linalg.eigh(R)
        v = V[:, -1] * np.sign(V[:, -1].sum())
        k = np.where(v < 0, -1.0, 1.0)
        flipped = int((k < 0).sum())
        R = R * np.outer(k, k)
    return (1 - n / R.sum()) * n / (n - 1), flipped, n


def difference_reliability(x, y, rxx, ryy):
    """Rd of the Supplement, "Reliability analysis" (Furr and Bacharach)."""
    sx, sy, r = x.std(ddof=1), y.std(ddof=1), np.corrcoef(x, y)[0, 1]
    c = 2 * r * sx * sy
    return (sx ** 2 * rxx + sy ** 2 * ryy - c) / (sx ** 2 + sy ** 2 - c)


def jzs_bf(y, X, rscale=np.sqrt(2) / 4):
    """Bayes factor of a linear regression against the intercept only, as BayesFactor::regressionBF.

    Zellner-Siow prior, g ~ inverse gamma(1/2, n rscale^2 / 2) (Liang et al. 2008; Rouder and Morey 2012).
    """
    X = np.asarray(X, float).reshape(len(y), -1)
    n, p = X.shape
    Xc, yc = X - X.mean(0), y - y.mean()
    b = np.linalg.lstsq(Xc, yc, rcond=None)[0]
    r2 = 1 - ((yc - Xc @ b) ** 2).sum() / (yc ** 2).sum()
    s = n * rscale ** 2 / 2

    def f(u):                                                  # u = log g
        g = np.exp(u)
        return np.exp((n - 1 - p) / 2 * np.log1p(g) - (n - 1) / 2 * np.log1p(g * (1 - r2))
                      + stats.invgamma.logpdf(g, 0.5, scale=s) + u)
    return integrate.quad(f, -15, 25, limit=400, points=[0, 3, 6])[0]
