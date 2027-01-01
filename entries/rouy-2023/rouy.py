"""Loading, selection and statistics for OpenNeuro ds004367 (raw EEG) and ds004368 (preprocessed EEG).

Rouy, Roger, Goueytes, Pereira, Roux & Faivre (2023), Schizophrenia, doi:10.1038/s41537-023-00333-4.

Files are read from the pinned snapshots (1.0.2 of each) into memory; nothing is written to disk.

Where the parameters come from. "Code" is gitlab.com/nfaivre/meta_scz_public at commit 95875fb, the
repository the paper links; "claims" is the opening comment of claims/rouy-2023.yaml.

- Selection (`curate`): code, curate_data.R, as the claims give it. Trials flagged rm_trial removed;
  baseline -700 to -200 ms per participant and channel (Methods), or -1 to -0.5 s for movement onset
  (code); trials dropped when their maximum over channels and time exceeds the 99th percentile of trial
  maxima or their minimum is below the 1st percentile of trial minima; confidence and onset z-scored
  within participant before changes of mind are removed; tertiles by rank as R's ntile.
- Confidence is rounded to two decimals before the 50% limit is applied, as load_data.R does
  (`conf=round(conf,2)`). The scale has steps of 1/300, and many ratings sit one step under its middle
  (0.4967), so this matters; the notebook shows both.
- Participants: code, curate_data.R. S04, S16 and S17 by hand, and those with more than 10 channels
  whose SD exceeds the mean over participants by 2 SD.
- Mixed models: `reml` gives the F tests of afex::mixed(method = "S"), that is REML fits with
  Satterthwaite degrees of freedom and sum-to-zero contrasts, for random intercepts per participant or
  per participant and electrode within participant. It is written here because no R is available; the
  notebook checks it against statsmodels and against exact values on balanced synthetic data.
- `permuted` and `participant_tests` are checks of the step 2 models, not methods of the paper.
- Bayesian models: brms's Gaussian model with the priors of the Methods and brms's defaults elsewhere
  (student_t(3, median, max(2.5, mad)) on the centred intercept, half student_t(3, 0, max(2.5, mad)) on
  SDs, LKJ(1) on correlations, flat on other coefficients), sampled with NUTS in numpyro. The random
  effects are integrated out analytically, which leaves the posterior of the other parameters unchanged.
- HMeta-d: the JAGS model of the code (behav/functions/Bayes_metad_group_R.txt), sampled by Metropolis steps.
- Time-frequency: a port of EEGLAB 2021.0's newtimef/timefreq/dftfilt3 (branch eeglab2021.0, commit
  eed420b) for the one call the code makes (time_freq_confidence.m).
"""
from __future__ import annotations

import contextlib
import io
import multiprocessing as mp
import os
import time
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

# The last digits of a sum depend on the instructions a processor has, and a sampler turns them into other draws. Every machine is
# therefore held to the instructions of AVX2 processors: numpy and OpenBLAS here, XLA in `_pool`.
os.environ.update(OPENBLAS_CORETYPE="Haswell", OPENBLAS_L2_SIZE="2048", NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR")
import numpy as np
import pandas as pd
import requests
import scipy.io as sio
from scipy import optimize, special, stats

RAW, PREP, TAG = "ds004367", "ds004368", "1.0.2"
SRATE = 128
TIME = (np.arange(1, 256) - 128) / 128.0          # code keeps -1 < time < 1 s
EXCLUDED_BY_HAND = ("S04", "S16", "S17")           # curate_data.R
COR_EL = ["Cz", "C1", "C2"]
CONF_EL = ["Cz", "C1", "C2", "FCz", "FC1", "FC2", "FC3", "Fz", "F1", "F2", "F3"]
ONSET_EL = ["Cz", "C1", "C2", "C3", "FCz", "FC1", "FC2", "FC3", "Fz", "F1"]
ROI_A = ["C3", "C1", "Cz", "C2", "C4", "FC3", "FC1", "FCz", "FC2", "FC4", "F3", "F1", "Fz", "F2", "F4"]
ROI_B = ROI_A[:10]


# ---------------------------------------------------------------- reading
def _retry(ask, tries=6):
    """A request, repeated after a pause when the connection drops or the server returns an error."""
    for k in range(tries):
        try:
            r = ask(); r.raise_for_status()
            return r
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(2 ** k)


def snapshot(ds, tag=TAG):
    """File table of a pinned snapshot: filename, size, id (checksum), url."""
    q = '{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed directory id urls}}}' % (ds, tag)
    r = _retry(lambda: requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120))
    f = pd.DataFrame(r.json()["data"]["snapshot"]["files"])
    f = f[~f.directory.astype(bool)].copy()
    f["url"] = f.urls.str[0]
    return f.set_index("filename")[["size", "id", "url"]]


def get(url, start=None, stop=None):
    h = {} if start is None else {"Range": f"bytes={start}-{stop - 1}"}
    return _retry(lambda: requests.get(url, headers=h, timeout=180)).content


def tsv(files, name):
    return pd.read_csv(io.BytesIO(get(files.loc[name, "url"])), sep="\t")


def _val(v):
    if isinstance(v, np.ndarray):
        return np.nan if v.size == 0 else (v.flat[0] if v.size == 1 else np.nan)
    return v


def _table(a):
    return pd.DataFrame([{k: _val(getattr(x, k)) for k in x._fieldnames} for x in np.atleast_1d(a)])


def read_set(files, name):
    """Header of a preprocessed .set file: trial table, rejected trials, channel labels."""
    m = sio.loadmat(io.BytesIO(get(files.loc[name, "url"])), squeeze_me=True, struct_as_record=False,
                    variable_names=["subject", "group", "trials", "pnts", "nbchan", "srate", "chanlocs", "event", "epoch",
                                    "oldevent", "rejectedM1", "rejectedmaxrt", "rejpreICA", "rejpostICA"])
    ev = _table(m["event"])
    resp = ev[ev.type == 14].groupby("trial").latency.first()
    ev = ev[ev.type == 13].groupby("trial").first()
    t = _table(m["epoch"]).drop(columns="event")
    for c in ("ch_mind", "rm_trial", "click"):
        t[c] = t.trial.map(ev[c])
    t["zero"] = t.rt - t.trial.map(resp - ev.latency) / SRATE      # time zero of the epoch, in seconds from the stimulus trigger
    return dict(suj=str(m["subject"]), group=str(m["group"]), trials=int(m["trials"]), pnts=int(m["pnts"]), table=t,
                chan=[c.labels for c in m["chanlocs"]], presented=len(np.atleast_1d(m["oldevent"])),
                early=np.atleast_1d(m["rejectedM1"]).astype(int), late=np.atleast_1d(m["rejectedmaxrt"]).astype(int),      # late: positions among the epochs left without the early trials
                artefact=np.size(m["rejpreICA"]) + np.size(m["rejpostICA"]))


def read_amp(files, name, h):
    """Epochs of a preprocessed file, trials x channels x samples (microvolts)."""
    x = np.frombuffer(get(files.loc[name.replace(".set", ".fdt"), "url"]), "<f4")
    return x.reshape(h["trials"], h["pnts"], len(h["chan"])).transpose(0, 2, 1)


def load_all(files, workers=6):
    """Every preprocessed recording once (S25 is stored twice, as ses-1 and ses-2; ses-1 is used)."""
    names = sorted(n for n in files.index if n.endswith("_eeg.set") and "ses-2" not in n)

    def one(n):
        h = read_set(files, n)
        x = read_amp(files, n, h)
        ok = ~(h["table"].rm_trial.fillna(0) != 0).values
        h["tab"] = h["table"][ok].reset_index(drop=True)
        x = x[ok]
        cz = h["chan"].index("Cz")
        h["cz"] = x[:, cz, 63:257].astype(float)      # -500 to 1000 ms, pop_newtimef's point range
        h["amp"] = np.ascontiguousarray(x[:, :, 1:256])
        return h
    with ThreadPoolExecutor(workers) as p:
        return list(p.map(one, names))


# ---------------------------------------------------------------- selection
def ntile(x, k):
    """R's dplyr::ntile: equal-sized groups by rank, ties in order of appearance, larger groups first."""
    x = np.asarray(x); n = len(x)
    r = np.empty(n, int); r[np.argsort(x, kind="stable")] = np.arange(n)
    big, rem = n // k + 1, n % k
    return np.where(r < big * rem, r // big, rem + (r - big * rem) // max(n // k, 1))


def z(x):
    x = np.asarray(x, float)
    return (x - np.nanmean(x)) / np.nanstd(x, ddof=1)


def curate(H, round_conf=True):
    """Apply the selection of curate_data.R to every recording, in place; returns the trial table."""
    T = []
    for h in H:
        t, x = h["tab"].copy(), h["amp"]
        h["base"] = x[:, :, (TIME >= -.7) & (TIME <= -.2)].mean((0, 2))
        h["base_early"] = x[:, :, (TIME >= -1) & (TIME <= -.5)].mean((0, 2))
        d = x - h["base"][None, :, None]
        mx, mn = d.max((1, 2)), d.min((1, 2))
        keep = ~((mx > np.quantile(mx, .99)) | (mn < np.quantile(mn, .01)))
        h["n_amp_dropped"] = int((~keep).sum())
        t = t[keep].reset_index(drop=True); d = d[keep]
        h["keep"] = keep
        h["sd_chan"] = d.std((0, 2), ddof=1)
        h["zmean"], h["zsd"] = float(d.mean(dtype=float)), float(d.std(dtype=float))
        t["conf"] = t.conf.round(2) if round_conf else t.conf
        t["low"] = t.conf < .5
        t["zconf"], t["zonset"] = z(t.conf), z(t.movRT)
        t["onset3"] = ntile(t.movRT, 3)
        t["conf3"] = -1
        for c in (0, 1):
            k = (t.cor == c) & ~t.low
            t.loc[k, "conf3"] = ntile(t.conf[k], 3)
        t["suj"], t["ssd"] = h["suj"], int(h["group"] == "Patient")
        t["com"] = t.ch_mind.fillna(0).astype(int)
        t["row"] = np.where(keep)[0]
        T.append(t)
    return pd.concat(T, ignore_index=True)


def outlier_channels(H):
    """Channels per participant whose SD exceeds the mean over participants by 2 SD (curate_data.R)."""
    S = np.array([h["sd_chan"] for h in H])
    return pd.Series((S > S.mean(0) + 2 * S.std(0, ddof=1)).sum(1), index=[h["suj"] for h in H])


def amplitudes(H, T, sel, electrodes=None, base="base"):
    """Baseline-corrected amplitude of the selected rows of T: trials x electrodes x samples."""
    out = []
    by = {h["suj"]: h for h in H}
    for s, t in T[sel].groupby("suj", sort=False):
        h = by[s]
        c = range(len(h["chan"])) if electrodes is None else [h["chan"].index(e) for e in electrodes]
        c = list(c)
        out.append(h["amp"][t.row.values][:, c] - h[base][c][None, :, None])
    return np.concatenate(out)


# ---------------------------------------------------------------- mixed models (REML, Satterthwaite)
class _Reml:
    def __init__(self, X, Y, part, cell=None):
        # X: n x p; Y: n x T; part: participant; cell: electrode within participant (None: one level)
        X = np.asarray(X, float); Y = np.asarray(Y, float)
        self.N, self.p = X.shape
        cid = part if cell is None else cell
        u, ci = np.unique(cid, return_inverse=True)
        first = np.array([np.argmax(ci == k) for k in range(len(u))])
        self.pu, self.pc = np.unique(np.asarray(part)[first], return_inverse=True)
        self.nested = cell is not None
        self.n = np.bincount(ci).astype(float)
        self.SX = np.stack([np.bincount(ci, X[:, j]) for j in range(self.p)], 1)
        order = np.argsort(ci, kind="stable")
        cut = np.r_[0, np.cumsum(self.n)[:-1]].astype(int)
        self.SY = np.add.reduceat(Y[order], cut, axis=0)
        self.XX, self.XY, self.YY = X.T @ X, X.T @ Y, (Y ** 2).sum(0)
        self.P = np.zeros((len(self.pu), len(u))); self.P[self.pc, np.arange(len(u))] = 1

    def parts(self, g1, g2, idx):
        """Pieces at variance ratios g1 (participant) and g2 (electrode), arrays over outcomes idx."""
        SY = self.SY[:, idx]; n = self.n[:, None]
        we = g2 / (1 + n * g2)
        A = self.XX[None] - np.einsum("et,ei,ej->tij", we, self.SX, self.SX, optimize=True)
        b = self.XY[:, idx].T - np.einsum("et,ei,et->ti", we, self.SX, SY, optimize=True)
        c = self.YY[idx] - (we * SY ** 2).sum(0)
        d = 1 / (1 + n * g2)
        Ux = np.einsum("pe,et,ei->pti", self.P, d, self.SX, optimize=True)
        Uy = self.P @ (d * SY)
        Np = self.P @ (n * d)
        wp = g1 / (1 + g1 * Np)
        A = A - np.einsum("pt,pti,ptj->tij", wp, Ux, Ux, optimize=True)
        b = b - np.einsum("pt,pti,pt->ti", wp, Ux, Uy, optimize=True)
        c = c - (wp * Uy ** 2).sum(0)
        ld = np.log1p(n * g2).sum(0) + np.log1p(g1 * Np).sum(0) + np.linalg.slogdet(A)[1]
        C = np.linalg.inv(A)
        beta = np.einsum("tij,tj->ti", C, b)
        return ld, c - (beta * b).sum(1), beta, C

    def crit(self, g1, g2, idx):
        ld, rss, _, _ = self.parts(g1, g2, idx)
        return ld + (self.N - self.p) * np.log(rss)


def reml(X, Y, part, cell=None, chunk=2000, ratios=None):
    """REML fit of each column of Y; F (1 numerator df), Satterthwaite df and p for every column of X.

    ratios: variance ratios to use in place of estimating them (for the permutations of `permuted`)."""
    R = _Reml(X, Y, part, cell); T = Y.shape[1]
    g = np.zeros((2, T))
    if ratios is not None:
        g = np.array(ratios, float)
    elif not R.nested:
        for s in range(0, T, chunk):
            idx = np.arange(s, min(T, s + chunk)); z0 = np.zeros(len(idx))
            grid = np.linspace(-14, 3, 18)
            V = np.array([R.crit(np.full(len(idx), np.exp(a)), z0, idx) for a in grid])
            k = np.clip(V.argmin(0), 1, len(grid) - 2)
            lo, hi = grid[k - 1], grid[k + 1]; r = (5 ** .5 - 1) / 2
            a, b = hi - r * (hi - lo), lo + r * (hi - lo)
            fa, fb = R.crit(np.exp(a), z0, idx), R.crit(np.exp(b), z0, idx)
            for _ in range(26):
                m = fa < fb
                hi, lo = np.where(m, b, hi), np.where(m, lo, a)
                na, nb = hi - r * (hi - lo), lo + r * (hi - lo)
                fa, fb = R.crit(np.exp(na), z0, idx), R.crit(np.exp(nb), z0, idx)
                a, b = na, nb
            best = np.exp((lo + hi) / 2)
            zero = R.crit(z0, z0, idx) <= R.crit(best, z0, idx)
            g[0, idx] = np.where(zero | (best < 2e-6), 0, best)
    else:
        # start from the best point of a grid of SD ratios: from a fixed start the search can stop at a variance of zero
        grid = np.r_[0, np.geomspace(.004, 4, 13)]; best = np.full(T, np.inf); x0 = np.zeros((T, 2)); every = np.arange(T)
        for u in grid:
            for v in grid:
                f = R.crit(np.full(T, u ** 2), np.full(T, v ** 2), every); m = f < best; best[m] = f[m]; x0[m] = u, v
        for t in range(T):
            idx = np.array([t])
            o = optimize.minimize(lambda q: R.crit(np.array([q[0] ** 2]), np.array([q[1] ** 2]), idx)[0], np.maximum(x0[t], .002),
                                  method="L-BFGS-B", bounds=[(0, 10)] * 2)
            g[:, t] = (o.x if o.fun <= best[t] else x0[t]) ** 2
        g[g < 1e-7] = 0
    F, df, B = (np.empty((R.p, T)) for _ in range(3))
    for s in range(0, T, chunk):
        idx = np.arange(s, min(T, s + chunk)); gg = g[:, idx]; L = R.N - R.p
        ld, rss, beta, C = R.parts(gg[0], gg[1], idx); sig = rss / L
        V = np.einsum("tii->ti", C) * sig[:, None]
        F[:, idx] = (beta ** 2 / V).T; B[:, idx] = beta.T
        # deviance(log g, log s) = L log s + ld(g) + rss(g)/s; df = 2 V^2 / (grad' (2 H^-1) grad)
        e = 1e-3
        def at(d1, d2):
            l, r2, _, C2 = R.parts(gg[0] * np.exp(d1), gg[1] * np.exp(d2), idx)
            return l + r2 / sig, r2 / sig, np.einsum("tii->ti", C2)
        f0, r0, c0 = at(0, 0); K = 2 if R.nested else 1
        H = np.zeros((len(idx), K + 1, K + 1)); G = np.zeros((len(idx), K + 1, R.p))
        H[:, K, K] = L; G[:, K] = V
        st = [(e, 0), (0, e)]
        for i in range(K):
            p_, m_ = at(*st[i]), at(-st[i][0], -st[i][1])
            H[:, i, i] = (p_[0] - 2 * f0 + m_[0]) / e ** 2
            H[:, i, K] = H[:, K, i] = -(p_[1] - m_[1]) / (2 * e)
            G[:, i] = sig[:, None] * (p_[2] - m_[2]) / (2 * e)
        if K == 2:
            q = [at(a * e, b * e)[0] for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
            H[:, 0, 1] = H[:, 1, 0] = (q[0] - q[1] - q[2] + q[3]) / (4 * e ** 2)
        for i in range(K):                                # a variance at zero is left out
            off = gg[i] == 0
            H[off, i, :] = 0; H[off, :, i] = 0; H[off, i, i] = 1; G[off, i] = 0
        A = 2 * np.linalg.inv(H)
        df[:, idx] = (2 * V ** 2 / np.einsum("tip,tij,tjp->tp", G, A, G)).T
    return dict(F=F, df=df, p=stats.f.sf(F, 1, df), beta=B, g=g, singular=int((g[0] == 0).sum()))


def bh(p, axis=None):
    """Benjamini-Hochberg adjusted p-values (R's p.adjust, method fdr)."""
    p = np.asarray(p)
    if axis is not None:
        return np.apply_along_axis(bh, axis, p)
    f = p.ravel(); o = np.argsort(f)[::-1]; m = len(f)
    q = np.minimum.accumulate(f[o] * m / np.arange(m, 0, -1)); out = np.empty(m); out[o] = np.minimum(q, 1)
    return out.reshape(p.shape)


def runs(sig, t, longer=.05):
    """Runs of adjacent significant samples longer than 50 ms, as (first, last) times in seconds."""
    s = np.r_[0, np.asarray(sig, int), 0]; d = np.diff(s)
    a, b = np.where(d == 1)[0], np.where(d == -1)[0] - 1
    return [(float(t[i]), float(t[j])) for i, j in zip(a, b) if t[j] - t[i] > longer]


def sumcode(t, pred):
    """Design of afex's `pred * group` with sum-to-zero contrasts: intercept, pred, group, interaction."""
    g = np.where(t.ssd == 1, -1., 1.)
    x = np.where(t.cor == 1, -1., 1.) if pred == "cor" else t[pred].values.astype(float)
    return np.column_stack([np.ones(len(t)), x, g, x * g])


def electrode_scan(H, T, sel, pred, base="base", lo=-.2):
    """Step 1: every channel and sample, amplitude ~ pred * group + (1 | participant)."""
    k = (TIME > lo) & (TIME < 1)
    t = T[sel]
    Y = amplitudes(H, T, sel, base=base)[:, :, k]
    n, c, s = Y.shape
    r = reml(sumcode(t, pred), Y.reshape(n, c * s), t.suj.values)
    lab = next(h["chan"] for h in H)
    return dict(p=r["p"].reshape(4, c, s), F=r["F"].reshape(4, c, s), beta=r["beta"].reshape(4, c, s), t=TIME[k], chan=lab,
                singular=r["singular"], n=n)


def responsive(scan, effect, family, rule):
    """Electrodes that respond in 0 to 500 ms, under an FDR family (a, b, c) and a rule (a, b)."""
    p, t = scan["p"][effect], scan["t"]; w = (t >= 0) & (t <= .5)
    if family == "a":
        q = bh(p, 1)[:, w]
    elif family == "b":
        q = bh(p[:, w])
    else:
        q = bh(p[:, w], 1)
    s = q < .05
    hit = s.any(1) if rule == "a" else np.array([len(runs(r, t[w])) > 0 for r in s])
    return [c for c, h in zip(scan["chan"], hit) if h]


def combos(scan, target, effect=1):
    """Every combination of FDR family, electrode rule and region, with the electrodes found."""
    out = []
    for f in "abc":
        for s in "ab":
            hit = responsive(scan, effect, f, s)
            for lab, roi in (("I-a", ROI_A), ("I-b", ROI_B)):
                e = [c for c in roi if c in hit]
                out.append({"FDR": "F-" + f, "rule": "S-" + s, "region": lab, "n target found": len(set(e) & set(target)),
                            "n other": len(set(e) - set(target)), "exact": set(e) == set(target),
                            "n of 63": len(hit), "electrodes": " ".join(e)})
    return pd.DataFrame(out)


def cluster_data(H, T, sel, pred, electrodes, covar=None, base="base", lo=-.2):
    """Design, amplitudes and grouping of step 2: amplitude ~ pred * group (+ covar) + (1 | participant/electrode)."""
    k = (TIME >= lo) & (TIME <= 1); t = T[sel]
    Y = amplitudes(H, T, sel, electrodes, base)[:, :, k]
    n, c, s = Y.shape
    X = sumcode(t, pred)
    if covar:
        X = np.column_stack([X, t[covar].values])
    part = np.repeat(pd.factorize(t.suj)[0], c); cell = part * 100 + np.tile(np.arange(c), n)
    return np.repeat(X, c, 0), Y.reshape(n * c, s), part, cell, TIME[k]


def _cluster(d):
    X, Y, part, cell, t = d
    r = reml(X, Y, part, cell)
    return {**r, "t": t, "q": bh(r["p"], 1), "n": len(Y)}


def clusters(H, T, specs, workers=4):
    """Step 2 for several {name: arguments of cluster_data}, in parallel processes of one thread each."""
    with _pool(workers) as p:
        return dict(zip(specs, p.map(_cluster, [cluster_data(H, T, **s) for s in specs.values()])))


def _permuted(a):
    (X, Y, part, cell, t), ratios, c, seed, n = a
    rng = np.random.default_rng(seed); Xt, pt = X[::c], part[::c]; out = []
    rows = [np.where(pt == s)[0] for s in np.unique(pt)]
    for _ in range(n):
        idx = np.arange(len(pt))
        for w in rows:
            idx[w] = rng.permutation(w)
        p = reml(np.repeat(Xt[idx], c, 0), Y, part, cell, ratios=ratios)["p"]
        out.append(dict(share=(p < .05).mean(1), runs=[runs(q < .05, t) for q in bh(p, 1)]))
    return out


def permuted(H, T, specs, fits, seeds, n=20, workers=4):
    """Step 2 with the trials' predictors shuffled within participant, so that no within-participant effect is left.

    specs: {name: arguments of cluster_data}; fits: results of `clusters` under the same names, whose variance
    ratios are kept; seeds: {name: list of seeds}, n shuffles each. Every electrode of a trial keeps its noise and
    gets the same shuffled predictors. Returns {name: one list per seed of dicts: share of samples with p < 0.05
    before correction, and the runs over 50 ms after it, per effect}."""
    out = {}
    for k, s in specs.items():                # one model's data in memory at a time
        d = cluster_data(H, T, **s)
        with _pool(workers) as p:
            out[k] = list(p.map(_permuted, [(d, fits[k]["g"], len(s["electrodes"]), q, n) for q in seeds[k]]))
    return out


def participant_tests(H, T, sel, pred, electrodes, covar=None, base="base", lo=-.2):
    """The effects of step 2 with the participant as the unit: one least-squares slope per participant and sample on
    the mean of the electrodes (and the covariate), tested against zero, and between groups (Welch)."""
    k = (TIME >= lo) & (TIME <= 1); t = T[sel]; A = amplitudes(H, T, sel, electrodes, base)[:, :, k].mean(1); B = []
    for s in t.suj.unique():
        w = (t.suj == s).values; u = t[w]
        X = np.column_stack([np.ones(w.sum()), u[pred].astype(float)] + ([u[covar]] if covar else []))
        B.append(np.linalg.lstsq(X, A[w], rcond=None)[0][1:])
    B = np.array(B); g = t.groupby("suj", sort=False).ssd.first().values == 1
    p = {1: stats.ttest_1samp(B[:, 0], 0).pvalue, 3: stats.ttest_ind(B[g, 0], B[~g, 0], equal_var=False).pvalue}
    if covar:
        p[4] = stats.ttest_1samp(B[:, 1], 0).pvalue
    return dict(t=TIME[k], p=p, q={e: bh(v) for e, v in p.items()}, slopes=B, ssd=g)


def window_mean(H, T, sel, electrodes, lo, hi, base="base", strict=False):
    """Mean amplitude over a window: trials x electrodes."""
    w = (TIME > lo) & (TIME < hi) if strict else (TIME >= lo - 1e-9) & (TIME <= hi + 1e-9)
    return amplitudes(H, T, sel, electrodes, base)[:, :, w].mean(2)


def participant_difference(H, T, sel, electrodes, peak, factor, high, low, base="base"):
    """Mean of level `high` minus level `low` of a factor per participant, 50 ms around a peak."""
    t = T[sel].assign(a=window_mean(H, T, sel, electrodes, peak - .025, peak + .025, base, strict=True).mean(1))
    m = t.groupby(["suj", factor]).a.mean().unstack()
    d = m[high] - m[low]
    return d, t.groupby("suj").ssd.first().reindex(d.index)


# ---------------------------------------------------------------- Bayesian models
def _jax():
    import jax
    jax.config.update("jax_enable_x64", True)
    import jax.numpy as jnp
    import numpyro
    import numpyro.distributions as dist
    from numpyro.infer import MCMC, NUTS
    return jax, jnp, numpyro, dist, MCMC, NUTS


def _mad(y):
    return 1.4826 * np.median(np.abs(y - np.median(y)))


_CACHE = {}


def seeds(claim_id, n=5):
    """The claim's seed, crc32 of "<paper key>/<claim id>", and the same plus 1000, 2000, 3000 and 4000."""
    s = zlib.crc32(f"rouy-2023/{claim_id}".encode())
    return [s + 1000 * k for k in range(n)]


def _sample(key, model, args, seed, warmup, draws, accept=.8, dense=True):
    """Four NUTS chains per seed, each group of four keyed by its own seed and adapting on its own.

    All seeds run side by side, and the compiled sampler is reused for other data of the same shape (`key`).
    Draws come back as seeds x chains x draws x ..."""
    jax, jnp, numpyro, dist, MCMC, NUTS = _jax()
    from numpyro.infer import init_to_median
    seed = list(np.atleast_1d(seed)); key = (*key, warmup, draws, len(seed))
    if key not in _CACHE:
        kern = NUTS(model, target_accept_prob=accept, dense_mass=dense, init_strategy=init_to_median(num_samples=50))
        _CACHE[key] = MCMC(kern, num_warmup=warmup, num_samples=draws, num_chains=4 * len(seed), chain_method="vectorized",
                           progress_bar=False, jit_model_args=True)
    m = _CACHE[key]
    keys = jnp.concatenate([jax.random.split(jax.random.PRNGKey(int(s)), 4) for s in seed])
    m.run(keys, *[jnp.asarray(a, float) for a in args], extra_fields=("diverging", "num_steps"))
    _sample.steps = float(np.asarray(m.get_extra_fields()["num_steps"]).mean())
    g = {k: np.asarray(v) for k, v in m.get_samples(group_by_chain=True).items()}
    g = {k: v.reshape(len(seed), 4, *v.shape[1:]) for k, v in g.items()}
    return g, int(np.asarray(m.get_extra_fields()["diverging"]).sum())


def worst_rhat(x):
    """Largest split R-hat over seeds and coefficients (seeds x chains x draws [x coefficients])."""
    x = x if x.ndim == 4 else x[..., None]
    return max(rhat(x[i, :, :, j]) for i in range(x.shape[0]) for j in range(x.shape[3]))


def rhat(x):
    """Split R-hat of chains x draws."""
    h = x.shape[1] // 2; y = np.concatenate([x[:, :h], x[:, h:2 * h]])
    W = y.var(1, ddof=1).mean(); B = h * y.mean(1).var(ddof=1)
    return float(np.sqrt(((h - 1) / h * W + B / h) / W))


def nested_bayes(A, Zt, suj, ssd, priors, seed, warmup=1000, draws=1000):
    """amplitude ~ Z * group + (Z | participant/electrode), brms priors.

    A: trials x electrodes; Zt: trials x q (first column ones); priors: {column of [Z, Z*ssd]: (mean, sd)}.
    Every electrode of a participant has the same trials, so the data enter through each electrode's
    least-squares coefficients and residual sum of squares. Returns draws of the 2q coefficients."""
    jax, jnp, numpyro, dist, *_ = _jax()
    q = Zt.shape[1]; E = A.shape[1]; S = pd.unique(suj)
    W, M, SC, RSS, Nn, G = [], [], [], 0., 0, []
    for s in S:
        k = suj == s; Zp, a = Zt[k], A[k]
        zz = np.linalg.inv(Zp.T @ Zp); bh_ = (zz @ Zp.T @ a).T
        RSS += ((a - Zp @ bh_.T) ** 2).sum(); Nn += (k.sum() - q) * E
        m = bh_.mean(0); d = bh_ - m
        W.append(zz); M.append(m); SC.append(d.T @ d); G.append(ssd[k][0])
    W, M, SC, G = map(np.array, (W, M, SC, G))
    ev, U = np.linalg.eigh(SC); SCh = U * np.sqrt(np.maximum(ev, 0))[:, None, :]      # SC = SCh SCh'
    Xc = np.column_stack([Zt, Zt * ssd[:, None]])[:, 1:].mean(0)
    y = A.ravel(); med = float(np.round(np.median(y), 1)); sc = float(max(2.5, np.round(_mad(y), 1)))

    has = [j in priors for j in range(1, 2 * q)]
    PR = np.array([priors.get(j, (0, 1)) for j in range(1, 2 * q)], float)
    # rough estimates, used only to put the sampler's coordinates on a common scale
    a0, a1 = M[G == 0], M[G == 1]
    v0, v1 = a0.var(0, ddof=1) / len(a0), a1.var(0, ddof=1) / len(a1)
    loc = np.r_[a0.mean(0), a1.mean(0) - a0.mean(0)]; scl = np.sqrt(np.r_[v0, v0 + v1])
    loc[0] += Xc @ loc[1:]

    def model(W, M, SCh, G, RSS, Nn, Xc, med, sc, PR, loc, scl):
        r_ = numpyro.sample("raw", dist.ImproperUniform(dist.constraints.real_vector, (), (2 * q,)))
        v = loc + scl * r_; ic, b = v[0], v[1:]
        numpyro.factor("p_ic", dist.StudentT(3, med, sc).log_prob(ic))
        for j in range(1, 2 * q):
            if has[j - 1]:
                numpyro.factor(f"p{j}", dist.Normal(PR[j - 1, 0], PR[j - 1, 1]).log_prob(b[j - 1]))
        full = jnp.concatenate([jnp.array([ic - jnp.dot(Xc, b)]), b])
        numpyro.deterministic("b", full)
        sig = _sigma(numpyro, dist, jnp, sc, RSS, Nn)
        L = []
        for l in (1, 2):
            sd = numpyro.sample(f"sd{l}", _half_t(dist, sc).expand([q]).to_event(1))
            lc = numpyro.sample(f"L{l}", dist.LKJCholesky(q, 1.))
            L.append(sd[:, None] * lc)
        S1, S2 = L[0] @ L[0].T, L[1] @ L[1].T
        C = S2[None] + sig ** 2 * W
        mu = full[:q] + G[:, None] * full[q:]
        cl = _chol(jnp, C)
        ld = 2 * sum(jnp.log(cl[i][i]) for i in range(q)).sum()
        # scatter of the electrodes' coefficients around their participant's mean
        tr = sum((x ** 2).sum() for x in _solve([[None if e is None else e[:, None] for e in r_] for r_ in cl], [SCh[:, i, :] for i in range(q)]))
        ll = -Nn * jnp.log(sig) - RSS / (2 * sig ** 2) - (E - 1) / 2 * ld - tr / 2
        cm = _chol(jnp, S1[None] + C / E)
        ll = ll - sum(jnp.log(cm[i][i]) for i in range(q)).sum()
        ll = ll - sum((x ** 2).sum() for x in _solve(cm, [M[:, i] - mu[:, i] for i in range(q)])) / 2
        numpyro.factor("ll", ll)
    g, div = _sample(("nested", len(S), E, q, *has), model, (W, M, SCh, G, RSS, Nn, Xc, med, sc, PR, loc, scl),
                     seed, warmup, draws)
    return dict(b=g["b"], div=div, rhat=worst_rhat(g["b"]))


def _chol(jnp, C):
    """Cholesky factor of small matrices, written out so that it vectorises over the batch; list of columns."""
    q = C.shape[-1]; L = [[None] * q for _ in range(q)]
    for j in range(q):
        d = C[..., j, j] - sum(L[j][k] ** 2 for k in range(j))
        L[j][j] = jnp.sqrt(d)
        for i in range(j + 1, q):
            L[i][j] = (C[..., i, j] - sum(L[i][k] * L[j][k] for k in range(j))) / L[j][j]
    return L


def _solve(L, v):
    """Forward substitution L w = v for v given as a list over the last dimension."""
    w = []
    for i in range(len(L)):
        w.append((v[i] - sum(L[i][k] * w[k] for k in range(i))) / L[i][i])
    return w


def _sigma(numpyro, dist, jnp, scale, rss, n):
    """Residual SD under its half-t prior, sampled as log(sigma) in units of its expected posterior SD."""
    k = 1 / jnp.sqrt(2. * n)
    s = numpyro.sample("s_raw", dist.ImproperUniform(dist.constraints.real, (), ()))
    sig = jnp.sqrt(rss / n) * jnp.exp(k * s)
    numpyro.factor("s_prior", dist.StudentT(3, 0., scale).log_prob(sig) + k * s)
    return sig


def _half_t(dist, scale):
    return dist.FoldedDistribution(dist.StudentT(3, 0., scale))


def single_bayes(y, X, Z, suj, seed, priors=None, warmup=1000, draws=1000):
    """y ~ X + (Z | participant), brms priors; X and Z start with a column of ones. Draws of X's coefficients."""
    jax, jnp, numpyro, dist, *_ = _jax()
    priors = priors or {}
    p, q = X.shape[1], Z.shape[1]; S = pd.unique(suj)
    mu, sdv = X[:, 1:].mean(0), X[:, 1:].std(0)
    Xs = np.column_stack([np.ones(len(y)), (X[:, 1:] - mu) / sdv])      # the sampler's scale only
    D = [np.column_stack([Z[suj == s], Xs[suj == s], y[suj == s]]) for s in S]
    D = np.array([d.T @ d for d in D]); N = len(y)
    ZZ, ZX, Zy = D[:, :q, :q], D[:, :q, q:-1], D[:, :q, -1]
    XX, Xy, yy = D[:, q:-1, q:-1].sum(0), D[:, q:-1, -1].sum(0), D[:, -1, -1].sum()
    med = float(np.round(np.median(y), 1)); sc = float(max(2.5, np.round(_mad(y), 1)))
    rss0 = float(sum(np.linalg.lstsq(Z[suj == s], y[suj == s], rcond=None)[1].sum() for s in S))

    ols = np.linalg.solve(XX, Xy); scl = np.sqrt(np.diag(np.linalg.inv(XX)) * rss0 / N)

    has = sorted(priors); PR = np.array([priors[j] for j in has] or [(0, 1)], float)

    def model(ZZ, ZX, Zy, XX, Xy, yy, mu, sdv, med, sc, rss0, N, ols, scl, PR):
        r_ = numpyro.sample("raw", dist.ImproperUniform(dist.constraints.real_vector, (), (p,)))
        f = ols + scl * r_
        numpyro.factor("p_ic", dist.StudentT(3, med, sc).log_prob(f[0]))
        raw = f[1:] / sdv
        for i, j in enumerate(has):
            numpyro.factor(f"pr{j}", dist.Normal(PR[i, 0], PR[i, 1]).log_prob(raw[j - 1]))
        numpyro.deterministic("b", jnp.concatenate([jnp.array([f[0] - jnp.dot(mu, raw)]), raw]))
        sig = _sigma(numpyro, dist, jnp, sc, rss0, N)
        sd = numpyro.sample("sd", _half_t(dist, sc).expand([q]).to_event(1))
        lc = numpyro.sample("L", dist.LKJCholesky(q, 1.))
        L = sd[:, None] * lc
        rr = yy - 2 * jnp.dot(f, Xy) + f @ XX @ f
        zr = Zy - ZX @ f
        K = jnp.eye(q) + (L.T @ ZZ @ L) / sig ** 2
        ck = _chol(jnp, K); v = zr @ L / sig ** 2
        w = _solve(ck, [v[:, i] for i in range(q)])
        numpyro.factor("ll", -N * jnp.log(sig) - rr / (2 * sig ** 2) + sum((x ** 2).sum() for x in w) / 2
                       - sum(jnp.log(ck[i][i]) for i in range(q)).sum())
    g, div = _sample(("single", len(S), p, q, *has), model,
                     (ZZ, ZX, Zy, XX, Xy, yy, mu, sdv, med, sc, rss0, N, ols, scl, PR), seed, warmup, draws)
    return dict(b=g["b"], div=div, rhat=worst_rhat(g["b"]))


def ratio(x, positive=True):
    """Evidence ratio of a one-sided hypothesis: posterior odds from the draws (inf when no draw is against)."""
    x = np.ravel(x); k = int((x > 0).sum() if positive else (x < 0).sum())
    return np.inf if k == len(x) else k / (len(x) - k)


def bf01(x, mean, sd):
    """Savage-Dickey ratio for a coefficient of zero under a normal prior (kernel density of the draws)."""
    x = np.ravel(x)
    return float(stats.gaussian_kde(x)(0.)[0] / stats.norm.pdf(0., mean, sd))


def est(x):
    x = np.ravel(x)
    return float(x.mean()), float(np.quantile(x, .025)), float(np.quantile(x, .975))


def _type2(C, d, c, lm, t1, t2):
    """Log-likelihood of HMeta-d per chain and participant; cells under 1e-5 are set to it, as in the JAGS file."""
    P = special.ndtr
    ll = 0.
    N, S = C[:, :8].sum(1), C[:, 8:].sum(1)
    h, f = P(d / 2 - c), P(-d / 2 - c)
    for k, n, q in ((C[:, 12:].sum(1), S, h), (C[:, 4:8].sum(1), N, f)):
        q = np.clip(q, 1e-12, 1 - 1e-12); ll = ll + k * np.log(q) + (n - k) * np.log1p(-q)
    half = np.exp(lm) * d / 2
    for side, o in ((-1, 0), (1, 8)):
        m = side * half
        g = P(t1 - m[..., None]); a = P(c - m)
        lo = np.stack([g[..., 0], g[..., 1] - g[..., 0], g[..., 2] - g[..., 1], a - g[..., 2]], -1) / a[..., None]
        g = P(m[..., None] - t2); a = P(m - c)
        up = np.stack([a - g[..., 0], g[..., 0] - g[..., 1], g[..., 1] - g[..., 2], g[..., 2]], -1) / a[..., None]
        for p, n in ((lo, C[:, o:o + 4]), (up, C[:, o + 4:o + 8])):
            p = np.maximum(p, 1e-5)
            ll = ll + (n * np.log(p / p.sum(-1, keepdims=True))).sum(-1)
    return ll


def hmetad(counts, seed, burn=10000, keep=10000):
    """HMeta-d for one group (the model of Bayes_metad_group_R.txt), four chains per seed.

    counts: participants x 16, left stimuli then right, responses from sure left to sure right. JAGS is not
    a Python package, so the same model is sampled here by random-walk Metropolis, one parameter of every
    participant at a time, with the code's 10000 iterations after 10000 of burn-in. The prior on the sorted
    criteria equals ordered criteria with the same normal prior. Returns draws of mu_logMratio, every fifth."""
    np.seterr(over="ignore", divide="ignore", invalid="ignore")      # proposals far out early in the burn-in
    seed = list(np.atleast_1d(seed)); G = [np.random.default_rng(int(s)) for s in seed]
    C = np.asarray(counts, float); n = len(C); K = 4 * len(seed)
    rn = lambda *q: np.concatenate([g.standard_normal((4, *q)) for g in G])
    ru = lambda *q: np.log(np.concatenate([g.random((4, *q)) for g in G]))
    pad = C + 1 / 8
    zh, zf = (stats.norm.ppf(pad[:, i + 4:i + 8].sum(1) / pad[:, i:i + 8].sum(1)) for i in (8, 0))
    th = dict(d=zh - zf + .1 * rn(n), c=-(zh + zf) / 2 + .1 * rn(n), lm=-.5 + .2 * rn(n))
    th["t1"] = th["c"][..., None] + np.array([-1.5, -1., -.5]) + .02 * rn(n, 3)
    th["t2"] = th["c"][..., None] + np.array([.5, 1., 1.5]) + .02 * rn(n, 3)
    hy = dict(mu_d=np.ones(K), s_d=np.full(K, .5), mu_c=np.zeros(K), s_c=np.full(K, .5), mu_2=np.ones(K), s_2=np.full(K, .7),
              mu=np.full(K, -.5), eps=np.full(K, .5), sdel=np.full(K, .5))
    lp = lambda x, m, s: -.5 * ((x - m) / s) ** 2 - np.log(s)
    def prior(t, name):
        h = {k: v[:, None] for k, v in hy.items()}
        if name == "d": return lp(t, h["mu_d"], h["s_d"])
        if name == "c": return lp(t, h["mu_c"], h["s_c"])
        if name == "lm": return lp(t, h["mu"], h["eps"] * h["sdel"])
        sg = -1 if name == "t1" else 1
        ok = (np.diff(t, axis=-1) > 0).all(-1)
        return np.where(ok, lp(t, sg * hy["mu_2"][:, None, None], hy["s_2"][:, None, None]).sum(-1), -np.inf)
    moves = [("d", None), ("c", None), ("lm", None)] + [(k, j) for k in ("t1", "t2") for j in range(3)]
    step = {m: np.full((K, n), .2) for m in moves}
    hs = {k: np.full(K, .2) for k in ("s_d", "s_c", "s_2", "eps", "sdel", "shift", "scale")}
    L = _type2(C, **th); out = []
    def gibbs(x, sd):                                   # mean of a normal with prior N(0, 10)
        m = x.shape[1]; v = 1 / (m / sd ** 2 + .01)
        return v * x.sum(1) / sd ** 2 + np.sqrt(v) * rn()
    for it in range(burn + keep):
        rate = min(.2, 5 / np.sqrt(it + 1)) if it < burn else 0
        for m in moves:
            k, j = m; new = th[k].copy(); e = step[m] * rn(n)
            if j is None: new += e
            else: new[..., j] += e
            L2 = _type2(C, **{**th, k: new})
            acc = ru(n) < L2 - L + prior(new, k) - prior(th[k], k)
            th[k] = np.where(acc if j is None else acc[..., None], new, th[k]); L = np.where(acc, L2, L)
            if rate: step[m] *= np.exp(rate * (acc - .44))
        crit = np.concatenate([-th["t1"], th["t2"]], 2).reshape(K, -1)
        hy["mu_d"], hy["mu_c"], hy["mu_2"] = gibbs(th["d"], hy["s_d"]), gibbs(th["c"], hy["s_c"]), gibbs(crit, hy["s_2"])
        tau = hy["eps"] * hy["sdel"]; v = 1 / (n / tau ** 2 + 1)
        hy["mu"] = v * th["lm"].sum(1) / tau ** 2 + np.sqrt(v) * rn()
        for k, x, mu in (("s_d", th["d"], "mu_d"), ("s_c", th["c"], "mu_c"), ("s_2", crit, "mu_2")):
            o = hy[k]; w = o * np.exp(hs[k] * rn())
            f = lambda q: lp(x, hy[mu][:, None], q[:, None]).sum(1) - q ** 2 / 200 + np.log(q)
            acc = ru() < f(w) - f(o); hy[k] = np.where(acc, w, o)
            if rate: hs[k] *= np.exp(rate * (acc - .44))
        f = lambda e, s: np.where((e > 0) & (e < 1), lp(th["lm"], hy["mu"][:, None], np.maximum(e * s, 1e-12)[:, None]).sum(1) - s ** 2 / 2 + np.log(s), -np.inf)
        for k in ("eps", "sdel"):
            new = {**{q: hy[q] for q in ("eps", "sdel")}}
            new[k] = new[k] + hs[k] * rn() if k == "eps" else new[k] * np.exp(hs[k] * rn())
            acc = ru() < f(new["eps"], new["sdel"]) - f(hy["eps"], hy["sdel"]); hy[k] = np.where(acc, new[k], hy[k])
            if rate: hs[k] *= np.exp(rate * (acc - .44))
        # joint moves, so that the group mean and spread mix: shift all log M-ratios with their mean ...
        e = hs["shift"] * rn(); lm = th["lm"] + e[:, None]; L2 = _type2(C, **{**th, "lm": lm})
        acc = ru() < (L2 - L).sum(1) - ((hy["mu"] + e) ** 2 - hy["mu"] ** 2) / 2
        th["lm"] = np.where(acc[:, None], lm, th["lm"]); hy["mu"] = hy["mu"] + acc * e; L = np.where(acc[:, None], L2, L)
        if rate: hs["shift"] *= np.exp(rate * (acc - .44))
        # ... and scale their deviations with sigma_delta
        e = hs["scale"] * rn(); mu = hy["mu"][:, None]; lm = mu + (th["lm"] - mu) * np.exp(e)[:, None]
        L2 = _type2(C, **{**th, "lm": lm}); s2 = hy["sdel"] * np.exp(e)
        acc = ru() < (L2 - L).sum(1) - (s2 ** 2 - hy["sdel"] ** 2) / 2 + e
        th["lm"] = np.where(acc[:, None], lm, th["lm"]); hy["sdel"] = np.where(acc, s2, hy["sdel"]); L = np.where(acc[:, None], L2, L)
        if rate: hs["scale"] *= np.exp(rate * (acc - .44))
        if it >= burn and it % 5 == 0: out.append(hy["mu"].copy())
    mu = np.array(out).T.reshape(len(seed), 4, -1)
    return dict(mu=mu, rhat=worst_rhat(mu))


def hdi(x, level=.95):
    x = np.sort(np.ravel(x)); k = int(np.ceil(level * len(x))); w = x[k - 1:] - x[:len(x) - k + 1]
    i = w.argmin(); return float(x[i]), float(x[i + k - 1])


# ---------------------------------------------------------------- running the samplers
def run_group(jobs):
    """Run a list of (name, function name, arguments) one after the other; jobs of one shape share a compiled sampler."""
    fn = dict(nested=nested_bayes, single=single_bayes, hmetad=hmetad)
    out = {}
    for name, kind, kw in jobs:
        t0 = time.time(); out[name] = fn[kind](**kw); out[name]["seconds"] = time.time() - t0
    return out


@contextlib.contextmanager
def _pool(workers):
    """Separate processes, each limited to one linear-algebra thread."""
    env = dict(OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", JAX_PLATFORMS="cpu",
               XLA_FLAGS="--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1 --xla_cpu_max_isa=AVX2")
    old = {k: os.environ.get(k) for k in env}; os.environ.update(env)
    try:
        with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as p:
            yield p
    finally:
        for k, v in old.items():
            os.environ.pop(k) if v is None else os.environ.__setitem__(k, v)


def run_jobs(groups, workers=4):
    """Groups of jobs, each group in one process; returns {job name: result}."""
    with _pool(workers) as p:
        return {k: v for o in p.map(run_group, groups) for k, v in o.items()}


# ---------------------------------------------------------------- behaviour
def jzs(t, n1, n2, scale=.7):
    """Bayes factor for a difference, two-sample t-test with a Cauchy prior (BayesFactor's ttestBF, rscale 0.7)."""
    from scipy.integrate import quad
    n, v = n1 * n2 / (n1 + n2), n1 + n2 - 2
    f = lambda u: ((1 + n * np.exp(u) * scale ** 2) ** -.5 * (1 + t * t / ((1 + n * np.exp(u) * scale ** 2) * v)) ** (-(v + 1) / 2)
                   * (2 * np.pi) ** -.5 * np.exp(-u / 2 - np.exp(-u) / 2))          # u = log g
    return quad(f, -8, 40)[0] / (1 + t * t / v) ** (-(v + 1) / 2)


def compare(x, ssd):
    """Controls against SSD on one value per participant: means, SDs, Welch and Student t-tests, Bayes factor."""
    x, g = np.asarray(x, float), np.asarray(ssd).astype(bool); a, b = x[~g], x[g]
    w, s = stats.ttest_ind(a, b, equal_var=False), stats.ttest_ind(a, b)
    return {"controls": a.mean(), "SD controls": a.std(ddof=1), "SSD": b.mean(), "SD SSD": b.std(ddof=1), "t (Welch)": w.statistic,
            "df": w.df, "p (Welch)": w.pvalue, "p (Student)": s.pvalue, "BF10": jzs(s.statistic, len(a), len(b))}


def behaviour(H, round_conf=True):
    """Every trial kept in the preprocessed files (reading T-c), with z-scores over them and the confidence history."""
    out = []
    for h in H:
        t = h["tab"].copy(); t["suj"], t["ssd"] = h["suj"], int(h["group"] == "Patient")
        if round_conf:
            t["conf"] = t.conf.round(2)
        t["com"] = t.ch_mind.fillna(0).astype(int); t["low"] = t.conf < .5
        by = t.set_index("trial").conf
        prev = np.column_stack([by.reindex(t.trial - k).values for k in range(1, 6)])
        t["hist_all5"] = prev.mean(1)                       # the five trials before, all of them in the file
        t["hist_last5"] = t.conf.shift(1).rolling(5).mean()  # the last five trials in the file, rejected ones skipped
        out.append(t)
    return pd.concat(out, ignore_index=True)


def within(t, *cols):
    """z-score columns within participant."""
    return t.assign(**{"z_" + c: t.groupby("suj")[c].transform(z) for c in cols})


def side_criterion(t):
    """0.5 (z(hit) + z(false alarm)) on left answers, as analysis_master.Rmd; the sign is turned so that left is negative."""
    left, right = t[t.dir == 1].groupby("suj").cor.mean() - .01, t[t.dir == 2].groupby("suj").cor.mean()
    return -.5 * (stats.norm.ppf(left) + stats.norm.ppf(1 - right + .01)) * pd.Series(1., left.index)


def type2_counts(t):
    """Trials by participant x [stimulus left, right] x [sure left ... unsure, unsure ... sure right] (metaperf.R)."""
    out = []
    for s, u in t.groupby("suj", sort=True):
        q = ntile(u.conf.values, 4); k = np.where(u.click == 1, 3 - q, 4 + q)
        out.append(np.r_[np.bincount(k[u.dir == 1], minlength=8), np.bincount(k[u.dir == 2], minlength=8)])
    return np.array(out)


def onset_design(t, signal):
    """Fixed and random designs of the regressions of confidence on onset (readings M-a with signal, M-b without)."""
    o, c, g = t.z_movRT.values, t.cor.values.astype(float), t.ssd.values.astype(float); one = np.ones(len(t))
    X = [one, o, c, g, o * c, o * g, c * g, o * c * g]; Z = [one, o, c]
    if signal:
        s = t.z_signal.values; X = X + [s * x for x in X]; Z = Z + [s]
    return np.column_stack(X), np.column_stack(Z)


def history_design(t, rt, hist):
    """The supplement's confidence ~ accuracy * group * (RT + history) + (accuracy + RT + history | participant)."""
    c, g, o, h = (t[k].values.astype(float) for k in ("cor", "ssd", rt, hist)); one = np.ones(len(t))
    return (np.column_stack([one, h, o, c, g, c * g, h * g, o * g, h * c, o * c, h * c * g, o * c * g]),
            np.column_stack([one, c, o, h]))


# ---------------------------------------------------------------- time-frequency (EEGLAB newtimef)
def tf_setup(frames=194, tlim=(-500., 1000.)):
    """Frequencies, wavelets and output times of newtimef([3 0.5], 'freqs',[4 45], 'padratio',16)."""
    win = max(2 ** (int(np.ceil(np.log2(frames))) - 3), 4)
    grid = np.linspace(0, SRATE / 2, win // 2 * 16 + 1)[1:]
    f = np.linspace(4, 45, ((grid >= 4) & (grid <= 45)).sum())
    cyc = np.linspace(3, 3 * 45 / 4 * .5, len(f))
    W = []
    for fk, c in zip(f / SRATE, cyc):
        st = c / (2 * np.pi * fk); h = int(np.floor(st * 3.5)); t = np.arange(-h, h + 1)
        W.append(np.exp(-t ** 2 / (2 * st ** 2)) * np.exp(2j * np.pi * fk * t) / np.sqrt(st * np.sqrt(np.pi)))
    L = max(map(len, W)); sr = 1000 * (frames - 1) / (tlim[1] - tlim[0]); wt = 500 * L / sr
    tv = np.linspace(tlim[0] + wt, tlim[1] - wt, min(200, frames - win, frames - L))
    idx = np.floor((tv - tlim[0]) / 1000 * sr + 1 + .5).astype(int) - 1
    return f, cyc, W, idx, np.linspace(tlim[0], tlim[1], frames)[idx]


def tf_power(x, setup):
    """Single-trial wavelet power: trials x frequencies x times (each window's mean removed, as timefreq.m)."""
    f, _, W, idx, _ = setup
    out = np.empty((len(x), len(f), len(idx)), np.float32)
    for k, w in enumerate(W):
        h = len(w) // 2
        seg = np.lib.stride_tricks.sliding_window_view(x, len(w), axis=1)[:, idx - h]
        seg = seg - seg.mean(2, keepdims=True)
        out[:, k] = np.abs(seg @ w) ** 2
    return out


def ersp(P, times):
    """10 log10 of mean power over trials, relative to its mean before time zero (newtimef defaults)."""
    m = P.mean(0, dtype=float)
    return 10 * np.log10(m / m[:, times < 0].mean(1, keepdims=True))
